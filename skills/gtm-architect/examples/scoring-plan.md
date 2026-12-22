# Example plan: account scoring

*The company in this example is fictional. Use it as a model for how much detail a plan needs. The counts are assumptions. All prices are left open, because they come from the workspace.*

**The brief:** "We sell shift planning software to warehouses. 6,000 accounts in Salesforce, 4 reps. 70 won and 210 lost deals in three years. Reps ignore the score we have. Make one they trust."

## Goal
Each open account has a fit score, a timing score and a tier that a rep can read in one line. Tier 1 is small enough for 4 reps to work.

## The hard part
The reps do not trust the score. So the plan shows the reason for each tier, tests on deals that the model did not see, and lets reps compare old and new before the change.

## Assumptions
- Tier 1: rep calls. Tier 2: sequence. Tier 3: no paid work. *(default, please confirm)*
- A rep can work 60 tier 1 accounts at a time, so tier 1 is about 240. *(guess)*
- Customers and open deals get a label, not a score. *(default)*
- I do not know if Salesforce keeps old headcounts. I will check.

## Step A: learn from closed deals (once)

1. Use the 200 oldest closed deals to set points. Keep the 80 newest for the test.
2. Use each value as it was before the deal opened. If there is no history, use only what does not change much: industry, number of sites, region.
3. For each group: wins, losses, win rate, and win rate ÷ 25% (70 of 280). **Fewer than 10 deals → "too few", no points.**
4. Compare with 300 random accounts that nobody contacted, to see who enters the pipeline at all.
5. Count how many of the 6,000 accounts have each input. If more than about 70% have it, it cannot rank.

You approve the points before anything runs.

## Draft model

| Input | Points | Required | If missing |
|---|---|---|---|
| Number of warehouse sites: 3 to 20 = 40, over 20 = 25, 1 or 2 = 10 | 40 | **Yes** | Needs data |
| Industry: logistics or retail = 30, food = 20, other = 0 | 30 | No | Leave out |
| Runs two or more shifts (Claygent, with link) | 20 | No | "Checked, no" = 0. "Not found" = leave out |
| Staff reported: 200 to 5,000 | 10 | No | Leave out |

**Timing,** apart from fit: new operations leader in 6 months = 50, new site announced in 6 months = 30, 5 or more open warehouse jobs in 60 days = 20. Each one needs a date and a link.

| Tier | Rule |
|---|---|
| 1 | Fit 70 or more **and** timing 30 or more |
| 2 | Fit 70 or more, timing below 30 |
| 3 | Fit below 70 |

## Workflow

| # | Step | How | Runs only when | If it finds nothing, or fails |
|---|---|---|---|---|
| 1 | One row per account, add up deals | Code | Always | |
| 2 | Label customers, open deals, competitors | Code | Always | Status `Excluded`, stop. Type not known → continue, marked |
| 3 | Number of sites, industry, staff | CRM, then one enrichment | Blank | Sites still blank → `Needs data`, stop |
| 4 | Fit on known inputs | Code | Sites known | |
| 5 | Two shifts? | Claygent: "evidence about their own sites only" | The missing 20 points can change the tier | Leave out |
| 6 | Timing | Signals and job data | Fit 70 or more | 0 only if the check ran. Failed → `Pending` |
| 7 | Fit, timing, coverage, tier, reason | Code | Nothing is pending | Coverage below 60% → `Needs data` |
| 8 | Write to **new** fields | By record ID | Scored | `Write failed`, with the error |

Tier is the run condition for each later contact or copy step.

**The rep sees:** `Tier 1 · fit 88 · timing 50` and "8 sites, retail, new operations leader 2026-02-11 (link). Missing: shifts. Scored on 3 of 4 inputs." Score and coverage are separate fields.

## Clay settings

| Step | Action or part of Clay | Setting or condition | Note |
|---|---|---|---|
| 3 | `cpj-enrich-company-v2` | Points from `size`, not from `employee_count` | R2 |
| 5 | Claygent | Evidence about their own sites only. `NOT_FOUND` is a successful answer | W1 |
| 6 | `cpj-find-lists-of-jobs` | LinkedIn company page as input. Words in the title **or** the description. `max_num_days_since_posted: 60` | D8, D10 |
| 6 | `predict-leads-get-events-for-company-v3` | `location_data` in the target country, `effective_date` in the window | G5 |
| 7 | Formula | Each `? :` in brackets. One test row that must reach the maximum | S1 |
| After 8 | Contacts table | Run the tier lookup again on all rows | T4, S2 |

## Cost

| Line | Rows at most |
|---|---|
| Free checks | 6,000 |
| Enrichment, only if sites, industry or staff are blank | 2,500 |
| Claygent, only if it can change the tier | 1,200 |
| Timing, fit 70 or more | 1,500 |

I will measure the price on 20 random accounts. **To spend less:** leave out accounts with no owner.

## Test

| Check | Pass means |
|---|---|
| Fit of 69, 70 and 71 | Tier 3, then tier 2 or 1 |
| Sites blank | `Needs data`, no score |
| A customer | Label, no score |
| The 80 newest deals | Tier 1 and 2 have a clearly higher win rate than tier 3. I show the counts |
| All 6,000 on free data | Tier 1 is near 240, not 1,500 |
| 5 accounts near 70, five times each | Same tier |
| 20 tier 3 accounts, read by hand | No obvious mistake |

## Launch
Old and new score side by side for two weeks. Each rep reads 10 of their accounts and marks "agree" or "disagree, because". Then you decide. Accounts are scored again when an input changes, and once a month. We look at won deals per tier each quarter.

## Needs your OK
1. The points and tiers, after step A.
2. New Salesforce fields: fit, timing, tier, reason, coverage, scoring date, model version.
3. The small test, then the full run at the measured price.
