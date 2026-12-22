# Example plan: signal-based outbound

*The company in this example is fictional. Use it as a model for how much detail a plan needs. The counts are assumptions. All prices are left open, because they come from the workspace.*

**The brief:** "Our best deals start when somebody who used our product moves to a new company. We have 2,400 contacts at customers in HubSpot. Tell the 6 reps, fast, with no noise."

## Goal
When a person who knew the product well starts at a new company that fits, the right rep knows within a week and has a first line. The owner of the old account knows too.

## The hard part
"The company is different from HubSpot" is not a move. It also happens after a promotion, a rename, an acquisition, or when the CRM record was always wrong. If these reach the reps, they stop reading.

## Assumptions
- "Knew the product well" = main contact, admin or buyer on a won deal. *(guess, please confirm the field)*
- A move is useful for 12 months. *(starting point)*
- At most 5 alerts per rep per week. The rest go in a Friday summary. *(default)*
- Alerts only. No automatic email yet. *(default)*

## Workflow 1: check the past, once

The signal sees only future moves, so check the 2,400 contacts first.

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Keep people who knew the product | HubSpot, code | Always | About 900 stay. *(guess)* |
| 2 | Current job, with dates | Person enrichment, by profile link | Kept | Failed → try once more, then list. **Save nothing** |
| 3 | Type of change | Code, table below | Job found | Not clear → no alert |
| 4 | Save the current job as the start value | Clay | Step 2 worked | |

| What we see | Type | Do |
|---|---|---|
| Same company, new title | Promotion | Tell the account manager |
| Old job has an end date, new company started in 12 months | **Move** | Workflow 2 |
| New company is the parent, or the old one renamed | Not a move | Update the record |
| Never worked at the customer | Wrong record | Fix list |
| Not listed, but no end date | Not clear | Wait |

## Workflow 2: each move (from workflow 1, then from the job change signal)

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Seen before? Key: person + new company domain | Code | Always | Seen → count, stop |
| 2 | **Save the key** | Clay | New | Failed → stop |
| 3 | Tell the owner of the **old** account: "Dana left. Who takes over?" | Slack | Old company is a customer | No owner → sales lead |
| 4 | New company in HubSpot? | By domain | Clean domain | None → continue as new |
| 5 | Choose the path | Code | Always | Open deal → deal owner only. Customer → account manager only. Do not contact → stop |
| 6 | Fit: 100 to 3,000 staff, right industry | One enrichment | Path is "new" | Not known → alert says so. Bad fit → log, stop |
| 7 | New work email | Waterfall and validator, with the **new** domain only | Fit is good or not known | Alert without an email |
| 8 | Who gets it | HubSpot owner, if active. If none, the rep for that region | Always | Sales lead |
| 9 | Alert, or Friday summary | Slack | Below 5 this week | Above 5 → summary, best fit first |
| 10 | Save result: useful or not useful | Slack buttons | Alert sent | |

**Alert:**
> **Dana Cole moved to Harbor Payroll** (VP Finance, started 2026-03-02, link)
> Used the product for 3 years at Juniper Racking, main contact on the 2024 deal.
> Harbor: 640 staff, fits, no owner, no open deal.
> **First line:** "Congratulations on the new role, Dana. How is the first month at Harbor?"

## Volume, before launch
If 900 people are watched and about 15% move each year *(guess)*, that is about 11 moves a month before the fit check, or fewer than 1 per rep per week. The first check of the past will find many more at once, so those go out over four weeks, newest first.

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 1.2 | `cpj-enrich-person` | A move needs an `end_date` on the old job | R3 |
| 1.4 | Audiences | Save under the original key, not under the link that comes back | A6 |
| 2 | Job change signal | Read `origin.recordId` to find the watched person | G4 |
| 2 | Segment trigger | First on a segment of 5 people. Stop if a status is set | A9 |
| 2.4 | CRM lookup | Only with a clean domain. Set `limit` | C4, C5 |
| 2.6 | `cpj-enrich-company-v2` | The 100 to 3,000 rule uses `size` | R2 |
| 2.7 | Validator | A clear pass only | E6 |

## Cost

| Line | Rows at most |
|---|---|
| First check | 900, once |
| Job change signal | 900 people watched, each month |
| Company fit | 15 a month, plus about 120 once |
| New email | 10 a month, plus about 80 once |

I will measure the price on 20 contacts.

## Test

| Row | Pass means |
|---|---|
| A real move that you know | One alert to the right rep, one to the old owner |
| The same move, run twice | One alert |
| A promotion | Account manager only |
| A customer that changed its name | No alert |
| A failed lookup | Nothing saved, no alert next week |
| A move to a company with an open deal | Deal owner only |
| A move to a bad fit | Logged, no alert |

I read the first 20 with you. If you would act on fewer than 16, I change the checks before launch. All tests go to my own Slack first.

## When it breaks
Each week, a short message: people checked, failed, moves, alerts. If there are no moves for 6 weeks, or the last run is late, it warns you.

## Needs your OK
1. Who counts as "knew the product well".
2. The first check, then the signal, at the measured price.
3. Slack channels, and the name of the sales lead.
