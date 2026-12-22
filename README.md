# The GTM Architect starter kit

Plan and build go-to-market workflows in Clay, with an assistant that starts from Clay's best practices and learns how your team likes to build.

**You get two things:**

1. **A strong start.** Practical designs for eight use cases, a simple way to choose between Claygent and a waterfall, and safety checks that protect your credits and your CRM.
2. **A system that becomes yours.** When you correct the architect, it can turn that correction into a rule. Next time, it builds your way.

## Install

You need a coding agent, a Clay account, and Python 3.9 or newer. The kit works best in Claude Code, and it also works in Codex, Cursor and other agents that can read files and run commands.

### Claude Code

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

### Codex

Run these in a terminal, then start a new session:

```
codex plugin marketplace add clay-run/agent-plugins
codex plugin add clay@clay-plugins
codex plugin marketplace add clay-run/clay-gtm-starter-kit
codex plugin add clay-gtm-starter-kit@clay-gtm-starter-kit
```

### Cursor, Copilot, Gemini CLI and other agents

**1. Set up Clay.** Tell your agent: *"Read https://raw.githubusercontent.com/clay-run/agent-plugins/main/GETTING_STARTED.md and set up Clay for me."*

**2. Add this kit.** Copy the three folders in `skills/` into the folder where your agent looks for skills. Keep them next to each other, because `learn` uses a script in `setup-playbook`. The open source [skills installer](https://github.com/vercel-labs/skills) can do this for many agents:

```
npx skills add clay-run/clay-gtm-starter-kit
```

**Your agent does not support skills?** Clone this repo and tell the agent: *"Read `skills/gtm-architect/SKILL.md` in the kit folder and follow it."*

### Start it by name

In agents other than Claude Code, name the skill in your first message. Some agents do not choose it by themselves:

> Use the gtm-architect skill. Score our accounts so reps know where to start.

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
You build  →  you correct it  →  learn suggests rules  →  you approve  →  the next build is better
```

Setup creates a `my-playbook/` folder in your project:

| File | What it holds |
|---|---|
| `business.md` | What you sell, who you sell to, your tools and your limits |
| `rules.md` | Your rules. They override the defaults in this kit |
| `sessions/` | Short notes from past sessions, used by the `learn` skill. Claude Code only |

Nothing becomes a rule until you approve it. Rules are plain text, so you can read, edit or delete them. Put the folder in git and your whole team builds the same way.

The playbook is separate from the kit, so you keep your rules when you update.

## Privacy

- The kit saves session notes only in Claude Code, and only in projects that have a `my-playbook/` folder.
- Notes stay on your computer, and git ignores them. The kit does not send them to Clay. When you run `learn`, your agent reads them like any other file in your project.
- Emails, phone numbers, personal LinkedIn links and common key formats are removed. **Names of people and companies are not removed.** Treat the notes as private.
- To stop, delete `my-playbook/`.

## What works in each agent

The `.claude-plugin` and `.codex-plugin` folders only tell Claude Code and Codex how to install the kit. The skills are the same in every agent.

| | Claude Code | Other agents |
|---|---|---|
| Plans, use cases, Clay notes, model tester | Yes | Yes |
| Your playbook and its rules | Yes | Yes |
| `learn` | From saved notes and the open conversation | From the open conversation. Run it before you close the session |
| Automatic session notes | Yes | No |

## Make it your own

Fork it. Everything is in `skills/`.

- **Change a default:** add a rule to your playbook first. Edit the kit only if everyone should get the change.
- **Add a use case:** copy a file in `skills/gtm-architect/use-cases/`, then add one row to the table in `skills/gtm-architect/SKILL.md`.

## License

[MIT](LICENSE). You can use, change and share this kit. Keep the license notice in copies.
