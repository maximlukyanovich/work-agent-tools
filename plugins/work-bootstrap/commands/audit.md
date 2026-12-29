---
description: Audit an existing agent harness against the layer model and report what drifted, in priority order; read the project's efficiency journal and, on a yes, audit the test suite by risk.
argument-hint: '[full]'
---

# /work-bootstrap:audit

The harness exists; the job is to find the gaps, not to rewrite it.
**Read-only** until a change is approved, and then one group at a time.

## Delta or full

**By default, only what changed in the method.** The baseline is the line
`Baseline: <id>` in `.claude/project-profile.md`, section `## Harness`; the
entries after it come from
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/harness_behind.py" --entries`
(`${CLAUDE_PLUGIN_ROOT}/reference/harness-behind.md`), whole —
`CHANGES.md` itself is not read. Check each one's `Check:` against the
project — nothing else. The report is
one row per entry: the entry, its state in this project, the proposed action;
an entry whose `Applies to:` does not fit is reported as not applicable.
A `Check:` that names a template is read in the one file the index
`${CLAUDE_PLUGIN_ROOT}/reference/templates.md` gives for it.
An entry whose `Supersedes:` names an earlier one replaces the part it
names: when the delta holds both, that part is checked against the later
entry alone, and a project already past the earlier one applies the later
as a change of its own.

- **No baseline**: the project predates the mechanism — say so and run the
  full audit, which ends by setting one. `Baseline: off` means the project
  opted out of the reminder; the audit still runs when asked, and offers to
  set a real baseline at the end.
- **Baseline not in `CHANGES.md`**: the installed plugin is older than the
  one that set it — say so; run nothing until the plugin is updated.
- **`0 newer entries`** speaks of the installed plugin alone, so it is a
  result only once that plugin is known current. A `source` with a `ref`
  stays on its tag: nothing is compared, and only a `full` audit's §13
  reports a newer one. Otherwise
  compare the `version` in `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`
  with `main`'s —
  `curl -fsS https://raw.githubusercontent.com/maximlukyanovich/work-agent-tools/main/plugins/work-bootstrap/.claude-plugin/plugin.json`.
  Older: there is no result, and an entry seen in `main` is not judged. Print
  `claude plugin marketplace update mluk-work-agent-tools` and
  `claude plugin update work-bootstrap@mluk-work-agent-tools --scope <scope>`
  as a block, then this audit in a new session. No answer from `main`: say
  the delta is unconfirmed.
- **`full`**: every check below, then the baseline.

**The efficiency journal is read in either mode** — section 14 below.

**Moving the baseline is the last step, and it is asked.** Once each entry is
applied, declined with a recorded reason, or not applicable, offer to set
`Baseline:` to the last entry of the delta; an entry seen elsewhere — in
`main`, in a release's notes — moves nothing. Not applicable is the result
of the check, never of the topic: a `What:` naming several changes has each
one checked. A declined entry stays declined: its reason
goes into the project's own docs, not into the baseline, so the next delta
does not raise it again.

## What to check

1. **Document against code.** Do the commands named in `AGENTS.md` exist in the
   manifest? Does the described architecture match the tree? Are the enforcement
   mechanisms it names actually wired up? **Prose that contradicts the code is
   stale prose, and it is worse than no prose** — it looks like a source of truth
   without being one.
   Does `AGENTS.md` or the profile name a chat language — a line in §4, a
   `conversation` key? It is the developer's, not the project's: one other
   than their `language` setting lives in `.claude/settings.local.json`, by
   `setup`. Such a line is a finding; on a yes its language goes into that
   file first, when it is not the running developer's `language`, then the
   line is removed. In a team repository the commit that removes it tells
   the other developers to keep the language their own way — their
   `language` or their own `.claude/settings.local.json`.

2. **Duplication.** The same rule in `AGENTS.md`, `CLAUDE.md` and a skill —
   collapse to one place plus links.

3. **A rule on the wrong layer.** A paragraph of prose about something a linter
   rule expresses — move it down. A hook that needs contextual judgement — move
   it up into a skill.

4. **Dead artefacts.** Commands and skills nobody uses, hooks with steady false
   positives, links to files that no longer exist.

5. **A review without memory.** Does the review command keep a pass ledger,
   compare against the last reviewed head, and tag what it finds against the
   previous passes? Without one, every pass starts cold, re-ranks deferred
   items and critiques the previous pass's fixes, and the finding count grows
   while the code does not change. Does a merging command read that ledger?
   Does a finding whose mechanism a ledger already holds end the report with
   a proposal to move it upstream?
   Does the commit command hand over after every commit — mid-task the next
   slice, after a task's last commit the review command with its range — from the last reviewed head after the first pass
   — or is the review left to someone's memory? Does a delta pass count, not
   list, the missed minors and nits in lines it does not change, mark a
   cheap and real one `fix-now`, and give every other one its place — a
   techdebt row, local when the project has no file, or
   `deferred (accepted: …)` — so none is `open` at the
   merge?
   And the other half: when findings are fixed — usually in the working
   session, from a pasted report — does a rule in `AGENTS.md` load the testing
   skill first, and does that skill carry the round — a budget that limits
   added measures, not fixes; the narrow fix; proof by risk; every state the
   fix touches, with a transition table before any edit to state — rows for
   the frame closed, reopened or remounted while a call is in flight among
   them; one read of the round's diff, what its text names found in the
   tree; the techdebt rows written with the
   fixes — and a proof table the commit command shows? Without it, each
   pass's fixes become the next pass's `major`s, or a round on a small task
   takes hours. Does the review end with the next step — the fix-round
   prompt that names the ledger, a ready verdict included while `fix-now`
   ids or techdebt rows are left, the merge command only without them —
   through `/work-bootstrap:handoff`, rather than a report to paste back?
   Does the testing skill hold proof by risk whole — the costly break where
   nobody looks with its condition, what a test asserts, a check through an
   imitation recorded as one, a guard over a class of entries walking the
   registry, which existing tests stay, tests of code conventions — and does the review's `test` lens grade
   by it, a removed guard and a false claim of coverage `major`?
   Does the rubric ask the four questions — pairs that must agree, a new
   path doing all the old one did, empty against unset and a repeat, a
   failed write that is not idempotent among it, new text true in every
   outcome? Does it read a neighbouring repository's
   contract at its remote head — the remote whose URL names it, fetched with
   `--prune`, its base branch unless the task names another, a failed fetch
   named stale — and name the commit? Does it read every diff by three
   angles — each hunk and its function, what a removed line held and where
   it is restored, the callers and callees of a changed function?
   After a round of fixes, does the commit command append a `## Fix round`
   line to the ledger, naming the commit the round went into — a round that
   changed nothing too, on a clean tree, naming none — does the
   reconcile make an id `fixed` only when
   angles B and C over the fix's lines find nothing — `open` and
   `fix-critique` otherwise, no new id — and does the handoff keep the ids a
   round left and those `disputed` out of a fix prompt until the developer's
   word on them? Does a pass short of ready, with `escalated` plus
   `fix-critique` over half its findings but `nit`, two passes running, end
   its header `· next: full`, and a ready one never?
   Does a ready verdict read the plan and the task's notes before the merge
   command, and print "continue the task" while work is left? Does the
   review command say that no new work lands on a branch while its fix round
   is open, and does the commit command hand over the review alone, leaving
   what follows to the review?
   Does the review command take its target from the project's copy of
   `${CLAUDE_PLUGIN_ROOT}/templates/review-target/review_target.py` —
   `diff` against the template shows nothing, the version line included —
   rather than from prose?
   Do review groups go to `.claude/agents/review-group.md` with
   `model: inherit` — not pinned to a cheaper model — with `model=` to
   override it and refutation left to the session?

6. **Where the gate runs.** Does the commit command run the targeted checks
   of the changed paths, with the full gate only for a path no row covers,
   which `full gate: ci` leaves to the pipeline? With `full gate: ci` in the
   profile — `local` without the key — does the pipeline really run the full
   gate on every merge request — if not, a finding with a question, never an
   edit? With `ci` nothing reads the gate's record: a project needs neither
   the script nor a `record` line, and one left in place is no finding.
   On GitLab, does the gate job keep off the deploys — merge request
   pipelines only, and on a runner shared with them a disk threshold before anything
   installs (`reference/templates/pipeline.md`) — and does
   `only_allow_merge_if_pipeline_succeeds` read true? A mismatch is a finding
   with a question, never an edit.
   Does the merge command wait by `reference/templates/merge.md`, "Waiting
   for CI" — the status from the merge request, on GitLab only a
   `merge_request_event` pipeline of the pushed head (`push` for a gate in
   branch pipelines), bounded in time, its
   errors visible, only `success` green — and does the review read its head
   the same way?
   With `local`: do the review and the push run the full gate once per
   branch, skipping it when `gate_record.py check` says so; does a merge
   count the paths it brought; where the project has a sync command, does a
   sync the rule sends to the full gate record it; does a run red by timeouts
   alone on a busy machine count as green only once its failing files pass
   alone and nothing is left unrun; is
   `scripts/gate_record.py` the project's copy of
   `${CLAUDE_PLUGIN_ROOT}/templates/gate-record/gate_record.py` — `diff`
   against the template shows nothing, the version line included?
   In either mode, does a command that runs a check read its exit code
   first, and a red output whole or from its end back to the cause —
   `head` and `tail` only on a green run?
   In either mode, does the profile list its `hub files` — a missing list
   asked as Q3 asks it — and
   does a change to one run the tests of its areas rather than `related`?
   Does every path class have a targeted row
   whose command narrows and runs every part of the gate that reads its
   paths, the formatter included? On one file of each row, ask the formatter
   (`prettier --file-info`: not ignored, a parser) and the linter (ESLint
   run on the file warns "File ignored" when it skips it); a file the gate
   reads that its row does not check, a `none` row included, is a finding.
   Does every gate tool whose files reach `.claude/worktrees/` or
   `docs/local/` past `.gitignore` ignore them
   (`${CLAUDE_PLUGIN_ROOT}/reference/layout.md`, after `.gitignore`)? A tool
   whose own `include` stays outside them needs no line.
   Does a gate of several parts skip a part whose
   content is unchanged — content being everything its tool reads, imports
   and disk reads included? Does every path a part excludes name its probe
   in a comment beside the rule — a command such as `tsc --listFilesOnly`
   or a search for imports and disk reads — rather than lean on the tool's
   `include`? Does a fix to a commit not yet pushed go into that
   commit, does a round of review fixes go by the last commit — into an
   unpushed `HEAD` when it belongs wholly to what `HEAD` introduced,
   otherwise into one fix commit that later rounds amend — and does the
   review command read a head rewritten that way as
   `git diff <last head> HEAD`? Is a git hook running the whole gate —
   minutes per push, soon bypassed? Does lint-staged run the formatter after
   the linter's fixes? The wrong order leaves linter edits unformatted while
   the hook passes. Does the commit command compare the index with its
   proposed list right before committing? A commit the `commit-msg` hook
   refused keeps its paths staged, and without the check the next commit
   carries them in. Do commit, review and merge take a target — a branch or
   a worktree path — and run their git calls and the gate in that tree?
   Does every command end with its next step as a block ready to paste, and
   does a stop that sends to another command print that command as one? A
   command that only reports into a task under way may end without one. Is a
   block for work in a worktree a command with its target or a prompt that
   enters the tree and says to leave before writing to the main tree, then
   enter again, never `cd <tree> && claude`? Does `AGENTS.md` §6 carry the
   line on a prompt offered to the developer, with a worktree prompt's
   entering, leaving and entering again, and the line on a question about a
   decision? Where the formatter formats Markdown, does a wide table of the
   harness have `<!-- prettier-ignore -->` above it, and does §4 name the
   rule? In a team repository — more than one author in
   `git log --format=%an`, or §6 says so — does §6 name the
   harness's owner, how a rule there changes and that the agent names a rule
   it added in the task's summary, and does `CODEOWNERS`
   give the owner those paths where the platform enforces it? No owner named
   is a finding with a question, never an edit.

7. **Gaps.** Layers from the model that are absent. Absence is allowed — but it
   must be deliberate and written down, with the conditions that would fill it.

8. **A merge that ends in silence.** Does every command that merges offer a
   plan document tracked in git, unless the rows the merge moves already
   hold their new statuses and no setting set by hand is open, its status edit before the push — the status the row holds
   once merged, a row the work unblocked moved with it, the open settings set
   by hand asked about — and the
   closing steps afterwards — result comment, worklog, the status of a plan
   kept outside git and the settings set by hand that plan holds open, branch deletion, anything raised for another team? Does it delete the remote branch as
   the profile's `delete branch` says (`ask` without the key), and does the
   platform's setting agree — `delete_branch_on_merge` on GitHub,
   `remove_source_branch_after_merge` on GitLab, read only — and below
   GitLab 18.10 (`glab api version`) the setting reaches only a merge
   request opened in the web UI, not one from `glab mr create`? A mismatch, or a
   branch of the chain the setting would delete, is a finding with a
   question to the user, never an edit. A command that merges and stops is how
   issues end up delivered but undocumented and untracked, and the gap is
   invisible precisely because the code shipped.
   Does a command that opens a merge request show its title and description
   in the chat as a code block before the confirmation of the push?
   The mirror check: does the command that starts a task offer the opening
   steps — the in-progress transition, the assignee, the parent's status —
   when a tracker is reachable, hold the issue's description against its
   sources and draft an update in the plan, posted on a yes before the
   first code, load `kickoff` before it asks and the
   testing skill before it writes the plan — and does its plan carry the
   state table, with the testing skill's state lists among its rows, the
   framework pointers and the structural line, and name every skill it
   loaded and the ones its first production edit will load? Does its answer name the
   change's level on its first line — small, normal, critical — by the
   surface of behaviour, a new isolated module with its wiring small, with
   a short plan and a yes for a small change, and does the review recommend a fresh
   session except for a small change, stopping on a critical one in the
   session that edited it? Does it
   take a `worktree` argument and offer one when a live `git status` finds
   the tree busy — does its setup generate the ignored framework types, give
   the dev server and the end-to-end run their own port and a Compose stack
   its own `COMPOSE_PROJECT_NAME` in the `.env` Compose reads, not a
   service's `env_file:` — each in a file copied into the tree rather than
   linked — and does the merge's closing step remove the worktree?

9. **Secret hygiene.** Are the generated MCP config and the environment file
   ignored? Did a token leak into a committed file, or into history?

10. **Cross-agent availability.** Do the rules live in `AGENTS.md` rather than only
   in a vendor file? Are the skill symlinks present and unbroken, and pointing the
   right way?

11. **Design fidelity.** With a design source: does the component skill extend
    the scale for an off-scale value instead of snapping, forbid inventing
    what the design does not draw (the plan asking what it does with a
    long, missing or unknown value of outside data), require every interactive state and the
    design's global CSS to be carried over from the source, require a visible
    state wherever something loads, require a layout for real content (long
    names, empty and long lists, narrow widths), and ask for a deviation
    table in the task report? Does the project's own component skill still
    say to snap — a rule an older template left behind? Is there a layout-measuring script, run in the task's browser
    check and in the review command's `layout` mode — and does a measurement
    through the browser check `window.devicePixelRatio` is 1 first, stopping
    when it is not?

12. **A server's first install.** Does `pnpm install --frozen-lockfile` pass
    on a fresh checkout — not in the developer's tree, where a dependency
    already built fails one install over a build script missing from
    `allowBuilds` and passes the next — and does the type-check pass there,
    where no generated types exist yet? Does no text of the project say that
    only a clean install fails, and does the `pnpm-workspace.yaml` header ask
    for a fresh-checkout proof when CI runs no clean install on a merge
    request? Once the project is deployed, does the root README's Deployment
    section name the production commands, the pinned versions and every
    variable the build and the start need — and does a fresh checkout without
    an env file agree?

13. **A fresh clone gets its plugins.** Does the settings file declare
    every marketplace `enabledPlugins` names, the library's with `autoUpdate`?
    When its `source` pins a `ref`: does it name an existing tag, and is a
    newer one out — the first line of
    `git ls-remote --tags --refs --sort=-v:refname https://github.com/maximlukyanovich/work-agent-tools 'v*'`?
    A newer tag is reported with its release, never moved here — moving is the
    project's own reviewed change. And does `~/.claude/settings.json` declare
    `mluk-work-agent-tools` too? That declaration wins, so the pin does not
    hold on this machine — report it with the entry to delete. A source without
    `ref` follows `main`: the delta that brings `library-pin` asks Q10's
    release question once, and following `main` changes nothing. A project that
    pins moves its baseline to the last entry at that tag, as `setup` does, not
    past it. Does the onboarding command install the declared plugins the
    checkout lacks — at local scope, on a yes, leaving one turned off here
    alone and never adding a marketplace by hand — print `AGENTS.md` §2's
    commands as blocks, and list the plugins' commands from their files rather
    than from the session's list?

14. **The efficiency journal.** Do `docs/local/efficiency-remarks.md` and its
    line in `AGENTS.md` §6 exist? Then read the rows not yet marked analysed
    and group them by cause:
    - a cause in this project — a rule, a skill, a command, a hook, a profile
      key, a check that does not narrow — is a finding of this audit, with
      its edit;
    - a cause in a library plugin goes into **one** issue draft for that
      library's repository (its `plugin.json` `repository`), the whole
      audit's worth: the mechanism and the proposed change, with no project
      or company name, issue key, path or quote — the library's issues are
      public. The draft is shown verbatim and filed with `gh issue create`
      only on an explicit yes; without `gh`, the draft and the repository's
      new-issue link are printed. When the session's instructions name
      another route for library proposals, the draft goes there instead.

    The analysed rows get the audit's date in their last column.

15. **Tests by risk.** Asked as a step of its own, with its price — it reads
    every test and spends a second reviewer, so the question names the
    suite's size and an estimate. On a yes, against the project's testing
    skill (`${CLAUDE_PLUGIN_ROOT}/reference/templates/testing-skill.md`):
    - **Every test sorted** A — proves nothing; B — its break shows in the
      live check of a change; C — it breaks silently or somewhere else. A and
      B go on the removal list. A second, independent reviewer — a subagent
      that never receives the first pass's sorting — goes over that list
      with one question per test: would whoever makes the change see this
      break? Observed on a live project: the second pass found mistakes of
      the first.
    - **What a test costs to keep** — the git history of each test file
      (`git log --follow --oneline`): a test edited along with its code in
      most commits is the expensive one.
    - **What the suite costs to run** — a test class inheriting a working
      `TestCase` that reruns its parent's tests, a slow password hasher left
      on in tests. Observed: these alone took a backend suite from 84 s to
      39 s.
    - **Gaps** — code in a risk class with no test is the report's first
      level, the rest the second.
    - **A defect found** becomes its own task — in the tracker or the
      roadmap — not an edit inside the audit.
    - **A researcher's claim** — "these tests send paid requests" — is proven
      by a run (a spy, a counter) before it enters the plan. Observed: one
      such claim was refuted by a spy that counted zero requests.

16. **Command names.** Is every file in `.claude/commands/` named
    `<prefix>-<verb>` with the profile's `Command prefix`
    (`${CLAUDE_PLUGIN_ROOT}/reference/layout.md` → Command names)? A project
    without the line is asked Q12 (`${CLAUDE_PLUGIN_ROOT}/reference/questions.md`),
    its options in that order, `my` the recommended one — a prefix is
    recommended, not required:
    `none` with its reason is a decline. With `none`, each name is checked
    against the page that rule names; a name on it is a defect — the
    project's command hides the built-in — and its rename is proposed. A
    command that reads its first argument at index one is a defect too
    (`${CLAUDE_PLUGIN_ROOT}/reference/templates/command.md` → Arguments
    count from zero).

## Report

A table: finding → what goes wrong if it stays → layer → severity → proposed
action. The second column is what earns a row: someone acts wrongly or spends
an extra cycle. A difference with no such answer — "nothing serious", a spare
line — is cosmetic: named in one line under the table, no action proposed. The delta keeps its row per entry
whatever the answer: the baseline moves on them. What the developer
must decide is asked with the questionnaire tool, never as a list in the
report's text: load the `work-bootstrap:kickoff` skill first — its
questionnaire rules apply, a closing "anything to add?" included. Apply
changes after confirmation, one group at a time, never all at once.

End with the next step as a block: changes applied — `/reload-skills` when a
command or skill changed, the project's commit command in this same session,
then `/work-bootstrap:handoff`; the report alone — the instruction that
applies the proposed changes.

## Hard rules

- **Read-only by default.** Findings first, edits after approval.
- **Do not rewrite a working harness to match a template.** A deliberate
  deviation is a finding only if it is undocumented.
- **Deleting an artefact is proposed, never done silently** — a command that
  looks unused may be someone's weekly ritual.
