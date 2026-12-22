---
name: setup-playbook
description: Set up the team's own playbook for the GTM architect. Creates a my-playbook folder with their business facts and their build rules, so that later builds follow them. Use for first-time setup, "set up my playbook", "make this learn how we build", or to update business facts.
license: MIT
---

# Set up the playbook

The playbook is what makes the kit theirs. Setup takes about five minutes.

## 1. Say what will happen

Before you create anything, tell the user in your own words:

- A `my-playbook/` folder is created in this project.
- To stop, delete the folder.

Then say only the part that fits the agent you run in.

**Claude Code with this plugin installed:**

- When a session that used Clay ends, a short note is saved in `my-playbook/sessions/`. It has what they typed, the end of the reply before it, and the Clay commands that ran.
- Emails, phone numbers, personal LinkedIn links and common key formats are removed. **Names of people and companies are not.**
- Notes stay on their computer, and git ignores them. The kit does not send them to Clay or to anyone else.

**Any other agent, or Claude Code with only the skill folders copied:**

- No session notes are saved. To keep what they corrected, they run the `learn` skill before they close the session. It reviews the open conversation.

Ask if they want to continue. If `my-playbook/` is already there, skip to step 3 and only update what changed.

## 2. Create it

The script is `scripts/playbook.py` in the folder of this skill. Replace `<this-skill>` with the full path of that folder, and run the command from the root of their project:

```bash
python3 "<this-skill>/scripts/playbook.py" init
```

It never overwrites a file.

## 3. Fill in business.md

Start with what you can find. Look at their website, files in the project, and the Clay workspace and CRM fields if they are connected. Then show a filled draft and ask them to correct it. People correct a draft faster than they answer ten questions.

Ask only for what you cannot find, five questions at most. The most useful ones are:

1. Who is your best customer, and why?
2. Who must we never contact?
3. Which CRM fields must Clay never change?
4. Who approves a live CRM write?
5. How many credits can one run use before I ask you?

Do not put passwords, API keys or customer lists in the playbook.

## 4. Add the rules they already know

Ask: "What do you always tell a new person who builds in Clay?" Write each answer as a rule in `my-playbook/rules.md` with the shape shown in that file. For **From**, write "setup" and today's date. If they gave no reason, ask for it once, or write "not given". Show them first.

## 5. Finish

Tell them to build something real, correct it freely, and then run the `learn` skill. If no session notes are saved here, they must run it before they close the session.
