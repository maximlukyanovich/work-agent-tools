# Harness changes

What `work-bootstrap` changed in the method that an already set-up project
should carry over. Read by `/work-bootstrap:audit` — which checks only the
entries after the project's baseline — and by the `SessionStart` hook, which
says when a project is behind.

**Only changes a project acts on.** A skill or command that runs from this
plugin reaches every project when the plugin updates and has no entry here;
neither does a rewording. An entry exists when a project's own files — its
`AGENTS.md`, commands, skills, hooks — need an edit to match.

**Append-only.** New entries go at the end; an entry is never rewritten or
removed, because a project's baseline names it. The id after the date is
unique and is what a baseline records.

Each entry:

- `What:` the change, in one or two sentences, as a project would apply it;
- `Check:` the checklist item or audit section that verifies it;
- `Applies to:` which projects — an entry that does not apply is skipped, and
  the baseline still moves past it;
- `Supersedes:` optional — the id of an earlier entry and the part this one
  replaces, or several such pairs separated by `;`. The earlier entry stays
  as it is; the audit checks that part against the later one.

## 2026-09-30 · closing-steps

What: every command that merges ends with one question offering the result
comment, the worklog, branch deletion and anything raised for another team,
carrying the current state; it merges without deleting the branch.
Check: checklist — "Any command that merges ends by offering the closing
steps"; audit §8.
Applies to: projects with a merging command.

## 2026-09-30 · review-ledger

What: the review command keeps a pass ledger in the personal space, reviews
the delta since the last reviewed head, runs blind before reconciling, tags
findings, recommends a fresh session; the merging command reads the ledger.
Check: checklist — "A review command, if there is one, keeps a pass ledger";
audit §5.
Applies to: projects with a review command.

## 2026-10-01 · gate-out-of-hooks

What: no git hook runs the whole gate; the commit and push commands run it,
the push skipping a tree already validated; lint-staged runs the formatter
after the linter's fixes.
Check: checklist — "Deterministic layer"; audit §6.
Applies to: every project.

## 2026-10-01 · opening-steps

What: the task-start command (`/task` or its equivalent) asks once, carrying
the current state, about the in-progress transition, the assignee and the
parent's status when a tracker is reachable; it loads `kickoff` before its
first question and, once the plan is approved, the project's placement,
component and testing skills before the first production edit.
Check: checklist — "The command that starts a task, when a tracker is
reachable, offers the opening steps"; audit §8, the mirror check.
Applies to: projects with a task-start command.

## 2026-10-01 · review-fix-proof

What: `AGENTS.md` says to load the testing skill before fixing review
findings, and that skill asks for a reverted-fix test per finding, every state
the fix touches, and a finding → test table before the commit.
Check: checklist — "Fixing review findings is a rule in `AGENTS.md`"; audit §5.
Applies to: every project; the testing skill's name is the project's own.

## 2026-10-03 · question-waiting-list

What: the task-start command names the issue's open questions from the
waiting list (`docs/local/questions.md`, `work-jira` `issues` skill) in its
opening-steps message; the merge command's closing step puts a newly posted
question on that list and closes one the merge answers.
Check: checklist — the opening-steps and closing-steps items; audit §8.
Applies to: projects that use `work-jira`.

## 2026-10-03 · design-fidelity

What: projects that implement a design add to their component skill — an
off-scale value becomes a new token (no silent snap) and goes to the designer;
nothing undrawn is invented; the task report lists deviations from the screen.
A layout-measuring script runs in the task's browser check, and the review
command gains a `layout` mode that runs it.
Check: checklist — "With a design source"; audit §11.
Applies to: projects with a design source.

## 2026-10-06 · stale-cache-state

What: the testing skill's list of a query's states gains success that may be
out of date — while a refetch is in flight, and while the cache still counts
as fresh by its stale time, so nothing is read again on mount. A fix that
closed only the first was followed by the second in the next review.
Check: checklist — "Fixing review findings is a rule in `AGENTS.md`", the
testing skill it points to; audit §5.
Applies to: projects whose data layer caches query results.

## 2026-10-06 · processed-answer-ack

What: the profile's `## Tracker` records how an answer the agent has acted on
is acknowledged — a fixed reaction (✅ offered) or asking each time whether to
react or to reply. The developer sets the reaction by hand: an API token cannot.
Check: checklist — "With Jira, the profile's `## Tracker` says how a processed
answer is acknowledged"; audit §7.
Applies to: projects that use `work-jira` with Jira.

## 2026-10-07 · clean-install-deploy

What: with pnpm 11, `AGENTS.md` §2 says a new dependency with a build script
needs an `allowBuilds` entry, and the `pnpm-workspace.yaml` header says to
prove it with a frozen install on a fresh checkout — a warm `node_modules`
hid a missing entry until the server's install failed. Once the project is
deployed, the root README gains a Deployment section: production commands,
pinned versions, and every variable the build and the start need.
Check: checklist — "A fresh checkout installs", "Once deployed anywhere";
audit §12.
Applies to: projects on pnpm 11; the README part, deployed projects.

## 2026-10-07 · review-handover

What: the commit command, after a task's last commit or a round of review
fixes, ends its report with the review command ready to paste into a fresh
session — the range `<base>..<head>`, what to skip, one code block per branch.
Check: checklist — "The commit command … ends its report with the review
command"; audit §5.
Applies to: projects with a commit command and a review command.

## 2026-10-08 · real-content-layout

What: a project with a design source adds to its component skill — lay out for
real content rather than the mock's (clamp what can grow with the full text
reachable, wrap what must wrap, check narrow widths), and name that work in
the result comment as work the design did not contain. Remove any leftover
"snap to the nearest token" wording.
Check: checklist — "With a design source"; audit §11.
Applies to: projects with a design source.

## 2026-10-09 · states-from-source

What: a project with a design source adds to its component skill — every
interactive state (hover, focus, pressed, selected, disabled, invalid, open,
loading) and every rule of the design's global stylesheet is read from the
source each time a component is built or changed and carried over as written;
nothing is filled in from memory, from the underlying library's defaults or
from a similar component.
Check: checklist — "With a design source"; audit §11.
Applies to: projects with a design source.

## 2026-10-09 · loading-states

What: a project with a design source adds to its component skill — wherever
something loads, decide what is on screen until it arrives; when the design
is silent, ask the designer and use a placeholder from existing primitives,
named in the task report, never a blank area.
Check: checklist — "With a design source"; audit §11.
Applies to: projects with a design source.

## 2026-10-09 · task-worktree

What: the command that starts a task takes an optional `worktree` argument
and, from a live `git status`, offers one when the tree is busy — a folder
beside the repository, with the ignored files the work reads linked in; the
command that merges offers `git worktree remove` with the branch deletion.
Check: checklist — "The command that starts a task takes an optional
`worktree` argument"; audit §8.
Applies to: every project with a command that starts a task.

## 2026-10-12 · sources-first

What: a project with a design source replaces "the screen wins over a
component source" in its design-source document: the design's guide,
component sources and tokens take precedence; a screen that disagrees is
escalated to the developer with the likely reading (a screen updated without
its sources usually means the screen is final); decisions go to the register
and the designer gets the gaps in one comment asking to update the sources.
Check: checklist — "With a design source"; audit §11.
Applies to: projects with a design source.

## 2026-10-12 · review-report-block

What: the review command's report opens with the same block on every pass,
zeros included — target and range, the trajectory, a blocker / major / minor
/ nit table, and the verdict that follows from it — then the findings.
Check: checklist — the review command item; audit §5.
Applies to: projects with a review command that keeps a pass ledger.

## 2026-10-12 · commit-index-check

What: the commit command, right before `git commit`, compares
`git diff --cached --name-only` with the paths it proposed and stops on a
difference; after a commit the `commit-msg` hook refused, it commits the same
index again with the message fixed instead of staging the next group on top.
Check: checklist — "The commit command compares the staged paths"; audit §6.
Applies to: every project with a commit command.

## 2026-10-13 · command-target

What: the commands that commit, review and merge take an optional target — a
branch or a worktree path, recognised by shape — and run there from the main
workspace: git calls as `git -C <tree>`, the gate in that tree, shared
records such as the validated tree in its git directory. A branch checked out
nowhere is reviewed by its refs, with the gate reported as not run.
Check: checklist — "The commands that commit, review and merge take a
target"; audit §6.
Applies to: projects with a commit, review or merge command.

## 2026-10-13 · next-step-handoff

What: every command ends with its next step as a block ready to paste, one
per option; at a phase boundary — a task's last commit, a review, before and
after a merge — through `/work-bootstrap:handoff`, for a fresh session. The
review ends with the fix-round prompt naming the pass, the ids, the ledger,
the plan and the target, or with the merge command when it reads ready; the
merge ends with the start of the next task.
Check: checklist — "Every command ends with its next step"; audit §5, §6.
Applies to: every project with commands.

## 2026-10-13 · review-group-agent

What: review groups above the delegation threshold go to a project agent,
`.claude/agents/review-group.md` (`model: sonnet`, read-only tools, findings
only, no ledger and no verdict), and `.gitignore` un-ignores
`.claude/agents/`. The review command takes `model=<name>` and passes it as
the Agent call's model; the synthesis, the refutation of every blocker and
major, and the ledger stay with the session's model.
Check: checklist — "Review groups above the delegation threshold"; audit §5.
Applies to: projects with a review command that delegates file groups.

## 2026-10-13 · plan-state-table

What: the task command's plan carries the three sections the `kickoff` skill
names — a state table (state × event → expected → test) for work that
changes state, the framework behaviour it rests on with file:line, one line
on the structural option. The testing skill asks for a transition table
before any edit to state, a fix or not, each row's test red with the edit
reverted; the commit command shows those rows before it asks.
Check: checklist — the task command item and "Fixing review findings";
audit §5, §8.
Applies to: every project with a task command or a testing skill.

## 2026-10-13 · worktree-typegen-port

What: the worktree setup in the command that starts a task runs the
framework's type generation when its generated types are ignored, and gives
the second dev server and the end-to-end run their own port — a runner that
reuses a running server otherwise tests the main tree's code.
Check: checklist — "The command that starts a task takes an optional
`worktree` argument"; audit §8.
Applies to: projects whose task command offers a worktree.

## 2026-10-13 · recurring-findings-upstream

What: the review command ends its report with one line proposing to move a
finding upstream — to the cheapest layer that would have caught it during the
work — when its mechanism is already in a ledger, this target's or another's;
the owner decides, the review applies nothing.
Check: checklist — "A review command, if there is one, keeps a pass ledger";
audit §5.
Applies to: projects with a review command.

## 2026-10-13 · generator-block

What: a block a generator owns in `AGENTS.md` or `CLAUDE.md` stays intact
between its markers, and the harness is written around it. Next.js writes
`nextjs-agent-rules`; removed, it is appended again by `next dev` run by an
agent, and the tree is dirty from then on.
Check: checklist — "A block a generator owns in `AGENTS.md` or `CLAUDE.md` is
intact"; audit §1.
Applies to: projects whose framework manages such a block — Next.js where
`node_modules/next/dist/server/lib/generate-agent-files.js` exists.

## 2026-10-13 · plugin-set

What: the `mluk-work-agent-tools` plugins a project uses are recorded in the
project — `enabledPlugins` in `.claude/settings.json`, or in
`settings.local.json` when the project's rules keep AI settings out of git —
through `claude plugin install <plugin>@mluk-work-agent-tools --scope project`
(or `local`). A plugin installed for one user only is missing for everyone
else; one installed at user scope loads into every project on that machine.
Check: checklist — "The plugin set is recorded where Q10 put it".
Applies to: projects that use any `mluk-work-agent-tools` plugin.

## 2026-10-13 · typegen-type-check

What: in a Next.js project whose code uses the generated route types —
`LayoutProps`, `PageProps`, `RouteContext` — the type-check script runs
`next typegen` before `tsc --noEmit`. Those types exist only after type
generation and `next-env.d.ts` is ignored, so `tsc` alone fails on a clean
checkout and in a fresh worktree.
Check: checklist — "A fresh checkout installs"; audit §12.
Applies to: Next.js projects that use the generated route types.

## 2026-10-14 · review-group-inherit-model

What: `.claude/agents/review-group.md` carries `model: inherit` instead of
`model: sonnet`, so review groups run on the model the developer chose for
the review session. The session's refutation removes false findings but
never recovers a missed one, and above the delegation threshold the groups
are where the diff is read. `model=<name>` still overrides it for one run.
Check: checklist — "Review groups above the delegation threshold"; audit §5.
Applies to: projects that carry `review-group-agent`.

## 2026-10-15 · ready-closes-range

What: a review that reads ready closes the range it read, not the task.
Before the merge command, the review command reads the plan and the task's
notes in the personal space; work the branch has not done yet makes the next
step "continue the task" — `Read <NEXT.md> and continue`, or the plan's next
step — and the merge waits. A review after the task's last commit goes to the
merge as before.
Check: checklist — "Every command ends with its next step"; audit §5.
Applies to: projects with a review command.

## 2026-10-15 · review-frozen-range

What: the review command says, next to "run it in a fresh session", that
while the branch's findings have a fix round open no new work lands on it —
the fixes, the repeat review, then the plan goes on. One tree, one writer.
Check: checklist — "A review command, if there is one, keeps a pass ledger";
audit §5.
Applies to: projects with a review command.

## 2026-10-15 · review-prints-what-follows

What: the commit command hands over the review command alone. The fix-round
prompt or the merge command is the review's to print at its end; a `NEXT.md`
written at the commit is for the step after the review and its fixes, and
says so.
Check: checklist — "The commit command, after a task's last commit"; audit §5.
Applies to: projects whose commit command hands the review over.

## 2026-10-15 · state-table-frame-events

What: the testing skill's transition table gives the frame around the state
its own rows — closed, opened again, asked to open while open, remounted —
each while a call is still in flight, saying where that call's outcome lands;
a reset by remount (a new `key`) discards it.
Check: checklist — "Fixing review findings"; audit §5.
Applies to: every project with a testing skill.

## 2026-10-15 · fold-unpushed-fixes

What: a fix to a commit no remote holds yet — a review finding, or a bug a
fix round brought in — goes into that commit (`--amend`, or `--fixup` and
`--autosquash`; a conflicting rebase is aborted and the fix is a new commit),
a pushed one takes a new commit; the commit command and the
commit conventions allow it, and the review command reads a head rewritten
that way as `git diff <last head> HEAD`.
Check: checklist — "A fix to a commit not yet pushed"; audit §6.
Applies to: projects with a commit command or commit conventions.

## 2026-10-15 · commit-skips-validated-gate

What: the commit command does not run the gate again when the session ran it
green after its last edit and the commit takes the whole diff; it names that
run and commits.
Check: checklist — "Deterministic layer"; audit §6.
Applies to: projects whose commit command runs the gate.

## 2026-10-17 · work-prefix

What: the plugins are `work-bootstrap`, `work-jira` and `work-estimation`,
from the `mluk-work-agent-tools` catalogue at
github.com/maximlukyanovich/work-agent-tools; a project names them and their
commands by these names.
Check: `.claude/settings.json` enables each plugin as
`<plugin>@mluk-work-agent-tools`; every plugin command the project's own files
name — `AGENTS.md`, commands, skills — starts with `/work-`.
Applies to: every project set up before 2026-10-17.

## 2026-10-18 · next-step-at-a-stop

What: a command that stops early and sends the developer to another command —
a dirty tree to the commit command, a missing docs update — also prints that
command as a code block ready to paste, with the target the work needs;
naming it inside a sentence is fine, the block is what the stop must not lack.
Check: checklist — "Every command ends with its next step"; audit §6.
Applies to: every project with its own commands.

## 2026-10-18 · onboarding-installs-plugins

What: the settings declare every marketplace `enabledPlugins` names, the
library's with `autoUpdate`, and the onboarding command installs the declared
plugins a checkout lacks — at local scope, on a yes, leaving one turned off
here alone and without adding a marketplace by hand — prints `AGENTS.md`
§2's commands as code blocks, and lists the plugins' commands from their
files, `help` included.
Check: checklist — "The plugin set is recorded" and "The onboarding command";
audit §13.
Applies to: every project with an onboarding command or enabled plugins.

## 2026-10-18 · worktree-compose-project

What: the command that starts a task in a worktree gives a Compose stack
there its own `COMPOSE_PROJECT_NAME` beside its port, so `up` in the
worktree does not recreate the main tree's containers. The name goes into
the `.env` beside the compose file (or the file `--env-file` names), which
Compose reads for its own variables — a service's `env_file:` does not set
it — and a file carrying the port or the name is copied into the tree, not
linked, since a value written through a link lands in the main tree's file.
Check: checklist — "The command that starts a task takes an optional
`worktree` argument"; audit §8.
Applies to: projects that run a Compose stack and start tasks in worktrees.

## 2026-10-21 · review-focus-leaves

What: the review command's rubric checks UI for an element that holds the
focus and leaves the page outside a modal's focus scope with nowhere named
for the focus to go, since the browser drops it to `<body>` — a `nit`,
`minor` only when a keyboard user loses their place in a flow under way. The
rule itself is written at planning time, as a row of `kickoff`'s state table.
Check: templates — the review command's rubric additions; audit §5.
Applies to: projects with a review command and a UI.

## 2026-10-21 · review-close-ready-range

What: when a review reads ready and stops because findings grew on a small
delta, and the growth is `missed` findings in code older than the delta, the
first option it offers is to close the range — one fix round on the open ids,
then a pass over that round's delta alone, listing minor and above — instead
of another full pass.
Check: templates — the review command's "Stop and ask"; audit §5.
Applies to: projects with a review command and a pass ledger.

## 2026-10-24 · gate-once-per-tree

What: between edits, in a commit and after a sync, the project's commands
run the targeted checks of the changed paths — a profile row per path class
whose command really narrows, tried once — and the full gate only for a path
no row covers; the review runs the full gate in the background on its head,
the merge command before the push, and every command skips a tree already
recorded green. A gate of several parts skips a part whose content is
unchanged since its last green run; timeouts under load are rerun alone
before the gate is called red.
Check: checklist — "Deterministic layer" and "The gate is fast"; audit §6.
Applies to: projects with a commit or review command.

## 2026-10-24 · review-delta-ready-ships

What: a delta pass of the review command writes out a `missed` finding in
lines the delta does not change only at `major` and above, and counts the
rest in its opening block and the ledger; a cheap and real minor or nit is
marked `fix-now`, and the other minors and nits do not hold the merge. A
ready verdict hands over the merge command first and, when there are
`fix-now` ids, the fix prompt for them second; closing a ready range offers
the same. After the first pass, the commit command hands over the review
from the last reviewed head, never `<base>..<head>`.
Check: checklist — the review command, the commit command handing the
review over, "Every command ends with its next step"; audit §5.
Applies to: projects with a review command and a pass ledger.

## 2026-10-24 · fix-commit-layout

What: the first round of review fixes is one new commit on top of the
series, and every later round goes into that fix commit while it is unpushed
— amended, or folded with `--fixup`; the series' own commits are not
rewritten for a review fix. Any other fix to an unpushed commit still goes
into the commit it corrects.
Check: checklist — "A fix to a commit not yet pushed"; audit §6.
Applies to: projects with a commit command or a commit-conventions skill.

## 2026-10-24 · fix-round-by-risk

What: the testing skill carries the fix round — a budget in proportion to
the findings that limits the measures added on top, never the fixes; the
narrow fix, a structural one asked first; proof by risk, a test for money,
data written or deleted, access, merges, what lets a confirmation through
and branching logic, a recorded live check for the rest, and a run on the
old code only for a test that may pass by coincidence; one read of the
round's diff for side effects. The review rubric follows: a missing test is
`major` only in a risk class. The fix prompt names the skill's fix round.
Check: checklist — "Fixing review findings is a rule in `AGENTS.md`"; audit
§5.
Applies to: projects with a testing skill or a review command.

## 2026-10-24 · next-step-nearest

What: a command's report and its first block name the same, nearest step: a
commit still to make is the commit command as a block, and the review
command comes only after the task's last commit. A finished slice ends with
blocks to commit, to continue after `/compact <focus>`, or to continue in a
fresh session.
Check: checklist — "Every command ends with its next step"; audit §6.
Applies to: every project with its own commands.

## 2026-10-24 · efficiency-journal

What: the project keeps `docs/local/efficiency-remarks.md`, and one line in
`AGENTS.md` §6 says that a remark from the developer about the agent's
speed, cost or quality of work goes there as a row in the same session. The
audit reads the rows in either mode: a project cause becomes a finding, a
library cause one depersonalised issue draft, filed only on an explicit yes.
Check: checklist — "`docs/README.md` and `docs/local/README.md` exist";
audit §14.
Applies to: every project.

## 2026-10-25 · proof-silent-break

What: the testing skill's proof by risk adds the class of breaks where
nobody looks — the request a page assembles, what lets a key, a tap or a
submit reach an action, a contract of shared code, a path the local check
cannot reach — under one condition: the break costs data, access, a merge or
a payment, or leaves the user stuck. It says what a test asserts (the
decision, not the look or a mock's answer), which existing tests an audit
removes and which stay, and that a test of a code convention is left to the
convention. The review's `test` lens grades by it: a missing test, a removed
or weakened guard and a document claiming coverage its test does not assert
are `major`; the same gap in untouched code is `minor` at most, for
techdebt; a test of the look is a `nit` to remove.
Check: checklist — "The testing skill proves by risk"; audit §5.
Applies to: projects with a testing skill or a review command.

## 2026-10-25 · test-audit-by-risk

What: the audit sorts the project's tests by what they prove, with a second
reviewer that never sees the first pass's sorting; reads each test file's
history; measures what the suite costs to run; puts untested risk-class code
first; and turns a defect it finds into a task of its own. It is asked, with
its price, before it runs.
Check: audit §15.
Applies to: projects with tests.

## 2026-10-25 · review-findings-placed

What: the review report gives every `minor` and `nit` that is not `fix-now`
its place at once — a techdebt row (what breaks, who sees it, the priority)
or `deferred (accepted: <reason>)`; a security finding goes only to
techdebt, or where the developer's word puts it. The ledger records the
place as the status, the fix round writes the techdebt rows with its fixes,
and after a merge the handoff names only a finding without a place instead
of the open ones.
Check: checklist — the review command, "Fixing review findings is a rule in
`AGENTS.md`"; audit §5.
Applies to: projects with a review command and a pass ledger.

## 2026-10-25 · ready-fixes-first

What: a ready verdict with `fix-now` ids open, or techdebt rows to write,
hands over the fix round first; the round's commit hands over the review of
its delta, and that review the merge. The merge command comes first only on
the developer's word to ship now; without such ids, the merge as before.
Supersedes: review-delta-ready-ships — the order of a ready verdict and of
closing a ready range (the merge first, the `fix-now` round second).
Check: checklist — the review command, "Every command ends with its next
step"; audit §5.
Applies to: projects with a review command and a pass ledger.

## 2026-10-27 · library-pin

What: the settings that declare `mluk-work-agent-tools` either follow `main` —
every raised plugin version arrives through `autoUpdate` — or pin a release
tag with `ref` inside `source`, beside `autoUpdate`; a team pins, and moving
to the next tag is a reviewed settings change that the next session start
applies. The marketplace is never added by hand: an add replaces the
declared source, its `ref` included. A pin holds only on a machine whose
user settings do not declare the marketplace, and a pinned project updates
through `autoUpdate` in its own session.
Check: checklist — "The plugin set is recorded where Q10 put it"; audit §13.
Applies to: every project; the audit asks once, and a project that follows
`main` changes nothing.

## 2026-10-29 · plan-loads-testing-skill

What: the command that starts a task loads the project's testing skill before
it writes the plan, not only before the first edit: the skill's proof by risk
sets the plan's verification, and its state lists — a write while another is
in flight, data out of date while a re-read runs — become rows of the state
table. It loads the skill again before the first edit when the plan was
approved in another session.
Check: checklist — "The command that starts a task, when a tracker is
reachable, offers the opening steps"; audit §8.
Applies to: projects with a task command and a testing skill.

## 2026-10-29 · gate-part-reads

What: a gate part's content is everything its tool reads — its own globs, the
files they import and the files they read from disk. A path leaves a part only
by a probe named in a comment beside the rule — a command such as
`tsc --listFilesOnly`, or a search for imports and disk reads in the part's
files — never by the tool's configuration; in doubt the path stays.
Check: checklist — "The gate is fast"; audit §6.
Applies to: projects whose gate has several parts that skip by content.

## 2026-10-29 · measure-at-scale-one

What: a browser measurement first checks that `window.devicePixelRatio` is 1
and stops when it is not: the browser keeps a zoom level per host, which
device-metrics emulation does not reset; the same server under another host
(`127.0.0.1` for `localhost`) opens at 1.
Check: checklist — "With a design source"; audit §11.
Applies to: projects with a design source whose task measures in a browser.

## 2026-10-29 · change-size-tier

What: the task command names the change's level on its first line — small
(prose, or a change that keeps behaviour, within the thresholds
`change_size.py` checks, in no risk class of the testing skill), normal, or
critical (money, access, a migration, deleted data). A small change gets a
short plan in chat and the developer's yes instead of the questionnaire and
plan mode, and its review and merge run in the same session; a critical
change's review runs only in a fresh session. The developer may raise the
level, the agent never lowers a critical one, and the handoff measures the
diff and raises a small change that outgrew its thresholds.
Check: checklist — the task command and the review command items; audit §8.
Applies to: every project with a task command.

## 2026-10-29 · branch-deletion-choice

What: who deletes a merged branch on the remote is the user's decision, asked
once with the facts — the platform's setting, the protected and default
branches, a branch the setting would delete, who may change it — and written
as `delete branch: ask | merge | platform` in the profile's `## Repository`;
without the key nothing changes, it reads `ask`. The merge command follows the
key: `ask` merges without deleting and asks in the closing steps, `merge`
deletes with the merge, `platform` leaves the remote branch to the platform.
Supersedes: closing-steps — "it merges without deleting the branch".
Check: checklist — "Any command that merges ends by offering the closing
steps"; audit §8.
Applies to: projects with a merging command.

## 2026-10-30 · description-current-at-start

What: the command that starts a task compares the issue's description with
its sources — the design, the backend, the answers and decisions recorded —
once the issue is read. A description that has drifted gets a draft in the
plan, posted on the developer's yes right after the plan is approved and
before the first code, not in the last slice. A developer without the right
to edit the issue posts the change as a comment for whoever keeps the issue
instead. With `work-jira`, the rules are the `issues` skill's "Description",
and `/work-jira:next` names the drift in its recommendation.
Check: checklist — the task command item; audit §8.
Applies to: projects whose task command reaches a tracker.

## 2026-10-31 · review-four-questions

What: the review command's rubric asks four questions for the classes human
reviewers find most: pairs that must agree — read and write, display and
submit, create, edit and copy, every entry point to one action — each checked
against a changed rule; a new path doing everything the old one did besides
its main effect; empty against unset, and a repeat that does not repeat a side
effect; new text true in every outcome.
Check: templates — the review command's rubric additions; audit §5.
Applies to: projects with a review command.

## 2026-10-31 · handoff-every-commit

What: the commit command ends every report through `/work-bootstrap:handoff`,
not only after a task's last commit: in the middle of a task it prints the
next slice — a fresh session when the task's notes hold all the slice needs,
`/compact <focus>` only while its decisions live in the conversation alone;
after the last commit of a task or of a fix round, the review command as
before.
Supersedes: review-handover — "after a task's last commit or a round of
review fixes".
Check: checklist — "The commit command ends every report"; audit §5.
Applies to: projects with a commit command.

## 2026-10-31 · review-target-script

What: the review command takes the target of a pass from a script instead of
reasoning it out: `scripts/review_target.py`, copied unchanged from the
plugin's `templates/review-target/`, reads the ledger's last head, `HEAD` and
the arguments and prints the mode — `none`, `delta`, `rewritten`, `range`,
`whole` — the diff and the reason in one line. The command's step that set
the target becomes the call.
Check: checklist — "A review command, if there is one, keeps a pass ledger";
audit §5.
Applies to: projects with a review command and a pass ledger.

## 2026-11-01 · tracker-plugin

What: `work-jira` is replaced by `work-tracker` — the same commands and the
same `scripts/jira.py` under a new prefix, the method kept apart from the
tracker's transport, Jira its recommended adapter. `work-jira` stays frozen at
1.2.0 until a later release takes it out of the catalogue. A project moves:
`work-tracker@mluk-work-agent-tools` enabled where `work-jira` was and
`work-jira` off; every `/work-jira:` in the harness becomes `/work-tracker:`,
and a line naming the `work-jira` plugin's script names `work-tracker`; a
batch script in the local notes that puts a path to `jira.py` on `sys.path`
drops that line and runs through `PYTHONPATH` (the adapter's `jira-batch.md`);
the profile's `## Tracker` names the system on its `System` line.
Check: checklist — "The plugin set is recorded where Q10 put it"; no
`work-jira` in the settings file or the harness files, and no script in the
local notes puts a plugin-cache path on `sys.path`.
Applies to: projects with `work-jira`.

## 2026-11-03 · command-prefix

What: the project's commands are named `<prefix>-<verb>` — `/my-task`,
`/my-commit` — and the profile's `## Harness` records `Command prefix:
<prefix>`: a command named like a built-in command or a bundled skill of
Claude Code hides it in the project. A project renames its commands and every
reference to them in the harness, or declines with `Command prefix: none —
<reason>`; with `none`, a name that is a built-in is renamed all the same.
Check: checklist — "Every command is named `<prefix>-<verb>`"; audit §16.
Applies to: projects with commands in `.claude/commands/`.

## 2026-11-03 · gate-per-branch

What: the full gate runs once per branch, not once per tree. The record is
kept by `scripts/gate_record.py`, copied unchanged from the plugin's
`templates/gate-record/`. The commit command records a commit whose every
changed path, the whole commit's after an amend, passed its targeted row
(`gate_record.py record targeted`, with `--commits <n>` after several
groups), a step that changed a path no row covers ran the full gate and
records it (`record full`), an amend that ran only its own rows over one is
not recorded, the review and the merge command record a green full run the
same way and skip the gate when `gate_record.py check` says so — a full run
earlier on the branch and every commit since recorded. The profile's
`## Repository` lists the hub files, whose related tests are most of the suite:
a change to one runs the tests of its areas by a path filter, and the commit
is not recorded. Its `full gate` says where the gate runs, `local` without the
key: with `ci` a path no row covers goes to the pipeline and its commit is not
recorded, the review reports the pipeline's status without rerunning the
commits' targeted checks, and the merge command waits for a green pipeline
instead of running the gate. A dev server or stack the session started is
stopped before a test run wider than a few files; one the developer runs is
named in the report. A full run red by timeouts alone is green for the record
once its failing files pass alone and nothing is left unrun, and a sync sent
to the full gate records it.
Check: checklist — "Deterministic layer"; audit §6.
Applies to: projects with a commit, review, sync or merge command.
Supersedes: gate-once-per-tree — "every command skips a tree already
recorded green"; commit-skips-validated-gate — the record it names.

## 2026-11-03 · change-level-surface

What: the task command names the level by the surface of behaviour: a new
isolated page or module whose rest of the diff is wiring — the route
registry, navigation links, catalogue rows, tests updated to the new link,
documentation lines — is small, whatever the thresholds say, and a file of a
risk class touched only to register the new path takes a test of that
registration, not the critical level. A small change's targeted checks stand
for the full gate, unless a commit touched a hub file or a path no row covers.
The handoff reads `new` in the measure, `changed` beside it when there is
wiring, and does not raise such a change.
Check: checklist — the task command item; audit §8.
Applies to: projects with a task command.

## 2026-11-05 · gate-merge-paths

What: a merge's paths for the gate's record are what it brought
(`git diff --name-only HEAD^1 HEAD`), not `git show --name-only HEAD`, which
lists none for a clean merge: every path of nothing has its row, so a sync
recorded `targeted` let `check` skip the full gate over everything the base
shipped. A run red by timeouts alone counts as green only on a busy machine,
as the template says, and the review does not raise such a run as a red gate.
The sync item is checked only in a project with a sync command.
Check: checklist — "Deterministic layer"; audit §6.
Applies to: projects with a commit, review, sync or merge command.

## 2026-11-05 · gate-record-local-only

What: the gate's record is needed only with `full gate: local`, or no key.
With `ci` no command runs `gate_record.py check`, so nothing reads the record:
the project needs neither `scripts/gate_record.py` nor a `record` line in its
commands, and may delete both. A decline of the copy recorded for this reason
can go. A project back on `local` copies the script again.
Check: checklist — "Deterministic layer"; audit §6.
Applies to: projects with `full gate: ci`.
Supersedes: gate-per-branch — "The record is kept by `scripts/gate_record.py`"
and what it says each step records, "its commit is not recorded" included;
gate-merge-paths — "a merge's paths for the gate's record", "A run red by
timeouts alone counts as green" and its sync item; each for a project with
`full gate: ci`.

## 2026-11-06 · merge-request-shown

What: a command that opens a merge request shows its title and description in
the chat as a code block before the confirmation of the push, the way the
commit command shows a message. A file path or a pointer alone is not showing
it.
Check: checklist — "A command that opens a merge request"; audit §8.
Applies to: projects with a merge command.

## 2026-11-06 · ci-wait

What: with `full gate: ci` the merge command waits by the block in
`reference/templates/merge.md`, "Waiting for CI", which replaces the wait on
`glab ci status`, a read by branch, and on `gh pr checks --watch`, whose exit
code does not decide. The status comes from the merge request: on GitLab it
counts only for a `merge_request_event` pipeline of the pushed head (`push`
for a gate in branch pipelines), since one sha carries two pipelines. The wait
is bounded, an error ends it where it can be seen, and only `success` is
green. The review reads its head the same way, once.
Check: checklist — "waits by `merge.md`"; audit §6.
Applies to: projects with `full gate: ci`.
Supersedes: gate-per-branch — "the merge command waits for a green pipeline",
as to how it reads the pipeline.

## 2026-11-06 · ci-pipeline-template

What: `reference/templates/pipeline.md` is the skeleton of a pipeline for
`full gate: ci` on GitLab. The gate job runs in merge request pipelines only,
so a red check never stands between a merge and its deploy; on a runner shared
with the deploys a disk threshold comes before anything installs; "Pipelines
must succeed" goes on after the first green run. What the runner has is read
by a probe job on a throwaway branch.
Check: checklist — "a pipeline written for `full gate: ci`"; audit §6.
Applies to: projects with `full gate: ci` on GitLab.

## 2026-11-06 · handoff-prompts

What: a block for work in a worktree runs in a session opened in the main
repository: a command takes the tree as its target, and a prompt opens by
entering it with `EnterWorktree`, never `cd <tree> && claude`. The prompt also
says to leave with `ExitWorktree`, `keep`, before writing what lives in the
main tree, then enter again, and any other path it names is absolute.
`AGENTS.md` §6 gets a line: a prompt offered to the developer, in any message,
is a code block of its own that names a step able to run now, and the line
above it says where it runs, the words for a fresh session in bold; a block for
a worktree is never `cd <tree> && claude`, in any message: a prompt enters the
tree by its absolute path with `EnterWorktree`, leaves with `ExitWorktree`,
`keep`, before writing to the main tree, and enters again. A command that only
reports into a task under way may end without a block.
Check: checklist — "A block for work in a worktree", `AGENTS.md` §6; audit §6.
Applies to: every project.

## 2026-11-07 · pnpm-warm-tree

What: with pnpm 11, a missing `allowBuilds` entry fails `pnpm add`, and every
install of a dependency the tree has not built, warm tree or clean; one the
tree has already built fails one install and passes when repeated. A text of the
project saying that only a clean install fails is corrected. The
`pnpm-workspace.yaml` header's proof on a fresh checkout stays for a project
with no clean install in CI on a merge request; one with it may drop the
line.
Check: checklist — "A fresh checkout installs"; audit §12.
Applies to: projects on pnpm 11.
Supersedes: clean-install-deploy — "a warm `node_modules` hid a missing entry
until the server's install failed".

## 2026-11-07 · one-commit-review-fix

What: on a branch of one commit no remote holds, each round of review
fixes is amended into that commit: there is no series to lay out. Every other
branch keeps one fix commit on top. The project's commit and review-fix
commands say so.
Check: checklist — "A fix to a commit not yet pushed"; audit §6.
Applies to: projects whose commit command places review fixes.

## 2026-11-07 · neighbour-at-remote-head

What: the review command's rubric reads a contract from a neighbouring
repository at its remote head, and the pass names the commit: the local
checkout lags, and its `origin` may be a fork. The remote whose URL names the
repository is fetched with `--prune`; the branch is the neighbour's base branch
unless the task names another, asked once when neither does; a failed fetch
leaves the old ref readable, so that read is named stale.
Check: checklist — "A review command"; audit §5.
Applies to: projects with a review command whose code repeats another
repository's contract.

## 2026-11-08 · ledger-fix-round

What: after a round of review fixes the commit command appends
`## Fix round — <date> — head <sha> · closes <ids> · left <ids>` to the
ledger, once the commit exists; it changes no status. The review's reconcile
step reads it and makes an id `fixed` only when its defect is gone at its
anchor and angles B and C over the fix's lines find nothing; when they find
something, the id stays `open`, tagged `fix-critique`, its line naming what
they found, with no new id; a blind finding on a fix's lines joins that id.
An id still `open` with its defect in place and one `disputed` are counted in
the report's table, and a techdebt place keeps its status; an id a round
names under `left`, and one `disputed`, goes to the open questions. A pass
writes each id's tag after its class and rewrites the id's `Open` line to its
line of this pass; an id leaves `Open` once it is not `open`, not `disputed`
and not a techdebt place without its row. The handoff sends a round's commit
to the review, not to another fix prompt for the ids the line names, and
leaves the ids any round left and those `disputed` out of a fix prompt until
the developer's word on them.
Check: checklist — "A review command, if there is one, keeps a pass ledger";
audit §5.
Applies to: projects with a review command and a pass ledger.

## 2026-11-08 · stop-rule-outcome

What: `escalated` plus `fix-critique` over half the findings but `nit`, two
passes running, on a verdict short of ready, no longer stops to ask: the pass
header ends `· next: full`, and `scripts/review_target.py`, copied again from
the template (v2), prints `whole — the last pass asked for full` for the next
pass; the handoff and the commit command hand over the review with `full`
instead of a range. A ready verdict never carries the marker.
Check: checklist — "A review command, if there is one, keeps a pass ledger",
the copy of `review_target.py` with no difference; audit §5.
Applies to: projects with a review command and a pass ledger.

## 2026-11-08 · diff-reading-angles

What: the review command's rubric reads every diff by three angles, on every
pass and over the changed lines on a delta: A, each hunk and its enclosing
function; B, what each removed or replaced line held and where it is
restored; C, the callers and callees of each changed function.
Check: templates — the review command's rubric additions; audit §5.
Applies to: projects with a review command.

## 2026-11-08 · red-output-whole

What: a command that runs a check reads its exit code first and a red output
whole, or from its end back to the cause; `head` and `tail` trim only a green
run, and a trimmed output proves neither green nor a finding.
Check: templates — `gate.md`, "Red output is read whole"; audit §6.
Applies to: projects with a command that runs the gate — commit, review,
sync or merge.

## 2026-11-14 · machine-share

What: outside CI the test runner and the gate run below normal priority,
and the worker count is the runner's default, a machine's own from an
ignored local file. When the developer says runs go slow or red as sessions
on one machine overlap, the step that takes every core — the whole suite,
alone or inside the gate — also takes the machine-wide lock
`/tmp/heavy-run.lock` (`flock`) and, holding it, stops with an exit code of
its own while something else keeps most of the cores busy, unless a flag
passed down from the gate says to run anyway. The gate's commands wait for
the lock and leave the flag to the developer.
Check: checklist — "A heavy local run leaves the machine usable"; templates —
`gate.md`, "Red under load is not red by code"; audit §6.
Applies to: projects whose gate or tests run locally; the lock only on the
developer's yes, a no recorded as advice, not a finding.

## 2026-11-28 · plan-status-at-merge

What: a plan document the project tracks in git — a roadmap — gets its
status edit in the task's branch, as a commit the merge command offers
before the push, unless the rows the merge moves already hold their new
statuses; the task's row takes the status it holds once merged and names the branch, a row the work unblocked moves
to its new status in the same edit, and the next such edit
replaces merged branch names with merge request numbers. A plan kept outside
git is an item of the closing question after the merge. The task command's
plan names every skill it loaded and the ones its first production edit
will load.
Check: checklist — the task command's and the merge command's items;
templates — `merge.md`, "The plan's status travels with the work" and the
closing steps, `task.md`; audit §8 and the task command's mirror check.
Applies to: projects with a merge command and a plan document; the task
command of every project.

## 2026-12-07 · review-fix-by-head

What: a round of review fixes is placed by the last commit, not by how many
commits the branch has: when every fix of the round belongs to what an
unpushed `HEAD` introduced, it is amended into `HEAD`; otherwise the unpushed
fix commit an earlier round added takes it, or it becomes that fix commit on
top. A round that fixes `HEAD` and an older commit at once is one fix commit.
A finding is `HEAD`'s when `HEAD` wrote its anchor's lines (`git blame`), or
when it is what `HEAD`'s change left out, such as a test — not when the fix
edits `HEAD`'s files. The ledger's `## Fix round` line names the fix commit's
subject after `fix`, or a series commit's after `into`, and the fix commit is
found by it; a later round keeps that subject. No `fix` line means no fix
commit yet; when no commit carries the subject, the agent asks. The
project's commit and review-fix commands say so.
Check: checklist — "A fix to a commit not yet pushed" and the review
ledger's `## Fix round` line; audit §6.
Applies to: projects whose commit command places review fixes.
Supersedes: one-commit-review-fix — "Every other branch keeps one fix commit
on top"; fix-commit-layout — "the series' own commits are not rewritten for
a review fix".

## 2026-12-08 · chat-language

What: the chat language is the developer's, not the project's. One that
differs from the `language` in their `~/.claude/settings.json` goes into
`.claude/settings.local.json` as `"language": "<language>"`, from the next
session; `AGENTS.md` and the profile name none, and a line that does is
removed — its language written into `.claude/settings.local.json` first,
when it is not the developer's `language`; in a team repository the commit
that removes it tells the other developers to keep it their own way. The
user's setting outranks a
line in `AGENTS.md`; a command's argument holds only for its own session,
named in its first message; a project's settings outrank the user's.
Check: questions Q8; audit §1.
Applies to: projects whose `AGENTS.md` or profile names a chat language.

## 2026-12-08 · targeted-covers-gate

What: every `targeted checks` row runs on its paths every part of the gate
that reads them, the formatter included; `none` stays only for paths no part
reads. A row that leaves a part out lets a commit record as targeted while
that part, run in full, is red.
Check: checklist — "Deterministic layer"; audit §6.
Applies to: projects with `targeted checks` in the profile.

## 2026-12-08 · worktrees-outside-tools

What: every gate tool whose files reach `.claude/worktrees/` or `docs/local/`
past `.gitignore` — ESLint with a flat config, Vitest with its default
`include`, Biome without `vcs.useIgnoreFile`, `tsc` for `docs/local/` —
ignores `.claude/worktrees/**` and `docs/local/**` in its own configuration
(`reference/layout.md`, after `.gitignore`); a tool whose own `include` stays
outside them needs no line.
Check: checklist — "A gate tool whose files reach"; audit §6.
Applies to: projects whose gate runs such a tool.

## 2026-12-08 · wide-tables-ignored

What: where the formatter formats Markdown, each wide table of the harness —
the commands, the layers, the profile's `targeted checks` — has
`<!-- prettier-ignore -->` on the line above it, and §4 names the rule next
to the formatter; one changed cell then changes one line of the diff.
Check: checklist — "a wide table of the harness"; audit §6.
Applies to: projects whose formatter formats Markdown.

## 2026-12-08 · question-not-instruction

What: `AGENTS.md` §6 carries a habit — a question about a decision ("is it
worth…", "is that right?") is answered on the merits, the decision kept with
its reason unless the developer asks for a change or the argument shows it
wrong.
Check: checklist — the `AGENTS.md` §6 item; audit §6.
Applies to: every project.

## 2026-12-08 · harness-owner

What: a team repository names the harness's owner in `AGENTS.md` §6 —
`AGENTS.md`, `CLAUDE.md`, `.claude/`, the git hooks, the profile — with the
rule that it changes in a change of its own, through that owner, and the
agent says in a task's summary that it added a rule; `CODEOWNERS` gives the
owner those paths where the platform enforces it.
Check: checklist — "A team repository"; questions Q6; audit §6.
Applies to: team repositories — by Q6, or more than one author in
`git log`.

## 2026-12-08 · command-args-zero

What: a project command reads its first argument as `$0` — Claude Code
counts from zero, `$1` is the second — and a free-text argument as
`$ARGUMENTS`; a `$1` meant as the first argument becomes `$0`.
Check: checklist — "A command reads its first argument as `$0`".
Applies to: projects whose `.claude/commands/` use `$N` or
`$ARGUMENTS[N]`.

## 2026-12-08 · day-hours

What: the profile's `## Tracker` holds `day hours: <N>` when the project's
working day is not 8 h — the budget `/work-tracker:next` plans a day or a
week by; ask the developer, and leave the key out for 8 h.
Check: checklist — the `## Tracker` item; questions Q4.
Applies to: projects with `work-tracker`.

## 2026-12-13 · fix-round-records

What: the project's commit command appends a `## Fix round` line for a
round that changed nothing as well — `HEAD` as the head, no `fix` or
`into` — so the handoff keeps its `left` ids out of the next fix prompt; an
amend rewrites the message body for the commit as it now stands instead of
adding a bullet per round; and the testing skill's fix round writes into a
techdebt row only what it checked of the mechanism against the code or a
probe.
Check: checklist — the review ledger item; audit §5.
Applies to: projects with a review command and its ledger.

## 2026-12-13 · plan-proof-handoff

What: the component skill's rule against inventing what the design does
not draw covers the values the mock drew short — for each field filled from
outside and each data state the plan asks what the design does with a long
value without spaces, a missing value, an unknown state, and what the
design's rules leave open goes to the designer before the code. The
testing skill records a check through an imitation — an emulator, a mocked
device, an event dispatched by code — as an imitation, never as live, and
leaves the real device's path to a person; a guard over a whole class of
entries is proved by walking the framework's registry, both ways, and goes
red once without the guard. The read of the round's diff finds in the tree
every file, function, flag or number a changed sentence or the commit message
names. The review command gives a deferred finding of a project without a
techdebt file a place in the gitignored `docs/local/techdebt.md`, which the
fix round creates, instead of accepting it for want of a file; its rubric
treats a network failure, a 5xx or an unreadable 2xx on a write that is not
idempotent as an unknown outcome — the screen drops the earlier result and
rereads the state, and says "offline" only when the request surely never left.
The plan's status lists each setting a change needs set by hand outside the
code, with its environment, until the developer says it is set; the merge
command asks about the open ones with the status edit before the push —
offered for them even when the rows already hold their new statuses — or
in its closing question for a plan kept outside git, and the handoff carries
them into the next prompt.
Check: checklist — the design-source item, audit §11; the testing skill, the
fix-round and the review-ledger items, audit §5; the merge item, audit §8.
Applies to: projects with a design source; projects with a testing skill;
projects with a review command; projects with a merge command.
