# Account hierarchies

**The result:** each account is linked to the right parent, and reps know who owns the family.

This is one of the hardest jobs in a CRM. A wrong link can move an open deal to another rep. Go slowly. When the evidence is weak, send the pair to a person.

Numbers marked *(measured)* come from real builds. They are examples, not promises. Measure your own.

## What good looks like

- Families that you know well come out right.
- No investor or franchise brand joins unrelated companies.
- No open deal changes owner by surprise.
- The CRM is not full of new accounts that nobody can sell to.

## Ask first

1. Does the CRM parent field hold the **direct** parent or the **top** parent? Is there a second field for the other one?
2. Only fix existing accounts, or also create missing parents? *Recommend fix existing first.*
3. Which accounts are sensitive, and who approves a change to them? *Recommend open deals, customers, named accounts and recent activity.*
4. Does ownership pass from parent to child in your CRM? *If yes, or if nobody knows, treat every link that would change an owner as sensitive.*

**Before you call today's links wrong, find out what they mean.** Read 30 of them. In one CRM, some parents were legal owners, some were operating groups, and some were only brand names that a person made to group records *(measured)*. If reps need "who do I sell to" and finance needs "who owns it", use two fields.

With "fix existing first", a missing parent goes on a list. Do not link the child to a higher company to fill the gap unless the CRM field holds the top parent.

## Rules for who counts as a parent

Agree on these before you research anything. **Read the special cases first. They beat the ownership rule**, even at 100%.

| Special case | Default |
|---|---|
| Private equity, venture or other investor | Not a parent. Store it in an investor field |
| Franchise brand | Not a parent of a location that someone else owns. Store it in a brand field |
| Franchise location | Link to the group that owns it. A single independent owner has no parent |
| Shell with no staff, site or customers | Skip it and link to the next operating company above. If there is none, see the next row |
| Holding company that owns several operating companies | Keep it as the top parent, even if it sells nothing itself |
| Country or regional office | Link to the regional or global company |
| Member firm of a professional network | Its own top parent |
| Deal announced but not closed | Keep the current parent |
| Holding company or foundation of the founding family | If it carries the group's name, it is the top parent. If it is only an investment office, treat it as an investor |
| Government body, university, hospital system | The state is not the parent. A unit with its own staff, budget and leaders can be its own account, even on a shared website |
| Clinic or practice run by a management group | The owner on paper can be a clinician. Check the privacy policy and careers page for the group's name, then review |

| Everything else | Default |
|---|---|
| Owns more than 50% | Parent |
| Owns 50% or less | Not a parent |
| Share not known | Parent if the company says so, such as "a subsidiary of", or if a named news source reports a **completed** purchase. Otherwise review |

## Best way to build it

Three workflows, in order. Do not join them into one.

### 1. Research each account

No CRM writes here.

1. **Clean the domain.** Keep the original domain and the one it redirects to. Accounts with no website go on a fix list.
2. **Screen with a low cost Claygent.** Ask four things: is there a parent, a subsidiary, an investor owner, or a franchise? Also get the HQ country and the LinkedIn company page. Allow three answers: "yes", "no evidence found" and "failed". If all four are "no evidence found", stop. Most accounts end here. Retry a failed answer once.

   **"No parent" is only true if the right searches ran.** Subsidiary sites often do not name the owner, and this step ends the research for good. Require these four, and make the prompt return the list of searches: `"X" acquired by`, `"X" acquisition`, `"X" parent company`, and `site:linkedin.com/company "X"`. If one did not run, the answer is "failed".
3. **Get the hierarchy** from a hierarchy enrichment. Use Claygent for what it misses and for recent acquisitions. No single source covers every company, so use two for the ones that matter.

   **Climb one level at a time.** When you find a parent, ask the same questions about that parent, until one has no parent. Research each parent once and use the result for the whole family. Stop at 6 levels and send it to review. Then look down from each top parent: compare its list of sites and old company names with your unmatched accounts. This finds the ones that still use the name from before they were bought.

   **Compare who the parent is, not only if there is one.** On 665 accounts, three sources agreed well on companies with no parent. When they named a parent, two sources agreed on **who** it is only 23% to 35% of the time *(measured)*. Count these two numbers apart, or your test looks better than it is.
4. **Find first, judge second.** The research prompt must report every related company with a label: legal owner, investor, brand owner, partner, subsidiary, not confirmed. Tell it: "Report every company you find. Do not leave one out because you think it should be excluded." Then apply the parent rules in the next step, in code, and log each company you drop with the reason. If one prompt does both, a wrong exclusion leaves no trace.
   - Labels can be wrong too. Before you drop an investor or brand that would leave the account with no parent, check a second source.
   - For an investor: what did it buy, this company or a part of it? Did it sell since then? Old owners stay in databases for years.
   - Never give a holding company the website of its operating company to fill a gap. The two become one.
5. **Should it be its own account?** Research returns divisions, shells and product brands. "A different company" and "an account we sell to" are two questions. Give each one a label and a reason:

   | Label | Means | Do |
   |---|---|---|
   | Independent | Its own site, staff and buyers | Link it. Create it after approval if it is missing |
   | Dependent | A division or brand, or its site now redirects to the parent | Link it if it is in the CRM. Never create it |
   | Not clear | Weak evidence | Review. Never create it |
6. **Find each company in the CRM:** An account that came from the CRM already has its record ID. For the others, search by LinkedIn page, then website and country, then website. A match is good only if the country agrees. If only the final domain of a redirect matches, use the test below first, because that record may be the buyer. A match on name only goes to review.

   **Get all the matches, not the first one.** One website can belong to several records: a partner, a test account, an old copy, a venture arm. Prefer the record with the right name and country, then customers, then the one with activity. If two are close, send it to review. Leave the account itself, and its own children, out of the results.
7. **Give each company a key.** Use the CRM record ID when there is one. If not, use the original domain, country and LinkedIn page together, such as `example.com|US|example-inc`. For franchise locations, use the brand, the owner and the address. For a holding company with no website, use the legal name, the country and the company registry number. If a part is still missing, send it to review. Do not build a key with a blank in it.
8. **Split the family into pairs,** one child and one direct parent. Give each family the key of its top parent.
9. **Ask if they are really two companies** (below). Do this for each pair, and for all CRM records that share a domain or a LinkedIn page.

#### Two companies, or one?

Stop at the first rule that fits:

1. HQ country is missing on either side → review
2. Different HQ country → separate
3. Different LinkedIn company pages → separate
4. Same LinkedIn company page → same company
5. Different domains, and neither redirects to the other → separate
6. Anything else → review

**A redirect alone does not prove that two companies are one.** After an acquisition, the old site often redirects to the buyer while the company still operates as a subsidiary. Keep the two records apart, and label the subsidiary "dependent" until you know that it has its own buyers.

When two CRM records are the same company, pick the one to keep with the order in `crm-enrichment.md`. Link children to that one, and list the pair for a CRM admin. Next to it, list what a merge does **not** move, such as billing or custom objects.

A parent record can also be a copy of one location, with that location's street and phone number. Do not build a family under it before you check.

### 2. Build each family

Wait until every account is finished, or is marked failed after one retry. A family with a failed account goes to review. A failed account with no known family goes on the fix list.

Then find the families:

1. For each account, collect every website in its family, top parent first.
2. Join accounts that share a website. Add their websites, and repeat until nothing new joins.
3. Leave out websites of investors, franchise brands, directories and social networks. One of these joins hundreds of companies.
4. Choose **one** top parent for the family. Ten accounts that you researched one by one can give ten different answers.

A shared website suggests a family. It does not prove who the direct parent is. That still needs a source.

Then remove duplicates and check for conflicts:

| Conflict | What to do |
|---|---|
| Two top parents for the same company | Look for proof that one owns the other. If it does, use the higher one. If not, review |
| A child with two direct parents | Keep the one with a current source. If both have one, review |
| A loop, where A owns B and B owns A | Review. Never write it |
| Two families share a domain | Review, unless they are franchise locations that share the brand's site |

**Mark sensitive pairs last,** after the conflicts are resolved. **Check three records, not one: the account, its parent today, and the new parent.** An account with no deal can still move under a parent that has a customer or another owner. For each of the three: open deal, customer, named account, owner, recent activity. If the new parent has a different owner, the pair is sensitive.

In one build of about 4,700 accounts, 21% needed a person *(measured)*. Tell the customer to plan time for this, and sort the list by deal value.

### 3. Update the CRM, one family at a time

1. Create missing accounts from the top down, after approval. Skip this if you chose fix only. Search the CRM again just before each create.
2. Link the pairs that are not sensitive and have no parent today.
3. **Send for approval:** sensitive pairs, and every pair that would replace a parent that is already there. Include accounts that should have no parent but have one now, such as an investor. Clear the field only after approval.
4. List merges for a CRM admin. Do not merge in the workflow.
5. Log the old and new parent for each change, so it can be undone.
6. **Block two bad writes in code:** an account that is its own parent, and a parent that is already below the child. See `../guides/formulas.md`.
7. Start with one family of 3 to 5 accounts. Open it in the CRM, and check that no owner changed.

**Know your CRM.** Salesforce has one field for the direct parent, so calculate the top parent and store it in its own field. HubSpot links companies with an association that has a direction. Read the available types first, then test one pair to see which side becomes the parent.

## After the links

- **Buy company data once for each different company.** If an account has no parent, then "account" and "top parent" are the same, and you pay twice.
- **A number that you find by website is usually for the whole group.** Save the name of the company that the headcount or revenue describes. Do not add group totals up the family, because you count the same people twice.
- Decide with the sales leader what the link is for: a rep view, a rule for ownership, or a total. A link that nobody uses is only risk.

## Keep it current

- Run new accounts through workflow 1.
- Watch for acquisitions with a signal, then research that family again. Read two things from the source: **who bought whom**, and if the deal is announced, closed or cancelled. Change a link only when it is closed.
- Add a "do not change" checkbox for accounts that a person fixed by hand. Every run skips them. A new field needs your CRM admin's approval.

## Mistakes to avoid

- You write to the CRM while research is still running. Two runs create the same parent twice.
- You use the domain alone as the key. Two country units that share a site become one.
- You treat a redirect as proof of a merge, and a live subsidiary disappears.
- A family looks very large. Check it. An investor or a shared domain is usually the cause.
- You never check the accounts that the screen stopped. Read 20 of them by hand.
- You create an account for each company that research finds.
- You check for an open deal on the child, but not on the two parents.

## Budget

The screen runs on every account, so its price decides the cost. The hierarchy enrichment runs only on accounts that pass it. A second source runs only on named accounts and conflicts. Give each line a number of accounts and a highest price. Add the hours for review: number of pairs × 2 or 3 minutes.

## Small example

> "Reps keep fighting over accounts that turn out to be the same company."

Fictional family: Alder Foods owns Birch Bakeries. Birch owns Clover Snacks. A fund owns 70% of Alder.

- The fund is an investor, so Alder is the top parent, even at 70%.
- **Pairs:** Clover → Birch, Birch → Alder.
- Clover's old site redirects to Birch, but Clover has its own LinkedIn page. They stay separate.
- Birch has an open deal and a different owner, so Birch → Alder goes to approval. Clover → Birch is linked.
- **Test on:** 5 families you know well. Include an investor, a shared domain, a redirect after an acquisition, a franchise location, and an account with no parent.

## Full example

Read `../examples/hierarchy-plan.md` for a full plan.
