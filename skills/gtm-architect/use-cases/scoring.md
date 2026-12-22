# Account and lead scoring

**The result:** a score or tier that a person can explain, and an action that follows from it.

## What good looks like

- The same record always gets the same score.
- A rep can read one line and see why.
- Records with missing data go to review. They do not get a low score.

## Ask first

1. What happens to each tier? If nothing changes between two tiers, use one.
2. What makes a good account? Ask for 10 of their best customers and 10 bad fits.
3. Who never gets scored? *Recommend customers and active deals.*
4. Which CRM fields can be changed?

If there is no scoring model yet, draft one from the best and worst customers. Mark it as a draft and get approval before you use it.

## Best way to build it

**Code does the math. AI only answers questions that need judgment.**

| Input | Method |
|---|---|
| Headcount, industry, region, tech | Code |
| "Do they sell to enterprises?" | Claygent, with a fixed list of answers. Then code gives the points |
| Total score and tier | Code, always |
| The reason in one line | Code, built from the top factors |

Keep **fit** (are they the right company?) separate from **timing** (is now a good moment?). A great company with no activity and a poor company with lots of activity can have the same total. They need different actions.

## Steps

1. **Write the model as a table:** input, points, and what to do if the input is missing. Write the exact limits. Is 200 employees tier 1 or tier 2?
2. **Remove** customers and active deals. Give them a label, not a score.
3. **Check for missing inputs.** Send them to "needs data", or enrich that field if it was approved.
4. **Score in code.** Save the score, the tier, the reason, the date and the model version.
5. **Test the limits.** Try values just below, at, and just above each one.
6. **Test against reality.** Score the 20 known accounts. The best customers should be in the top tiers. If they are not, show the user why and let them change the model.
7. **Write by record ID** to agreed fields only.

## Mistakes to avoid

- You ask an AI "score this account from 1 to 100". It changes each run and nobody can explain it.
- Missing data counts as zero. A great account with no headcount becomes tier 4.
- There are fifteen inputs. Start with four to six.
- You change the weights without telling anyone.
- Half of the accounts are tier 1. Then tier 1 means nothing.

## Example

> "Score our accounts so reps know where to start."

| Input | Points | If missing |
|---|---|---|
| Headcount 200 to 2,000 | 30 | Needs data |
| Software or financial services | 25 | Needs data |
| Has a RevOps team | 25 | 0 |
| Sells to other businesses | 20 | Review |

- **Tier 1** is 75 and above: rep calls this week. **Tier 2** is 50 to 74: sequence. **Tier 3** is below 50: marketing only.
- **Test rows:** a record at exactly 75, a customer (no score), one with no headcount (needs data), and a clear bad fit.
