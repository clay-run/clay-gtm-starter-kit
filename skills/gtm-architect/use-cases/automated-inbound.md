# Automated inbound

**The result:** each new lead is identified, qualified and sent to the right person within minutes, and no lead disappears.

**Clay notes for this build:** the ones on this page, plus these in `../guides/clay-notes.md`: W1, W2, W10 to W15 (workflows), C1 to C6 (CRM writes), E1, E2, E8, E9 (emails and phones), A1, A2, A5 (Audiences), T8, T9 if you use a webhook table.

## Ask first

1. Where do leads come from, and which forms show real intent? *A demo request is not a content download.*
2. How fast must it be, and measured from where to where? *Recommend: form submit to owner alerted.*
3. What are the routing rules, and who gets a lead that fits none of them? *Ask for a person's name, not a team.*
4. What happens with existing customers and open deals? *Recommend: send to the current owner.*

## Speed: be honest about it

A workflow that starts from a webhook does not always start at once. The start alone has taken from a few seconds to a few minutes *(measured)*. Then each step adds time.

- **Someone is waiting on the page?** Let the form or the scheduling tool show the calendar from its own fields. Clay then checks the lead and corrects the owner.
- **"Within a few minutes" is enough?** Clay can do all of it. Alert the rep as soon as the lead has an owner. Send the extra research after that.
- **Measure it on the live version,** from the form to the alert, before you promise a number. Save "received at" and "assigned at" on every lead.
- **Misses are the slow leads.** A lookup that finds nothing tries every provider first. One mobile search took 11 seconds for a hit and more than 9 minutes for a miss *(measured)*. Never put a waterfall, a mobile search or a Claygent before the alert.

**A promised limit needs a fallback that is faster than the limit.** An hourly check cannot protect a 2 minute promise. For a demo request:

1. **Save first, enrich second.** After the free checks and the CRM search, create the lead in the CRM with the queue as owner. Then do the lookup that can be slow or fail. The lead exists even if every later step fails.
2. **Put the timer outside Clay.** If the queue still owns the lead at about half of the limit, a CRM rule assigns it from the form fields. If Clay is slow or down, the lead still gets a person. Take rejected leads out of the queue, so this rule does not assign them.
3. Clay can correct the owner later, for a short time, and only if the rep has not started work.

**Fix the form first.** Ask for country and company size in the same bands that your routing uses. Send a unique submission ID and the submit time. If the email is personal, ask for the website.

## Two paths, one set of rules

| Path | For | What it does |
|---|---|---|
| **Fast** | Work email | Free checks, CRM lookup, **one** company lookup, qualify, route, alert |
| **Slow** | Personal email, no match, missing data, a timeout | Alert the queue if the form shows high intent. Research in the background, then use the same qualify and route steps |

Keep the routing rules in one shared function or table. Two copies drift apart.

## Steps

### 1. Receive
Save the raw lead before anything else. Make a key from the clean email, the form and a time window, because people submit twice and webhooks deliver twice. A repeat does not get researched again, but a second demo request still reaches the current owner. It is a buying signal.

### 2. Free checks
- Clean the email, names and country. Remove titles and hidden characters from names.
- Set the email type with an action that classifies it, not with your own list of free domains. A list goes out of date.
- Label the address: `valid` `personal` `education` `catch-all` `shared inbox` `invalid` `none`.
- Use `extract-email-components` for the type. It still returns `gmail.com` as the domain, so read E1.

- **A personal or education domain never becomes the company.**
- Find spam, students and competitors.
- For high volume, give a score from the form fields only. Low scores stop before any paid step. **Exempt demo requests:** a director with a personal email looks bad on form fields.

### 3. Match in the CRM
Run each step only if all earlier ones found nothing:

1. A record ID from the form, if there is one.
2. **Contact and Lead,** both by exact email. A person can be either. Checking only one creates duplicates. If both exist, use the contact.
3. Account by exact clean domain, in every field that can hold a domain. Never use "contains".
4. Account by LinkedIn company page, then by name and country. Name alone goes to review.

If several accounts match, do not take the first one. Use the open deal, then the customer, then the one with an owner. If it is still close, send it to review.

An empty key can match every record. If the domain is blank, skip the step.

A customer, or a company with an open deal, goes to the current owner and leaves the flow here. **If that owner is inactive,** use the routing rules to pick a new one. An existing contact gets a task or an alert, never a second record as a lead.

This step comes before every paid lookup. If not, you pay to research your own customers.

### 4. Enrich the company once
Look for saved data first. If you have none, make one lookup, and save the result by clean domain for 30 to 90 days. **Every lead reads the saved result.** If it stays on the first lead only, the second person from that company never qualifies.

### 5. Qualify in code
- "Checked and no" is 0. "Could not find out" is blank. See the score with coverage in `../guides/code-steps.md`.
- **Unknown size or region:** do not reject. Send it to the slow path or the queue.
- **Unknown on an exclusion,** such as "is it a competitor?": let it through.
- Something must read the result. A score after the spend, or a "do not contact" flag that no step reads, does nothing.

### 6. Route
Use this order. Save which rule decided it.

1. Owner of the open deal
2. Owner of the customer or existing account
3. Active owner of the existing lead or contact
4. Owner of the parent account, unless the parent is an investor. Skip this if no step looks up the parent
5. Territory and size
6. Round robin inside that group
7. The named queue

Each input to this rule must come from a named step. List them next to the code.

- Use the company's HQ, not the place where the person sits.
- **Use one table for countries,** with full names and codes. Homemade rules fail in silence: the first two letters of Germany are GE, which is Georgia. Run every country from your last 1,000 leads through it, and read what lands in "no rule".
- Check that the owner is still active. Keep the rep list in a table, not in code.
- Test round robin with one region. Some built-in versions rotate through the whole team and ignore the filter. A pick from a hash of the email always gives the same person the same rep. See `../guides/code-steps.md`.

> **Clay I1.** `distribute-leads-weighted-round-robin-from-table-view` can ignore its column filter and rotate through every rep in the view. It takes 30 reps at most. **Do:** make one view for each region, with only that region's reps. Or use `pick_rep` in `../guides/code-steps.md`. Send 10 test leads for one region, and check each owner. *(seen in builds)*

### 7. Act
1. **Claim, then alert.** First write "alert sent" for this lead or company, and only if it is not there yet. Then alert. Two people from one company can arrive in the same second, and the rep should get one message. If the alert fails, remove the claim.
   Tell the rep who it is, the company in one line, why it qualified, what they asked for and any history.
2. **Write to the CRM.** Use the submission ID as a unique key, so a retry cannot create a second record. Search again just before a create. Create only when both searches worked and both were empty. Keep Lead ID and Contact ID in separate fields.
3. **Turn off assignment rules** on the update (C1), or the CRM can replace the owner that you just set.
4. Ignore blank values, and use exact picklist values. One bad value can reject the whole update.
5. Do not create records for spam. For a demo request from a person you cannot confirm, create the lead with the company as plain text. Do not link an account.

### 8. The slow path: personal emails
Research the **person** first, then the company.

1. Use the full name, the company they typed, the country and any phone number.
2. Find a professional profile that connects them. A common name with no other link is not a match.
3. **A company typed in a form is a claim, not proof.** The company can be real when the person does not work there. Until the current job is confirmed, do not pay for company research, link an account or write a company to the CRM.
4. Confirmed: use the same steps 3 to 7. Not confirmed, with high intent: send to the queue with what you know. A person can ask.

If you buy a work email later, compare its domain with the confirmed employer. A valid address can belong to someone else with the same name.

### 9. End every path
Each lead gets a status, a reason, an owner and the rule that decided. Set the default to `Error`, not blank, so that a failure shows.

`Routed` `To current owner` `Not qualified` `In review` `Duplicate` `Spam` `Error`

## Keep it alive

> **Clay I2.** By default, a failed step stops the workflow run (W12), and an address at a school or a government office can stop the managed profile function (E8). In one build, 26 leads stopped there before the guard, and none after *(measured)*. **Do:** set the owner and send the alert **before** the first step that can fail. *(seen in builds)*

- **A provider error can stop the whole run, and the lead with it.** Clean inputs before paid steps. Look for leads that were received and have no final status, more often than your promised time. Run them again once, then send them to the queue.
- **Publish after every edit.** Live leads use the published version, but manual tests can use your draft. Send one test lead through the real form after each change.
- **When two paths join again,** use W10, and test each path to the end.
- **A large batch job can stop live inbound.** Actions are a separate budget from data credits. Check both before you run a backfill in the same workspace.

## Budget

Average cost per lead = (fast leads × one lookup + slow leads × slow path) ÷ all leads.

**With a fixed limit, make the limit a number of rows, not a hope:**

```
rows allowed at each paid step = its share of the budget ÷ the highest price of one row
```

- Rank leads with free data first. Only the top ones, up to that number, reach a paid step.
- Use the highest price, because a miss tries every provider.
- Decide where the counter lives, and which step reads it. A limit with no counter is not a limit.

## Test

| Lead | It must |
|---|---|
| Good company, work email | Reach the right rep, with one CRM record |
| Existing customer | Reach the current owner, with no paid step |
| Exists as a lead, not a contact | Create nothing new |
| Personal email with a real company typed in | Not link to that company until the person is confirmed |
| Exactly at a size limit | Follow the written rule |
| A country with no rule | Reach the queue |
| The same form sent twice | Be researched once |
| A lookup that fails | End as `Error` and reach the queue |
| An existing contact with an inactive owner | Get a new owner, and no second record |
| Two people from one company at the same second | Send one alert |
| Clay is off | Still reach a person inside the limit |

## Example

Read `../examples/automated-inbound-plan.md` for the full plan.
