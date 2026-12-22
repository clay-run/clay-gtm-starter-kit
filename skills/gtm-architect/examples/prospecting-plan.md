# Example plan: prospecting list

*The company in this example is fictional. Use it as a model for how much detail a plan needs. The counts are assumptions. All prices are left open, because they come from the workspace.*

**The brief:** "Find the people who own fleet maintenance at 150 regional trucking companies in the US and Canada. Up to 3 each, with emails. Mobiles for the best 50 companies."

## Goal
150 companies that pass the checks, up to 3 people at each one who own maintenance today, with a confirmed email.

## The hard part
At a small trucking company, nobody has a "fleet maintenance" title. The owner or the shop manager does it, and often has no online profile. A normal title search will show many of these as empty.

## Assumptions
- Regional = 50 to 1,000 trucks. If I cannot find the number of trucks, I use staff of 80 to 1,500. *(guess, please confirm)*
- Leave out customers, open deals, do-not-contact and people in your CRM. *(default)*
- Best 50 = the most trucks. *(guess)*

## Titles

| Company size | Decision maker | Champion |
|---|---|---|
| Under 200 staff | Owner, President, General Manager, Operations Manager | Shop Manager, Maintenance Manager |
| 200 and over | VP or Director of Maintenance, Fleet or Equipment, VP Operations | Fleet Manager, Maintenance Manager |

Search exclusions: only intern, student, retired, former. "Driver", "dispatcher" and "maintenance technician" are rejected later, in the role step. I will compare both lists for the same words before the run.

## Workflow

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Find about 220 companies, to end with 150 | Company search | Always | Fewer → tell you, before I widen the filters |
| 2 | Remove customers, open deals, duplicates | Code and CRM | Always | CRM check failed → hold |
| 3 | Right site, active, does trucking? | Claygent, company site | Not removed | Not clear → review |
| 4 | People: name, title, profile only | People search, titles for that size | Step 3 passed | Continue to 6 |
| 5 | Join, remove duplicates, sort roles with headcount | Code, then AI for unclear titles | People found | |
| 6 | **Fewer than 3 qualified?** Operations and safety titles, then the parent without the country filter | People search | Total below 3 | Continue |
| 7 | Still fewer than 2? Names on the team, about and news pages | Claygent, with a link for each person | Total below 2 | Row stays with the reason |
| 8 | Rank all together, take the best 6 | Code | Any qualified | |
| 9 | Works there now? | Person enrichment | In the best 6 | Left, with an end date → **drop**. Not clear → use only if nobody else |
| 10 | Rank again, keep up to 3 | Code | Step 9 passed | |
| 11 | Email, with a check after each step | Waterfall and validator | Kept | No email → keep the person, marked |
| 12 | Is it their address? | Code: name in address, same domain | Email found | Fails → review |
| 13 | Mobile | Waterfall and validator | Best 50 companies, kept people | Marked |

People from steps 6 and 7 get a label, such as "closest owner: Operations Manager".

**Prompt for step 7 (main part):** "Find who is responsible for truck maintenance at {{company}} ({{domain}}). Check the team, about, contact and news pages first, then search. For each person return name, title, page link and the words that show the role. Copy a contact detail only if the page prints it. Do not guess an email. If you find nobody, return NOT_FOUND."

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 4 | `cpj-find-lists-of-people-v2` | `company_identifier_type: company_domain`, `identifiers_only: true`. At 500 results, split by level | P3, P4 |
| 4 | Same action | Save the list once. Steps 5 to 9 read the saved list, and never run the search again | P5 |
| 6 | Same action, parent domain | No country filter | P8 |
| 6, 7 | Conditions | Count with `?.people?.length`, not with the text in the cell | P6 |
| 7 | Claygent | `NOT_FOUND` is a successful answer | W1 |
| 11 | Finders | Only with a clean first **and** last name. Titles removed | E2 |
| 11 | `enrichley-verify-email` | Accept `ok` and `catch_all_validated`. Keep `catch_all` apart | E4 |
| 13 | `trestle-validate-number-v2` | Number with `+` and prefix, country empty, skip blanks | E9 |

## Cost

| Line | Rows at most |
|---|---|
| Company search | 220 |
| Site check | 190 |
| People searches | 150 × 2 |
| Web search for people | 60 |
| Current job check, 6 per company | 900 |
| Emails, up to 3 per company | 450 |
| Mobiles, best 50 companies | 150 |

I will measure the price on 20 companies. **To spend less:** check 4 people per company, not 6.

## Test

First 5 companies, then 20.

| Row | Pass means |
|---|---|
| A 90 person family company | Finds the owner or shop manager, with a label |
| A 1,000 truck company | No search stops at exactly 10, 50 or 500 |
| A current customer | Stops at step 2 |
| A brand of a larger group | Finds the group's maintenance leader |
| A person who left last month | Dropped, next person used |
| An email with another person's name | In review |

## You get
One row per person: company, trucks, name, title, role, label, profile, email and its status, mobile and its status, source link. A second table: each company with its number of people, and the reason if it has none. I will report how many companies have 1, 2 and 3 people. **I do not promise 450 people.**

## Needs your OK
1. The size rule, the titles and the best 50 rule.
2. The test on 5, then 20 companies.
3. The full run, at the measured price.
