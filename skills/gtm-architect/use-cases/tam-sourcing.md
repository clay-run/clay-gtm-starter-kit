# TAM sourcing

**The result:** every company in your market that fits, minus the ones you already have, saved in your CRM or in Clay Audiences.

The comparison with what you already know is what makes this different from a list. This build only **adds** companies. To fill blanks on the ones you have, use `crm-enrichment.md`.

Numbers marked *(measured)* come from real builds. They are examples, not promises. Measure your own.

## What good looks like

- Companies you know should be there are there.
- A sample checked by hand fits.
- No duplicates in the CRM.
- Every company has one status and a reason. "Not checked yet" never looks like "no".

## Ask first

1. What must be true for a company to fit? What is only nice to have? *Draft this from their request and ask them to correct it.*
2. What does "in this region" mean: head office, any office, or sells there? *Recommend head office or a staffed office.*
3. **What is one row?** A company, a location or a brand? *For chains and local businesses this changes the count, the price and the match. Recommend the unit that signs the contract.*
4. Where do the new companies go, and who checks the unclear ones? *Recommend their CRM, with a review table in Clay.*

## Choose the source by the shape of the market

Decide this yourself. The wrong source is the one mistake that later steps cannot fix.

| The market is defined by | Start with | The trap |
|---|---|---|
| Normal filters: industry, size, region | Company search in counted slices | Blank fields and size fields that disagree |
| What companies sell or do | **Broad search, then qualify** (below) | Generic terms that pull in everything |
| Shops, clinics and other local sites | Maps or a local business source, with phone and address as keys | Result caps, wrong area, no real website |
| A license, where one entry is a working business | The public register, then find each website | Shortened names and blank status fields |
| A register of legal entities | Maps first. Use the register for the owner and as a coverage check | Home addresses that look like businesses |
| One directory or association | Its data feed or listing pages, before you scrape the page itself | The layout changes |

Use two sources when one is known to be weak. Compare their counts for each area, and spend the second search where the gap is largest.

## Sort every criterion before you price anything

You pay for every company you source, not for every company you keep. If 5% survive, the real cost for each kept company is 20 times the price of one check.

| Type | Example | Where it goes |
|---|---|---|
| **Free to filter** | Country, size band, industry | In the search |
| **Paid to filter** | Headcount in one team | One low cost lookup, after the free checks |
| **Paid to discover** | "Runs its own warehouses" | Claygent, only on what is left |
| **Nice to have** | "Recently raised money" | A score on the survivors. Never a filter |

**Every check must stop something.** For each one, name the paid step that it blocks. If it blocks nothing, move it earlier or delete it. This is the most common waste in TAM builds: the fit check runs, and then the expensive steps run on everyone.

## Broad search, then qualify

Use this when no filter fits, such as "companies that sell payment software to clinics".

1. Take 20 to 50 of your best customers. Write down what they have in common. With no customer list, ask for 5 companies that fit and 5 that do not.
2. Combine three things: industry values, industry codes, and words that describe what the company sells. For one trade, the code alone found under 500 companies, and description words found more than 15,000 *(measured)*. Codes also let in the wrong trades, so subtract those.
3. **Count each branch alone.** A generic branch, such as "software" or the word "payment", needs a second condition. A noisy but specific branch is fine.
4. Use the local language and the local search index. Translated words on the wrong country's index still miss local firms.
5. Ask Claygent clear yes or no questions, all in one call. "Sells payment software?" "Sells to clinics?" Do not ask "is this a good fit?"
6. Decide the fit in code from those answers.

## Steps

### 1. Write the fit rules
Use the table above. State the exact field behind each size rule. The size band that a company declares and the modeled headcount can give very different counts for the same filter: 37,600 and 15,100 in one market *(measured)*.

### 2. Test each filter for blanks
List the values and the fill rate before you trust a filter. A blank can mean "normal". One status filter kept 76 of about 2,000 good businesses, because active ones had an empty status *(measured)*. Funding filters drop every company with no funding data, so allow the blank and check it later.

### 3. Slice, count, then pull
- Split by region, industry or size, and count each slice first.
- Exclude known companies in the search itself. If the CRM records are in Clay Audiences, this line goes in the search query:
  ```
  clay.exclude_company_identifiers(@audience_segment("ALL"))
  ```
- **Map searches:** enter the city with its state, and check which place the tool found. A radius crosses borders, so filter the returned addresses against your own list of postcodes.
- **Dense areas hit a limit** and still look complete. Use many small circles, add a text search for each postcode, and page until nothing new comes back.

### 4. Clean and collapse
- Reduce each domain to its root. A social page, a booking page or a site builder address is not the company's domain. If you enrich it, you get the headcount and the executives of the platform.
- If most of the market has real websites, blank these and look for the real one. If many have none, keep the link, label it "social page" or "booking page", and block every step that uses a domain.
- Collapse duplicates on place ID, phone or street address. Do not merge on a phone number that more than about six listings share. It is probably a switchboard.
- Report both numbers, listings and companies.

### 5. Match against the CRM, twice
1. **Before any paid step,** match on what you have: domain, LinkedIn page, phone, and a cleaned name plus city or postcode. See "Name keys" in `../guides/formulas.md`.
2. Find the website for the rows that have none.
3. **Match again on the confirmed domain.** This second pass found about 10% more known companies in one build *(measured)*. Without it, those become duplicates.

A match on a strong key with the same country is a known company: record it and stop. A name match with only a city goes to the review table. A different country or LinkedIn page is probably a subsidiary: review.

If many CRM records have only a name and a phone number, the phone is your best key. Clean both sides to digits with the country code first.

### 6. Prove the identity
Do this before the first paid research step. One wrong identity makes every later field wrong, including the contacts.

Accept the website when one of these is true:
- The page shows the same phone number or address as your record.
- The company name on the page shares at least two real words with your record, and the location agrees.

If not, send it to review. Use code to check that the site is alive. A site that blocks robots (status 403) is alive. A redirect to a different company is not a pass.

### 7. Qualify, then enrich
Run the free, then the cheap, then the Claygent checks. Pay for more fields only on the companies that pass. Give each company one status:

`Excluded: ...` `Stopped: ...` `Pending: ...` `Not qualified: ...` `Review: ...` `Qualified: ...`

- Leave "qualified" blank while a step is pending or failed. In one build, more than a third of the rows said "no" only because they were not finished *(measured)*.
- **An unknown answer:** let it pass a rule that excludes ("not a franchise"). Hold it on a rule that is required ("sells to clinics").
- **Do not send thin evidence to a person.** They have the same sources. Store "unknown", and use the review table only when sources disagree. That halved one review queue *(measured)*.

### 8. Groups, chains and franchises
Skip this when ownership does not matter. When you need "independent only", or want the group as the account:

- **Work from the top down.** List the groups that own companies in this market. Then collect the locations from each group's own website. Local sites often keep the old name and do not mention the owner, so a check that starts from the site misses many. One build missed more than 200 that way *(measured)*.
- Match those locations on phone or full address. A name or domain match is only medium confidence.
- Then ask Claygent about ownership only for the rows that did not match. "No evidence of a parent" is not proof of independence. Label it that way.
- For franchises, the owner of the location is the account. The brand is context.

### 9. Save in stages
Check 10 to 20 rows with no writes. Then save 5, and then the rest. Search the CRM again just before each create.

Keep the rejected companies, with the reason, where the next run can read them. If you do not, a scheduled run pays for the same rejects again. Mark them clearly so that nobody contacts them.

If the user asks for tiers, use only known inputs and show the coverage. See "Score with coverage" in `../guides/formulas.md`. Check in the `searches` skill that a filter exists before you plan on it.

## Test

- **The first results are not a sample.** Searches rank, often with the largest companies first. Draw test rows from every slice and size. One pass rate moved from 30% to 71% because of this *(measured)*.
- **Completeness:** take 20 companies that should be in your market. If the search missed more than a few, find out why.
- **Known customers:** run 10 through the fit rules. Every "no" is a bug in the rules.
- **Rejects:** run the full paid check on 10 rejected companies. Good ones hide there.

## Budget

Work backwards from the budget. This is the shape:

```
companies in the slices          counted, free
- known in the CRM               free
- wrong area, closed, duplicate  free
= need a website                 × price of one search
= need a fit check               × price of one check
= qualified                      × price of the extra fields
+ 20% for retries and tests
```

If it does not fit, cut in this order: extra fields, nice-to-have checks, then whole regions. Do not cut the identity check.

## Example

Read `../examples/tam-plan.md` for a full plan.
