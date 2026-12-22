# Signal-based outbound

**The result:** when something important changes at an account, the right person acts while it still matters.

A list filtered once on hiring or news is a `prospecting-lists.md` job. Here the flow runs without anyone starting it.

## What good looks like

- Each alert is real, recent and new. One false alert costs more trust than ten good ones build.
- It reaches the person who owns the account.
- The number of alerts is one that the team can handle.

## Ask first

1. Which event has led to deals before? Ask for examples of won deals and what happened just before them.
2. What happens when it fires? *Recommend an alert to the rep first. Automate outreach after two good weeks.*
3. Which accounts do you watch? *Recommend a named list, not the whole market.*
4. How old can an event be? *Recommend 30 days.*

## Choose the signal

Start with **one or two**. A good signal has five qualities:

- It changes what a rep would do today.
- You can detect it from a source you can link to.
- It has a date.
- It connects to the problem you solve.
- It is not true of everyone.

| Signal | Good when | Watch out for |
|---|---|---|
| A past champion changes jobs | You have happy users | A promotion is not a job change |
| New leader in your buyer's team | New leaders buy new tools | Check the start date |
| Hiring for a role you help | The role shows the pain | Old job posts that nobody removed |
| Funding | You sell to companies that grow | Everyone else writes to them too |
| Website visit | You have enough traffic | Never mention it in the message |

## Best way to build it

- **Clay has a signal for it:** use the native signal on an Audience.
- **No native signal:** run a check on a schedule, compare with the last value, and act only on a change.
- **Many small events,** such as site visits: group them by company and by day.

## Steps

1. **Detect** the event.
2. **Free checks first:** customer? open deal? contacted recently? too old? seen before? Stop if any of these applies.
3. **Remember it.** Save a key for each event: account, type and date. Add a cooldown per account, such as 30 days.
4. **Check that it is relevant** with one cheap AI step. Is the event really about this company? If the check fails, the answer is no.
5. **Check fit.** A signal shows a change. It does not make a bad account good.
6. **Find the owner** in the CRM. Decide what happens when there is none.
7. **Find people,** only now, and with a cap.
8. **Act.** An alert needs: what happened, when, the link, why it matters, and a suggested first line.
9. **Test before you turn it on.** Use one event that should pass and one that should not. Then look at the message in Slack or the sequencer itself.

## Mistakes to avoid

- People search runs on every raw event. This is the most common way to waste credits.
- The same event fires twice because two sites reported it.
- You turn it on for a full audience before a test.
- There are ten signals and nobody reads the channel.

## Example

> "Tell reps when a company starts hiring for RevOps."

- **Watch:** 800 tier 1 and 2 accounts. **Event:** a new RevOps job post from the last 30 days.
- **Flow:** job signal → customer or open deal? stop → seen in the last 30 days? stop → real RevOps role? → owner → 2 contacts → Slack alert.
- **Test rows:** a real new post (alert), an 8 month old post (stop), a customer (stop), and a "Sales Rep" post that mentions RevOps (stop).
