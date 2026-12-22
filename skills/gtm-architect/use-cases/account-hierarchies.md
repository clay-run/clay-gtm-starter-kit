# Account hierarchies

**The result:** each account is linked to the right parent, and reps know who owns the family.

This is one of the hardest jobs in a CRM. A wrong link can move an open deal to another rep. Go slowly. When the evidence is weak, send the pair to a person.

## What good looks like

- Families that you know well come out right.
- No investor or franchise brand joins unrelated companies.
- No open deal changes owner by surprise.

## Ask first

1. Does the CRM parent field hold the **direct** parent or the **top** parent? Is there a second field for the other one?
2. Only fix existing accounts, or also create missing parents? *Recommend fix existing first.*
3. Which accounts are sensitive, and who approves a change to them? *Recommend open deals, customers, named accounts and recent activity.*
4. Does ownership pass from parent to child in your CRM? *If yes, or if nobody knows, treat every link that would change an owner as sensitive.*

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

| Everything else | Default |
|---|---|
| Owns more than 50% | Parent |
| Owns 50% or less | Not a parent |
| Share not known | Parent only if the company itself says so, such as "a subsidiary of". Otherwise review |

## Best way to build it

Three workflows, in order. Do not join them into one.

### 1. Research each account

No CRM writes here.

1. **Clean the domain.** Keep the original domain and the one it redirects to. Accounts with no website go on a fix list.
2. **Screen with a low cost Claygent.** Ask four things: is there a parent, a subsidiary, an investor owner, or a franchise? Also get the HQ country and the LinkedIn company page. Allow three answers: "yes", "no evidence found" and "failed". If all four are "no evidence found", stop. Most accounts end here. Retry a failed answer once.
3. **Get the hierarchy** from a hierarchy enrichment. Use Claygent for what it misses and for recent acquisitions. No single source covers every company, so use two for the ones that matter.
4. **Apply the parent rules.** Log each company you drop and the reason.
5. **Find each company in the CRM:** An account that came from the CRM already has its record ID. For the others, search by LinkedIn page, then website and country, then website. A match is good only if the country agrees. If only the final domain of a redirect matches, use the test below first, because that record may be the buyer. A match on name only goes to review.
6. **Give each company a key.** Use the CRM record ID when there is one. If not, use the original domain, country and LinkedIn page together, such as `example.com|US|example-inc`. For franchise locations, use the brand, the owner and the address. For a holding company with no website, use the legal name, the country and the company registry number. If a part is still missing, send it to review. Do not build a key with a blank in it.
7. **Split the family into pairs,** one child and one direct parent. Give each family the key of its top parent.
8. **Ask if they are really two companies** (below). Do this for each pair, and for all CRM records that share a domain or a LinkedIn page.

#### Two companies, or one?

Stop at the first rule that fits:

1. HQ country is missing on either side → review
2. Different HQ country → separate
3. Different LinkedIn company pages → separate
4. Same LinkedIn company page → same company
5. Different domains, and neither redirects to the other → separate
6. Anything else → review

**A redirect alone does not prove that two companies are one.** After an acquisition, the old site often redirects to the buyer while the company still operates as a subsidiary.

When two CRM records are the same company, pick the one to keep with the order in `crm-enrichment.md`. Link children to that one, and list the pair for a CRM admin.

### 2. Build each family

Wait until every account is finished, or is marked failed after one retry. A family with a failed account goes to review. A failed account with no known family goes on the fix list.

Then group by family key, remove duplicates, and check for conflicts:

| Conflict | What to do |
|---|---|
| Two top parents for the same company | Look for proof that one owns the other. If it does, use the higher one. If not, review |
| A child with two direct parents | Keep the one with a current source. If both have one, review |
| A loop, where A owns B and B owns A | Review. Never write it |
| Two families share a domain | Review, unless they are franchise locations that share the brand's site |

**Mark sensitive pairs last,** after the conflicts are resolved. A changed parent can change the owner.

### 3. Update the CRM, one family at a time

1. Create missing accounts from the top down, after approval. Skip this if you chose fix only. Search the CRM again just before each create.
2. Link the pairs that are not sensitive and have no parent today.
3. **Send for approval:** sensitive pairs, and every pair that would replace a parent that is already there. Include accounts that should have no parent but have one now, such as an investor. Clear the field only after approval.
4. List merges for a CRM admin. Do not merge in the workflow.
5. Log the old and new parent for each change, so it can be undone.

## Keep it current

- Run new accounts through workflow 1.
- Watch for acquisitions with a signal, then research that family again.
- Add a "do not change" checkbox for accounts that a person fixed by hand. Every run skips them. A new field needs your CRM admin's approval.

## Mistakes to avoid

- You write to the CRM while research is still running. Two runs create the same parent twice.
- You use the domain alone as the key. Two country units that share a site become one.
- You treat a redirect as proof of a merge, and a live subsidiary disappears.
- A family looks very large. Check it. An investor or a shared domain is usually the cause.
- You never check the accounts that the screen stopped. Read 20 of them by hand.

## Example

> "Reps keep fighting over accounts that turn out to be the same company."

Fictional family: Alder Foods owns Birch Bakeries. Birch owns Clover Snacks. A fund owns 70% of Alder.

- The fund is an investor, so Alder is the top parent, even at 70%.
- **Pairs:** Clover → Birch, Birch → Alder.
- Clover's old site redirects to Birch, but Clover has its own LinkedIn page. They stay separate.
- Birch has an open deal and a different owner, so Birch → Alder goes to approval. Clover → Birch is linked.
- **Test on:** 5 families you know well. Include an investor, a shared domain, a redirect after an acquisition, a franchise location, and an account with no parent.
