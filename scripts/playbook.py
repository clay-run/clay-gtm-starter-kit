#!/usr/bin/env python3
"""
The learning loop for the Clay GTM starter kit.

  playbook.py init [folder]        create my-playbook/ (never overwrites a file)
  playbook.py status               list the saved sessions that are not reviewed yet
  playbook.py capture              turn finished sessions into short, redacted notes
  playbook.py mark-reviewed NAME   mark a session note as reviewed (or "all")

  playbook.py hook-start           SessionStart hook
  playbook.py hook-end             SessionEnd hook

No my-playbook/ folder means no capture. Everything stays in that folder: this
script has no network code. It uses the standard library only (Python 3.9+).
"""
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

PLUGIN = "clay-gtm-starter-kit"
ROOT = Path(__file__).resolve().parent.parent
FOLDER = "my-playbook"
MAX_TURN = 3000      # characters kept from one message you typed
MAX_BEFORE = 700     # characters kept from the end of the reply before it
MAX_COMMAND = 300

REDACT = [
    (re.compile(r"\b(?:sk|rk|pk)[-_][A-Za-z0-9_\-]{16,}"), "[KEY]"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}"), "[KEY]"),
    (re.compile(r"\bxox[abposr]-[A-Za-z0-9\-]{10,}"), "[KEY]"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[KEY]"),
    (re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]*"), "[KEY]"),
    (re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{16,}"), "Bearer [KEY]"),
    (re.compile(r"(?i)((?:api|access|secret|auth)[_\- ]?(?:key|token)|password|passwd|token|secret)"
                r"(\"?\s*[:=]\s*\"?)[^\s\"',}]{6,}"), r"\1\2[KEY]"),
    (re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"), "[EMAIL]"),
    (re.compile(r"(?i)(?:https?://)?(?:[a-z]{2,3}\.)?linkedin\.com/in/[^\s\"')>]+"), "[LINKEDIN]"),
    (re.compile(r"(?<![\w/.\-])\+\d{1,3}[\s.\-]?\(?\d{1,4}\)?(?:[\s.\-]?\d{2,4}){2,4}(?![\w/\-]|\.\d)"), "[PHONE]"),
    (re.compile(r"(?<![\w/.\-])\(?\d{3}\)?[\s.\-]\d{3}[\s.\-]\d{4}\b(?![\w/\-]|\.\d)"), "[PHONE]"),
]

# Text that Claude Code adds to a user message. A person did not type it.
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
INJECTED = ("<command-", "<local-command", "<system-reminder", "<task-notification",
            "[Request interrupted", "Base directory for this skill", "Caveat:", "Stop hook feedback")
CLAY_COMMAND = re.compile(r"(?:^|[;&|(\n])\s*(clay\s+[^;&|\n)]*)")
REJECTED = "The user doesn't want to"


def redact(text):
    for pattern, label in REDACT:
        text = pattern.sub(label, text)
    return text


def find_playbook(start=None):
    """my-playbook/ in this folder or the nearest parent, or None."""
    here = Path(start or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()).resolve()
    for folder in (here, *here.parents):
        if (folder / FOLDER / "rules.md").is_file():
            return folder / FOLDER
    return None


# ── reading a session ─────────────────────────────────────────────────────────

def load(path):
    records = []
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            if isinstance(rec, dict) and not rec.get("isSidechain"):
                records.append(rec)
    return records


def blocks(rec):
    content = (rec.get("message") or {}).get("content")
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return [b for b in (content or []) if isinstance(b, dict)]


def text_of(rec):
    return "\n".join(b.get("text") or "" for b in blocks(rec) if b.get("type") == "text")


def result_text(block):
    content = block.get("content")
    if isinstance(content, list):
        return "\n".join(c.get("text") or "" for c in content if isinstance(c, dict))
    return content if isinstance(content, str) else ""


def skill_named(rec):
    """The kit skill that this record starts, by tool call or typed command."""
    if rec.get("type") == "assistant":
        for b in blocks(rec):
            if b.get("type") == "tool_use" and b.get("name") == "Skill":
                name = str((b.get("input") or {}).get("skill") or "")
                if name.startswith(PLUGIN + ":"):
                    return name.split(":", 1)[1]
    elif rec.get("type") == "user":
        m = re.search(r"<command-name>/?%s:([\w-]+)" % re.escape(PLUGIN), text_of(rec))
        if m:
            return m.group(1)
    return None


def clay_calls(rec):
    calls = []
    if rec.get("type") == "assistant":
        for b in blocks(rec):
            if b.get("type") != "tool_use":
                continue
            name = str(b.get("name") or "")
            if name == "Bash":
                command = str((b.get("input") or {}).get("command") or "")
                calls += [c.strip() for c in CLAY_COMMAND.findall(command)]
            elif name.startswith("mcp__") and "clay" in name.lower():
                calls.append(name)
    return calls


def note_from(records):
    """The markdown body for a session, or None when it has nothing to learn from."""
    # /learn reads the open conversation itself, so what came before it is done.
    for i in range(len(records) - 1, -1, -1):
        if skill_named(records[i]) == "learn":
            records = records[i + 1:]
            break
    if not any(skill_named(r) == "gtm-architect" or clay_calls(r) for r in records):
        return None

    lines, before, tools, turns = [], "", {}, 0

    def said(label, text):
        if before.strip():
            tail = before.strip()
            tail = ("..." + tail[-MAX_BEFORE:]) if len(tail) > MAX_BEFORE else tail
            lines.append("**Claude, just before:**\n\n" + quote(tail) + "\n")
        lines.append(f"**{label}:**\n\n" + quote(text[:MAX_TURN]) + "\n")

    for rec in records:
        kind = rec.get("type")
        if kind == "assistant":
            text = text_of(rec)
            if text.strip():
                before = text
            for b in blocks(rec):
                if b.get("type") == "tool_use":
                    tools[b.get("id")] = str(b.get("name") or "")
            for call in clay_calls(rec):
                lines.append(f"- ran `{call[:MAX_COMMAND].replace('`', '')}`\n")
        elif kind == "user" and not rec.get("isMeta"):
            results = [b for b in blocks(rec) if b.get("type") == "tool_result"]
            for b in results:
                text = result_text(b)
                if tools.get(b.get("tool_use_id")) == "AskUserQuestion":
                    said("You answered", text)
                    turns += 1
                elif text.startswith(REJECTED):
                    said("You rejected a step", text)
                    turns += 1
            text = REMINDER.sub("", text_of(rec)).strip()
            if not results and text and not text.startswith(INJECTED):
                said("You", text)
                before, turns = "", turns + 1
    return redact("\n".join(lines)) if turns else None


def quote(text):
    return "\n".join("> " + line for line in text.splitlines())


# ── files ─────────────────────────────────────────────────────────────────────

def pending_dir(book):
    folder = book / "sessions" / ".pending"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def reviewed(book):
    path = book / "sessions" / ".reviewed"
    return set(path.read_text().split("\n")) if path.is_file() else set()


def unreviewed(book):
    done = reviewed(book)
    notes = sorted((book / "sessions").glob("*.md"))
    return [n for n in notes if f"{n.name} {digest(n)}" not in done]


def capture(book):
    made = 0
    for job in sorted(pending_dir(book).glob("*.json")):
        try:
            entry = json.loads(job.read_text())
            transcript = Path(entry["transcript"])
            if transcript.is_file():
                body = note_from(load(transcript))
                if body:
                    name = f"{entry['ended'][:10]}-{entry['session'][:8]}.md"
                    for old in (book / "sessions").glob(f"*-{entry['session'][:8]}.md"):
                        old.unlink()       # a resumed session replaces its older note
                    head = f"# Session {entry['session'][:8]}, {entry['ended'][:10]}\n\n"
                    (book / "sessions" / name).write_text(head + body, encoding="utf-8")
                    made += 1
        except Exception as error:         # one bad file must not block the rest
            print(f"skipped {job.name}: {error}", file=sys.stderr)
        job.unlink()
    return made


def init(folder):
    target = Path(folder).resolve() / FOLDER
    made = []
    for source in sorted((ROOT / "playbook-template").rglob("*")):
        if not source.is_file():
            continue
        name = source.relative_to(ROOT / "playbook-template")
        # packaging tools drop dotfiles, so the template ships this one without the dot
        dest = target / (".gitignore" if str(name) == "gitignore.txt" else name)
        if dest.exists():
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, dest)
        made.append(str(dest.relative_to(target)))
    (target / "sessions").mkdir(exist_ok=True)
    print(f"{target}: " + ("created " + ", ".join(made) if made else "already set up, nothing changed"))


# ── hooks ─────────────────────────────────────────────────────────────────────

def hook_input():
    try:
        data = json.loads(sys.stdin.read() or "{}")
        return data if isinstance(data, dict) else {}
    except ValueError:
        return {}


def hook_end():
    """SessionEnd hooks have about a second, so only leave a small job file."""
    data = hook_input()
    session, transcript = str(data.get("session_id") or ""), data.get("transcript_path")
    book = find_playbook(data.get("cwd"))
    if book and transcript and re.fullmatch(r"[A-Za-z0-9-]{8,64}", session):
        now = dt.datetime.now().isoformat(timespec="seconds")
        (pending_dir(book) / f"{session}.json").write_text(
            json.dumps({"session": session, "transcript": transcript, "ended": now}))


def hook_start():
    data = hook_input()
    book = find_playbook(data.get("cwd"))
    if not book:
        return
    if any(pending_dir(book).glob("*.json")):
        # in the background, so a long session never delays the start of the next one
        subprocess.Popen([sys.executable, __file__, "capture", str(book)], stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    waiting = len(unreviewed(book))
    context = (f"This project has a team playbook at {book}. For any Clay or go-to-market work, read "
               f"business.md and rules.md there first. Rules in it override the defaults of {PLUGIN}.")
    out = {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}}
    if waiting >= 3 and data.get("source") == "startup":
        out["systemMessage"] = f"{waiting} Clay sessions are ready to learn from. Run /{PLUGIN}:learn"
    print(json.dumps(out))


def main(argv):
    command = argv[0] if argv else "help"
    if command in ("hook-start", "hook-end"):
        try:
            hook_start() if command == "hook-start" else hook_end()
        except Exception:
            pass                            # a hook must never get in the way of a session
        return 0
    if command == "init":
        init(argv[1] if len(argv) > 1 else os.getcwd())
        return 0
    if command not in ("capture", "status", "mark-reviewed"):
        print(__doc__)
        return 0 if command == "help" else 2
    book = Path(argv[1]) if command == "capture" and len(argv) > 1 else find_playbook()
    if not book:
        print("No my-playbook folder here. Run the setup-playbook skill first.")
        return 1
    if command == "capture":
        print(f"{capture(book)} new session note(s)")
    elif command == "status":
        capture(book)
        notes = unreviewed(book)
        print(f"Playbook: {book}\nTo review: {len(notes)}")
        for n in notes:
            print(f"  {n}")
    else:
        wanted = {Path(a).name for a in argv[1:]}
        notes = [n for n in unreviewed(book) if "all" in wanted or n.name in wanted]
        missing = wanted - {"all"} - {p.name for p in (book / "sessions").glob("*.md")}
        with open(book / "sessions" / ".reviewed", "a") as f:
            f.writelines(f"{n.name} {digest(n)}\n" for n in notes)
        print(f"Marked {len(notes)} as reviewed")
        if missing or not wanted:
            print("No such note: " + (", ".join(sorted(missing)) or "give a note name, or all"))
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
