# Choose a prompt and a model by a test

Model names and prices in Clay change often. A name that worked last month can be refused today. So this kit names no "best model". It gives you a test that takes a few minutes on the user's own rows.

## When to test

| Situation | What to do |
|---|---|
| The step runs on more than about 200 rows, or its answer changes a CRM field, a score or a route | Test 2 prompts and 2 or 3 models |
| A small list that a person will read | Use the workspace default, and check 5 rows by hand |
| A live step, and Clay retires its model | Test the old prompt on 2 or 3 new models before you switch |
| Two runs give different answers | Test with `--repeat 3`, and look at the "same" column |

A waterfall, a formula or a database lookup needs no model. Try those first.

## Before you test

1. **Take 10 to 15 real rows.** Include 3 where the right answer is "nothing", 2 with a similar company name, and 2 that a person got wrong before.
2. **Write the right answers before the first run.** Ask the user for them. If you write them after you see the results, you will agree with the model.
3. **Agree on the bar with the user.** For example: "no wrong answers, at most 2 blanks". For a CRM write, one wrong value costs more than three blanks.
4. **Choose the models from the live list.** Take one of the cheapest, one in the middle, and the one that the user has now. Do not start with the strongest.

## Run it

The script is `scripts/model_test.py` in the folder of the `gtm-architect` skill. Replace `<this-skill>` with the full path of that folder. It needs the Clay CLI and a test workflow. It makes one test step for each prompt and model, and sends the same rows to all of them.

```bash
clay workflows create --name "Model test"
python3 "<this-skill>/scripts/model_test.py" models --workflow <id>
python3 "<this-skill>/scripts/model_test.py" plan --workflow <id> --prompt a.txt --prompt b.txt \
  --models <model 1>,<model 2> --web no --rows rows.csv --fields '{"parent":"Name of the parent"}'
python3 "<this-skill>/scripts/model_test.py" run
python3 "<this-skill>/scripts/model_test.py" clean
```

- `plan` shows the estimated credits, and runs nothing. **Show the number to the user, and wait for a yes.**
- `run` spends credits. If Clay asks for an approval, show the request to the user. Never approve it for them.
- `--web` must be the same as in the real step. With web access, a vague prompt can send the agent on a long search for something that is already in the input.
- To delete a workflow, you must be a workspace admin. Tell the user before you create one.

For a table, use the same method: one column for each prompt and model, on the same 10 rows.

## Choose

1. Remove each pair that is below the bar.
2. Read every "wrong" row. Sometimes the expected answer is the wrong one.
3. If the same rows fail for **every** model, the prompt or the input is the problem. Fix that, not the model.
4. From the rest, take the one with the lowest cost. Use speed only for live steps, such as an inbound form.
5. Compare the measured cost, not only the estimate. An agent that searches more can cost more, also with a cheap model.
6. Then run 20 new rows that were not in the test. A prompt can fit the test rows only.

Ten rows show a large difference, not a small one. If two pairs differ by one row, treat them as equal and take the cheaper one.

## Save the result

Write this in the plan and in the playbook: date, prompt version, models tested, right, wrong, blank, credits for each run, and the choice. Test again when Clay retires the model, when the prompt or the input changes, or when a weekly check of 10 rows falls below the bar.
