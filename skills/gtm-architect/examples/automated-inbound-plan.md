# Example plan: automated inbound

*The company in this example is fictional. Use it as a model for how much detail a plan needs. All prices are left open, because they come from the workspace.*

**The brief:** "Harbor Payroll gets about 400 demo requests a month. They sit for a day before anyone replies. We have 6 reps, split by region and company size."

## Goal
Each demo request reaches the right owner within a few minutes, with a short summary. No request is lost.

## Assumptions
- Target: companies with 50 to 2,000 employees in the US, Canada and the UK. *(from the user)*
- Customers go to their account manager. *(from the user)*
- The form's scheduling tool shows a calendar at once. Clay corrects the owner after that. *(default)*
- The form asks for country and company size, and for the website when the email is personal. *(default, please confirm)*
- "Fast" means form submit to rep alerted. We measure it on the live version before we promise a number. *(default)*
- Leads with no match go to "Inbound review", checked daily by the sales manager. *(default, please confirm the person)*

## Playbook rules applied
None yet.

## Flow

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Save the raw lead, the time, and a key from email, form and day | Webhook, code | Always | |
| 2 | Clean the email, name and country. Set the email type | Code and an email classifier | Always | Bad email → status `In review` |
| 3 | Spam, student, competitor | Code | Always | Match → status `Spam` or `Not qualified`, stop |
| 4 | Same key seen before | Lookup | Passed step 3 | Seen → tell the current owner, status `Duplicate`, stop |
| 5 | Find the contact **and** the lead | Two CRM lookups by exact email | Passed step 4 | Both empty → step 6 |
| 6 | Find the account | CRM lookup by exact domain, then LinkedIn page | Work email, no account yet | Continue as new |
| 7 | **Save the lead in the CRM,** owner = the queue, submission ID as unique key | Create | No contact or lead found | Retry once → alert ops |
| 8 | Customer or open deal → current owner. Inactive owner → step 12 | Condition | Account found | Continue |
| 9 | Read saved company data | Audiences lookup by clean domain | Work email | Step 10 |
| 10 | Size, industry and HQ | One company enrichment, then save it | Nothing saved in 90 days | Slow path |
| 11 | Qualify | Code | Size and HQ known | Missing data → slow path. Not qualified → take it out of the queue, set the CRM status, go to step 15 |
| 12 | Route | One shared function: account owner, territory and size, then hash of the email | Qualified | No rule → "Inbound review" |
| 13 | Claim the alert, alert the rep, save "assigned at" | Slack | Has an owner, not claimed yet | Alert fails → remove the claim, alert ops |
| 14 | Update the CRM record with the owner and the data | Update by record ID, blanks only, assignment rules off | Always. Link an account only if the company is confirmed | Failed → status `Error`, alert ops |
| 15 | Final status, reason and rule | Code | Every path, including the stops | Default is `Error` |

**Slow path:** personal emails, plus misses from steps 10 and 11.

1. Route from the form's country and size at once, and alert that rep. The owner is marked "not confirmed".
2. Find a professional profile from the name, typed company and country (Claygent).
3. Confirm the current job. **Not confirmed → stop here.** The rep keeps the lead, marked "company not confirmed". Do not link the typed company.
4. Confirmed → waterfall for size and HQ, then the same steps 11 to 15. Change the owner only if the rep has not started.

**Fallback in the CRM:** if the queue still owns a new lead after 5 minutes, a CRM rule assigns it from the form's country and size. It works even if Clay is down. Every 15 minutes, find leads with no final status and run them again once.

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 1 | Webhook | Publish first. Judge a test by its run, not by `success: true` | W14 |
| 2 | `extract-email-components` | Company domain is blank when `isLikelyPersonalEmail` is true | E1 |
| 7 before 10 | Order of steps | The lead exists before the first step that can fail | W12, I2 |
| 9 | `lookup-in-audiences` | On `normalized_domain`, lower case, with `limit` set | A1, A2 |
| 10 | Company enrichment | `.edu` and `.gov` go to the slow path first | E8 |
| 12 | Rep choice | Hash of the email inside one region, not a filter on one view | I1 |
| 14 | `update-object` | `disableAutoAssignmentRules: true`, `removeNullValues: true` | C1, C2 |
| Join | Paths that meet at step 15 | A default for each value from a path that did not run. Save which path ran | W10 |

## Fields

| Field | Source | How it is checked | Written to |
|---|---|---|---|
| Company size | Enrichment, waterfall in the slow path | A number above 0 | Account, if blank |
| HQ country | Enrichment | In the CRM country list | Account, if blank |
| Qualified, reason | Code | Tested at 49, 50, 2,000 and 2,001 | Contact or lead |
| Owner, routing rule | Code | Is an active user | Contact or lead |
| Status, received at, assigned at | Code | Never blank | Clay only |

## What gets excluded
Spam, students, competitors (list of 9 domains) and repeats at steps 3 and 4. Customers and open deals leave at step 8. All of this happens before any paid step.

## Cost
- 400 leads a month. Assume that 80 stop at the free checks, 60 go to a current owner and 60 use saved company data. That leaves 200.
- Assume that 140 of those have a work email and need one company enrichment. About 20 of them miss and go to the slow path.
- The other 60 have a personal email and go to the slow path. So the slow path gets about 80.
- **Monthly cost = 140 × one enrichment + 80 × one profile search + the confirmed ones × one waterfall,** plus 20%.
- I will read the prices from the workspace catalog before you approve, and confirm them with 20 leads.

## Test

| Row | Why | Pass means |
|---|---|---|
| US company, 300 people, work email | Normal case | Right owner, one CRM record, time recorded |
| Existing customer | Must not reach a new rep | Goes to the account manager, no paid step runs |
| A person who exists only as a lead | Duplicate risk | The lead is updated, no contact is created |
| Gmail address, real company typed in | Slow path | Company linked only after the job is confirmed. `gmail.com` never enriched |
| Company with exactly 50 people | Limit | Qualified |
| Company in Germany | No rule fits | Lands in "Inbound review" |
| The same request twice | Repeat | One research run, owner told twice |

Use test contacts, and delete them after. Send the last test through the real form, on the published version.

## Needs your OK
1. This plan and the small test.
2. The first live CRM write, with the field list above.
3. The form changes, and the CRM fallback rule.
4. The first alert to a real rep.
5. The switch from the current form process to this one.
