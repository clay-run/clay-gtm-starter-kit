# Example plan: CRM enrichment and cleanup

*The company in this example is fictional. Use it as a model for how much detail a plan needs. The counts are assumptions. All prices are left open, because they come from the workspace.*

**The brief:** "Our CRM is a mess. 12,000 accounts, half have no industry or headcount. We want to score them next month."

## Goal
Every account that the team may work has a confirmed domain, industry and headcount, with no duplicates, so that scoring can start.

## Assumptions
- Fill blanks only. Replace a value only when it failed a check. *(default)*
- No merges and no replaced values on open deals. *(default)*
- A CRM admin approves every merge. *(default, please name the person)*
- Contacts are not in this build. *(default)*

## Playbook rules applied
None yet.

## Workflow 1: duplicates (must finish first)

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Test that every field can be read | CRM | Always | Hidden field → ask for access |
| 2 | Clean domains, names and LinkedIn pages. Blank the junk values | Code | Always | |
| 3 | Group by domain, external ID or LinkedIn page | Code | **The key is not empty** | No group → workflow 2 |
| 4 | Take out possible subsidiaries: different HQ country or LinkedIn page | Code | In a group | Hierarchy list |
| 5 | Do two independent keys agree? | Code | In a group | One key only → review list |
| 6 | Pick the record to keep, write "merge into: ID" to a list | Code | Two keys agree | Two customers or two open deals → a person |

Nothing is merged by the workflow.

## Workflow 2: fill the gaps

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Leave out records on the merge list, and closed accounts | Code | Always | |
| 2 | Does the domain belong to this company? | Code on the page title, then AI on the page text | Has a domain | Fails → step 3 |
| 3 | Find the right website | Claygent | Blank or failed domain | Status `Review: no domain`, stop |
| 4 | Still active? | Same page check | Has a good domain | Closed → stop. Could not check → continue, marked unknown |
| 5 | Industry, headcount and its basis, HQ | One company enrichment | Industry or headcount is blank | Step 6 |
| 6 | Headcount | Waterfall, with zero treated as unknown | Still blank | Leave blank |
| 7 | Match the industry to the picklist | AI with no web access, fixed list | Industry found | Not in the list → blank |
| 8 | Before and after check | Code | Any new value | Large difference → owner's list |
| 9 | Update the account | By record ID. Ignore blanks, assignment rules off | At least one real value, and the domain passed step 2 or 3 | `Write failed`, with the error |
| 10 | Write the "last enriched" date | Separate update | The CRM confirmed step 9 | |

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 1.1 | CRM connection | Read `IsSandbox` or the portal name first | W15 |
| 1.3 | Lookups | Never with a blank key | C5, T5 |
| 2.5 | `cpj-enrich-company-v2` | Headcount group from `size`. `employee_count` in its own field, labelled "profile count" | R2 |
| 2.5 | Table column | HQ state is an optional input, so rows outside the US still run | T1 |
| 2.9 | CRM update | "Ignore blanks" switch on, with the name for this CRM. Assignment rules off | C1, C2 |
| 2.10 | CRM update | A second, separate step for the date | C3 |

## Fields

| Field | Source | How it is checked | Written to |
|---|---|---|---|
| Domain | CRM, then Claygent | Name and location agree with the page | Account, if blank or failed |
| Industry | Enrichment | Exact picklist value | Account, if blank |
| Headcount, basis | Enrichment, then waterfall | Above 0. Basis saved next to it | Account, if blank. Basis is a new field |
| Merge into | Code | Two keys agree | Clay list for the admin |
| Old value, new value, source | Code | | Clay only |

## Cost

| | Accounts |
|---|---|
| All | 12,000 |
| On the merge list | 900 |
| Closed or not worked | 1,100 |
| In scope | 10,000 |
| Already have industry and headcount | 5,000 |
| **Need the domain check and one enrichment** | **5,000** |
| Need the headcount waterfall, at 25% | 1,250 |

I will measure the price on 20 random accounts. The 5,000 complete accounts get the free domain check only.

**To spend less:** start with accounts that have an owner.

## Test
Random rows, plus these:

| Row | Pass means |
|---|---|
| A complete record | Nothing changes, no paid step runs |
| A blank record | Industry and headcount filled, date written after |
| A domain that belongs to another company | Not enriched with that domain |
| A closed company | Stops at step 4 |
| A headcount of 0 from the first provider | Second provider runs |
| Two duplicates | On the merge list, not merged |
| A UK office and a US head office with one website | On the hierarchy list, not the merge list |

Then update 5 live accounts, and open each one in the CRM: the owner is the same, and nothing good was lost.

## Needs your OK
1. This plan and the small test.
2. The merge list, by your CRM admin.
3. Two new CRM fields: headcount basis and last enriched.
4. The first 5 updates, then the full run at the measured price.
