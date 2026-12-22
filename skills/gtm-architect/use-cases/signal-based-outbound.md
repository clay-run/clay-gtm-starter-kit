# Signal-based outbound

**The result:** when something important changes at an account, the right person acts while it still matters.

A list filtered once on hiring or news is a `prospecting-lists.md` job. Here the flow runs without anyone starting it.

**Clay notes for this build:** the ones on this page, plus these in `../guides/clay-notes.md`: A9 to A11 (segment triggers), T3, T4, T9 (tables), W12 to W14 (workflows). Also D1 to D14 in `../guides/provider-selection.md`, and O1 to O3 in `always-on-outbound.md` before you enroll anyone.

## Ask first

1. Which event came just before deals that you won? Ask for examples.
2. Who acts on it, where do they see it, and what do they do? *Recommend an alert to the account owner first. Automate outreach after the alerts prove to be right.*
3. Which accounts do you watch? *Recommend a named list, not the whole market.*
4. How many alerts can each person handle in a week? *Recommend that you set a limit.*

**Plan from the end.** Of 11 signal builds that we reviewed, 7 had no way out: the signal arrived in a table and nobody acted *(measured)*. Name the person, the place and the action before you choose a source.

## Choose the signal

Start with **one or two**. A good one changes what a rep does today, has a date and a link, connects to the problem you solve, and is not true of everyone.

The windows are starting points. Set one for each signal. One limit for all of them is wrong.

| Signal | What it really proves | Use it for | Usual false alarm | Check |
|---|---|---|---|---|
| Past champion moved | A person who knows you has a new employer | 12 months | They were a light user, or only changed office | Their role in the old deal, and the fit of the new company |
| New leader | Someone started a role | 6 months | A promotion, or no start date | Start date of the role **and** of the company |
| Promotion | More power, same company | 3 months | A new hire | Two roles at the same company |
| Hiring | A role is open | 30 to 60 days | A word in the legal text, or an agency's post | Whole words, posted date, still open |
| Funding | They got money. Not that they will change tools | 6 months | A grant, a sale of old shares, a company with the same name | Round type, amount above 0, domain |
| News | A report exists | 3 months | The company is only mentioned, or the event is in another country | The company's role in the event, and the place |
| Tool added or removed | A tool was seen, or was no longer seen | 3 months | An old detection | First and last seen dates |
| Website visit | Someone on that company's network visited | 7 days | Your own customers and staff | On your list, not a customer, which page |
| Post or comment | This person said it | 3 months | General interest | Post date and link |

**Before you use a tech, jobs, funding, growth or intent provider as an input, read D1 to D14 in `../guides/provider-selection.md`.** Each one has given points for something that was not true.

**Is the signal early enough?** Many events are public long after the decision. Before you build, take 20 past examples. For each one, compare the first public trace in each source with the date when the buyer chose. If the source was too late for most of them, look for an earlier trace, such as a job post, a permit or the end of a contract. Do this before you launch, because fast alerts on late news do not help.

A strong play often needs two: the event, plus a reason that it matters to you. Start on the **rarer** event. Check the second one live in the same run. One trigger cannot wait for two events.

## Best way to detect it

- **Clay has a signal for it:** use the native signal on an Audience.
- **No native signal:** run a check on a schedule, compare with the saved value, and act only on a change.
- **Website visits:** these can bill for each visitor, not each company. One site with a customer login used about 30,000 credits in nine days with no filters *(measured)*. Before the full start, filter by page and country, leave out your own staff and logged in users, set a monthly limit, and test for 3 to 7 days.

> **Clay G1.** If you turn off a web intent signal on its table, only the rows stop. The identification of visitors, and its cost, continue. **Do:** to stop the cost, use the switch in Settings, Website Tracking. Set the monthly limit there before you install the code. *(seen in builds)*
>
> **Clay G2.** On a web intent table, the full visit is in one column. A lookup from another table sees only the columns that you extracted. **Do:** first add columns for Last Seen, sessions and pages. Then read them by name: `r?.["Last Seen"]`. *(seen in builds)*

**A native signal sees only the future.** It misses every change from before you turned it on. For champions and job changes, check your CRM contacts once first. Then turn on the signal.

### When you compare with a saved value

This is where false alerts come from.

> **Clay G3.** When a column runs again, the old value is gone. Clay keeps no history in the cell. **Do:** copy the old value to an Audiences field before the run. Save `newValue || oldValue`, so that a failed run does not delete it. *(seen in builds)*

1. Clean the key first. A domain in a new format starts a second history.
2. **Save the new value only if the check worked.** A failed check that saves a blank makes next week's normal result look like a change.
3. **Compare names, not counts.** One vendor leaves and one arrives: the count is the same.
4. For numbers, set a smallest change that counts, and convert it to a 30 day rate. A late run shows a larger change for no reason.
5. The first run only saves the values. It must not alert.

## Steps

1. **Detect.** Save the raw event with its source, link and date.

> **Clay G4.** Each row of a native signal has `origin.tableId` and `origin.recordId`: the exact row that you watch. **Do:** look up that record. A match by domain mixes accounts that share one. *(seen in builds)*
>
> **Clay G5.** `predict-leads-get-events-for-company-v3` (PredictLeads) returns events from every country, with two dates. `found_at` is the report. `effective_date` is the event, and it can be years in the future. **Do:** drop events where `location_data` has only other countries. Use `effective_date`, then `found_at` if it is blank. Put future dates in a "planned" group. *(tested, 2026-12-22)*

2. **Free checks, before any paid step:** on the watch list? inside the window? No date means no. Measure age from the day that the event arrived, so that a second run gives the same answer.
3. **Is it new?** Clean the link, because tracking codes make one article look like several. Key: account, signal type and event (such as the person, the job or the round). A repeat does not alert again. Add it to a count on the first event, because wide coverage is useful to know.
4. **What is this account to you?** Do not only stop customers. Choose a path:

| Account | Path |
|---|---|
| Open deal | Tell the deal owner. No outreach |
| Customer | Tell the account manager. A champion who leaves is a risk, and a new leader is a new relationship. No cold outreach |
| Do not contact | Stop. Pay for nothing |
| Contacted in the last 30 days | Tell the owner. No new sequence |
| Everyone else | Continue |

5. **What was the company's role in the event?** One cheap AI step with a fixed list: subject of the event, buyer, target, investor, only mentioned, publisher, not clear. **This answer is the first condition on every later paid step.** If the step fails, the answer is no. In 6 of 11 builds, nothing blocked the expensive half *(measured)*.
6. **Check fit.** A signal shows a change. It does not make a bad account good.
7. **Verify a job change with dates.** "The company is different from the CRM" is not enough.

| What you see | It is |
|---|---|
| Role started recently, company start is older | Promotion |
| Both started recently, and the old job has an end date | A move |
| New company is the parent, or the old one renamed | Not a move |
| Never worked at the old company | A wrong CRM record. Fix it, no alert |

8. **Find the owner** in the CRM. Is that user active? If there is no owner, use a named person, not a random rep.
9. **Find people,** only now, and with a cap. The person in the news is often not the person to write to. For a new hire, find the leader of that team. Save the reason for the choice.
10. **Save the event key, then act.** If you save it after the alert, a second run sends it twice.
11. **Alert or message** (below).

**A champion who moves makes two jobs.** *Follow:* check the new company's fit, then find the new email, never the old one. *Repair:* tell the owner of the old account, and find who took over.

## The alert

> **Harbor Payroll: new VP of Finance.** Dana Cole started 2026-03-02 (link). Moved from Juniper Racking, where Dana was your main contact.
> **Why it matters:** new finance leaders often review payroll tools in the first months.
> **Do this:** write to Dana this week. **First line:** "Congratulations on the new role at Harbor…"
> Account owner: Sam. Fit: tier 1. Last contact: none.

Add two buttons: useful, not useful.

**When there are more alerts than the limit,** send the best by fit and age. Put the rest in one daily summary. Do not drop them in silence.

## If you write to the person

- Say the event only if it is public. Never mention a website visit.
- An event in another country, or an old plan, is not "your recent growth".
- Funding is a weak opener. Use what the money is for.
- Use the send checks in `always-on-outbound.md`. They are not optional here.

## Know when it breaks

A broken source looks like a quiet week. In one build, 3 of 8 feeds failed and nothing reported it *(measured)*. For each source, save the last good run and the number of events. Warn yourself when it is late, or when it returns zero for longer than normal.

> **Clay G6.** An RSS source can stop with `ERROR_ACTION_OUTPUT_DATA_SIZE_LIMIT_EXCEEDED` when a feed has long texts. The table shows only that no rows arrive. **Do:** read the last status of each source, not the rows. Save the newest date for each feed. *(seen in builds)*
>
> **Clay G7.** A Google News search with a company name **and** a long list of `OR` words returned nothing for 95 of 95 accounts *(measured, one build)*. **Do:** search for the company name only. Then filter the headlines in a formula. *(seen in builds)*

## Before you turn it on

1. Use real past events, not only new ones: 20 for each signal. Read them all. How many would a rep call useful? If it is less than 8 of 10, fix the checks first.
2. **Count the volume.** Events in the last 30 days, after all the checks, divided by the people who get them. Compare this with the limit from question 4.
3. **An audience trigger can run everyone who is already in it** (A9). Start with an almost empty audience, or with the send step off. Mark old events as seen.
4. Send to yourself first. Look at the message in Slack or the sequencer itself.

## Budget

Pay per check: accounts × checks per month. Then pay per event that passes: the AI step, people, email. Give each line a number and a highest price. If the budget is tight, watch fewer accounts, not less often.

## Test rows

A real new event (alert), the same event from a second site (count only), an event with no date (stop), one outside the window (stop), a customer (account manager only), an open deal (deal owner only), a company that is only mentioned (stop), a promotion (not a move), a failed check (no alert, old value stays), and an account with no owner.

## Example

Read `../examples/signal-plan.md` for a full plan.
