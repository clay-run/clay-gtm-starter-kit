# Always-on outbound

**The result:** a steady number of good prospects enters each rep's sequence, week after week, without list building.

Rep capacity starts this flow. If an event starts it, use `signal-based-outbound.md`.

**Clay notes for this build:** the ones on this page, plus these in `../guides/clay-notes.md`: A1, A2, A9 to A11 (Audiences and triggers), W12 to W14 (workflows), E2 to E12 (emails and phones), T3, T4 (tables).

## Ask first

1. How many new people can each rep handle per week? This number drives the whole build.
2. How many people per account at one time? *Recommend 2 or 3.*
3. How long before you try an account again? *Recommend 90 days after the sequence ends.*
4. Which sequencer, how many steps, and who approves the copy? *Recommend that a person approves every message at first.*

Also ask which countries you write to. Some need consent before a cold email. The customer's legal adviser decides, and the send check must read that answer.

The 2 or 3, and the 90 days, are common starting points, not measured limits.

## Do the math before you build

Most always-on plans fail here. Show this to the customer first.

**1. What can be sent?** Every step counts, not only the first one. In a steady state:

> emails per week for each mailbox = new people per week × email steps

40 new people × 4 steps = 160 emails a week, or 32 a day. Ask what your sequencer and mail team allow. About 30 a day for each mailbox is a careful limit. If you need more, use fewer steps, more calls, or fewer people. New mailboxes need some weeks of warm-up first.

**2. How many accounts does that need?**

> accounts per week = new people per week ÷ people per account ÷ usable share

**Usable share** is the part of the accounts that still have someone to write to after all the checks. Measure it in the test. Do not assume 100%.

**3. How long until you run out?**

> accounts for a full cycle = accounts per week × (sequence weeks + cooldown weeks)

If you have fewer, the flow runs dry. Say it now, with the choices: a slower pace, a wider market, or a shorter cooldown. New accounts from `tam-sourcing.md` add to the supply each month.

**Check the first months too.** If the plan needs accounts or people to come back after the cooldown, nobody comes back until the first cooldown ends. Until then, every place needs someone new.

**Do it for each rep,** not only for the team. One region can run dry while another has too many.

## Best way to build it

**Two workflows.** One prepares accounts, slowly. One picks people, each week. If you mix them, you pay for the same company research three times.

### 1. Accounts, each month

1. Start with your target market. See `tam-sourcing.md`.
2. Remove customers, do-not-contact and accounts in the cooldown.
3. **Check open deals by account, not by person.** A cold message in the middle of a negotiation is the worst mistake here. Read all open deals from the CRM. Former customers are a choice: ask.
4. Score or tier them. See `scoring.md`. Each account belongs to the rep who owns it in the CRM.
5. **Check that there is someone to write to before you pay for research.** An account with nobody in the right role needs no pitch.
6. Research each company **once**. Save facts with a date and a link on the account. Research again after 90 days, or when the account comes up.

### 2. People, each week

**Start:**

1. **Is the rep ready?** Active CRM user, email known, mailbox connected. If not, hold the accounts and tell the manager. Never send from another person.
2. **Open places for each rep** = weekly number minus people already added this week, but not above what the mailbox can still send. Count from the sequencer, not from your table, because reps add people by hand.
3. Pick the rep's best accounts. Give no places to another rep's accounts.
4. **Reserve the place at once.** Save person, rep and week as "reserved", before any slow step. If the flow starts twice, the second run must see it. In one build, a second start processed 10 people twice *(measured)*. Free the place if the person fails a later check, and take the next one.

**Prepare:**

5. Find people with the method in `prospecting-lists.md`: rank, check the current job, keep the best. Load your CRM contacts into an audience first, so that the search can leave them out. Pick about 30% more than you need.
6. Email: check the CRM one first. Buy only if it is missing or failed. **Is it this person's address?** In one build, 29 of 750 valid addresses belonged to someone else with the same name *(measured)*. Send only to confirmed addresses. Keep the status next to the address.
7. Write the copy (below). A person approves it.

**Send:**

8. **Check again right before you add each person.** Read it live from the sequencer and the CRM: opted out, bounced, replied, active in any sequence, new open deal, still the same owner. The sequencer knows about opt-outs that your table does not.

> **Clay O1.** **Outreach:** run `lookup-prospect` with `includeSequences` on, and `outreach-lookup-mailbox`, right before you enroll. Continue only when the person did not opt out, is not in an active sequence, and the mailbox exists. *(seen in builds)*
>
> **Clay O2.** **Gong Engage:** `gong-get-assigned-flows-for-prospect` returns `numberAssigned`. If the lookup failed, the value is blank, and a simple "is it 0?" check can let people in twice. **Do:** use `(!{{Get Assigned Flows}} ? false : {{Get Assigned Flows}}?.numberAssigned === 0)`. *(tested, 2026-12-22)*

9. **A check that did not run must block.** Blank is not "no". See the send check in `../guides/code-steps.md`.
10. Add to the sequence, with the CRM owner as the sender.
11. **"Added" is not proof.** A sequencer can accept a person and leave them pending, for example when its own CRM connection cannot see the record. Read the status back. Before the first wave, watch one test person become active and get the first email.

> **Clay O3.** `gong-add-prospect-to-flow` can show success while the person stays at "Pending" and gets nothing. The assigned flows action then reads back your own assignment, so it proves nothing. The cause was Gong's own CRM connection. **Do:** before launch, check in Gong who owns that connection and when it last synced. Watch one real person become active. *(seen in builds)*

12. Give each person one final status: Added, Already in a sequence, Opted out, Bad email, Rejected by reviewer, Held, Error. The default is Error. Then nobody disappears.

## Stop rules

Build these on the same day as "add". A flow that only adds is not finished.

| Event | Do |
|---|---|
| Any reply | Stop this person. Tell the rep. Pause the others at that account until the rep decides |
| "Not interested" | Stop this person. Start the cooldown for the account |
| "Not me, talk to X" | Stop. Create X for the rep to approve |
| Out of office | Pause until the date. It is not a reply |
| Opt-out | Stop everywhere, for ever. Write it to the CRM |
| Hard bounce | Stop. Mark the address as bad. Free the place |
| Meeting or new deal | Stop everyone at the account |
| Rep leaves, or the owner changes | Pause. The new owner decides |

Pause a mailbox when more than about 2% of its emails bounce.

## Copy

Decide the level first.

- **Same reason for everyone at the company:** write once per account. The text must work for any reader there, so do not name a role.
- **The role changes the reason:** write per person.

Then:

1. Every claim comes from a saved fact with a source. **If a fact is blank, leave the sentence out.** Make the email shorter. Do not invent.
2. **Keep facts about your own company in a fixed, approved list.** The AI picks one. It does not write or change a number.
3. **Do not put a sample email in the prompt.** Describe the rules instead. In one test, one sample question came back in 8 of 8 drafts *(measured)*.
4. Ask for more than the text: the angle it chose, the facts it used with links, and what it did not know. The reviewer can then check a draft in seconds.
5. **Check the final text in code,** after the names are filled in: an empty name ("Hi ,"), a `{{` that is left, a missing link, a company name with "Inc." or all capitals. A failure goes to a person.

## From approval to automatic

Keep approval until a person accepts at least 9 of 10 drafts with no change, for two weeks. Then review a random 10% and all tier 1 accounts. Turn full approval on again if bounces or complaints go up.

## Track each week

For each rep: places, reserved, valid email, approved, added, **active**, replied, meetings. Then **weeks of supply left**: accounts ready ÷ accounts used per week. Warn at 4 weeks. When one number falls, you know which step to fix.

## Budget

Each week: people to find, checks, emails to buy, drafts. Each month: new accounts and research. Give each line a number of rows and a highest price. Show the cost per person who becomes active, not per row.

## Test

Do one rep and 5 people first, with sending off. Rows: a good account, a customer (stop), an open deal (stop), an account in the cooldown (stop), a person who opted out **in the sequencer only** (stop), a person a rep added by hand (already in a sequence), a failed status check (held), a rep with no open places (gets nobody), a rep with a mailbox that is not connected (held), and the same run started twice (no double). Then send to yourself. Then go live with one rep for a week.

## Example

Read `../examples/always-on-plan.md` for a full plan.
