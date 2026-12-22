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

## Score with coverage

A missing input adds zero, so an unknown account looks like a bad fit. Show how much you knew.

```javascript
(() => {
  const parts = [
    { max: 40, value: {{Size Points}} },
    { max: 35, value: {{Industry Points}} },
    { max: 25, value: {{Signal Points}} },
  ];
  const known = parts.filter(p => p.value !== null && p.value !== undefined && p.value !== "");
  const possible = known.reduce((sum, p) => sum + p.max, 0);
  const points = known.reduce((sum, p) => sum + Number(p.value), 0);
  if (possible < 60) return "Needs data";
  return Math.round((points / possible) * 100) + " (based on " + possible + "% of the model)";
})()
```

A confirmed "no" is 0 points. "Could not find out" is blank. Keep them different.
