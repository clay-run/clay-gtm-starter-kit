# Code for workflow steps

Use these functions in the code steps of a Clay workflow. Do not write new versions. Each one handles blank and wrong input.

**How to use one:** copy the function above your `handler`, read the inputs with `context.get_input("name")`, and return named outputs. Code steps use Python with the standard library only. They have no network access, and they stop after one second. Read notes W6 to W8 in `clay-notes.md` first.

**Test before you add the step.** Use a real value, a blank and a zero:

```bash
clay workflows code test --file step.py --inputs '{"website":"https://www.example.com/about"}'
```

**In a table?** Use the same logic in a formula column, and read notes S1, T6 and E6 for the traps of formulas.

## A full step

This one cleans the keys that you match on. It returns every output on every path, as text.

```python
import re

def clean_domain(website):
    text = re.sub(r"^https?://", "", str(website or "").strip().lower())
    return re.split(r"[/?#:]", re.sub(r"^www\.", "", text))[0]

def handler(context):
    result = {"domain": "", "status": "no_domain"}
    domain = clean_domain(context.get_input("website"))
    if "." in domain:
        result = {"domain": domain, "status": "ok"}
    return result
```

`clean_domain` keeps subdomains. Send social, booking, site builder and free email hosts to a separate path.

## Name key

Use the same function on both sides, or nothing matches.

```python
import re
import unicodedata

def name_key(name, german=False):
    text = unicodedata.normalize("NFD", str(name or "").casefold())
    text = "".join(c for c in text if not unicodedata.combining(c)).replace("&", " and ")
    if german:
        text = re.sub(r"([aou])e", r"\1", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    text = re.sub(r"\b(inc|llc|ltd|limited|corp|corporation|gmbh|ag|plc|bv|sarl|pty)\b", " ", text)
    return " ".join(text.split())
```

- For German names, set `german=True` on both sides. Then "Müller" and "Mueller" are equal.
- Compare with "equals", not "contains".
- Add the city or postcode. A name alone is never enough.
- If one source cuts long names, cut both keys to the same length, a little shorter than its limit.
- A name in another script, such as Japanese, gives a blank key. Send it to review.

## Phone key

```python
import re

def phone_key(phone):
    digits = re.sub(r"\D", "", str(phone or ""))
    return digits[-10:] if len(digits) >= 10 else ""
```

For the US and Canada. In other countries, use the full number with the country code.

**A blank key must never reach a lookup.** It can match every record that is also blank. Put a conditional before the lookup, and send blank keys to another path.

## Number, with zero as unknown

Use this for headcount, revenue and funding. Providers often send 0 when they do not know.

```python
def known_number(value):
    try:
        number = float(str(value).replace(",", "").strip())
    except ValueError:
        return None
    return number if 0 < number < float("inf") else None

def first_known(*values):
    for value in values:
        number = known_number(value)
        if number is not None:
            return number
    return None
```

**In a waterfall,** run the next provider only when `first_known` of the earlier ones is `None`. Test the field, not the step: a provider can find the company and still have no headcount. If a declared output is a number, do not return `None`. Return a text output such as `"unknown"` next to it.

## Final email: the stored one if it is good, then the first valid one

```python
def final_email(stored, stored_ok, found):
    """found: a list of (email, is_valid) in the order of the waterfall."""
    failed = str(stored or "").strip().lower()
    if failed and stored_ok is True:
        return failed
    for email, is_valid in found:
        email = str(email or "").strip().lower()
        if email and is_valid is True and email != failed:
            return email
    return ""
```

The last test stops a provider from giving back the address that just failed. `is True` accepts only a clear pass, so change what your validator returns into `True` first.

## The company to use for a contact

This stops the old employer from coming back after a person moved.

```python
def company_for_contact(current_company, has_moved, crm_company):
    if current_company:
        return current_company
    return (crm_company or "") if has_moved is False else ""
```

If nobody checked for a move, the answer is blank. Send it to review.

## Pick a rep, always the same one for the same person

```python
def pick_rep(email, reps):
    key = str(email or "").strip().lower()
    if not key or not reps:
        return ""
    number = 0
    for letter in key:
        number = (number * 31 + ord(letter)) % 1000003
    return sorted(reps)[number % len(reps)]
```

`reps` is the list of active reps for that region and size. It spreads leads about evenly over time. It does not look at who is busy. If the list of reps changes, some people get a different rep, so save the owner the first time.

## Score, when some inputs are missing

A missing input is not zero. This scores on the inputs that you know. It gives no score if a required input is blank, or if you know less than 60% of the model.

```python
def score(parts, minimum_known=60):
    """parts: a list of {"name", "max", "points", "required"}. Unknown points are None or ""."""
    known, missing = [], []
    for part in parts:
        try:
            points = float(part.get("points"))
            if points != points:
                raise ValueError("not a number")
            known.append((min(max(points, 0), part["max"]), part))
        except (TypeError, ValueError):
            missing.append(part)
    possible = sum(part["max"] for _, part in known)
    coverage = int(100 * possible / sum(part["max"] for part in parts) + 0.5)
    strong = sorted((k for k in known if k[0] > 0), key=lambda k: -k[0])[:3]
    reason = "Strong: " + (", ".join(part["name"] for _, part in strong) or "nothing")
    if missing:
        reason += ". Missing: " + ", ".join(part["name"] for part in missing)
    result = {"score": 0, "scored": False, "coverage": coverage, "reason": reason + "."}
    if coverage >= minimum_known and not any(part.get("required") for part in missing):
        result["score"] = int(100 * sum(points for points, _ in known) / possible + 0.5)
        result["scored"] = True
    return result
```

A confirmed "no" is 0 points. "Could not find out" is blank. Keep them different. Read `scored` before you use `score`: a 0 with `scored` false means "not enough data", not a bad account.

## Search again only while you have too few people

Test the total of all searches. An "is it empty?" test stops after one person.

```python
def need_more_people(searches, people_needed):
    """searches: a list with the people list of each search."""
    return sum(len(people or []) for people in searches) < people_needed
```

## Does this email belong to this person?

A valid address can belong to a colleague. If this is false, send it to review. Do not delete it: `jd@` or a nickname can be correct.

```python
import re
import unicodedata

def email_fits_person(email, first_name, last_name):
    def letters(text):
        text = unicodedata.normalize("NFD", str(text or "").casefold())
        return re.sub(r"[^a-z]", "", text)
    box = letters(str(email or "").split("@")[0])
    first, last = letters(first_name), letters(last_name)
    if not box or not first or not last:
        return False
    return ((len(first) > 2 and first in box) or (len(last) > 2 and last in box)
            or box == first + last[0] or box == first[0] + last)
```

## Safe to send?

This check blocks when it does not know. A check that never ran is not a "no".

```python
def safe_to_send(checks, email_status, sender_mailbox):
    """checks: {"opted_out", "bounced", "replied", "in_a_sequence", "open_deal"}, each True or False."""
    names = ("opted_out", "bounced", "replied", "in_a_sequence", "open_deal")
    return (all(checks.get(name) is False for name in names)
            and email_status == "valid" and bool(sender_mailbox))
```

Change what your sequencer and validator return into `False` and `"valid"` first. Never turn a blank into `False`.

## Open places for a rep this week

The weekly number, but never more than the mailbox can still send after the follow-ups that are already planned.

```python
def open_places(mailbox_connected, weekly_new_people, added_this_week,
                mailbox_weekly_limit, emails_already_planned, emails_in_first_week=2):
    try:
        left = int(weekly_new_people) - int(added_this_week)
        room = (int(mailbox_weekly_limit) - int(emails_already_planned)) // int(emails_in_first_week)
    except (TypeError, ValueError, ZeroDivisionError):
        return 0
    return max(0, min(left, room)) if mailbox_connected is True else 0
```

`emails_in_first_week` is how many steps a new person gets in the first week. A missing number gives 0 places.

## Is it safe to set this parent?

It stops an account from being its own parent, and it stops a loop.

```python
def safe_parent(account_id, parent_id, ids_above_parent):
    """ids_above_parent: every account above the new parent. [] if there are none, None if unknown."""
    return (bool(account_id) and bool(parent_id) and account_id != parent_id
            and isinstance(ids_above_parent, list) and account_id not in ids_above_parent)
```

If the list is missing, the answer is no.
