---
description: Set up a repository's agent harness — inventory, questions, plan, then create AGENTS.md, skills, commands, hooks, MCP and docs.
argument-hint: '[<chat language>] [<brief>]'
---

# /work-bootstrap:setup

Create the agent harness for this repository. Stack-agnostic.

**Writes files.** Nothing is created before the plan is approved, and nothing is
committed — apart from rewording the first commit, on a yes (step 4).

**Arguments** — a chat language first, then the brief `/work-bootstrap:new`
hands over on the lines below: the project's description and the stack
decided there. A language given here is this session's: the first message
names it, and the session keeps to it whatever the user's `language` setting
says, and answers the chat part of Q8. The brief answers Q1, and the stack
decisions the generator did not take go into the plan as decided — none of
them is asked again.

## Steps

The order is fixed. Steps are not reordered or skipped.

1. **Inventory the repository.** Everything visible from code, config and git
   history is **not** a question. What exists already: `AGENTS.md`, `.claude/`,
   other agents' config. The stack and its quality commands, from the manifest
   files. Branches, remotes, commit style, git hooks. Documentation and local
   notes. Integrations: MCP examples, environment templates.

   Decide the mode from what you found: no manifest and nothing but tool
   configuration → offer `/work-bootstrap:new`, which creates the project
   first, as a code block; nothing or fragments → set up — an `AGENTS.md` or
   `CLAUDE.md` that holds only a generator's block is a fragment; a harness
   already there → say so and offer `/work-bootstrap:audit` instead, as a code
   block. A stack with a recipe in
   `${CLAUDE_PLUGIN_ROOT}/reference/scaffold/` — read its "For the harness"
   section.

2. **Ask what the code cannot answer.** One or two batches, never one question
   per turn, every question with an explicit default. The list is in
   `${CLAUDE_PLUGIN_ROOT}/reference/questions.md` — twelve of them, and the
   most valuable is "what has already gone wrong here", because without it the
   hook set comes out speculative. Before Q6, read the facts its branch
   deletion question carries — the platform's setting, the default and the
   protected branches, the version on GitLab — read only. Wait for the
   answers.

3. **Show the plan**: which files will be created, which changed, which left
   alone — in the chat's language, as the `kickoff` skill says. Wait for
   confirmation.

4. **Create.** Layout and the two traps that cost a rewrite:
   `${CLAUDE_PLUGIN_ROOT}/reference/layout.md`. Skeletons: the
   index `${CLAUDE_PLUGIN_ROOT}/reference/templates.md`, then the file under
   `templates/` it names for each file created, read when that file is
   written. Which layer each rule
   belongs on: the `layers` skill. A review command comes with
   `${CLAUDE_PLUGIN_ROOT}/templates/review-target/review_target.py`, and,
   unless Q3 chose `full gate: ci`, a commit, review, sync or merge command
   with `${CLAUDE_PLUGIN_ROOT}/templates/gate-record/gate_record.py`, each copied
   unchanged into the project's scripts folder — a project command cannot
   reach the plugin's own files.
   `full gate: ci` with no pipeline yet: the job from
   `${CLAUDE_PLUGIN_ROOT}/reference/templates/pipeline.md`, after its probe
   job — a push, so on the developer's word.

   Order: `AGENTS.md` first — everything else references it — then `CLAUDE.md`,
   the profile, skills, commands, agents, hooks, MCP, docs —
   `docs/local/README.md` and the efficiency journal among them. In a team
   repository the harness's owner from Q6 goes into §6 and `CODEOWNERS`, by
   `${CLAUDE_PLUGIN_ROOT}/reference/templates/files.md`.

   The profile gets a `## Harness` section whose `Baseline:` is the id of the
   last entry in `${CLAUDE_PLUGIN_ROOT}/CHANGES.md`: the harness was built
   to the method as it stands, and `/work-bootstrap:audit` later checks only
   what changed after it. When Q10 pinned a release, it is the last entry at
   that tag instead —
   `curl -fsSL https://raw.githubusercontent.com/maximlukyanovich/work-agent-tools/<tag>/plugins/work-bootstrap/CHANGES.md`:
   a pinned clone installs the plugin from the tag, and its `SessionStart`
   hook reports a later id as unknown on every start, which no update cures.
   The section's `Command prefix:` is Q12's answer, and the commands are named by it.

   The chat language is the developer's: `AGENTS.md` and the profile do not
   name it. When Q8's chat language is not the `language` in
   `~/.claude/settings.json`, it goes into `.claude/settings.local.json` as
   `"language": "<language>"`: a project's settings outrank the user's, the
   local file is this developer's alone, and the key applies from the next
   session (probed on Claude Code 2.1.332). A line in `AGENTS.md` does not
   win over the user's setting.

   The plugin set goes where Q10 put it:
   `claude plugin install <plugin>@mluk-work-agent-tools --scope project` — or
   `local` — for each, from the repository root; the same file declares each
   marketplace the set names in `extraKnownMarketplaces` —
   `mluk-work-agent-tools` with `autoUpdate` — or a fresh clone has nowhere to
   install from and no update arrives on its own (`${CLAUDE_PLUGIN_ROOT}/reference/templates/onboarding.md`). When Q10 pinned a release,
   its `source` carries `"ref": "<tag>"` beside `repo`, `autoUpdate` kept: the
   latest tag, the name after `refs/tags/` in the first line of
   `git ls-remote --tags --refs --sort=-v:refname https://github.com/maximlukyanovich/work-agent-tools 'v*'`.
   The pin holds only on a machine whose user settings do not declare the
   marketplace: when `~/.claude/settings.json` has a `mluk-work-agent-tools`
   entry under `extraKnownMarketplaces`, the report says to delete it — the
   project's settings declare it now. The installs above came from the
   catalogue this machine already knows; the next session start here fetches it
   from the tag, and `autoUpdate` moves the installs there — or
   `claude plugin update <plugin>@mluk-work-agent-tools --scope <scope>` right
   after that start — the report says so. When Q7 settled a format the
   repository's only commit does not follow, and that commit is not pushed,
   offer to reword it: `git commit --amend --only -m "<message>"`, on a yes.

5. **Run the final check** from `${CLAUDE_PLUGIN_ROOT}/reference/checklist.md`
   and report what is green and what is not.

6. **Report**: created, changed, deliberately left out and why, still open.
   End with the next step as a block: `/reload-skills` — the session started
   before these directories existed — then the project's commit command, in
   this same session, since the message needs its context; then
   `/work-bootstrap:handoff`.

## Hard rules

- **Never invent a missing requirement.** No tracker, stack, branch scheme or
  documentation language — ask. A placeholder is tolerable only while a question
  is open and only if it is listed in the report.
- **Never carry another project's domain over.** Examples in skills and commands
  are written for this project.
- **No empty placeholder directories and no stub READMEs.** A directory appears
  with its first real file.
- **Nothing is committed, pushed or opened as a PR.** Not without an explicit
  instruction on the current turn.
- **One fact, one place.** Before writing a rule, check it does not already live
  in another file. If it does, link to it.
- **A missing layer is a decision, not an oversight** — recorded in `AGENTS.md`
  with its reason and the conditions that would add it later.
