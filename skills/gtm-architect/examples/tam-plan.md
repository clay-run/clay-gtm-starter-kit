# Example plan: TAM sourcing

*The company in this example is fictional. Use it as a model for how much detail a plan needs. The counts are assumptions. All prices are left open, because they come from the workspace.*

**The brief:** "Juniper Racking sells storage systems. Find every company in the UK and Ireland that runs its own warehouses. We have about 2,000 accounts in HubSpot."

## Goal
A checked list of new companies that run at least one warehouse in the UK or Ireland, in HubSpot, with no duplicates.

## Assumptions
- One row is one operating company, not one warehouse. *(default, please confirm. It changes the count)*
- A company that outsources all of its warehousing does not fit. *(default)*
- 50 employees or more, by the size band that the company declares. *(default)*
- We only add companies. Blanks on your 2,000 accounts are a separate job. *(default)*
- Unclear companies go to a review table in Clay. *(default, who checks it?)*

## Playbook rules applied
None yet.

## Criteria

| Criterion | Type | Where |
|---|---|---|
| UK or Ireland, 50+ employees | Free to filter | Search |
| Retail, wholesale, food, manufacturing, logistics | Free to filter | Search, 6 slices |
| Operates at least one warehouse | Paid to discover | Claygent |
| Outsources all warehousing | Paid to discover | Same Claygent call |
| New site announced | Nice to have | Not in this build |

## Flow

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Load the 2,000 accounts: ID, name, domain, LinkedIn page, city | CRM, read only | Always | Stop. Duplicates cannot be prevented without it |
| 2 | Count each slice, and each industry branch alone | Company search | Always | Change the filter |
| 3 | Pull the slices, without known domains | Company search | You approved the counts | |
| 4 | Clean domains and names, collapse duplicates | Code | Always | No real domain → step 6 |
| 5 | First match: domain, LinkedIn page, name plus city | Code | Has that key | Strong match → `Excluded: in CRM`. Name match → `Review` |
| 6 | Find the website | Claygent | No usable domain | `Review: no website` |
| 7 | Second match on the confirmed domain | Code | Step 6 found one | |
| 8 | Site is alive, name and location agree | Code first, then AI on the page text | New company | `Stopped: wrong company` or `Stopped: closed` |
| 9 | Fit questions | Claygent, prompt below | Passed step 8 | No answer → retry once, then `Pending: failed` |
| 10 | Decide | Code: operates = yes and outsources all = no | Both answered | One unknown → store `Unknown` and the reason. Do not create it |
| 11 | Search the CRM again, then create | HubSpot | Qualified, and you approved | `Pending: write failed` |
| 12 | Save the outcome and reason for every company | Code | Always | |

## Prompt for step 9

```
GOAL
Decide if this company operates its own warehouse. A sales team uses the answer.

INPUTS
Company: {{company_name}}
Website: {{domain}}
Country: {{country}}

STEPS
1. Open the company site. Check the about, locations, careers and logistics pages.
2. If it is not clear, search: "{{company_name}}" {{domain}} warehouse OR "distribution centre"
3. Look at open jobs for warehouse staff who are employed by this company.

RULES
- Every page must be about the company at {{domain}}.
- A shop, a shared storage unit or an office is not a warehouse.
- A logistics partner named as the operator means outsourced.
- If the pages do not say, answer "unknown". That is a good answer. Do not guess.

OUTPUT
{
  "operates_warehouse": "yes | no | unknown",
  "outsources_all": "yes | no | unknown",
  "evidence": "one short sentence, or empty",
  "source_url": "the page, or empty"
}
```

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 2 | Company search | No funding filter exists. Do not plan one | M3 |
| 4 | `get-page-redirect`, `normalize-url` | Before the first match | M8 |
| 5 | Name match | Never with a blank key | T5 |
| 9 | Claygent | "unknown" is a successful answer. A conditional before it sends rows with no name or website to review | W1, W2 |
| 11 | HubSpot search before the create | Set `limit`. As many results as the limit means "not checked" | C4 |
| 11 | HubSpot create | Data in one step, run date and status in another | C3 |

## Fields

| Field | Source | How it is checked | Written to |
|---|---|---|---|
| Name, domain, LinkedIn page | Search, step 6 | Step 8 | New account |
| Size band, industry, HQ | Search | Exact picklist value | New account |
| Warehouse evidence and link | Step 9 | A "yes" needs a link | New field, needs your OK |
| Status and reason | Code | Never blank | Clay only |

## Cost

| | Companies |
|---|---|
| In the slices (counted, free) | 9,000 |
| Known, duplicate or no match on size | 1,500 |
| Need the identity check | 7,500 |
| Stopped there | 500 |
| **Need the fit questions** | **7,000** |
| Expected to qualify, at 30% | 2,100 |

The fit questions are almost the whole cost: 7,000 calls for 2,100 companies, or 3.3 calls for each one that you keep. I will run 60 rows, spread over all slices, before I give you a price. If 30% is wrong, the price changes.

**To spend less:** start with wholesale and logistics, where most companies should fit.

## Test

| Row | Pass means |
|---|---|
| A current customer | Excluded at step 5, no paid step runs |
| A customer with an old domain in the CRM | Caught at step 7 |
| A grocery chain | Qualified, with a link |
| A consultancy | Not qualified |
| A retailer that uses a logistics partner | Not qualified |
| A company with a social page as its website | Real site found, or review |

Then: 20 companies that should be here, to check that the search found them. 10 of your customers through the fit rules, where every "no" is a bug. 10 rejected companies, read by hand.

## Needs your OK
1. This plan, and the 60 row test after I tell you the price.
2. The slice counts before the full pull.
3. The full run.
4. The first 5 HubSpot creates, then the rest.
