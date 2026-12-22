# Cost

Never quote a price from memory. Prices depend on the workspace and the plan. Read them with the `workflows-discover-actions` skill, and use `workflows-optimize-credits` when a build costs too much. Without those skills, start with `clay --help`.

## Estimate

```
rows left after the free checks × average cost per row × runs per year
```

- **Count the right thing.** 1,000 accounts with 3 people each is 3,000 rows for every step about people.
- **A waterfall costs less than the sum of its steps,** because most rows stop early.
- **For recurring work, count only new or old records.** Do not enrich the whole database each cycle.
- **Actions are separate from data credits.** A step on your own API key can use no data credits and still use an action. Check both balances before a large run. When actions run out, live workflows in the same workspace stop too.
- **A miss can cost more than a hit,** because it tries every provider. Put misses in the sample.
- Add about 20% for retries and tests. A small sample can still be wrong. One run cost 1.7 times its 10 row estimate.

This is a plan, not a quote. Measure it.

## How many rows to test

| Stage | Rows | What it tells you | Approval |
|---|---|---|---|
| Does it work? | 3 to 5, varied | Each path runs and the values are right | Part of the plan |
| Prompt check | 5 to 10 | The AI answers match their sources | Part of the plan |
| What does it cost? | 10 to 20, varied | Real cost per row | Part of the plan, if you stated the size |
| Does one provider work here? | 25 to 50, random | A first view of the fill rate | Ask, with the cost |
| Which provider is better? | 100 to 200, random | Fill rate and cost per correct answer | Ask, with the cost |
| Full run | All | | Always ask |

Skip a stage when you do not need its answer. A small sample can prove that something is broken. It cannot give you a reliable fill rate.

## What makes a build expensive

| Cause | Fix |
|---|---|
| Mobile numbers for everyone | Priority people only |
| Paid steps before the free checks | Move duplicates, exclusions and fit checks to the front |
| Company research repeated for each person | Research once per company, then look it up |
| Claygent on every row | Check fit first |
| Tech lookups with no limit | Set a limit and name the tools |
| A full refresh each month | Refresh only what is older than 90 days |

## When the budget is too small

Do not cut scope in silence. Offer two or three choices with the effect of each one. For example: "Email only for tier 2 saves about X credits. You lose mobile numbers for about 600 people."
