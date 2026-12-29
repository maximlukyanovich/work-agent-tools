# Final check

Run it and show the result. Anything unchecked is reported, not quietly skipped.

- [ ] `AGENTS.md` exists, covers the seven sections, and does not contradict the
      code.
- [ ] `CLAUDE.md` imports it and duplicates not a single line of it.
- [ ] A block a generator owns in `AGENTS.md` or `CLAUDE.md` is intact,
      between its markers.
- [ ] Skills: real directories under `.claude/skills/`, working symlinks in
      `.agents/skills/`, each with a precise `description`.
- [ ] Commands: only the ones actually needed, each with frontmatter and a hard-
      rules section; shared rules live in the index, not in every file.
- [ ] Every command is named `<prefix>-<verb>` with the profile's
      `Command prefix`; with `none`, no name is a built-in command or a
      bundled skill (`reference/layout.md` → Command names).
- [ ] A command reads its first argument as `$0`, a free-text one as
      `$ARGUMENTS` (`reference/templates/command.md` → Arguments count
      from zero).
- [ ] The command that starts a task, when a tracker is reachable, offers the
      opening steps — in-progress transition, assignee, parent status — as one
      question carrying the current state, and loads `kickoff` before asking
      and the testing skill before writing its plan; with `work-tracker`, it
      also names the issue's open questions from the waiting list. It holds
      the issue's description against its sources and drafts an update in
      the plan, posted on a yes before the first code. Its plan
      carries `kickoff`'s state table — the testing skill's state lists among
      its rows — framework pointers and structural line, and names every
      skill the command loaded and the ones the first production edit will
      load. Its answer names
      the change's level on its first line — small, normal or critical — by
      the surface of behaviour, a new isolated module with its wiring being
      small, and a small change gets a short plan in chat and a yes, not
      plan mode.
- [ ] The command that starts a task takes an optional `worktree` argument
      and offers one when a live `git status` finds the tree busy: beside the
      repository, with the ignored files the work reads linked in, generated
      types produced, its own port for the dev server and the end-to-end
      run, and its own `COMPOSE_PROJECT_NAME` for a Compose stack in the
      `.env` Compose reads, not a service's `env_file:` — each in a file
      copied into the tree, not linked; the merge command's closing steps
      remove it with its branch.
- [ ] A command that opens a merge request shows its title and description
      in the chat as a code block before the confirmation of the push.
- [ ] On GitLab, a pipeline written for `full gate: ci` keeps to `pipeline.md`: the gate
      job in merge request pipelines only, a disk threshold before anything
      installs on a runner shared with the deploys, and "Pipelines must
      succeed" on once a run was green.
- [ ] With `full gate: ci`, the merge command waits by `merge.md`, "Waiting
      for CI": the status from the merge request, on GitLab only a
      `merge_request_event` pipeline of the pushed head (`push` for a gate in
      branch pipelines), bounded in time, its
      errors visible, only `success` green; the review reads its head the
      same way.
- [ ] Any command that merges offers a plan document tracked in git, unless
      the rows the merge moves already hold their new statuses and no setting
      set by hand is open, its status edit as a
      commit before the push — the status the row holds once merged, a row
      the work unblocked moved with it, the open settings set by hand asked
      about — and ends by offering the
      closing steps — result comment, worklog, the status of a plan kept
      outside git and the settings set by hand that plan holds open, branch deletion, anything raised for another team —
      as one question carrying the current state, and deletes the remote
      branch as the profile's `delete branch` says — `ask` (the default)
      merges without deleting; with `platform`, the platform's setting is on
      and no branch of the chain but the last is exposed to it; with `work-tracker`, a posted question goes on the waiting list
      and an answered one is closed there.
- [ ] With a design source: the component skill extends the scale for an
      off-scale value, invents nothing the design does not draw (the
      long, missing and unknown values of outside data asked in the plan), carries
      every interactive state and the design's global CSS over from the
      source, shows something wherever anything loads, lays out for real content rather than the mock's, and asks for a deviation table
      in the task report; a layout-measuring script runs in
      the task's browser check and in the review command's `layout` mode,
      and a browser measurement stops unless `window.devicePixelRatio` is 1.
- [ ] Hooks: each silent outside its area, each with a test, all wired into
      `settings.json`.
- [ ] Deterministic layer: linter, formatter, types, tests, git hooks, and one
      `validate` command that runs them; the commit runs the targeted checks
      of the changed paths — a profile row per path class whose command
      narrows, tried once, and runs on those paths every part of the gate
      that reads them, the formatter included; `none` only for paths no part
      reads, or a commit the row covers records as targeted and the red part
      (`prettier --check .` over Markdown) reaches the base — and the full
      gate only for a path no row covers,
      which `full gate: ci` leaves to the pipeline;
      the profile records `full gate: ci` when a pipeline runs it, `local`
      without the key, and lists its `hub files`, each changed with the tests
      of its areas, not `related`; with `ci` nothing reads the gate's record,
      so neither the script nor a `record` line is required. With `local`,
      all of this holds: the review and the push run the full gate once per
      branch and skip it
      when `gate_record.py check` says so, from the project's copy of
      `templates/gate-record/gate_record.py`, the template's version line and
      no difference; a merge's paths are what it brought; where the project
      has a sync command, a sync sent to the full gate records it; a run red
      by timeouts alone on a busy machine is green for the record only once
      its failing files pass alone and nothing is left unrun. In either
      mode no git hook runs the whole gate, and lint-staged runs the formatter
      after
      the linter's fixes.
- [ ] A gate tool whose files reach `.claude/worktrees/` or `docs/local/`
      past `.gitignore` ignores `.claude/worktrees/**` and `docs/local/**`
      in its own configuration, by `reference/layout.md` after `.gitignore`;
      a tool whose own `include` stays outside them needs no line.
- [ ] The gate is fast: one of several parts skips a part whose content is
      unchanged since its last green run — fingerprinted before and after its
      checks, recorded only when the two match — and `--all` runs everything;
      a part's content is everything its tool reads, and every path a part
      excludes names its probe, a command or a way to look; tests run in
      parallel only where they share no outside state, the linter keeps a
      cache when no rule needs type information, the type-check is
      incremental. CI runs without these caches.
- [ ] A heavy local run leaves the machine usable. Outside CI the test
      runner and the gate run below normal priority (`nice`,
      `os.setPriority`, inherited by the workers), and the worker count is
      the runner's default, a machine's own from an ignored local file; CI
      runs on defaults. Whether runs also queue is the developer's answer,
      not the agent's guess: asked whether runs go slow or red when sessions
      on one machine overlap, a yes adds a lock around the step that takes
      every core — the test runner over the whole suite, alone or inside
      the gate — `/tmp/heavy-run.lock` in every project, so the machine runs
      one at a time and a waiting run says so: a kernel lock that its
      process's exit drops (`flock`), never a marker file; without `flock`
      the run goes unqueued and says so. A run filtered to some files and
      the single-threaded parts — lint, type-check, format — take no lock:
      queued, they would leave cores idle. Holding the lock, the step does
      not start while something else keeps most of the cores busy: their
      share over a few seconds against the project's threshold, which a
      machine may override — not the load average, which lags a minute and
      still counts a run that just ended. The step then names the busiest
      processes and exits with a code of its own, not red's, unless a flag
      passed down from the gate says to run anyway. A no leaves the lock as
      advice to the developer, not a finding. Observed on one machine:
      three sessions' runs at once each took about as long as three single
      runs add up to, and all went red.
- [ ] A review command, if there is one, keeps a pass ledger in the personal
      space: reviews the delta since the last reviewed head — its target
      from the project's copy of `templates/review-target/review_target.py`,
      the template's version line and no difference — runs blind before
      reconciling, tags findings `new` / `missed` / `escalated` /
      `fix-critique`, opens every report with the same block — trajectory,
      a blocker / major / minor / nit table with zeros, the verdict — and
      recommends a fresh session, except for a small change, and for a
      critical one stops and prints the block for it; while its findings have a fix round open,
      no new work lands on the branch. A finding whose mechanism a ledger
      already holds ends the report with a proposal to move it upstream. A
      delta pass counts, not lists, the missed minors and nits in lines the
      delta does not change; a cheap and real minor or nit is marked
      `fix-now`, and every other one gets its place in the report — a
      techdebt row, in the gitignored `docs/local/techdebt.md` when the
      project has no file, or `deferred (accepted: <reason>)`, a security
      finding only techdebt — so none is `open` at the merge. A ready
      verdict with `fix-now` ids or techdebt rows to write offers the fix round first, the
      review of its delta next and the merge last; the merge first only on
      the developer's word. A contract from a neighbouring repository is read
      at its remote head — the remote whose URL names it, fetched with
      `--prune`, its base branch unless the task names another, a failed
      fetch named stale — and the pass names the commit. Every diff is read
      by three angles, over the changed lines on a delta: each hunk and its
      function, what a removed line held and where it is restored, the
      callers and callees of a changed function. After a round of fixes the
      commit command appends a `## Fix round` line — its head, the subject
      of the commit it went into, the ids it closes and those it left; a
      round that changed nothing gets one too, on `HEAD`, naming no commit;
      the
      reconcile makes an id `fixed` only when its
      defect is gone at its anchor and angles B and C over the fix's lines
      find nothing — `open`, tagged `fix-critique`, with no new id otherwise
      — and the handoff gives no fix prompt for an id a round left or one
      `disputed` before the developer's word on it. `escalated` plus
      `fix-critique` over half the findings but `nit`, two passes running,
      short of ready, ends the pass header
      `· next: full`, which `review_target.py` reads; a ready verdict never
      carries it.
- [ ] Review groups above the delegation threshold go to
      `.claude/agents/review-group.md` (`model: inherit`, read-only tools,
      findings only), un-ignored in `.gitignore`; the review command passes
      `model=<name>` as the Agent call's model; synthesis and refutation
      stay with the session.
- [ ] The commit command ends every report through
      `/work-bootstrap:handoff`: in the middle of a task with the next slice
      — a fresh session or `/compact`, by the handoff's criterion; after a
      task's last commit or a round of review fixes with the review command
      ready to paste: the range — from the base for the first pass, from the last reviewed head
      after it — what to skip, one code block per branch, and no prompt for
      what follows the review, which the review prints itself.
- [ ] The commands that commit, review and merge take a target — a branch or
      a worktree path — and run there: `git -C <tree>`, the gate in that
      tree.
- [ ] Every command ends with its next step as a block ready to paste, one
      per option, and so does a stop that sends to another command — a
      commit still to make included; at a phase boundary through
      `/work-bootstrap:handoff`. The text and the first block name the same,
      nearest step. The review's is the fix-round prompt naming the ledger —
      when it reads ready too, while `fix-now` ids or techdebt rows are left
      — and otherwise the merge command, once the plan and the task's notes
      show no work left, and "continue the task" while they do; the merge's
      is the next task. A command that only reports into a task under way may
      end without one.
- [ ] A block for work in a worktree is a command with its target or a prompt
      that enters the tree and says to leave before writing to the main tree,
      then enter again, never `cd <tree> && claude`.
- [ ] A fix to a commit not yet pushed goes into that commit — `--amend`, or
      `--fixup` and `--autosquash`; a round of review fixes that belongs
      wholly to what an unpushed `HEAD` introduced is amended into `HEAD`,
      any other round goes into the unpushed fix commit an earlier round
      added, or becomes that fix commit on top; a pushed commit takes a new
      commit. The review command reads a head rewritten
      that way as `git diff <last head> HEAD`.
- [ ] The commit command compares the staged paths with its proposed list
      right before `git commit`, and after a commit the hook refused commits
      the same index again instead of staging the next group on top.
- [ ] Fixing review findings is a rule in `AGENTS.md` that loads the testing
      skill, and that skill carries the round: a budget in proportion to the
      findings that limits added measures, never fixes; the narrow fix, a
      structural one asked first; proof by risk — a test for a change in a
      risk class, a recorded live check for the rest, a run on the old code
      only for a test that may pass by coincidence; every state the fix
      touches; a transition table before any edit to state — with rows for
      the frame closed, reopened or remounted while a call is in flight; one
      read of the round's diff for side effects, and for files, functions,
      flags and numbers its text names that the tree does not hold; the techdebt
      rows the review placed, written with the fixes; and a finding or transition
      → proof table that the commit command shows before it asks.
- [ ] The testing skill proves by risk: the risk classes, a costly break
      where nobody looks among them with its condition; a test asserts the
      decision, not the look or a mock's answer; a check through an
      imitation is recorded as one, the real device's path left to a
      person; a guard over a whole class of entries walks the framework's
      registry and goes red without the guard; an audit removes a test that
      proves nothing or whose break the change's live check shows, and keeps
      one for a silent break; a test of a code convention is left to the
      convention. The review's `test` lens grades by it — a missing test, a
      removed guard and a false claim of coverage `major`, the same gap in
      untouched code `minor` for techdebt, a test of the look a `nit` to
      remove.
- [ ] A fresh checkout installs: with pnpm 11, `allowBuilds` lists every
      dependency build script with its reason, `AGENTS.md` §2 says a new one
      needs an entry — never that only a clean install fails — and the
      `pnpm-workspace.yaml` header asks for a fresh-checkout proof unless CI
      runs a clean install on a merge request; `pnpm install
      --frozen-lockfile` passes there — and so does the type-check, with no
      generated types left over.
- [ ] Once deployed anywhere: the root README has a Deployment section —
      production commands from a frozen install, pinned versions, every
      variable the build and the start need — proven on a fresh checkout.
- [ ] MCP: the example in git, the generated file and `.env` ignored, generation
      works.
- [ ] `docs/README.md` and `docs/local/README.md` exist; `docs/local/` is fully
      ignored except its README. `docs/local/efficiency-remarks.md` exists,
      and `AGENTS.md` §6 has the line that fills it, and the line on a
      prompt offered to the developer, with a worktree prompt's entering,
      leaving and entering again, and the line on a question about a
      decision.
- [ ] A team repository — by Q6, or more than one author in `git log` —
      names the harness's owner in §6, with the rule that the harness
      changes through that owner and that the agent names a rule it added in
      the task's summary, and gives the owner its paths in `CODEOWNERS` where
      the platform enforces it.
- [ ] Where the formatter formats Markdown, a wide table of the harness has
      `<!-- prettier-ignore -->` above it, and §4 names the rule next to the
      formatter.
- [ ] `.claude/README.md` is a map with links; the command index is in
      `.claude/COMMANDS.md`; nothing inside `commands/` is not a command.
- [ ] `.claude/project-profile.md` exists if any shared plugin is installed.
- [ ] The plugin set is recorded where Q10 put it — `enabledPlugins` in
      `.claude/settings.json` or `settings.local.json` — and the same file
      declares every marketplace it names in `extraKnownMarketplaces` —
      `mluk-work-agent-tools` with `autoUpdate` (and `ref` when Q10 pinned a
      release), `claude-plugins-official` when its plugins are on — and none
      of them is one the catalogue marks replaced.
- [ ] With `work-tracker`, the profile's `## Tracker` names the system on its
      `System` line and says how a processed answer is acknowledged — a
      reaction, or ask each time — and holds `day hours` when the working
      day is not 8 h.
- [ ] No harness file contains a secret, an absolute path, or a person's name.
- [ ] The onboarding command installs, on a yes and at local scope, the
      declared plugins this checkout lacks, prints `AGENTS.md` §2's commands
      as blocks, lists the plugins' commands from their files, and runs:
      a green table — or rows with concrete actions.

Then report: what was created, what was changed, what was left out and why, and
which questions are still open.
