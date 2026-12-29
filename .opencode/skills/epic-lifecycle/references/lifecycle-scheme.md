# Lifecycle scheme — epics and stories on GitHub Issues + Projects

Reference for the `epic-lifecycle` skill. The GitHub-native mapping of a PDCA issue
cycle: **Issues** carry the content, **the Project** carries the board, **sub-issues**
chain stories to their epic, **linked PRs** carry the review state.

## Tracking

| Object | Lives in | Notes |
|---|---|---|
| Epic | Issue labeled `epic` | Body per the PRD template below; the epic carries the intent |
| Story | Issue labeled `story`, **sub-issue of the epic** | One chained increment of the epic Trajectory; `Closes #n` in its PR closes it |
| Debt | Issue labeled `debt` | Inventory of known gaps left open by a story closure |
| Component | Label `comp:<name>` | Mandatory classification on every epic and story (inherited) |
| Board | Project « GodProject » (Pauldatcom, number 3) | Field `Status` (native single-select) + linked PRs |

## Status field (native, single select)

| Status | Means | Gate |
|---|---|---|
| **Todo** | Backlog — collected, not started | The default on creation; an epic with an unfilled hypothesis or metric stays here |
| **In Progress** | A story is being developed | Set when the story's worktree exists |
| **Done** | Shipped and verified | Only through the closure gate below |
| *(closed, not Done)* | Dropped | Close the issue with an Act comment — never silently |

The review state lives on the **linked pull request** (draft → ready → merged), not in
Status: a story with an open PR stays *In Progress* with the PR linked on the issue.

## Epic PRD template (compact, PDCA)

An epic is **a PDCA cycle on one hypothesis** taken from a broader initiative. The
epic is the dev's intent — a reformulation of the kick-off in their own words; the
stories are the chained *Do* steps.

```markdown
## Hypothesis (P)
<one-liner: the bet. Initiative + scope lines. Component label.>

## Metric & safeguards (C)
🔑 key metric (validates or refutes the hypothesis) · 🦺 safeguards

## Stories — one at a time (D)
| Next story | Importance | Issue |
Trajectory: 1. … 2. … 3. …  (one line per chained increment)

## Act (rule)
hypothesis holds → close epic, next hypothesis | partial → iterate (the gap is the
next story) | refuted → close dropped, back to the initiative

## Acceptance & verification
- [ ] criterion — how verified

## Open questions
| Question | How it gets settled |
```

Quality bar: skimmable under two minutes; the hypothesis and the metric are the
core; every open question blocks *In Progress*; no section duplicates GitHub's
native fields (status, assignee, labels).

## Working rules

- **Always scope code work to an issue.** No issue → create one (label `story`,
  sub-issue of its epic) before writing code.
- **Structure: Epic > Story > PR. One story in flight at a time** — scope, build,
  ship and verify one story before creating the next. Never prepare a batch upfront.
- **Branches**: `<n>-<slug>` from the story issue number (e.g. `12-skill-archify`),
  inside a dedicated worktree (feature-worktree skill). A merged branch is never
  left open — remote auto-deleted on merge via `delete_branch_on_merge`, local
  force-deleted after the squash merge; restored only on need.
- **Commits**: conventional commits. **PR titles**: `type(scope)?: subject (#n)` —
  validated by CI (`pr-title` workflow), squash merge lands the title on main.
- **PRs open as draft by default**; mark ready for review only on explicit approval.
- **main is protected**: PR-only merges (ruleset `protect-main`), no direct push,
  no force-push, no deletion — for everyone including the owner.
- **Collect before producing**: a request that opens a new subject goes to an epic
  (inventory, sources, open questions, grilling) before any story is produced.
- **Transitions wait for explicit user approval** — never auto-transition an epic
  or auto-merge a PR.

## Review routines

- **Daily** (trigger: "revue du jour" / "daily review"): status sanity of every
  active epic — one story in flight per epic, next-increment readiness, PRs awaiting
  review. Output: one review line per epic.
- **Weekly** (trigger: "revue EPIC" / "weekly review"): Trajectory vs reality —
  divergences appended as dated lines, open questions, Act decisions proposed for
  approval, debt drain triage (label `debt`).

Both review **epic preparation** — the state of the cycle, not individual code
diffs (per-story PR reviews belong to feature-worktree).