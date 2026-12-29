---
description: At a phase boundary — after a commit, after a review, before or after a merge — print the next step as a prompt for a fresh session, here for a small change, and /compact where staying is cheaper.
argument-hint: '[<branch | worktree path>] [<next step>]'
---

# /work-bootstrap:handoff

Ends a phase of work so the next one starts small. A session re-reads its
whole context on every tool call, so a review, a fix round, a merge or the
next task costs a fraction in a fresh session that gets a short prompt.
**Read-only**, apart from `NEXT.md` below.

The agent runs it itself at a phase boundary: after a commit, after a review,
before promoting, after a merge. Before a commit it prints only the project's
commit command, to run in this session — the message needs the context this
session holds.

## Steps

1. **Read the target live.** A branch or a worktree path; none means the
   current tree. An existing directory is a worktree; a name that
   `git rev-parse --verify` resolves is a branch, and its worktree comes from
   `git worktree list --porcelain`. With `git -C <tree>`: the branch, its
   base, the commits since the base, a clean or dirty tree.

   **The change's level.** From the first line of the task command's answer
   in this session, else from the plan or the task's `NEXT.md`; found
   nowhere — a new session, a compacted context — the change is normal.
   After a commit, measure the diff:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/change_size.py" <target> --base <base>`
   (`${CLAUDE_PLUGIN_ROOT}/reference/change-size.md`). A small change whose
   measure reads `normal` becomes normal, said in one line with the
   script's reason — unless the overage is the wiring of a new isolated
   page or module (`new` in the line, `changed` beside it when there is
   wiring, by the task command's level), which the line names instead; the
   measure never lowers a level.

2. **Collect pointers, not content.** The files the next phase reads, those
   that exist: the plan (the session's plan file, `~/.claude/plans/` unless
   the settings move it), the review ledger with its last pass, open ids and
   any `## Fix round` after that pass
   (`docs/local/reviews/<key>.md` unless the project's review command puts it
   elsewhere), the task's notes and decisions in the personal space. A report
   is never pasted into a prompt — the next session reads the file it lives
   in.

   **Settings set by hand** are the exception, a line each: what a change
   needs set outside the code (an environment variable, an admin value, a
   server secret), with its environment, as the plan's status lists them —
   the task's row, else the plan. One the developer has not called set stays
   open from task to task, until they do.

3. **Pick the next step** — named by the caller, or read from the state:

   | Boundary | Fresh session | `/compact` here |
   |---|---|---|
   | uncommitted changes | none — the project's commit command with the target, as a block to run here; it hands off after | — |
   | a task's last commit, or a fix round's | the review command with its range, flags and what to skip — `full` instead of the range when the ledger's last pass header ends `· next: full` — and no prompt for what follows it | no — a review runs fresh |
   | the same, for a change step 1 left small | none — the review command with its range, as a block to run here; the merge follows here too | — |
   | a review with an open `blocker` or `major`, which no `## Fix round` after the last pass names under `closes` or `left` with its commit, `fix` or `into` — one that does is a fix round's commit, the row "a task's last commit, or a fix round's"; an empty round's line, with neither, stays here | "Fix the open findings of pass N from `<ledger>` (R…) by the testing skill's fix round. Plan — `<path>`. Target — `<branch or worktree>`." — the ids but those a `## Fix round` of any pass names under `left` and those `disputed`, until the developer's word on them: they wait on it, and another round would not close them. None else → no prompt, the open question of what each waits on | no |
   | a review that reads ready | the task done: with `fix-now` ids open or techdebt rows to write, the fix prompt for them, the ids chosen as in the row above — the round's commit hands over the review of its delta, and that review the merge; without them, the merge command with the target. The merge command first only on the developer's word to ship now. Work left in the plan: "continue the task" | no |
   | before promoting | the merge command with the target | no |
   | after a merge | the start of the next task — `/work-tracker:next` or the project's start command. Findings are not listed: by now each has its place; only a gap is named — an id still `open`, or a techdebt place whose row the file lacks — and the open settings (step 4) | no |
   | a commit in the middle of the plan, or the next slice of a long phase | the goal, what is done, where the decisions are, the next step; findings the ledger holds open come before the slice | `/compact <focus>`, then go on — by the criterion below |

   **A fresh session or `/compact` for the next slice.** A fresh session
   when the task's notes — `NEXT.md`, the plan, the decisions — hold all the
   next slice needs; heavy context — screenshots, long logs — counts for it
   too, since every tool call re-reads it. `/compact <focus>` only while the
   slice's decisions live in the conversation alone, and better: write them
   into the notes, then go fresh. The recommended block comes first.

   **Ready closes the range, not the task.** A verdict speaks for the commits
   the review read. Before the merge command, read the plan and the task's
   notes: work the branch has not done yet — a slice, a live check — makes
   the block "continue the task" (`Read <absolute path>/NEXT.md and continue`,
   or the plan's next step), and the merge waits for the task's end. A review
   after the task's last commit, the usual case, goes to the merge as before.

   **The review prints what follows it.** When the next step is a review,
   the block is the review command. It may name what comes after, but the
   fix-round prompt or the merge command is the review's to print at its
   end, and the task's notes do not argue with it: a `NEXT.md` written now
   is for the step after the chain of review and fixes, and says so.

4. **Print one code block per option**, ready to paste, in the chat's
   language; identifiers, paths and commands verbatim. The text above the
   blocks and the first block name the same step, the nearest one: while a
   commit or another step of the task is ahead, the block is for it, and a
   review command follows only the task's last commit. The line above each
   block says where it runs, the words for a fresh session in bold, in any
   case and the chat's language: **a fresh session**, в **свежей сессии**. A
   target in a worktree follows
   `${CLAUDE_PLUGIN_ROOT}/reference/templates/command.md`, "A block for work
   in a worktree": a command takes the target; a prompt, the fix prompt and
   "continue the task" included, opens by entering the tree, names
   `EnterWorktree` and says to leave before writing to the main tree, then
   enter again. A prompt longer than about eight lines goes into `NEXT.md` in
   the task's folder in the personal space — an entered session leaves to
   write it — and its block holds the prompt's words on the tree, then "Read
   `<absolute path>/NEXT.md` and continue."

   The open settings of step 2 go into a prompt as one line — `Still to set
   by hand: <setting> on <environment>; …` — and below a command's block as
   plain text in the same words, so the command's arguments stay its own.
   None open → no line.

5. **Say how to choose the model** when the next phase is routine — a merge,
   tracker tails: the `/model` picker with `s` switches that session only;
   `/model <name>` typed saves the model as the default for every later
   session.

## Hard rules

- **Read-only**, except `NEXT.md` in the personal space.
- **Before a commit, only the commit command.**
- **A review always gets a fresh session, except for a small change.** The
  session that wrote the code confirms its own reasons; `/compact` does not
  make it forget them. A change step 1 left small accepts that for its narrow
  surface of behaviour; a critical change never does.
- **A review freezes its range.** While the branch's findings have a fix
  round open, no new work lands on it — the fixes, the repeat review, then
  the plan goes on. One tree, one writer.
- **Pointers, never a summary** of a report, a plan or a ledger.
