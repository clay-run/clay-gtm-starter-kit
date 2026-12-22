# Automated inbound

**The result:** each new lead is enriched, qualified and sent to the right person within minutes.

## What good looks like

- Good leads get a reply or a booking link while they still care.
- Every lead has an owner or a clear reason why not.
- You do not pay to research students, spam or customers.

## Ask first

1. Where do leads come from, and which forms show real intent? A demo request is not a content download.
2. How fast must it be? *Recommend seconds for demo requests and minutes for the rest.*
3. What are the routing rules, and who gets a lead that fits none of them?
4. What happens with existing customers and open deals? *Recommend: send to the current owner.*

## Best way to build it

**Two paths. One fast, one thorough. Both use the same routing logic.**

| Path | For | What it does |
|---|---|---|
| **Fast** | Demo request with a work email | Free checks, CRM lookup, **one** company lookup, route, booking link |
| **Slow** | Personal email, no match, low intent, or a timeout | Full enrichment in the background, then route |

Do not put a waterfall or a Claygent in the fast path. A person is waiting on the page.

## Steps

1. **Receive the lead** by webhook. Reply at once so that the form never waits.
2. **Free checks:** clean the email and domain. Find spam, students, competitors and repeat leads.
3. **Look in the CRM.** Customer, open deal or known contact? Send it to the current owner and stop.
4. **Enrich the company** from the domain. Keep the result for 30 to 90 days. A second lead from the same company is then free.
5. **Qualify in code** with your fit rules. See `scoring.md`.
6. **Route in code.** Use company HQ and company size, not where the person says they are. No match goes to a named queue that someone checks.
7. **Act:** booking link, alert to the rep with context, and a CRM update by record ID.
8. **Handle personal emails in the slow path.** Use the name and company from the form. If there is no company, look for a professional profile. Do not guess a company from a personal email.

## What the rep should see

One short message: who it is, the company in one line, why it qualified, what they asked for, and any history with you.

## Mistakes to avoid

- You enrich gmail.com as a company.
- You route on the location of the person. A buyer on vacation goes to the wrong team.
- Two sets of routing rules, one for each path. They drift apart.
- A lead with missing data disappears. It must reach a queue.
- You create a second CRM contact because you did not search first.

## Example

> "Demo requests sit for a day before anyone replies."

Read `../examples/automated-inbound-plan.md` for the full plan.
