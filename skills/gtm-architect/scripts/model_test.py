#!/usr/bin/env python3
"""Compare prompts and models for one Claygent step, on the user's own rows.

  models    --workflow WF
  plan      --workflow WF --prompt p1.txt [--prompt p2.txt] --models a,b,c
            --rows rows.csv --fields '{"parent":"Name of the parent"}' --web no [--repeat 2]
  run       (same workflow; uses the saved plan and spends credits)
  clean     --workflow WF   (deletes only the test steps that "plan" made)

rows.csv: one column for each {{variable}} in the prompt, and one column
expected_<field> for each field you want to check. Accept more than one right
answer with "|". Leave expected_<field> blank if nobody knows the answer.

It needs a test workflow: clay workflows create --name "Model test".
Python standard library only. State: ./model-test/plan.json
"""
import argparse, csv, json, os, re, statistics, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

DIR = "model-test"
PLAN = os.path.join(DIR, "plan.json")
EMPTY = {"", "not_found", "none", "null", "n/a", "unknown"}


def clay(*args, allow=()):
    p = subprocess.run(["clay", *args], capture_output=True, text=True)
    text = p.stdout.strip() or p.stderr.strip()
    try:
        out = json.loads(text)
    except ValueError:
        sys.exit(f"The clay command gave no JSON: {text[:400] or 'empty answer'}")
    err = out.get("error") if isinstance(out.get("error"), dict) else None
    if err and err.get("code") == "approval_required":
        rid = (err.get("details") or {}).get("actionApprovalRequestId")
        sys.exit(f"Clay needs the user's approval ({rid}). Show the request to the user "
                 f"with: clay approvals get {rid}\nDo not approve it for them. Then run this again.")
    if err and err.get("code") not in allow:
        sys.exit(f"Clay error: {err.get('code')}: {err.get('message')}")
    return out


def models(wf):
    """Clay lists the valid models when it rejects a name. Nothing is created."""
    out = clay("workflows", "nodes", "create", wf, "--input", json.dumps({
        "nodeType": "agent", "name": "model list", "agentName": "model list",
        "agentModel": "no-such-model", "agentPrompt": "x"}), allow=("validation_error",))
    msg = (out.get("error") or {}).get("message", "")
    m = re.search(r"Choose one of: (.*?)(?:, or omit|$)", msg)
    if not m:
        sys.exit(f"Clay did not return a model list. It said: {msg}")
    return [x.strip() for x in m.group(1).split(",")]


def plan(a):
    if os.path.exists(PLAN):
        sys.exit(f"{PLAN} exists. Run 'clean' first, or use another folder.")
    rows = list(csv.DictReader(open(a.rows, newline="", encoding="utf-8-sig")))
    fields = json.loads(a.fields)
    if not rows:
        sys.exit("The rows file is empty.")
    live = models(a.workflow)
    chosen = [m.strip() for m in a.models.split(",") if m.strip()]
    bad = [m for m in chosen if m not in live]
    if bad:
        sys.exit(f"Not in Clay's live list: {', '.join(bad)}.\nLive list: {', '.join(live)}")
    os.makedirs(DIR, exist_ok=True)
    state = {"workflow": a.workflow, "rows": rows, "fields": fields,
             "repeat": a.repeat, "limit": a.limit, "tests": []}
    total = 0
    stamp = time.strftime("%m%d-%H%M%S")  # Claygent names must be unique
    for pf in a.prompt:
        text = open(pf, encoding="utf-8").read()
        names = sorted(set(re.findall(r"\{\{\s*([\w ]+?)\s*\}\}", text)))
        missing = [n for n in names if n not in rows[0]]
        if missing:
            sys.exit(f"{pf} uses {missing}, but the rows file has no such column.")
        for m in chosen:
            label = f"{os.path.splitext(os.path.basename(pf))[0]} / {m}"
            node = clay("workflows", "nodes", "create", a.workflow, "--input", json.dumps({
                "nodeType": "agent", "name": label[:80],
                "agentName": f"model test {stamp} {label}"[:120],
                "agentModel": m, "agentPrompt": text,
                "agentInternetSearchEnabled": a.web == "yes",
                "inputSchema": {"type": "object", "properties": {n: {"type": "string"} for n in names}},
                "outputSchema": {k: {"type": "string", "description": v} for k, v in fields.items()},
            }))["nodeId"]
            state["tests"].append({"label": label, "model": m, "node": node, "vars": names})
            json.dump(state, open(PLAN, "w"), indent=1)
            state["tests"][-1]["claygent"] = clay("workflows", "nodes", "get", a.workflow, node)["node"].get("agentClaygentId")
            json.dump(state, open(PLAN, "w"), indent=1)
            est = (clay("workflows", "estimate-credits", a.workflow, "--node", node)
                   .get("estimatedCredits") or {}).get("data") or 0
            state["tests"][-1]["estimate"] = est
            json.dump(state, open(PLAN, "w"), indent=1)
            n = len(rows) * a.repeat
            total += est * n
            print(f"{label}: about {est} credits a run, {n} runs")
    print(f"\nAbout {total:g} credits in total. Nothing has run. Ask the user, then use 'run'.")


def norm(v):
    v = re.sub(r"[^\w ]", "", str(v or "").lower().replace("&", " and "))
    return re.sub(r"\s+", " ", v).strip()


def grade(got, want):
    empty = str(got or "").strip().lower() in EMPTY
    if not str(want or "").strip():
        return "unchecked"
    right = [w.strip() for w in str(want).split("|")]
    if any(w.lower() in EMPTY for w in right):
        return "right" if empty else "wrong"
    if empty:
        return "blank"
    return "right" if norm(got) in {norm(w) for w in right} else "wrong"


def one(job):
    s, t, i, k = job
    row = s["rows"][i]
    rid = clay("workflows", "nodes", "test", s["workflow"], t["node"], "--inputs",
             json.dumps({v: row.get(v) or "" for v in t["vars"]}))["runId"]
    r = clay("workflows", "runs", "get", rid, "--verbose", "--wait", str(s["limit"]))
    if r.get("status") not in ("completed", "failed", "cancelled"):
        clay("workflows", "runs", "pause", s["workflow"], rid, allow=("validation_error", "conflict", "not_found"))
        r["status"] = "too slow"
    n = (r.get("nodes") or [{}])[0]
    sec = re.match(r"(?:(\d+)m)?\s*(?:(\d+)s)?", str(r.get("duration") or ""))
    return {"test": t["label"], "row": i + 1, "try": k + 1, "status": r.get("status"),
            "answer": (n.get("outputs") or {}).get("structuredOutputs") or {},
            "credits": r.get("dataCreditsUsed") or 0, "actions": r.get("actionCreditsUsed") or 0,
            "seconds": int(sec[1] or 0) * 60 + int(sec[2] or 0) if sec else 0, "run": rid}


def run(a):
    s = json.load(open(PLAN))
    # Every row goes to all tests before the next row, so a busy hour hits each model equally.
    jobs = [(s, t, i, k) for k in range(s["repeat"]) for i in range(len(s["rows"])) for t in s["tests"]]
    # One run first: it shows an approval request or a broken prompt before the rest start.
    done = [one(jobs[0])]
    with ThreadPoolExecutor(6) as ex:
        for n, d in enumerate(ex.map(one, jobs[1:]), 2):
            done.append(d)
            if n % 10 == 0:
                print(f"{n} of {len(jobs)} runs finished", file=sys.stderr)
    out = []
    print(f"{'prompt / model':42} right wrong blank failed  same  credits  est.  sec")
    for t in s["tests"]:
        mine = [d for d in done if d["test"] == t["label"]]
        c = dict(right=0, wrong=0, blank=0, unchecked=0)
        failed = sum(d["status"] != "completed" for d in mine)
        for d in mine:
            for f in s["fields"]:
                want = s["rows"][d["row"] - 1].get("expected_" + f, "")
                g = "failed" if d["status"] != "completed" else grade(d["answer"].get(f), want)
                if g in c:
                    c[g] += 1
                out.append({k: d[k] for k in ("test", "row", "try", "status", "credits", "seconds", "run")}
                           | {"field": f, "answer": d["answer"].get(f, ""), "expected": want, "grade": g})
        same = 0
        for i in range(1, len(s["rows"]) + 1):
            got = {json.dumps({k: norm(v) for k, v in d["answer"].items()}, sort_keys=True)
                   for d in mine if d["row"] == i and d["status"] == "completed"}
            same += len(got) == 1
        cr = sum(d["credits"] for d in mine) / len(mine)
        print(f"{t['label'][:42]:42} {c['right']:5} {c['wrong']:5} {c['blank']:5} {failed:6} "
              f"{(str(same) + '/' + str(len(s['rows']))) if s['repeat'] > 1 else '-':>5} {cr:8.2f} {t.get('estimate') or 0:5g} "
              f"{statistics.median(d['seconds'] for d in mine):4g}")
    f = os.path.join(DIR, "results.csv")
    with open(f, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(f"\nEvery answer: {f}. Read each 'wrong' row: the expected value can be the wrong one.")
    if any(t.get("estimate") and not sum(d["credits"] for d in done if d["test"] == t["label"]) for t in s["tests"]):
        print("A model with an estimate shows 0 measured credits. Compare on the estimate, and check the workspace's usage page.")
    if any(d["status"] == "too slow" for d in done):
        print("Some runs passed the time limit. Clay can be busy: run those rows again before you blame the model.")
    if any(o["grade"] == "unchecked" for o in out):
        print("Some rows have no expected value. A person must read those.")


def clean(a):
    s = json.load(open(PLAN))
    for t in s["tests"]:
        clay("workflows", "nodes", "delete", s["workflow"], t["node"], allow=("not_found",))
        print("deleted step:", t["label"])
    os.rename(PLAN, os.path.join(DIR, "plan.done.json"))
    print("These test Claygents stay in the workspace. Each one needs the user's approval to delete:")
    for t in s["tests"]:
        if t.get("claygent"):
            print("  clay claygents delete", t["claygent"], " #", t["label"])
    print("The workflow stays. To delete a workflow you must be a workspace admin.")


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("command", choices=["models", "plan", "run", "clean"])
p.add_argument("--workflow")
p.add_argument("--prompt", action="append", default=[])
p.add_argument("--models", default="")
p.add_argument("--rows")
p.add_argument("--fields", default="{}")
p.add_argument("--repeat", type=int, default=2)
p.add_argument("--web", choices=["yes", "no"], help="may the agent search the web? Use the same value as in the real step")
p.add_argument("--limit", type=int, default=300, help="seconds before a run counts as failed")
if __name__ == "__main__":
    a = p.parse_args()
    if a.command == "models":
        if not a.workflow:
            p.error("models needs --workflow")
        print("\n".join(models(a.workflow)))
    elif a.command == "plan":
        if not (a.workflow and a.prompt and a.models and a.rows and a.web and a.fields != "{}"):
            p.error("plan needs --workflow, --prompt, --models, --rows, --fields and --web")
        plan(a)
    elif not os.path.exists(PLAN):
        p.error(f"no {PLAN} in this folder. Use 'plan' first.")
    else:
        {"run": run, "clean": clean}[a.command](a)
