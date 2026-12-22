# Data checks

Empty is honest. Wrong is expensive. Check each value before another step depends on it. These are the checks that plans most often forget.

## Company

- **Keep the original domain and the final one.** A redirect can mean a rebrand or an acquisition. A social link, a directory, a booking page or a site builder address is not a company domain.
- **Confirm that the enrichment answered for your company.** Compare the domain or LinkedIn page that comes back with the one that you sent. A success does not prove it.
- **Is it still active?** Paid steps run only on active companies. A failed check does not count as active. For hierarchy work, keep acquired companies, because they are often the child that you need.
- **A number that you find by domain belongs to the owner of the domain.** Do not put a group's revenue on a branch.

## Person

- **The company must be a current role,** with allowance for brands, parents and new names.
- **"Left" needs an end date** on the old job. No end date is missing data.
- **A new title at the same company is a promotion.**

## Email and phone

- **A valid mailbox is not proof of the person.** The address must contain part of their name, and the domain must be the current employer's.
- **Catch-all is a third answer.** Keep it apart (E4 in `clay-notes.md`).
- **A valid phone is not always a mobile.** Keep the line type (E11).
- Rules for calls and email are different in each country. If nobody knows, hold the contact back and write the reason.

## Events

Each event needs a **date**, a **link**, and proof that it is about **this company in the target country**. Ten articles about one round are one event.

## Matches

- Two blanks are not a match, and in some lookups a blank matches everything (C5, T5).
- Match on a record ID, a domain or a LinkedIn page. A match on name alone goes to review.
- The same domain with a different country or LinkedIn page is probably a subsidiary, not a duplicate.

## Results

- "Found nothing" and "the search failed" are different. Store them differently.
- Report the **fill rate** and the **accuracy** as two numbers. Twenty rows show what is broken. Use 100 or more for a percentage.
