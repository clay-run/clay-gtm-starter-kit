# Prompts

## Before you write one

1. **Can code do it?** Dates, math, thresholds and exact lookups belong in code.
2. **Is the answer already in the row?** Use an AI step with no web access. It costs less and does not wander.
3. **Does it need the web?** Use Claygent.

One prompt should answer one kind of question. Fields that come from the same pages belong together. If a prompt needs three unrelated kinds of source, split it.

## The structure

```
GOAL
One sentence. What to find, and what the answer is used for.

INPUTS
Company: {{company_name}}
Website: {{domain}}

STEPS
1. Start on the company's own site. Check the home, product and about pages.
2. If the answer is not there, search: "{{company_name}}" {{domain}} <topic>
3. Use a third-party source only if the first two fail.
4. If the company is outside an English-speaking market, repeat step 2 in the local language.

RULES
- Use facts from the pages you opened. Do not guess.
- Confirm that each page is about the company at {{domain}}, not one with a similar name.
- If you cannot find it, return "" for text and null for numbers. Do not write "N/A" or "Unknown".

ALLOWED VALUES
business_model: "B2B", "B2C", "Both", ""

OUTPUT
{
  "business_model": "",
  "evidence": "",
  "source_url": ""
}

EXAMPLES
One full answer. One answer where nothing was found.
```

The example where nothing was found is important. It shows the model that empty is allowed.

**In a workflow, give "nothing found" its own word.** A blank does not tell you if the agent found nothing or if the step did not run. Ask for `NOT_FOUND`, say that it is a good answer, and turn it into a blank with the status "not found" in the next code step.

## Test it

1. Run 5 to 10 real rows. Include a hard one and one where the right answer is empty.
2. Open the sources and read them. Do not judge by fill rate.
3. Fix the most common mistake only. Run the same rows again.
4. Start with a small model. Move up only if accuracy is not good enough. For a step that runs on many rows or changes a CRM field, compare prompts and models with `model-test.md`.

## When a prompt gives bad answers

| Problem | Likely fix |
|---|---|
| Wrong company | Put the domain in the search and require a match |
| Made-up facts | Require a source link, then reject rows without one in code |
| Different answer each run | Use a fixed list of values. Move thresholds to code |
| "Not found" text in a data field | State the empty rule and show it in an example |
| High cost | Give it a start page, cut the number of questions, check fit first |

## Outreach copy

- **Do not put a sample email in the prompt.** This is the one exception to the structure above. The model copies the sample into every draft. Describe the rules instead.
- Pass only checked facts, each with its date and source. Never paste in raw research.
- Four sentences at most: a true reason to write, the problem, how you help, and a small ask.
- If there is no good fact, start with the problem. Do not invent a compliment.
- Do not mention that you tracked a website visit.
- A person reviews the copy before it is sent.
