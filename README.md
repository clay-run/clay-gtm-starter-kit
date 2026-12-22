# The GTM Architect starter kit

Plan and build go-to-market workflows in Clay, with an assistant that starts from Clay's best practices and learns how your team likes to build.

**You get two things:**

1. **A strong start.** Practical designs for eight use cases, a simple way to choose between Claygent and a waterfall, and safety checks that protect your credits and your CRM.
2. **A system that becomes yours.** When you correct the architect, it can turn that correction into a rule. Next time, it builds your way.

## Install

You need [Claude Code](https://claude.com/claude-code), a Clay account, and Python 3.9 or newer.

**1. Add the Clay plugin.** It lets Claude work in your Clay workspace.

```
/plugin marketplace add clay-run/agent-plugins
/plugin install clay@clay-plugins
```

**2. Add this kit.**

```
/plugin marketplace add clay-run/clay-gtm-starter-kit
/plugin install clay-gtm-starter-kit@clay-gtm-starter-kit
```

**3. Restart Claude Code** in the folder where you want to work, then run:

```
/clay-gtm-starter-kit:setup-playbook
```

This takes about five minutes. You can skip it and still use the kit, but it will not learn.

## Your first build

Describe the result you want, in normal words:

> Score our accounts so reps know where to start.

> Find every company in the UK that runs its own warehouses.

> Demo requests sit for a day before anyone replies. Fix that.

The architect asks a few questions, writes a plan, and waits for your OK. Then it builds, tests on a few rows, and tells you what the test cost. It asks again before it writes to your live CRM or messages a real person.

You can also just ask: *"Should I use Claygent or a waterfall to find company revenue?"*

## Use cases

| Use case | What you get |
|---|---|
| Prospecting lists | The right people at the right accounts, with contact details |
| TAM sourcing | Every company in your market that fits, without duplicates |
| CRM enrichment and cleanup | Complete, correct and current records |
| Account hierarchies | Parents and subsidiaries linked safely |
| Account and lead scoring | A score that reps can understand and act on |
| Automated inbound | Leads qualified and routed in minutes |
| Signal-based outbound | Action when something important changes |
| Always-on outbound | A steady flow of good prospects to each rep |

Not sure where to start? Start with CRM enrichment. Most of the others work better on clean data.

## Choose the best model for your prompt

Models change often. The kit does not tell you which one is best. It tests two or three models and prompts on your own rows, and shows right answers, wrong answers and credits side by side. Ask for it:

> Which model should I use for this prompt? Test it on these 10 companies.

It shows the estimated credits first, and waits for your OK.

## How it learns

```
You build  →  you correct it  →  /learn suggests rules  →  you approve  →  the next build is better
```

Setup creates a `my-playbook/` folder in your project:

| File | What it holds |
|---|---|
| `business.md` | What you sell, who you sell to, your tools and your limits |
| `rules.md` | Your rules. They override the defaults in this kit |
| `sessions/` | Short notes from past sessions, used by `/clay-gtm-starter-kit:learn` |

Nothing becomes a rule until you approve it. Rules are plain text, so you can read, edit or delete them. Put the folder in git and your whole team builds the same way.

The playbook is separate from the kit, so you keep your rules when you update.

## Privacy

- The kit saves session notes only in projects that have a `my-playbook/` folder.
- Notes stay on your computer, and git ignores them. The kit does not send them to Clay. When you run `learn`, Claude reads them like any other file in your project.
- Emails, phone numbers, personal LinkedIn links and common key formats are removed. **Names of people and companies are not removed.** Treat the notes as private.
- To stop, delete `my-playbook/`.

## Other tools

The skills are plain Markdown, so other assistants can read them. The automatic session notes work only in Claude Code. In other tools, run the learn skill at the end of a session and it will review that conversation.

## Make it your own

Fork it. Everything is in `skills/`.

- **Change a default:** add a rule to your playbook first. Edit the kit only if everyone should get the change.
- **Add a use case:** copy a file in `skills/gtm-architect/use-cases/`, then add one row to the table in `skills/gtm-architect/SKILL.md`.
