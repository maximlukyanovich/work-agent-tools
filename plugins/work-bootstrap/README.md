# work-bootstrap

Start a project in an empty folder; initialise and audit a repository's agent
harness. Stack-agnostic: frontend, backend, monorepo, library, CLI.

## Install

```bash
claude plugin install work-bootstrap --marketplace maximlukyanovich/work-agent-tools --scope project
```

`--marketplace` (Claude Code 2.1.292 or later) adds the marketplace when it
is not there yet. The scripts and the session-start hook need `python3` in
`PATH` — Linux, macOS or WSL; without it the hook fails as a non-blocking
error and the session starts without the reminder.

Other scopes and updating: [`docs/updates.md`](../../docs/updates.md).

## Commands

| Command | What it does |
| --- | --- |
| `/work-bootstrap:new` | In an empty folder: asks what the project is and recommends the stack, runs its official generator by the stack's recipe, pins the versions, initialises git, offers the first commit and the remote. Then `setup`. |
| `/work-bootstrap:setup` | Inventories the repository, asks only what the code cannot answer, shows a plan, then creates the harness. |
| `/work-bootstrap:audit` | Checks only the method changes after the project's baseline ([CHANGES.md](CHANGES.md)); `full` checks the whole harness against the model. Either way it reads the project's efficiency journal: project causes become findings, library causes one issue draft, filed only on your yes. Read-only until a change is approved. |
| `/work-bootstrap:handoff` | Ends a phase of work: prints the next step as a prompt for a fresh session — the review, the fix round, the merge, the next task — or here for a small change, measured by `scripts/change_size.py`, and `/compact` where staying is cheaper. The agent runs it itself at a phase boundary. |
| `/work-bootstrap:help` | What this plugin can do: commands, the layer model it applies, what it creates. Optional language argument. |

## What it creates

`AGENTS.md` as the canonical document, `CLAUDE.md` as a thin vendor layer,
skills, commands, hooks, `.mcp.json.example`, the `docs/**` skeleton, and the
project profile that every other plugin reads first.

## Keeping a set-up project current

The method changes after a project is set up. A change the project should
carry over is an entry in [CHANGES.md](CHANGES.md); `setup` records the last
entry as the project's `Baseline:` (profile, section `## Harness`).

A `SessionStart` hook ([hooks/hooks.json](hooks/hooks.json)) runs on every new
session wherever this plugin is enabled. It is silent unless the project has a
baseline older than the installed plugin's last entry; then it shows the
developer one line — never added to the model's context — pointing at
`/work-bootstrap:audit`, which checks only the newer entries.

A project set up before the mechanism has a profile but no `## Harness`
section: the hook asks once for `/work-bootstrap:audit full`, which sets the
baseline. A project without a profile never hears from it, and
`Baseline: off` in the profile silences it on purpose.

## The five-layer model

A rule lives on the cheapest layer that can catch it: deterministic checks →
agent hooks → documents → skills → commands. Duplication across layers is
sometimes deliberate; duplication within a layer is always a bug.

## Skills

`skills/layers` — the five layers, what each costs, and the anti-patterns that
make a harness expensive. Loaded by the agent whenever a rule needs a home.

`skills/kickoff` — how a task is planned before code: exploring before asking,
the questionnaire rules, a decisions table, a plan in the chat's language,
approval before code; a small change takes a short plan in chat instead.
Loaded when a task needs a plan.

## Reference

Read one at a time, not as a whole: `questions.md` (the twelve asked in phase 1),
`layout.md` (target file tree, gitignore, and the two traps that cost a rewrite),
`templates.md` (the index of the skeletons in `templates/`), `project-profile.md` (the file shared plugins read),
`checklist.md` (the final check), `change-size.md` (what `change_size.py`
measures and prints), `harness-behind.md` (the reminder hook and the audit's
delta), `scaffold/<stack>.md` (one recipe per stack:
the generator's options and traps for `new`, what the harness keeps for
`setup`).
