# Example plan: automated inbound

*The company in this example is fictional. Use it as a model for how much detail a plan needs.*

**The brief:** "Harbor Payroll gets about 400 demo requests a month. They sit for a day before anyone replies. We have 6 reps, split by region and company size."

## Goal
Each demo request gets a booking link or an owner within one minute, and the rep gets a short summary.

## Assumptions
- Target: companies with 50 to 2,000 employees in the US, Canada and the UK. *(from the user)*
- Existing customers go to their account manager. *(from the user)*
- Company data is reused for 90 days. *(default)*
- Leads with no match go to the "Inbound review" queue, checked daily by the sales manager. *(default, please confirm the person)*

## Playbook rules applied
None yet.

## Flow

| # | Step | How | Runs only when | If it finds nothing |
|---|---|---|---|---|
| 1 | Receive the form | Webhook trigger | Always | |
| 2 | Clean email and domain, set email type | Code | Always | Bad email → review queue |
| 3 | Spam, student, competitor, repeat in 24 hours | Code | Always | |
| 4 | Find the contact and account | CRM lookup | Passed step 3 | Continue as new |
| 5 | Customer or open deal → current owner | Condition | Account found | Continue |
| 6 | Look for saved company data | Audiences lookup | Work email | Continue to 7 |
| 7 | Company size, industry and HQ | One company enrichment | Work email, nothing saved | Slow path |
| 8 | Qualify | Code | Size and HQ known | Missing data → slow path |
| 9 | Route | Code, one shared function | Qualified | No rule fits → review queue |
| 10 | Send booking link and alert the rep | Email and Slack | Has an owner | |
| 11 | Create or update the CRM record | Update by record ID, blanks only. Search again just before a create | Always | Failed write → alert ops |

**Slow path:** personal emails, plus misses from steps 7 and 8. Find the company from the form or a professional profile, confirm the current job, run a waterfall for size and HQ, then go to the same steps 8 to 11.

## Fields

| Field | Source | How it is checked | Written to |
|---|---|---|---|
| Company size | Enrichment, waterfall in the slow path | A number above 0 | Account, if blank |
| HQ country | Enrichment | In the CRM country list | Account, if blank |
| Qualified, reason | Code | Tested at 50 and 2,000 | Contact |
| Owner | Code | Is an active user | Contact |

## What gets excluded
Spam, students, competitors (list of 9 domains) and repeats at step 3. Customers and open deals leave at step 5. All of this happens before any paid step.

## Cost
- 400 leads a month. Assume that about 140 stop at the free checks and 60 use saved company data.
- About 200 leads need one company enrichment. About 60 of those need the slow path.
- Price per lead: **read from the workspace catalog before approval.** Then confirm with the test.

## Test

| Row | Why | Pass means |
|---|---|---|
| US company, 300 people, work email | Normal case | Right owner, booking link, one CRM record |
| Existing customer | Must not reach a new rep | Goes to the account manager, no paid step runs |
| Gmail address with a real company in the form | Slow path | Company found, `gmail.com` never enriched |
| Company with exactly 50 people | Limit | Qualified |
| Company in Germany | No rule fits | Lands in the review queue |

Use test contacts, and delete them after.

## Needs your OK
1. The first live CRM write.
2. The first booking email to a real lead.
3. The switch from the current form process to this one.
