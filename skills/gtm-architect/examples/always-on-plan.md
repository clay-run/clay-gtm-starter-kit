# Example plan: always-on outbound

*The company in this example is fictional. Use it as a model for how much detail a plan needs. The counts are assumptions. All prices are left open, because they come from the workspace.*

**The brief:** "Five reps sell scheduling software to outpatient clinics. Each wants 30 new people a week, every week. We have 1,400 target accounts in Salesforce and a sequencer with 4 emails."

## Goal
Each rep gets up to 30 new, correct people a week, with approved copy, and nobody gets a message who should not.

## The hard part
**1,400 accounts are not enough for this pace.** Please choose before we build.

| Step | Math | Result |
|---|---|---|
| Emails per mailbox | 30 people × 4 emails = 120 a week | 24 a day. Below a careful limit of 30 |
| Accounts used per week | 150 people ÷ 2 per account ÷ 60% usable *(guess, I will measure it)* | 125 |
| Full cycle | 3 weeks of sequence + 13 weeks of cooldown | 16 weeks |
| Accounts needed | 125 × 16 | 2,000 |
| You have | 1,400 | **Empty after about 11 weeks** |

| Choice | Effect |
|---|---|
| A. Slower pace *(recommended to start)* | 21 people per rep per week. It never runs dry |
| B. Add about 600 accounts | 30 per week. Needs a sourcing project first |
| C. Cooldown of 60 days | About 1,450 accounts needed. Close, but accounts hear from you more often |

I will also do this math for each rep, because the 1,400 are probably not divided equally.

## Assumptions
- 2 people per account. *(default)*
- You approve each message for at least two weeks. *(default)*
- Former customers are left out until you decide. *(default)*

## Workflow 1: accounts, each month

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Leave out customers, do-not-contact, cooldown | Salesforce, code | Always | CRM check failed → hold all |
| 2 | Any open deal on the account? | Salesforce, by account | Always | Yes → stop. Failed → hold |
| 3 | Tier | Existing score | Always | None → last |
| 4 | Is there someone in the right role? | People search, names only | Tier 1 and 2 | Status `No contact`, no research |
| 5 | Three facts, each with date and link | Claygent, once | Step 4 found someone | Marked `General email` |

## Workflow 2: people, each Monday

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | Rep active, mailbox connected | Salesforce, sequencer | Always | Hold the rep's accounts, tell the manager |
| 2 | Open places | Code, counts from the sequencer | Rep is ready | 0 → stop for this rep |
| 3 | Best accounts that this rep owns | Code | Open places above 0 | Tell the manager: supply is empty |
| 4 | Pick people, **reserve at once** (person + rep + week) | Clay | Not reserved | Already reserved → stop |
| 5 | Works there now? | Person enrichment | Reserved | Left → free the place, next person |
| 6 | Email, and is it theirs? | CRM first, then waterfall, validator, name check | Works there | No → free the place, next person |
| 7 | Write | AI, no web, saved facts only | Confirmed email | No fact → general email |
| 8 | Check the text: empty names, `{{`, links | Code | Draft exists | To a person |
| 9 | Approve | Rep | Step 8 passed | Rejected → free the place, save the reason |
| 10 | **Live check:** opted out, bounced, replied, in a sequence, open deal, same owner | Sequencer and Salesforce | Approved | **Any answer missing → Held** |
| 11 | Add, with the owner as sender | Sequencer | All checks are a real "no" | `Error`, with the reason |
| 12 | Read the status back | Sequencer | Added | Not active after 1 hour → warn |

**Stop rules, built at the same time:** a reply pauses everyone at that account. An opt-out stops the person everywhere and goes to Salesforce. A new deal or a meeting stops the account. A bounce marks the address. An owner change pauses until the new owner decides.

**Copy rules in the prompt:** "Use only the facts below. If a fact is blank, leave out that sentence and make the email shorter. Choose one line from the approved list about our product, and do not change it. Return subject, body, facts used with links, and what you did not know." There is no sample email in the prompt.

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 1.2 | Salesforce | `IsSandbox` checked. Lookup by account ID, never blank | W15, C5 |
| 2 | Segment trigger | Wait 10 minutes before you start anything by hand | A9, A10 |
| 2.5 | Person enrichment | "Left" needs an `end_date` | R3 |
| 2.6 | Validator | `ok` and `catch_all_validated` only | E4 |
| 2.10 | Sequencer check | For Outreach: `lookup-prospect` with `includeSequences`, and `outreach-lookup-mailbox`. For Gong: blank `numberAssigned` means Held | O1, O2 |
| 2.11 | Add step | If Clay says that it "lost track", read the sequencer before a retry | W13 |
| 2.12 | Sequencer | Watch one real person become active before the first wave | O3 |

## Cost each week, for choice A

| Line | Rows at most |
|---|---|
| Accounts checked and searched | 90 |
| Company research | 90 |
| Current job check, with 30% extra | 140 |
| Emails to buy | 90 |
| Drafts | 105 |

I will measure the price on 20 people, and report the cost per person who becomes active.

## Test
One rep and 5 people, with sending off:

| Row | Pass means |
|---|---|
| A good account | 2 people, 2 drafts, waiting for approval |
| An open deal on the account, with another contact | Stop |
| A person who opted out in the sequencer only | Stop at step 10 |
| A person the rep added by hand | Already in a sequence |
| The opt-out check fails | Held, not sent |
| The run starts twice | No person twice |
| Mailbox not connected | Rep held, manager told |

Then one email to me. Then one real person, seen as active in the sequencer. Then one rep for a week, then all five.

## Each Friday
For each rep: places, approved, active, replied, meetings, held and why, and **weeks of supply left**. A warning at 4 weeks.

## Needs your OK
1. Choice A, B or C.
2. The test, then one rep live for a week.
3. The first real message, and later the move to a 10% review.
