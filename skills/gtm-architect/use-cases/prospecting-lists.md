# Prospecting lists

**The result:** a list of people who do the job you sell to, at companies that fit, with contact details that work.

If the list is compared with the CRM and saved there as the source of truth, use `tam-sourcing.md`.

**Clay notes for this build:** the ones on this page, plus these in `../guides/clay-notes.md`: all of E (emails, phones and profiles), W2, W5, W8, W12 (workflows), T1, T2, T6, T10 (tables).

## Ask first

1. Who is the target? Company type, size, region, and the roles you sell to.
2. How many people per account? *Recommend up to 3.*
3. Email only, or mobile numbers too? *Recommend email, with mobile for the best accounts only.*
4. Who must be excluded? *Recommend customers, open deals, do-not-contact, and people you already have.*

## Who really buys?

Decide this before you write a title list. **Look at where the contract is signed, not at where you see the need.** A restaurant chain shows the need in each location, but head office may sign the contract.

- **Bought centrally:** the head office function is the buyer. The store manager or franchisee is a champion.
- **Bought on site:** the owner or local manager is the buyer.

**The same title changes with company size.** A finance manager decides at 50 people, and is probably a champion at 5,000. Give the headcount to the step that sorts roles. Use broad titles for small companies, and director and above for large ones.

## Choose the search

| You have | Start with |
|---|---|
| Filters such as size, industry and title | A people search in Clay |
| "N companies of this type, with a cap for each" | A company search first. Then a people search for each company |
| A list of named accounts | A people search for each account |
| Small or local businesses | A local business search for the companies. Then the web for the people (below) |
| "Companies that sell X" and no filter for it | The method in `tam-sourcing.md`, then the people |

**Small and local businesses are a different job.** Many owners have no professional profile. Their names are on the team page, the legal page and public registers. For 159 local contractors, databases found 23 contacts and the web found 136 *(measured)*. Try the low cost search first. When it finds fewer than 2 people, use Claygent and ask for the page that names each person. One specialist database did very well for one trade, so test on 50 accounts before you choose.

> **Clay P1.** OpenMart (`openmart-find-smb-decision-makers`) looks at the business **and** its parent. For a store in a chain, it can return the chief executive of the chain. **Do:** use it only for independents. For a chain, search the corporate domain for the function that signs. *(seen in builds)*
>
> **Clay P2.** The same action adds a charge for each email and each phone that it finds. It can also return the business itself as a "person". **Do:** leave `include_emails` and `include_phone_numbers` off. Buy contact details later, for the people you chose. Drop each result where the name is the company name. *(seen in builds)*

## Steps

### 1. Accounts

1. **Agree what the number counts.** "200 companies" should mean 200 that pass the checks, so search for more.
2. **Exclude in the search itself** where you can, so that you do not pay for people you must remove. Remove the rest before any paid step.
3. Check each company once: right site, still active, right parent.

4. **When one owner has many locations,** decide what joins them, before you count. Use the company register number or tax number first, then the owner's own website, then director plus address. A brand's website, a social page or a directory must never join two companies. The same director name alone goes to review.

### 2. Titles

1. **Turn each role into the titles people really use.** Include short forms, levels and combined titles: "Head of RevOps", "Revenue Operations Director", "VP Sales Operations", "GTM Operations Lead". In a search that matches by meaning, a few clear titles are enough. In a keyword filter, you may need 30 or more.
2. **Use the words of the industry.** An insurer says "policyholder" where a bank says "member".
3. **For other countries,** look at the titles that people at that company use. Add the normal local title. Keep the English one too.
4. **Compare the include list with the exclude list.** An exclusion usually wins. In one build, six titles were on both lists, and nobody could find those buyers *(measured)*. Exclude only "intern", "student", "retired" and "former" in the search. Reject other roles later, where you can see them.

### 3. Search wide, but thin

1. Get only name, title and profile. Contact details come later.

> **Clay P3.** In `cpj-find-lists-of-people-v2` (Find contacts at company), the type for a website is `company_domain`. The value `domain` stops the step with an error. **Do:** set `company_identifier_type` to `company_domain`, or leave it empty. *(tested, 2026-12-22)*
>
> **Clay P4.** The same action returns 10 people at most. With `identifiers_only` on, it returns up to 500, with name, title and profile only. Exactly 500 means that the list was cut, and nothing tells you. **Do:** turn on `identifiers_only`. At 500, split by level or function. *(tested, 2026-12-22)*
>
> **Clay P5.** When a list is cut at its limit, the same search returns **different people** each time. Two equal searches with a limit of 200 differed in 40 of 199 people *(measured)*. So you cannot get the rest with a second run. **Do:** split the search until each part is below the limit. Save the result once, and use the saved list in each later step. *(tested, 2026-12-22)*
>
> **Clay P6.** The text in the cell ("Found 40 people") counts all matches, not the people that you received. **Do:** count with `{{Finder}}?.people?.length || 0`. *(seen in builds)*
>
> **Clay P7.** A people search **inside a workflow** returns 50 records at most. It takes a value for each run in `clay.filter_to_companies(...)`, but a city filter refused one. **Do:** send one company for each run, keep the titles narrow, and filter the rest in code. *(seen in builds)*

2. **Watch for exactly 10, 50 or 500 results from one company.** The search probably hit a limit. Split it by level or function, so that the parts do not overlap.
3. **Join all the searches and remove duplicates before you go on.** "Chief People and Strategy Officer" matches both HR and strategy, and you would pay twice. Use the cleaned profile link as the key. Check across offices of the same parent too.

### 4. Sort roles

Use code for clear titles and AI for the rest. Give the AI the title, the headcount, the industry and what you sell. Use a fixed list: decision maker, champion, influencer, not a fit.

A simple filter fails on "Vice President" (contains "President"), a VP at a bank (can be a branch manager), "HR Business Partner", and "Executive Administrator to the CFO". At a very small firm, the "roofer" can be the owner.

### 5. Rank, check, then rank again

Search titles are often old, so your top 3 can include someone who left.

1. Rank everyone. Take **twice the cap** for each account: for a cap of 3, take 6.
2. Check the current job of those 6.
3. **Drop people who left.** Do not follow them. If you do, you save a person with an email at another company under your target account. A person has left only if the old job has an end date. No end date is missing data, so use the next person.
4. Rank again with the confirmed titles. Keep up to 3.

### 6. When an account has too few people

**"Nobody found" usually means that your titles missed.** Someone owns the job under another title. Count **qualified** people, not results. If there are fewer than you need, go down this list and stop when you have enough:

1. **Close functions.** For security: risk, facilities, legal, operations. At a small company: the founder or the operations lead.
2. **The same company by domain** if you searched by company page, or the other way around.
3. **The parent company, without the country filter.** Group staff are listed where they sit. Rank people in your market first.

> **Clay P8.** Staff of a brand are often listed under the parent, in another country. For two hotel brands, a search on their own domain found 0 people, and a search on the parent found 23. All of them were outside the target country *(measured)*. **Do:** remove the country filter for this search. *(seen in builds)*

4. **The web,** with a link that proves each person's role.

Then rank **all** the people again together. Mark each fallback person, such as "closest owner, no RevOps title".

On 99 accounts, this moved the number of empty accounts from 30 to 2, and qualified people from 255 to 581 *(measured, one build)*.

**Limit rung 4 at large companies.** In another build, a web agent ran on 131 empty enterprise accounts and found people at 11 *(measured)*. It costs credits when it finds nothing. Use it for top accounts, or for small businesses, where it works well.

Test the running total, not "is it empty?". See `../guides/code-steps.md`.

### 7. Contact details, for the people you chose

1. Clean the name first. Remove "Dr" and "Mr". Reject values such as "########" or "redacted", because they count as filled. Require a first and a last name.
2. **If the profile came from a name search, prove it.** The current employer must match the account by name, and the country must fit. In one build, 192 of 398 profiles belonged to someone with the same name *(measured)*.
3. Waterfall for the email, with a check after each step (E3 to E6).
4. **Is it this person's email?** A valid address can belong to a colleague. In one build, a manager's address came back for 58 of 200 people, valid each time *(measured)*. The address must contain part of the person's name. If its domain is different from the account's, send it to review. It can be a sister brand.
5. Mobiles last, for the best accounts. "Valid number" does not mean "mobile". Report both. Choose the source by country (E10).
6. Keep info@ and main phone lines in a separate "company contact" field. Never write to them with a person's name.

7. **May you contact them?** The rules for cold email and calls are different in each country, and some need consent first. Give each person a "contact basis" field, and let the customer's legal adviser decide. Do not guess.

### 8. Report

One table with a row for each drop: found, right role, still employed, kept after the cap, valid email, valid mobile. Then the spread:

| Accounts with | 1 or more | 2 or more | 3 or more |
|---|---|---|---|
| One build, 100 corporate accounts *(measured)* | 96 | 91 | 76 |

Say "up to 3", never "3 per account". Give each empty account its own row with the reason.

**What to expect.** At corporate companies, most of the loss is before contact details: wrong role, or left. After that, 76% to 89% had an email *(measured, three builds)*. At owner-run businesses, the loss is at the contact step. In one build, 30% of the named people had a verified email or mobile *(measured)*.

## Budget

Spend in this order, and give each line a number of rows and a highest price: search, role check, current job for twice the cap, email for the cap, mobile for the top tier. The size of the cap decides the cost. Moving from 3 to 5 people usually costs more than all the searches together.

## Test

Use about 5 accounts, then 20: a small company, a very large one (does it hit a limit?), a current customer (must be excluded), a subsidiary with few people of its own, a company where no title matches (must use the fallback and label the person, or show a proven zero), a person who left, and an email that belongs to a colleague.

## Example

Read `../examples/prospecting-plan.md` for a full plan.
