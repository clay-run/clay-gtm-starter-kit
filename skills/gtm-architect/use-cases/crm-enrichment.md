# CRM enrichment and cleanup

**The result:** the records you already have are complete, correct and current, and the changes are safely back in the CRM.

New companies are `tam-sourcing.md`. Parent and child links are `account-hierarchies.md`.

**Clay notes for this build:** the ones on this page, plus these in `../guides/clay-notes.md`: all of C (CRM writes), A1 to A8 (Audiences), E1 to E12 (emails and phones), W8, W11 to W16 (workflows), T1, T4, T5 (tables).

## Ask first

1. Which fields matter, and what does each one drive?
2. Fill blanks only, or replace old values too? *Recommend blanks only to start. Replace only a value that failed a check.*
3. Which records are off limits? *Recommend no replaced values and no merges on open deals, or on fields that people edit by hand. Blanks can be filled.*
4. One time or ongoing? *Recommend one backfill, then a refresh that starts from a change, with a slow schedule as a safety net.*

Before you design, **read each field through the real connection.** A CRM can report a hidden field as "does not exist", and one hidden field can fail the whole request. Confirm that you are not in a sandbox.

> **Clay R1.** A test from the CLI can answer from the sandbox and show success. Read W15 before you trust any CRM read. *(seen in builds)*

## Order of work

**Accounts first: remove duplicates, link hierarchies, enrich. Then contacts.** If you enrich first, you pay for records that you are about to merge. If you clean contacts first, you match them to accounts that will disappear.

Use one workflow for accounts and one for contacts.

## 1. Look before you spend

Free, and it decides the rest of the plan.

- Get the fill rate of each field. Read 20 records.
- Blank the junk before you match anything: "N/A", "test", placeholder LinkedIn links, team inboxes.
- Count what you can remove from scope: merged records, closed companies, contacts with no name and no email, accounts that nobody works.
- Take a **random** sample for tests. The first 50 rows are often the oldest.

## 2. Duplicates

1. Clean domains, LinkedIn pages and names on every record. See `../guides/code-steps.md`.
2. Group accounts that share a domain, an external ID or a LinkedIn page. Group contacts by email or personal LinkedIn page, after the accounts are done.
3. **Recommend a merge only when two independent keys agree.** Central phone numbers and shared inboxes join unrelated records. Do not trust an email or LinkedIn page that three or more different names share.
4. **Hold out possible subsidiaries.** Any group with different HQ countries or different LinkedIn company pages goes to `account-hierarchies.md`, not to the merge list.
5. Send groups that match on name only to a person.
6. Pick the record to keep with a fixed order: customer or open deal, then has an owner, then most contacts, then oldest. Two customers, or two open deals, go to a person.
7. **Mark the merge. Do not run it.** Write "merge into: ID" to a field and let a CRM admin approve it. A wrong merge is very hard to undo.

**Danger: an empty key matches everything** (C5, T5). Never run a match step with an empty key.

## 3. Accounts

1. **Check the domain against the company name before you enrich.** Read the website itself. Do not enrich by the stored domain and then compare the result with the same domain, because a wrong domain always passes that test. A filled domain can be a parent's brand site, a blog or a parked page. In one CRM, 9% of stored domains belonged to another company *(measured)*. If it fails, find the right one or stop. Do not enrich the wrong company.
2. **Is it still active?** Stop for closed companies. If the check itself failed, that is "unknown", not "closed".
3. **One company enrichment,** then a waterfall for each field that is still blank.

> **Clay R2.** `cpj-enrich-company-v2` returns two sizes. `size` is the range that the company states. `employee_count` is the number of online profiles. They can disagree by a factor of ten: one company had about 6,800 profiles and a stated range of 501 to 1,000 *(measured)*. **Do:** use `size` for each limit. Save `employee_count` with its own label. *(tested, 2026-12-22)*

4. **Guard against zero.** Providers return 0 for "unknown". Without a guard, the waterfall stops at 0 and saves it.
5. **Compare with what is there** before you replace anything:

| Field | Keep the CRM value when | Replace it when |
|---|---|---|
| Domain | It belongs to this company | It failed the name check and you found the right one |
| Headcount | The new value is only a count of online profiles | The new value is reported by the company, or a total estimate, and the CRM value is old |
| Revenue | Almost always | A public filing says so. Send other large differences to the account owner |
| Industry, country | It is set | It is blank, and the new value is an exact picklist value |
| Parent account | It is set | Never automatically |
| Owner, stage, hand-edited fields | Always | Never |

**Who edited it last?** If the CRM cannot tell you, treat the field as edited by hand. Write the new value to a "suggested" field, and let the owner accept it with a checkbox.

**Why headcounts disagree:** a count of online profiles is not the number of employees. In one test the median was 20% low, and the error went both ways, so no fixed correction works *(measured)*. Save the basis next to the number: reported, estimated or profile count. Then ask what the number drives. Two sources that disagree on the count often agree on "more than 50".

**A quick way to find wrong accounts:** divide the found revenue by the CRM revenue. When the result is under 0.2 or over 5, the cause is usually the wrong domain, a merged company, or a parent's numbers on a subsidiary. Look at these first.

## 4. Contacts

Do these in order. Each step decides who gets the next one.

1. **Validate the stored email.** Put every contact in one group: valid, catch-all, personal, shared inbox, invalid, or none. Buy nothing yet.
2. **Check the current job once,** before you buy any email or mobile. Match on the company domain first and the name second. Before you call it a move, check if the old company was renamed or bought. The profile then shows a closed job and a "new" company. Use these groups, because each one needs a different fix:

| Group | Do this |
|---|---|
| Same company, same job | Keep. Buy only what is missing or failed |
| Same company, new title | Update the title. This is not a job change |
| Moved | Mark the old record. Keep it. Offer a new contact at the new company |
| **Never worked there** | The record is wrong, not old. Find the right person again before you do anything else |
| Not clear | "No longer listed" with no end date is missing data, not a move. Change nothing |

   > **Clay R3.** In profile data, `is_current: false` with an empty `end_date` is a default of the provider. It is not proof that the person left. **Do:** call it a move only when the old job has an `end_date`. *(seen in builds)*

   Ignore board, advisor and investor roles when you decide the current employer. Many people never close an old job on their profile. Two open jobs is "not clear", not "same company".

3. **When a person has moved, stop using the old company** as an input. If it stays as a fallback, every email and phone step searches at the wrong employer.
4. **Find an email only where the stored one is missing or failed,** or the person moved and you want to follow them. Put "the stored email failed" as the first condition on every paid step. This is usually the largest saving in the whole project.

> **Clay R4.** When the stored address failed and the finder returns a valid one at another company, the person moved. In one build, 228 of 858 failed contacts were like this, and only 151 had a new address at the same account *(measured)*. **Do:** compare the two root domains. Save "valid, at another company", and start the job change path. Do not write the address to the old account. *(seen in builds)*

5. **If the search returns the same address that just failed, save nothing.** Providers share old data. Agreement on a bad address is not proof.
6. **Check whose email it is.** A validator tests the mailbox, not the person. If the domain is not the current employer's, or the address has no part of the person's name, send it to review.
7. **Mobiles:** first group the stored numbers. The same number on several people at one company is the switchboard. Then buy mobiles only for priority people whose number is missing, invalid or a landline. Report "valid" and "mobile" as two numbers.

A catch-all address is its own group. If the validator confirms that specific address, use it. If not, keep it apart so that the sender can limit it.

## 5. Write back

This is where a good build damages a CRM. Check every line.

**Read C1 to C6 now.** They are the settings that protect the CRM.

1. **Turn on "ignore blank values"** (C2). Then also require at least one real value before the write runs. If not, the record gets an "enriched" date with nothing in it.
2. **Put the identity check in the write condition.** Builds often find "wrong person" and then save that person's title anyway.
3. **Turn off assignment rules** for the update (C1).
4. **Write by record ID.** Before you create a record, search again with the old domain and the new one. In a CRM with leads and contacts, search both, and keep the two IDs in separate fields.
5. **Match the format.** Picklists must use the exact values that the CRM allows. One bad value or field name can reject the whole update.
6. **Write the "last enriched" date in a separate step,** only after the CRM confirms the first write. If the field does not exist, ask before you create it.
7. **Keep the old value, the new value and the source** for each change, so you can undo it.
8. Start with 5 records. Open them in the CRM and read them.

An update that ignores blanks cannot clear a field. If a wrong value must go, handle it as a separate, approved list.

## 6. Stay current

**Time decides when to look. The evidence decides what to write.** Do not replace a value only because it is 90 days old.

- Contacts: use a job change signal where you can. Check the rest on a slow schedule.
- Accounts: re-check records older than 90 days, and those with an open deal or new activity first.
- Read A9 to A11 before you turn on an audience trigger. Make every write safe to repeat.

## Budget

Rank the records, then finish one group before the next: free checks on everything, validation for contacts that someone will use, accounts with an owner or an open deal, contacts there in the right role, then mobiles for the best. Give each line a number of rows and a highest price. The number of rows that your rules send to a step must fit its line.

## Test

Use random records, plus these: a complete record (must not change), one with a wrong domain, a closed company (must stop), a person who moved, a person who never worked there, and two duplicates.

## Example

Read `../examples/crm-plan.md` for a full plan.
