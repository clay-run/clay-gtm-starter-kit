# Data checks

Empty is honest. Wrong is expensive. Check each value before another step depends on it.

## Company

- **Clean the domain** down to its root and follow redirects. Keep both the original and the final domain. A redirect can mean a rebrand or an acquisition. A social link, a directory, a booking page or a site builder address is not a company domain. For small local businesses, keep it with a label and block every step that uses a domain.
- **Confirm the site belongs to the company.** Names collide. Check the location or the product as well.
- **Confirm the company still operates.** Mark it active, acquired or closed. Paid steps run only on active companies. For hierarchy work, keep acquired companies, because they are often the child you need. A failed check does not count as active.
- **Do not copy a parent's numbers** onto a subsidiary.
- Do all of this once per company, not once per person.

## Person

- **Check the current job,** not just the profile. The company must appear as a current role. Allow for brand names, parents and rebrands.
- **A new title at the same company is a promotion.** It is not a job change.
- **Use the job start date** to decide if a change is recent. Do not use the date that you noticed it.
- **When someone leaves,** keep the old record and mark it. Do not overwrite their history.

## Email and phone

- A validator decides if an email is deliverable. An AI does not.
- Report **catch-all** domains as their own group. They are not valid and not invalid. If the validator confirms the specific address, use it.
- A deliverable email at an old employer is useless. Check it against the current company.
- A valid phone number is not always a mobile. Keep the line type.
- Rules for calls and email differ by country. Ask the user which apply. If nobody knows, hold the contact back and write the reason. A blank looks like a miss.

## Events and signals

Every event needs a **date**, a **source link**, and proof that it is about **this company**. Remove it if one is missing. Ten articles about one funding round are one event.

## AI answers

- Fix the list of allowed answers. Anything outside the list goes to review.
- Require a source link for each important fact.
- "Found nothing" and "the search failed" are different results. Store them differently.

## Duplicates

- Clean both sides before you compare: domains, LinkedIn addresses and names.
- Two blanks are not a match.
- Match on strong keys: record ID, domain, LinkedIn page. For people, use the email or the personal LinkedIn page. Send matches on name alone to review.
- A subsidiary is not a duplicate. The same domain with a different country or LinkedIn company page is probably a subsidiary.

## Report two numbers

For each field, give the **fill rate** (how many rows have a value) and the **accuracy** (how many are right when you check them by hand). A high fill rate with wrong values is a bad result.

Reading 20 rows finds what is broken. It is too few to state a percentage. For a number that you report, check 100 or more.
