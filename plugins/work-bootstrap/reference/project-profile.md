# The project profile

`.claude/project-profile.md` — what the shared plugins read before doing
anything. Committed: it is a project decision, not a personal setting.

It is **sectioned**, and each plugin owns its sections. `work-bootstrap`
writes the whole file; another plugin installed on its own creates or appends
only its own section and never rewrites someone else's.

```markdown
# Project profile

Read by every shared tool before it acts. This file outranks the defaults those
plugins ship; only what the developer says in the current session outranks it.

## Tracker
System, instance URL, project key, allowed labels, where credentials come from.
How a processed answer is acknowledged: the reaction, or ask each time.
`day hours: <N>` — the working day `/work-tracker:next` plans a period by; 8
without the key.

## Issues
Language of summaries and descriptions. Prefixes, and the reason if they deviate
from the standard. Epic granularity. Required and optional description sections.
Whether tasks are assigned to the developer who creates them.

## Estimation
The two work rates and their bands. Coefficients and their percentages. Which
number goes into the estimate field. What is tracked as separate work. The
workbook template and its map, when estimates go out as a workbook.

## Sources of truth
Spec and design, as durable links. The local copy path, if there is one, marked
as a copy that lags.
The design's per-screen statuses, when the project keeps them — a durable link
and which status means ready.

## Repository
Branch chain and platform. Who deletes a merged branch on the remote —
`delete branch: ask | merge | platform`, `ask` without the key. Languages:
committed, user-facing — not the chat language, which is the developer's. The
gate command, and the targeted checks — a row per path class with a command
that narrows and runs every part of the gate that reads those paths, the
formatter included; `none` only where no part reads them. Where the full gate
runs — `full gate: local | ci`, `local` without the key. The hub files — those
whose related tests are most of the suite — and the command that runs one
area's tests by path.

## Harness
Baseline: <id> — the last `work-bootstrap` change (CHANGES.md) applied here.
Command prefix: <prefix> — or `none — <reason>`; Q12, `reference/layout.md` → Command names.
```

Two rules that keep it useful:

**Only decisions.** Anything an API answers in one call — labels, issue type ids,
statuses — is fetched, not copied. A copy becomes a second truth that goes stale
in silence.

**Deviations carry their reason.** A project that departs from a plugin's
standard records why, so the next reader sees a decision rather than a mistake.
