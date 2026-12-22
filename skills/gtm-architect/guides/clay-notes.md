# Clay notes

How Clay behaves in places where a normal design goes wrong. Most of these failures show a green status.

**How to use this file:** read the sections for the parts that you will build. Then do the check in Step 5 of the skill: compare your plan with each note, by its number.

**How we know:** *schema* means that we read it in Clay's live action list. *Tested* means that we ran it. *Seen* means that it happened in a real build, and we did not run it again. The date is the last check. Clay changes, so if a note and the product disagree, trust the product and tell the user.

- [Workflows](#workflows) W1 to W17
- [Tables](#tables) T1 to T10
- [Audiences](#audiences) A1 to A12
- [CRM writes](#crm-writes) C1 to C6
- [Emails, phones and profiles](#emails-phones-and-profiles) E1 to E14

## Workflows

### Agents and prompts

- **W1. A blank from an agent does not tell you why it is blank.** The agent found nothing, or the step did not run, or the page did not open: all three look the same. **Do:** tell it to return the word `NOT_FOUND`, and say that this is a successful answer. The next code step saves "not found" and "not run" as two different results. *(tested, 2026-12-22)*
- **W2. An agent runs, and charges, when its input is blank.** It then answers `NOT_FOUND`, or it guesses from the company name. **Do:** put a conditional before the agent, and send rows with a blank required input to review. For an optional input, tell the prompt what a blank means. *(tested, 2026-12-22)*
- **W3. Any text in double curly brackets becomes a required input,** even an example. **Do:** write examples and mail merge tags as `[first_name]`. Convert them in a later code step. *(seen in builds)*
- **W4. A change to an agent's prompt or model from the CLI can remove its saved output fields.** Later steps then read blanks. **Do:** send the full `outputSchema` again with each change. Then read the node back. *(seen in builds)*
- **W5. An agent can return a short list, or no list, and still show "completed".** This happens on long pages. **Do:** test on the longest page you expect. Ask for the total that the page states, and compare it with the number of rows in code. *(seen in builds)*

### Code steps

- **W6. Return every declared output on every path, with the declared type.** A missing key or `None` stops the run. **Do:** build one result at the top with every key set to `""`. Fill it in, and return that same result from each exit. *(tested, 2026-12-22)*
- **W7. Code stops after one second.** A full home page or some hundred records can be too much, and the same input can pass once and fail once. **Do:** remove scripts, cap the HTML at about 220 KB, and split heavy work into several steps. *(tested, 2026-12-22)*
- **W8. Lists from a provider arrive as real lists, not as JSON text.** Code that parses them as text gets an empty result with no error. **Do:** `value if isinstance(value, (list, dict)) else json.loads(value or "[]")`. *(tested, 2026-12-22)*

### Branches and failures

- **W9. A route of a conditional goes to one step only.** Clay ignores the second one, and the run shows "completed". **Do:** send the route to a small code step, and start the parallel steps from there. *(tested, 2026-12-22)*
- **W10. A step that joins a normal path and a conditional route also runs when the route was not used.** Each value from that route is then `None`. **Do:** give every such value a default in the join step, and save which route ran. *(tested, 2026-12-22)*
- **W11. `ignore_errors` does not protect a list with one item,** or a list where every item fails. The run stops. The "continue" setting in W12 does not apply to a list step either. **Do:** for one record, turn list mode off and use W12. For a real list, check the input before the step. *(tested, 2026-12-22)*
- **W12. By default, a provider step that fails stops every step after it.** `clay workflows update <id> --on-node-failure continue_empty` changes that: the failed step finishes with an empty result, and the run shows "completed". So a failure now looks like "nothing found". **Do:** in the next code step, read `success` and `handledError.reason` from the failed step, and save "failed" apart from "not found". Put the steps that must happen (save the lead, set the owner, alert) before any enrichment. *(tested, 2026-12-22)*
- **W13. "Clay lost track of this action after sending it, so it may have run once."** Believe the message. A retry can send or create the thing twice. **Do:** read the destination first. A write by record ID is safe to repeat. A message or an enrollment is not. *(seen in builds)*

### Tests and launch

- **W14. A webhook answers `{"success":true}` before the workflow is published, and nothing runs.** After an edit, it runs the old version until you publish again. **Do:** publish, then judge the test by the run that it creates, not by the answer. *(tested, 2026-12-22)*
- **W15. `clay workflows actions test` cannot choose the connected account.** It ignores an account ID with no warning. With a sandbox and a live Salesforce, it can answer from the sandbox and show success. **Do:** run `SELECT Id, Name, IsSandbox FROM Organization` first. For data that you must trust, set `tools[0].appAccountId` on a step, read back `appAccountName`, and use `clay workflows nodes test`. *(seen in builds)*
- **W16. A Google Sheets or Slides step can pass every check, publish, and then fail with "File not found".** The connection can see only files that a person picked. **Do:** ask the user to open the step in Clay and pick the file once. Then run it once. *(seen in builds)*
- **W17. In `http-api-v2`, a 4xx or 5xx answer stops the run when `returnResponseMetadata` is off.** With it on, you get the status and the body. **Do:** turn it on, and test the status in the next step. For the text of a web page, use `scrape-website`. *(seen in builds)*

## Tables

- **T1. A column does not run when any required input is blank, not only the main one.** A blank State turns the column off for every row outside the US, with no error. **Do:** make context inputs optional. If the prompt needs the field, use `{{State}} || "NONE"`. *(seen in builds)*
- **T2. `!{{Primary}}` starts the backup when the first provider failed, not only when it found nothing.** And a provider can return a full result with a count of 0, so the backup never starts. **Do:** test the count field. Test errors apart with `Clay?.getCellStatus?.({{Primary}})?.toLowerCase()?.includes("error")`. *(seen in builds)*
- **T3. A filled column does not run again because its run condition becomes true again.** It runs when an input changes. **Do:** for a schedule, pass the date of the run into the prompt as an input, such as `As of {{Run Date}}`. *(seen in builds)*
- **T4. A lookup column keeps old values.** It does not run again when the other table changes. In one build, 91 changed tiers stayed old in the contacts table for four days *(measured)*. **Do:** after a change in the source table, run the lookup again on all rows, not only the empty ones. *(seen in builds)*
- **T5. `lookup-multiple-rows-in-other-table` can stop at 100 rows, and a blank key matches every row.** **Do:** use a narrow key. For a blank key, send `~~none~~`. Treat exactly 100 rows as not complete, and compare with the total that the action returns. *(seen in builds)*
- **T6. A formula column that returns a long list can cut it, or show `[object Object]`,** at about 8 KB. **Do:** put the list formula into the `arrayOfObjects` input of `filter-list-of-objects`, with a filter that removes nothing. Then read `?.filteredArray`. *(seen in builds)*
- **T7. A child table reads its parent by column name.** If you rename the parent column, the child reads blank with no error. **Do:** fix the names before you send rows. After you add child columns, send the rows again. *(seen in builds)*
- **T8. A webhook table makes one row for each request,** even if the body is a list of 50 leads. It also fixes its fields from the first requests. **Do:** send one record per request. Make the first request a sample with every field that you will ever send. *(seen in builds)*
- **T9. A webhook table can lose rows when hundreds of requests arrive at once.** One batch of about 300 lost 77 *(measured)*. **Do:** send about 20, wait about 15 seconds, and repeat. Put an ID in each one, count at the end, and send the missing ones again. *(seen in builds)*
- **T10. A people table that starts from a company table already has the link.** The `Company Table Data` column points to the exact company row. **Do:** read `{{Company Table Data}}?.["Tier"]`. Do not look up by domain again. *(seen in builds)*

## Audiences

- **A1. `lookup-in-audiences` compares the exact text.** A capital letter, `www.` or a last slash gives zero records and a success. The next step then makes a duplicate. **Do:** filter on `normalized_email` for people and `normalized_domain` for companies, in lower case. For LinkedIn, store your own text field as `in/<slug>`, and look up on that. *(seen in builds)*
- **A2. The same lookup returns 5 records if you set no limit, and its filters join with AND only.** One lookup cannot mean "same email or same LinkedIn". **Do:** use one lookup for each key, and join the results in code. Set `limit`. If the result fills the limit and has no match, the answer is "not checked", not "new". *(seen in builds)*
- **A3. An upsert with `domain` as its key changes every company with that domain.** **Do:** find the record first, choose one, and write by its Audiences record ID. *(seen in builds)*
- **A4. A company CSV import that matches on domain can join accounts that you keep apart,** such as country units. It can also replace your name and headcount with Clay's. You may not be able to split them again. **Do:** for a CRM file, use a workflow that starts from the CSV. It finds each record by the CRM ID and writes one row to one record. Always map the CRM ID to its own field. *(seen in builds)*
- **A5. A person is not linked to a company because the domain is the same.** **Do:** find the company, then send its record ID in `associations|accountId`. Use two paths, because an empty association stops the step. *(seen in builds)*
- **A6. Do not use the LinkedIn link that a provider returns as the key for the write.** It can be a different address for the same person, and you get a second record. **Do:** carry the original key through the workflow. *(seen in builds)*
- **A7. Clay can add a LinkedIn link, a country or an email that you did not send, and it can be another person's.** **Do:** run `clay audiences records get` and read `sources`. Treat `ENTITY_RESOLUTION` values as not confirmed. Never save a placeholder link such as `/in/unknown`, because records that share it can mix. *(seen in builds)*
- **A8. An empty text does not clear a field.** The step shows success, and the old tier or owner stays. **Do:** write a clear value, such as `Not assigned`, and use it in your filters. *(seen in builds)*
- **A9. To publish a workflow with a segment trigger can start it for everyone who is already in the segment,** some minutes later. It happened in one workspace and not in another. **Do:** test on a segment of 5 people. At the top, read a status field and stop if it is set. *(seen in builds)*
- **A10. Runs from a segment can start 3 to 10 minutes late.** If you see nothing and start them by hand, the same people run twice. **Do:** wait 10 minutes, and list the runs again. *(seen in builds)*
- **A11. If you delete a segment, you also delete the triggers that use it.** The workflow shows no error and never starts again. **Do:** list the workflows first. A trigger cannot move to a new segment, so make a new trigger and publish. *(seen in builds)*
- **A12. A workspace can stop at about 135 text fields for each record type.** Text, email and link fields count together. **Do:** count them before you design. Save scores and flags as numbers or yes/no. *(seen in builds)*

## CRM writes

- **C1. A Salesforce update can start the assignment rules and change the owner.** **Do:** set `disableAutoAssignmentRules: true` on each `update-object` step that only adds data to a Lead. The field appears after you choose the object. *(seen in builds)*
- **C2. The switch that protects good values has two names.** Salesforce `update-object`: `removeNullValues`. HubSpot `hubspot-update-object`: `removeBlankValues`. Set both to true. In Salesforce it works on text fields only. A blank number never arrives, so to clear a number on purpose, use a formula such as `{{Employees}} ?? null`. *(schema, 2026-12-22)*
- **C3. A HubSpot update is all or nothing.** One renamed field rejects all the others. If the run date is in the same step, you also lose the record of the attempt. **Do:** use two `hubspot-update-object` steps: one for the data, and one for the date and status. *(seen in builds)*
- **C4. `hubspot-lookup-object` returns 10 records if you set no limit.** A duplicate check then sees only the first 10. **Do:** set `limit`. If the number of results is the same as the limit, do not choose a record to keep. *(schema, 2026-12-22)*
- **C5. A blank key is not "no match".** A Salesforce lookup with an empty domain returns the accounts that have no domain. **Do:** run it only when the key is filled. *(seen in builds)*
- **C6. A Salesforce campaign member needs `ContactId` or `LeadId`, not one shared ID.** **Do:** keep two ID columns and use two create steps. *(seen in builds)*

## Emails, phones and profiles

### Email

- **E1. `extract-email-components` returns `gmail.com` as the domain of a personal address.** **Do:** `{{Extract}}?.isLikelyPersonalEmail ? "" : {{Extract}}?.domain`. Run each company step only when this is filled. *(tested, 2026-12-22)*
- **E2. Clean the name first.** `find-email-v2` (Hunter) gives an error, not a blank, for a name with one word, and in a workflow that stops the run. "Mr. Smith" passes a two word test. **Do:** remove titles, letters after the name and nicknames. Run the finder only when a first and a last name exist. *(tested, 2026-12-22)*
- **E3. `clay-infer-email` builds an address from a name pattern, and it lists no credit price.** So it goes first, not last. **Do:** give it the pattern that you see at that company, and use a validator. Accept only a clear pass. *(tested, 2026-12-22)*
- **E4. `enrichley-verify-email` has two different "catch-all" answers.** `catch_all_validated` means that this address was confirmed. `catch_all` means that it was not. **Do:** send to `ok` and `catch_all_validated`. Keep `catch_all` in its own low volume group. *(tested, 2026-12-22)*
- **E5. Do not buy the same address twice.** A waterfall that rejects a catch-all address has already paid for it. **Do:** save the rejected address in its own column, and use it as the fallback. *(seen in builds)*
- **E6. A formula such as `(hit && !validator) || validator.pass` accepts an address when the validator failed or still runs.** **Do:** accept only a clear pass: `{{Validator}}?.is_valid === true ? {{Finder}}?.phone : ""`. *(tested, 2026-12-22)*
- **E7. Most personal email actions need a LinkedIn link.** `pdl-find-personal-email` (People Data Labs) also takes a Facebook link, or a name with a company. **Do:** use it for the people who have no LinkedIn page. *(schema, 2026-12-22)*
- **E8. The managed profile and email functions can refuse `.edu`, `.gov` and webmail addresses,** and each refusal stops the run. **Do:** send those leads to a lookup by name and company before the function. *(seen in builds)*

### Phone

- **E9. `trestle-validate-number-v2` with the country set to `US` gives an error for a Canadian mobile, although the two share `+1`.** A blank phone also gives an error. **Do:** send the number with `+` and its country prefix, leave the country empty, and skip the step when the phone is blank. *(tested, 2026-12-22)*
- **E10. Use the phone source for the region.** Pubrio (`pubrio-find-phone-number`) covers Asia Pacific, Weekday (`weekday-find-phone-number`) covers India, and Firmable (`firmable-find-mobile-phone`) covers Australia. All three need the LinkedIn link. **Do:** split contacts by country first. *(schema, 2026-12-22)*
- **E11. In a mobile waterfall, each validator column describes only its own number.** The line type next to the final number can belong to another one. **Do:** `[{{Validate A}}, {{Validate B}}].filter(v => v?.is_valid === true && v?.line_type).map(v => v?.line_type)[0] || ""`. *(tested, 2026-12-22)*
- **E12. Meer (`meer-screen-phone-number`) checks do-not-call registers** in the US, UK, Ireland, Belgium, Germany, Spain, Australia and New Zealand. It returns the register and the time. **Do:** run it once, on the final number. Block the call when the answer is yes **or** blank. For other countries, it gives you no answer. *(schema, 2026-12-22)*

### Profiles

- **E13. `cpj-enrich-person-from-search` can return a different person, not "no match".** That answer has a charge. **Do:** run it only with a full name and a company. Then compare the last name and the current employer before any step uses the profile. *(tested, 2026-12-22)*
- **E14. A person with a Japanese, Korean, Russian or Arabic name can be stored in one script only.** **Do:** search once in each script. Run the second search only when the first finds nothing. *(seen in builds)*
