# CRM enrichment and cleanup

**The result:** the records you already have are complete, correct and current, and the changes are safely back in the CRM.

New companies are `tam-sourcing.md`. Parent and child links are `account-hierarchies.md`.

## What good looks like

- Fill rate and accuracy for each field.
- The share of records with **all** the required fields. Five fields at 80% each can leave less than half of the records complete.
- Nobody lost good data.

## Ask first

1. Which fields matter, and what does each one drive?
2. Fill blanks only, or replace old values too? *Recommend blanks only to start.*
3. Which records are off limits? *Recommend no replaced values and no merges on open deals, or on fields that people edit by hand. Blanks can be filled.*
4. One time or ongoing? *Recommend one backfill, then records older than 90 days.*

## Best way to build it

**Order matters: remove duplicates, fix hierarchies, then enrich.** If you enrich first, you pay for records that you are about to merge.

| Job | Method |
|---|---|
| Prove value first | Enrich a random sample of about 50 rows and compare. Ask first, with the cost |
| Fill gaps | Backfill |
| Stay current | Refresh on a schedule, old records only |
| Too many duplicates | Cleanup |
| Contacts have left | Contact check |

## Backfill

1. **Look at the data.** Leave out records that are marked for a merge. Get the fill rate of each field and read 20 records.
2. **Check what is there before you replace it.** Check that the stored domain works and is the right one. This is often the largest saving. Contacts and their emails are a separate workflow (Contact check).
3. **Confirm the company:** correct domain, still active. Stop here for records that fail.
4. **Make one company enrichment.** Then use a waterfall for each field that is still blank.
5. **Match the CRM format.** Industry, country and other picklists must use the exact values that the CRM allows.
6. **Write by record ID, blanks only.** Keep the old value, the new value and the source for each change.
7. **Add a "last enriched" date,** so the next run skips fresh records. If the field does not exist, ask before you create it.

## Cleanup: duplicates

1. Clean domains, LinkedIn pages and names on every record.
2. Group records that share a strong key: domain, external ID or LinkedIn page. For contacts, use the email or the personal LinkedIn page.
3. **Hold out possible subsidiaries.** Any group with different HQ countries or different LinkedIn company pages goes to `account-hierarchies.md`, not to the merge list.
4. Send groups that match on name only to a person.
5. Pick the record to keep with a fixed order: customer or open deal, then has an owner, then most contacts, then oldest. Two customers, or two open deals, go to a person.
6. **Mark the merge. Do not run it.** Write "merge into: ID" to a field and let a CRM admin approve it. A wrong merge is very hard to undo.

## Contact check

1. Validate the stored email first.
2. Look up the current job. Put each person in one group: same job, promoted, moved, or unknown.
3. **Moved:** keep the old record and mark it. Create a new contact at the new company if you want to follow them.
4. Buy a new email only for people who moved, or whose email failed.

## Mistakes to avoid

- A blank result overwrites a good value. Turn on the setting that skips empty values.
- You trust a CRM domain because the field is full.
- You test the first 50 rows. They are often the oldest. Use a random sample.
- A new industry value does not exist in the picklist and the write fails.

## Example

> "Our CRM is a mess. 12,000 accounts, half have no industry or headcount."

- **Workflow 1, cleanup:** clean domains → group → 900 possible duplicates → admin review list.
- **Workflow 2, backfill:** validate domain → active? → one company enrichment → waterfall for headcount gaps → match picklists → write blanks only.
- **Test rows:** a complete record (must not change), a blank one, a closed company (must stop), and two duplicates.
