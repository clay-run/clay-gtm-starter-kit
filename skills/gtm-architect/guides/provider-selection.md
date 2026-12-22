# Provider selection

Do not start with a list of providers. Start with one question: **where does the answer live?**

| Where the answer lives | Use | Examples |
|---|---|---|
| On a public web page | **Claygent** | What a company sells, its customers, pricing model, recent news, leadership, office locations |
| In a private database | **Waterfall** | Work email, mobile number, headcount, revenue estimate, funding |
| Already in the row, but messy | **AI step with no web access** | Sort a job title into a persona, summarize a call, normalize an industry |
| It can be calculated | **Code or a formula** | Score, tier, routing, dates, duplicates |
| It is a yes or no fact about a value | **Validator** | Is this email deliverable? Is this number a mobile? Some domains accept every address, so "catch-all" is a third answer |

When two rows fit, use the lower cost option that you can check.

## The order to try

1. Use the value that is already there, after you check it.
2. Use code or a formula.
3. Make one broad company or person enrichment. It often fills several fields in one call.
4. Use Claygent for public facts, or a waterfall for private data.
5. Use a premium provider only for the rows that are still empty and worth it.

## Defaults by field

The names are examples of what is in Clay's catalog. They are not a ranking. Search the workspace catalog before you put one in a plan.

| Field | Default | Actions in Clay |
|---|---|---|
| Company website | Check the one on file, then Claygent | `get-page-redirect`, `normalize-url` |
| Description, products, customers | Claygent, company site first | |
| Industry, size, HQ | One company enrichment, then a waterfall for the gaps | `cpj-enrich-company-v2`. Use `size` for limits, not `employee_count` |
| Headcount growth | One lookup | `cpj-get-company-employee-growth-v2` (D13) |
| Revenue | Waterfall. Claygent first for public companies | It is an estimate for private companies, so label it |
| Funding | One lookup | `enrich-crm-enrich-company-latest-funding` (D12) |
| News and events | A Clay signal, or one lookup | `predict-leads-get-events-for-company-v3` |
| Personal LinkedIn profile | See below | `cpj-enrich-person-from-search` (E13) |
| Work email | Validate the one on file, then waterfall plus validator | `clay-infer-email` first (E3), then finders. Validator: `enrichley-verify-email` (E4) |
| Mobile number | Waterfall plus validator, priority people only | By region (E10). Validator: `trestle-validate-number-v2` (E9) |
| Tech stack | See below | D1 to D7 |
| Open jobs | Jobs data source, or Claygent | `cpj-find-lists-of-jobs`, `theirstack-find-jobs` (D8 to D11) |
| Topic intent | Only with a second reason | `bombora-find-company-topic-intent`, `intentsify-find-company-topic-intent` (D14) |
| Parent company | Claygent to screen, then a hierarchy action | See the table in `use-cases/account-hierarchies.md` |

### Personal LinkedIn profiles

This means the page of one person (`linkedin.com/in/...`), not a company page.

- **You have a name and a company:** Claygent first, then a waterfall for the misses.
- **You only have an email:** waterfall first. An email address is rarely on a public page, but a database can match it. Use Claygent for the misses only when you now know the name and the company. Skip shared inboxes such as info@ or sales@, because they are not a person.
- **It must be instant,** such as an inbound form: waterfall first, because Claygent is slower.

Claygent uses credits even when it finds nothing. If a batch of about 50 comes back more than about a third empty, compare it with a waterfall first. That number is a starting point, not a measured limit.

Whatever finds it, check it. The name must match, and the profile must show the company you expect as a current job. If you started with only an email and have nothing to compare, mark the profile as not confirmed. A wrong profile is worse than an empty one, because every later step trusts it.

### Tech stack

Ask what decision the answer supports. Then choose the kind of source:

| Question | Source | It sees |
|---|---|---|
| "Do they use this product?" | HG Insights, `hg-insights-get-company-tech-stack-v3` | Products inside the company too, such as finance and HR systems |
| "What is on their website?" | BuiltWith, `lookup-technology-stack-new`. Also `enrich-crm-enrich-website-tech-stack` | Only what a web page loads |
| "What do they mention?" | PredictLeads, `predict-leads-get-tech-stack-for-company-v3` | Website, DNS **and** job posts, mixed together |
| "What does this local business use?" | Claygent on their site and booking page, or OpenMart, `openmart-find-smb-tech-stack` | Booking, orders, payments |

> **Clay D1.** A website scan can miss tools that do not run on the website, such as a CRM, a finance system or a data warehouse. It finds some of them at some companies. A blank says nothing. **Do:** save "not known", never "does not use". *(seen in builds)*
>
> **Clay D2.** A `filter` on BuiltWith matches parts of words, in names **and** in descriptions. "NCR" found a cloud storage tool, because its description has the word "increase". "SAP" found GSAP. `exactTechnologyMatch` then returned nothing at all. **Do:** read `Name` and `Parent` in each result, and test the whole word in a formula. Never test only if there is a result: `matchesFound` is a group for each filter word, not a list. *(tested, 2026-12-22)*
>
> **Clay D3.** In HG Insights, `product_names` and `vendor_names` match any part of a name. "xPression" returned a Microsoft product, "Data Analysis Expressions". **Do:** use a distinctive product name, and check `installs[].vendor_name`. *(tested, 2026-12-22)*
>
> **Clay D4.** HG Insights charges for each record that it returns, up to 100. One large company can cost more than the rest of the table. **Do:** set `limit` to 5 or less, and name the products. Run 5 rows, and read the real charge. *(schema, 2026-12-22)*
>
> **Clay D5.** One call for several categories fills up with the largest category. The others look empty. **Do:** make one call for each category with `product_category_names` and a `limit` of 1 or 2. *(seen in builds)*
>
> **Clay D6.** In PredictLeads, `technologiesFound` includes tools that only a job post mentions. **Do:** never make it a yes or no field. Ask for a second source, and check `last_seen_at`. *(tested, 2026-12-22)*
>
> **Clay D7.** BuiltWith also returns tools that the site removed years ago. **Do:** turn on `showAdditionalFields`, and accept a tool only if `LastDetected` is recent. Or use `dateFilter`. *(tested, 2026-12-22)*

### Jobs

> **Clay D8.** In `cpj-find-lists-of-jobs`, title words **and** description words must both match. One large company had 14 jobs with "SAP" in the description, and 0 with "SAP" in both fields. **Do:** fill one of the two. *(tested, 2026-12-22)*
>
> **Clay D9.** Description words match parts of words, and the legal text at the end. "xPression" finds "expression" in almost every US job post. **Do:** confirm each hit with a whole word test, such as `/\bexstream\b/i`. *(seen in builds)*
>
> **Clay D10.** The LinkedIn company page gives the most accurate match. A domain also works, but it failed in one build, and the failed run had a cost. **Do:** find the LinkedIn page first. In `max_num_days_since_posted`, write only a number. *(tested, 2026-12-22)*
>
> **Clay D11.** Claygent often sees no jobs on boards from Workday, Workable, ADP, Dayforce, iCIMS and Oracle, and answers "no jobs found". This happened for about 20 of 32 accounts in one test *(measured)*. **Do:** tell it not to open the board. Ask for Google searches such as `site:company.wd5.myworkdayjobs.com "Tool A"`, and make it return each search that it ran. *(seen in builds)*

### Funding, growth and intent

> **Clay D12.** The latest "funding" can be a grant, a sale of old shares with an amount of 0, or shares sold after an IPO. **Do:** keep a list of the round types that you accept. Test `lastFundingType`, `lastFundingAmountUsd` above 0, and `latestFundingDate`. *(tested, 2026-12-22)*
>
> **Clay D13.** Growth over 12 months can be more than 100,000% when the company was very small a year ago. **Do:** use the 6 month field, and require a smallest headcount in `employee_count_12_months_ago`, such as 20. *(seen in builds)*
>
> **Clay D14.** In a workflow, Bombora refuses a relative date such as "90 days ago", although the help text permits it. Intentsify did the same in a build. TrustRadius (`trustradius-enrich-company`) sends activity on **other** vendors' products also, and it charges for each record. **Do:** send a date as `YYYY-MM-DD`, and set `limit`. For TrustRadius, give points only when the activity names a product or a rival that you sell against. *(tested, 2026-12-22)*

## How to build a waterfall

**First try a better key, then another provider.** When a provider finds nothing, the domain or the name is often wrong. Find the LinkedIn company page and ask the same provider again. That usually helps more than a fourth provider with the same bad key.

1. Put the best value first. That is price divided by how often it finds an answer, not the lowest price.
2. Each step runs only if every step before it came back empty. Test the value, not only the status. A step can succeed and return nothing, or return 0 for "unknown". See `formulas.md`.
3. Validate after each step, not at the end, unless the waterfall that you use already does it. If an email fails, the next provider gets a chance.
4. Stop at the first valid answer.
5. Keep the name of the provider that found it. After 50 rows you will know which ones to remove.

Start with three or four providers. Add one only if a test shows that it finds values the others miss. If the last one finds almost nothing, remove it.

## When not to use Claygent

- To guess an email or a phone number. One exception: a small business often prints its contact details on its own site. Claygent can copy those, with the link.
- To count, score, sort or compare dates. Use code.
- To read text that is already in the row. Use an AI step with no web access.
- To repeat a lookup that a provider does in one cheap call.

## Before you put a provider in a plan

1. Search the workspace catalog with the `workflows-discover-actions` skill, or with the Clay CLI if you do not have that skill (start with `clay --help`). Providers, prices and connected accounts are different in each workspace.
2. Read the schema of the action. Use its real input and output names in the plan.
3. If the user already pays for a provider, use their account.
4. Do not say that one provider is better than another. If the user must choose, run both on the same 100 to 200 random rows, and compare the cost of each **correct** answer. Save the result as a playbook rule.
