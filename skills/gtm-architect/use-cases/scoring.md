# Account and lead scoring

**The result:** a score or tier that a person can explain, and an action that follows from it.

**Clay notes for this build:** the ones on this page, plus these in `../guides/clay-notes.md`: T1 to T4 (tables), A3, A8, A12 (Audiences), C1, C2 (CRM writes), W1, W2 (workflows). Also D1 to D14 in `../guides/provider-selection.md`.

## Ask first

1. What happens to each tier? If nothing changes between two tiers, use one.
2. Do you have won and lost deals to learn from? How many of each? *If you have fewer than about 30 wins, recommend a simple draft model from the team's judgment.*
3. Who never gets scored? *Recommend customers and active deals. They get a label.*
4. Is there a score today, and does anyone use it? *Recommend that both run side by side for a short time.*

## Fit and timing are two scores

Do not add them into one total. A great company with no activity and a poor company with a lot of activity can get the same number, and they need different actions.

For people, score the role separately. Then use the account's fit as a limit, so that a perfect title at a bad company does not reach the top.

## Best way to build it

**Code does the math. AI only answers questions that need judgment.**

| Input | Method |
|---|---|
| Headcount, industry, region, product usage | Code |
| "Do they sell to enterprises?" | Claygent, with a fixed list of answers and a link. Then code gives the points |
| Total score and tier | Code, always |
| The reason in one line | Code, from the top factors. AI can write a longer note, and can say "I disagree because" |

Why not AI for the tier? One company near a limit got two different tiers when the same prompt ran eight times. Companies far from the limit stayed stable, so a quick test did not show the problem *(measured)*. After code took over the tier, repeat runs agreed.

## 1. Choose the inputs

Start with four to six. **Use what you already own first:** product usage, past deals, contract dates, support history. It costs nothing, and teams often forget it.

**Before you set any points, count how many accounts have each input.** Something that most accounts have cannot rank them. In one build, 90 of 99 accounts were "regulated" and 82 had a recent incident. Those points put 66 of 99 in the top tier *(measured)*. Give a common input few points, or make it stricter: newer, larger, or in the team that buys.

**Write exact rules.** "Mid-market" is not a rule. For size, name the field too:

- A count of online profiles and the size that the company reports can be far apart. One company had about 7,200 profiles and reported 501 to 1,000 staff *(measured)*.
- In `cpj-enrich-company-v2`, the stated range is `size` and the profile count is `employee_count`.

- Test the reported size range first. If the range crosses your limit, use the count, or send it to review.
- Pay for a second source only when the value is blank or close to a limit.

**Before you use a tech, jobs, funding, growth or intent provider as an input, read D1 to D14 in `../guides/provider-selection.md`.** Each one has given points for something that was not true.

**Every signal that earns points needs a date, a link, and proof that it is this company.** In one build, a product name matched a normal word in the legal text of job posts, and two companies went to the top tier for nothing *(measured)*. Check two more traps:

- **They do it, or they sell it?** An AI often counts a company's own product as a sign that it needs one. Write in the prompt: "Evidence must be about their own operations. List products that they sell as excluded."
- **The same fact twice.** Ten articles about one event are one event. Use date windows that do not overlap: 0 to 6 months, then 7 to 12.

## 2. Set the points

### If you have enough closed deals

Do this in code, and show the counts.

1. **Use the data as it was before the deal opened.** Today's headcount, funding and tools can be a result of the sale. If your CRM has no history, say so, and trust these inputs less.
2. **Never use a tool list as proof for won accounts.** It now shows your own product, or the tools that came with it. Take the earlier tool from notes or calls.
3. For each value, such as an industry or a size range, calculate: wins, losses, win rate, and win rate divided by the overall rate.
4. **Do not rank a group with fewer than 10 closed deals.** Mark it "too few". Both 10 and 30 are starting points, not measured limits.
5. **Compare winners with losses, and with accounts that you never contacted.** Winners alone only show where your reps sold in the past. Won against lost shows who buys after a deal opens. It does not show who opens one.
6. Turn the result into simple points: 0, 10, 20 or 30. Exact decimals only copy the noise.
7. **Set the points on older deals. Test them on newer ones.**

Leave out reasons for lost deals. Reps often choose "other" or "price".

### If you have few customers

The points are judgment, so say that. Use three to five inputs with simple points, and write the team's reason next to each one. Use the wins to look for contradictions, not to calculate. Call it a draft. Set a date to check it again, such as after 20 more closed deals.

## 3. Missing data

A missing value is not zero. Keep three answers apart:

| Situation | Value |
|---|---|
| Checked, and the answer is no | 0 points |
| One optional input is missing | Leave it out, and score on the rest. Show how much of the model you used |
| A required input is missing, or less than 60% of the model is known | No score. Status "Needs data" |

Mark each input as required or optional. Keep **score** and **coverage** in separate columns. A joined text such as "82, tier 1" cannot be sorted. See `../guides/code-steps.md`.

**Decide what each check does when it does not know:**

- An exclusion, such as "competitor", lets an unknown through and marks it.
- A requirement, such as minimum size, holds an unknown.
- "Is this company still active?" stops all paid steps until it is known.

## 4. Steps

1. **One row per account.** CRM exports often have a row for each product or contract. Add them up first, or you pay twice and score one random row.
2. **Remove** customers, active deals and competitors, with a label.
3. **Score on what you already know.** Buy missing inputs only for accounts that can still reach the next tier.
4. **Calculate in code:** required inputs, exclusions, fit, timing, coverage, tier.

> **Clay S1.** In a formula column, `A + B || C ? 2 : 0` reads as `(A + B || C) ? 2 : 0`, so a score of 8 becomes 2 with no error. A ratio with a blank input writes the text `NaN%`, which counts as filled. **Do:** put each `? :` in brackets. Wrap each input as `Number({{x}} || 0)`. Test one row that must get the highest score. *(tested, 2026-12-22)*
>
> **Clay S2.** The contacts table does not see a new tier until its lookup column runs again (T4). **Do:** write that run into the plan as a step. *(seen in builds)*

5. **Set one status with a reason:** Excluded, Needs data, Pending, Review, Scored. While a step still runs, the tier is blank, not "no". In one build, 768 of 2,038 rows said "no" when they were only not finished *(measured)*.
6. **Save** the score, tier, coverage, reason, scoring date and model version. Measure "recent" from the scoring date, not from today. If not, the score changes each day and nobody can repeat it.
7. **Make the tier a run condition** on every later step that finds people or writes copy. This is the most common fault in scoring builds: the score is the last column, and the money is already spent. One build bought details for more than 5,000 contacts with no tier check *(measured)*.
8. **Write to new CRM fields, by record ID.** Never replace a score that people use until they agree.

## 5. What the rep sees

Four fields: tier, score, top reasons, and what is missing in plain words. Hide the rest.

> **Tier 1 · 85.** Strong: 640 staff, sells to hospitals, new operations leader on 2026-03-02 (link). Missing: revenue. Scored on 5 of 6 inputs.

Build three views: one per tier, one for review, and one for low coverage.

## 6. Keep it current

- Score again when an input changes, plus a slow schedule.
- **A failed lookup must not replace a good value.** Keep the old one, and change the "checked" date only when new data arrived. If not, the next run reports a change that did not happen.
- Fit changes slowly. Timing gets old: give each signal an end date, and remove its points then.
- When you change the model, run old and new side by side. Read every account that changed tier. Then turn the old one off.
- Each quarter, compare the tiers with new won and lost deals. A person approves any change.

## Budget

Free inputs on every account. Low cost data on accounts that can still reach the next tier. Claygent only for the inputs that decide a tier. Contacts and copy only for the top tier.

## Test

1. Values just below, at and just above each limit.
2. Each input at blank, zero and its maximum.
3. **The split.** Run the whole list on free data. If more than about 20% is tier 1, or more than the reps can work, the model does not choose.
4. **Known accounts.** Use won and lost deals that you did not use to set the points. Twenty accounts find faults. They do not prove accuracy.
5. **Repeat** 5 accounts near a limit, five times each. The tier must not change.
6. **Read 20 low scores by hand.** Nobody complains about a good account that the model hid.
7. Read each tier 1 account that got there from one signal.

## Example

Read `../examples/scoring-plan.md` for a full plan.
