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

| Field | Default | Why |
|---|---|---|
| Company website | Check the one on file, then Claygent | It is public, and stored domains are often old |
| Company description, products, target customer | Claygent, company site first | Providers have generic text. The site has the real answer |
| Industry, headcount, HQ | One company enrichment, then a waterfall for the gaps | Core firmographics are what databases do best |
| Revenue | Waterfall. Use Claygent first for public companies | Public companies publish it. For private ones it is an estimate, so label it |
| Funding and news | Claygent or a Clay signal | Public, and the date matters |
| Personal LinkedIn profile | See below | |
| Work email | Validate the one on file, then waterfall plus validator | It is not public. Never ask an AI to guess it |
| Mobile number | Waterfall plus validator, priority people only | Usually the most expensive contact field |
| Tech stack | See below | |
| Open jobs | Jobs data source, or Claygent on the careers page | Public. Always keep the posting date |
| Parent company | Claygent to screen, then a hierarchy enrichment | Most companies have no parent, so screen before you pay |

### Personal LinkedIn profiles

This means the page of one person (`linkedin.com/in/...`), not a company page.

- **You have a name and a company:** Claygent first, then a waterfall for the misses.
- **You only have an email:** waterfall first. An email address is rarely on a public page, but a database can match it. Use Claygent for the misses only when you now know the name and the company. Skip shared inboxes such as info@ or sales@, because they are not a person.
- **It must be instant,** such as an inbound form: waterfall first, because Claygent is slower.

Claygent uses credits even when it finds nothing. If a batch of about 50 comes back more than about a third empty, compare it with a waterfall first. That number is a starting point, not a measured limit.

Whatever finds it, check it. The name must match, and the profile must show the company you expect as a current job. If you started with only an email and have nothing to compare, mark the profile as not confirmed. A wrong profile is worse than an empty one, because every later step trusts it.

### Tech stack

Ask what decision the answer supports.

- **"Do they use this specific tool?"** Use a tech data provider that lets you search for that tool. Confirm with a job post or the company site.
- **"What is on their website?"** Use a website tech lookup. It sees marketing and analytics tools. It does not see back-office tools such as a CRM, a finance system or a data warehouse.
- **"What do small or local businesses use?"** Claygent on their site, booking page and footer. Providers have little data on them.

Some tech providers charge for each tool they return. **Set a limit before the first run**, or one large company can use the budget for the whole list.

A job post that asks for experience with a tool shows that they hire for it. It does not prove that they use it today. Old detections are common, so keep the last seen date.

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

## Name a provider only after you check it

Before you name a provider, search the workspace catalog with the `workflows-discover-actions` skill. Providers, prices and connected accounts are different in each workspace. If the user already pays for a provider, use their own account for it.

Not sure which is better? Run both on the same 100 to 200 random rows. Compare the number of correct answers and the cost per correct answer. Your own data is better evidence than any default here. Then save the result as a playbook rule.
