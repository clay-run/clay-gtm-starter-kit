# TAM sourcing

**The result:** every company in your market that fits, minus the ones you already have, saved in your CRM or in Clay Audiences.

The comparison with what you already know is what makes this different from a list. This build only **adds** companies. To fill blanks on the ones you have, use `crm-enrichment.md`.

## What good looks like

- Companies you know should be there are there.
- A sample checked by hand fits.
- No duplicates in the CRM.

## Ask first

1. What must be true for a company to fit? What is only nice to have? *Draft this from their request and ask them to correct it.*
2. What does "in this region" mean: head office, any office, or sells there? *Recommend head office or a staffed office.*
3. Where do the new companies go, and who checks the unclear ones? *Recommend their CRM, with a review table in Clay.*
4. One time, or ongoing? *Recommend: one full pull, then new companies only.*

## Best way to build it

Decide this yourself. Do not ask the user which method to use.

| Your market is defined by | Method |
|---|---|
| Normal filters: industry, size, region | Split into slices and search each one |
| What companies sell or do | **Broad search, then qualify each one** (below) |
| Local businesses | Maps or local business search. Match on phone and address, because many have no website |
| A small niche | Add trade directories, association member lists and event exhibitor lists to the search |

### Broad search, then qualify

Use this when no filter fits, such as "companies that sell payment software to clinics".

1. Take 20 to 50 of your best customers. Write down what they have in common. With no customer list, ask for 5 companies that fit and 5 that do not.
2. Build a wide search from those traits. Use search terms in the local language too. Most results will not fit. That is expected.
3. Ask Claygent clear yes or no questions about each company, all in one call. "Sells payment software?" "Sells to clinics?" Do not ask "is this a good fit?"
4. Decide the fit in code from those answers.
5. Spend more only on the companies that pass.

## Steps

1. **Write the fit rules.** Separate required from nice to have.
2. **Split the market** by region, industry or size. Count each slice first. Slices keep you under table and search limits, and let you refresh one part at a time.
3. **Exclude known companies in the search itself,** so you do not pay for them.
4. **Clean domains and names,** then remove duplicates between slices.
5. **Match against the CRM** by domain first. This finds the ones that the search missed, such as records with an old domain. No match is new. A match with the same country and LinkedIn page is a known company: record it and stop. A different country or LinkedIn page is probably a subsidiary: send it to the review table. An unclear match goes to the review table.
6. **Qualify, then enrich.** Pay for more fields only on the companies that pass. If one low cost enrichment decides the fit, run it first.
7. **Save in stages.** Check 10 to 20 rows with no writes. Then save 5, and then the rest. Search the CRM again just before each create.
8. **Record an outcome for every company:** saved, already known, in review, failed, or rejected and why.

## Mistakes to avoid

- You pull everything, then clean it.
- You narrow a broad search because the results look messy. The qualify step fixes that.
- You drop a company because the match was unclear. Put it in the review table in Clay, not in the CRM.
- You never check what the filters rejected. Read 20 rejected rows. Good companies hide there.

## Test for completeness

Take 20 companies that should be in your market. Check how many the search found. If it missed more than a few, find out why before you go on.

## Example

> "Find every company in the UK and Ireland that runs its own warehouses."

- **Problem:** "runs its own warehouses" is not a filter.
- **Broad search:** retail, wholesale, food, manufacturing and logistics, 50+ employees, in 6 slices.
- **Questions:** "Operates at least one warehouse?" "Outsources all of its warehousing?" Each with a source link.
- **Fit in code:** first answer yes, second answer no.
- **Test rows:** a known customer (must be excluded), a grocery chain (yes), a consultancy (no), and a retailer that outsources (no).
