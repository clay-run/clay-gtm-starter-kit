# Example plan: account hierarchies

*The companies in this example are fictional. Use it as a model for how much detail a plan needs. The counts are assumptions. All prices are left open, because they come from the workspace.*

**The brief:** "We have 3,500 manufacturing accounts in Salesforce. Reps in different regions sell to the same group and do not know it. Link them, and do not break ownership."

## Goal
Each account shows its direct parent and its top parent, with a source. No open deal or customer changes owner without a yes.

## The hard part
Two things look the same in the data and are not: a plant that is part of a group, and a company that a fund owns together with 40 others. If the fund becomes the parent, 40 companies that have nothing in common become one family.

## Assumptions
- The Salesforce parent field is the **direct** parent. The top parent goes in a new field. *(guess, I will read 30 links first)*
- Link existing accounts only. Missing parents go on a list. *(default)*
- I do not know if ownership passes to child accounts, so I treat a different owner as sensitive. *(default)*

## Who counts as a parent
More than 50% → parent. Funds → "investor" field, never a parent. A holding company with the group's name → top parent. A deal that is announced but not closed → no change. Not clear → review.

## Workflow 1: research, no CRM writes

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Clean website, keep where it redirects | Code | Always | No website → fix list |
| 2 | Any parent, subsidiary, investor? Country and LinkedIn page | Low cost Claygent, four required searches | Has a website | Searches not all run → `Failed`, once more. All "no evidence" → `No parent`, stop |
| 3 | Family tree | Hierarchy enrichment | Any "yes" | Step 4 |
| 4 | Fill the gaps, recent deals | Claygent | Tree is empty or two sources are needed | Review |
| 5 | Apply the parent rules | Code | Family found | Each dropped company is saved with the reason |
| 6 | Own account, or only a division? | Code, then AI if not clear | Each company | Not clear → review |
| 7 | Find each one in Salesforce, **all** matches | LinkedIn page, website and country, website | Each company | None → "missing" list. Two close → review |
| 8 | Pairs: child → direct parent, with link and date | Code | Both sides found | |

**Prompt for step 4 (main part):** "Report every company that owns, is owned by, or invests in {{company}} ({{domain}}, {{country}}). Label each one: legal owner, investor, brand owner, partner, subsidiary, not confirmed. Do not leave one out because you think it should be excluded. For each, give the share if stated, the date, if the deal is closed, and a link. Say if the owner sold it later. Return the list of searches you ran."

## Workflow 2: build families

Starts when all accounts are finished or marked failed.

1. Join accounts whose family websites overlap, until nothing new joins. Leave out the websites of funds and directories.
2. One top parent for each family. Two candidates → proof that one owns the other, or review.
3. Stop loops, two direct parents and any family above 30 accounts for review.
4. **Mark as sensitive** if the child, its parent today or the new parent has an open deal, is a customer, is a named account, or has a different owner.

## Workflow 3: write

| Pair | Do |
|---|---|
| Not sensitive, no parent today | Write by record ID, after the parent check in `../guides/code-steps.md` |
| Sensitive, or replaces a parent | Approval list, highest deal value first |
| Parent is not in Salesforce | Missing list, no write |
| Same company twice | Merge list for the admin, with what a merge does not move |

Each change is saved with the old parent, the new parent, the source and the date. Accounts with "do not change" are skipped.

## Example family
Alder Foods owns Birch Bakeries, and Birch owns Clover Snacks. A fund owns 70% of Alder.

| Child | Direct parent | Top parent | Result |
|---|---|---|---|
| Clover | Birch | Alder | Same owner, no deal → written |
| Birch | Alder | Alder | Open deal, other owner → approval |
| Alder | None | Alder | Fund saved as investor |

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 1.1 | `get-page-redirect`, `normalize-url` | On the child and on each parent. Compare the two roots | H7 |
| 1.2 | Claygent in a workflow | Returns `NOT_FOUND` as a successful answer | W1 |
| 1.3 | `cpj-enrich-company-hierarchies` | Use the family only if `resolved_input_company.domain` is our domain or a confirmed alias | H1 |
| 1.3 | `magellan-find-pe-ownership` | Only when step 1.2 says "investor". `pe_firm_name` goes to the investor field, never to the parent | H6 |
| 1.7 | Salesforce lookup | Runs only when the domain or LinkedIn page is filled. Get all matches | C5 |
| 3 | `update-object` | `removeNullValues: true`, by record ID, one record for each run | C2, W11 |
| Test | Salesforce connection | Read `IsSandbox` first | W15 |

## Cost

| Line | Accounts at most |
|---|---|
| Screen | 3,500 |
| Family tree, if 35% have a signal *(guess)* | 1,225 |
| Second source: named accounts and conflicts | 250 |
| Review by a person, if about 20% of 1,225 | 245 pairs, 2 to 3 minutes each: about 10 hours |

I will measure the price on 20 accounts. **To spend less:** start with accounts that have an owner and a deal in the last two years.

## Test
On 5 families that you know well, before the full run:

| Row | Pass means |
|---|---|
| A company owned by a fund | Fund is not the parent |
| Two countries, one website | Two accounts, linked |
| A bought company whose site redirects to the buyer | Kept apart, linked, not merged |
| Two owners for one company in two sources | Review |
| A child with no deal, new parent has another owner | Sensitive |
| A company with no parent | `No parent`, with four searches listed |

I also read 20 random "no parent" results by hand. I report two numbers apart: "has a parent" correct, and "the right parent" correct. Then one family of 4 goes live, and we look at it in Salesforce together.

## Needs your OK
1. The parent rules, and a person who approves sensitive pairs.
2. New fields: top parent, investor, source, do not change.
3. The test, the first live family, then the full run at the measured price.
