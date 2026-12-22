# Formulas that work

Copy these, then change the names. In a Clay table, `{{Column}}` is a column. In a workflow, use the same logic in a code step.

Test each one with a real value, a blank and a zero.

## Domain

```javascript
({{Website}} || "").toLowerCase().trim()
  .replace(/^https?:\/\//, "").replace(/^www\./, "")
  .split(/[\/?#:]/)[0]
```

This keeps subdomains. Send social, booking, site builder and free email hosts to a separate path.

## Name keys

Use the same steps on both sides, or nothing matches.

```javascript
({{Company}} || "").toLowerCase()
  .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
  .replace(/&/g, " and ")
  .replace(/[^a-z0-9]+/g, " ")
  .replace(/\b(inc|llc|ltd|limited|corp|corporation|gmbh|ag|plc|bv|sarl|pty)\b/g, " ")
  .replace(/\s+/g, " ").trim()
```

- For German names, add `.replace(/([aou])e/g, "$1")` after the accent line, on both sides. Then "Müller" and "Mueller" are equal.
- Compare with "equals", not "contains".
- Add the city or postcode. A name alone is never enough.
- If one source cuts long names, cut both keys to the same length, a little shorter than its limit.

## Phone key

```javascript
({{Phone}} || "").replace(/\D/g, "").slice(-10)
```

For the US and Canada. In other countries, use the full number with the country code. Treat fewer than 10 digits as blank.

## A key that is never empty

A lookup with an empty key can match every record that is also empty. Do not run the lookup, or use a value that cannot exist.

```javascript
{{Clean Domain}} || "~~none~~"
```

## Waterfall: run the next step only when the field is missing

Test the **field**, not the step. A provider can find the company and still have no headcount.

```javascript
!({{Provider A}} && {{Provider A}}?.employee_count)
```

For a third step, join the tests for A and B with `&&`.

## Treat zero as unknown

Use this for headcount, revenue and funding, in the condition and in the final value.

```javascript
({{Provider A}}?.employee_count != 0 ? {{Provider A}}?.employee_count : "") ||
({{Provider B}}?.employee_count != 0 ? {{Provider B}}?.employee_count : "") || ""
```

## Final email: the stored one if it is good, then the first valid one

```javascript
({{Check stored}}?.valid === true ? {{Stored Email}} : "") ||
({{Check A}}?.valid === true && {{Provider A}}?.email !== {{Stored Email}} ? {{Provider A}}?.email : "") ||
({{Check B}}?.valid === true && {{Provider B}}?.email !== {{Stored Email}} ? {{Provider B}}?.email : "") || ""
```

The middle test stops a provider from giving back the address that just failed. Change `valid === true` to what your validator returns.

## The company to use for a contact

This stops the old employer from coming back after a person moved.

```javascript
{{Current Company}} || (!{{Has Moved}} ? {{CRM Company}} : "")
```

## Pick a rep, always the same one for the same person

```javascript
{{Reps}}[
  ({{Email}} || "").toLowerCase().trim().split("")
    .reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 1000003, 0) % {{Reps}}.length
]
```

`Reps` is the list of active reps for that region and size. It spreads leads about evenly over time. It does not look at who is busy.

## Score, when some inputs are missing

A missing input is not zero. This scores on the inputs that you know. It gives no score if a required input is blank, or if you know less than 60% of the model.

```javascript
(() => {
  const parts = [
    { max: 40, value: {{Size Points}}, required: true },
    { max: 35, value: {{Industry Points}} },
    { max: 25, value: {{Signal Points}} },
  ];
  const isKnown = p => p.value !== null && p.value !== undefined && p.value !== "";
  if (parts.some(p => p.required && !isKnown(p))) return "";
  const known = parts.filter(isKnown);
  const all = parts.reduce((sum, p) => sum + p.max, 0);
  const possible = known.reduce((sum, p) => sum + p.max, 0);
  if (possible / all < 0.6) return "";
  const points = known.reduce((sum, p) => sum + Math.min(Number(p.value), p.max), 0);
  return Math.round((points / possible) * 100);
})()
```

Put the coverage in its own column, so that people can sort by score.

```javascript
Math.round(100 * [
  { max: 40, value: {{Size Points}} },
  { max: 35, value: {{Industry Points}} },
  { max: 25, value: {{Signal Points}} },
].filter(p => p.value !== null && p.value !== undefined && p.value !== "")
  .reduce((sum, p) => sum + p.max, 0) / 100)
```

Then the reason for the rep: the best factors, and what is missing.

```javascript
(() => {
  const parts = [
    { name: "size", value: {{Size Points}} },
    { name: "industry", value: {{Industry Points}} },
    { name: "signal", value: {{Signal Points}} },
  ];
  const blank = v => v === null || v === undefined || v === "";
  const strong = parts.filter(p => !blank(p.value) && Number(p.value) > 0)
    .sort((a, b) => Number(b.value) - Number(a.value)).slice(0, 3).map(p => p.name);
  const missing = parts.filter(p => blank(p.value)).map(p => p.name);
  return "Strong: " + (strong.join(", ") || "nothing") +
    (missing.length ? ". Missing: " + missing.join(", ") : "") + ".";
})()
```

A confirmed "no" is 0 points. "Could not find out" is blank. Keep them different. When you add numbers from a table, use `Number()` on each one, because `"30" + "20"` is `"3020"`.

## Search again only while you have too few people

Test the total of all searches. An "is it empty?" test stops after one person.

```javascript
(({{Search 1}}?.people?.length || 0) + ({{Search 2}}?.people?.length || 0)) < {{People Needed}}
```

## Does this email belong to this person?

A valid address can belong to a colleague. If this is false, send it to review. Do not delete it: `jd@` or a nickname can be correct.

```javascript
(() => {
  const clean = t => (t || "").toLowerCase().normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "").replace(/[^a-z]/g, "");
  const box = clean(({{Email}} || "").split("@")[0]);
  const first = clean({{First Name}}), last = clean({{Last Name}});
  if (!box || !first || !last) return false;
  return (first.length > 2 && box.includes(first)) ||
    (last.length > 2 && box.includes(last)) ||
    box === first + last[0] || box === first[0] + last;
})()
```

## Send check that blocks when it does not know

`!{{Opted Out}}` is true when the check never ran. Ask for a real `false`.

```javascript
[{{Opted Out}}, {{Bounced}}, {{Replied}}, {{In A Sequence}}, {{Open Deal}}]
  .every(v => v === false) && {{Email Status}} === "valid" && !!{{Sender Mailbox}}
```

Change `false` and `"valid"` to what your sequencer and validator return.

## Open places for a rep this week

The weekly number, but never more than the mailbox can still send after the follow-ups that are already planned. `Emails In First Week` is how many steps a new person gets in the first week, often 2.

```javascript
{{Mailbox Connected}} === true
  ? Math.max(0, Math.min(
      Number({{Weekly New People}} || 0) - Number({{Added This Week}} || 0),
      Math.floor((Number({{Mailbox Weekly Limit}} || 0) - Number({{Emails Already Planned}} || 0))
        / Number({{Emails In First Week}} || 1))))
  : 0
```

## Is it safe to set this parent?

It stops an account from being its own parent, and it stops a loop. `IDs Above Parent` is the list of every account above the new parent. Use an empty list if there are none. If the list is missing, the answer is no.

```javascript
!!{{Parent ID}} && !!{{Account ID}} && {{Parent ID}} !== {{Account ID}} &&
  Array.isArray({{IDs Above Parent}}) && !{{IDs Above Parent}}.includes({{Account ID}})
```
