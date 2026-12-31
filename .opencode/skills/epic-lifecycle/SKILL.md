---
name: epic-lifecycle
description: Build and chain epics on GitHub Issues + Projects — create an epic per the PDCA template (label epic, component label mandatory, old body preserved as a comment), then drive its stories one at a time, each derived from the epic Trajectory: close a story, propose and create the next. Also runs the daily and weekly epic reviews (preparation state of the board, one story in flight, Trajectory vs reality, Act decisions). Development of each story is delegated to the feature-worktree skill. Use when the user asks to create or rewrite an epic ("crée l'EPIC", "create the epic"), to chain or continue a story ("la Story suivante", "next story", "enchainer"), at story-closure time before a new one starts, or for the daily/weekly review ("revue du jour", "revue EPIC", "daily review", "où en sont les EPICs").
---

# Epic lifecycle

Two responsibilities, in order:

1. **Build** — create an epic properly: labels, body per the PDCA template.
2. **Chain** — drive its stories **one at a time**: each next story is derived from
   the epic Trajectory when the previous one closes. Never a batch.

The epic layer only. Development of each story is **handed off to the
`feature-worktree` skill** (issue → worktree → PR → merge); this skill takes over
again at story closure. GitHub Issues track delivery; the epic body carries the
intent.

## Source of truth

The PRD template, status field, label table, working rules and review routines live
in [references/lifecycle-scheme.md](references/lifecycle-scheme.md) — read it before
authoring or chaining anything.

## Tools

GitHub through the `gh` CLI. Core commands:

```bash
gh issue create --repo Pauldatcom/GodProject --title "…" --body-file <f> \
  --label epic --label comp:<name> --assignee "@me"   # or someone / omit for nobody
gh issue edit <n> --repo Pauldatcom/GodProject --body-file <f>   # rewrite (comment first!)
gh issue comment <n> --repo Pauldatcom/GodProject --body "…"      # historical intro, Act notes
gh project item-add 3 --owner Pauldatcom --url "<issue-url>"      # board the issue
gh project item-edit 3 --owner Pauldatcom --id <item-id> --field Status --value "In Progress"
```

Sub-issue chaining (story → epic) — `-F` (raw integer), `-f` fails with HTTP 422:

```bash
id=$(gh api repos/Pauldatcom/GodProject/issues/<story> --jq .id)
gh api -X POST repos/Pauldatcom/GodProject/issues/<epic>/sub_issues -F sub_issue_id="$id"
```

Status values are the native single-select: `Todo`, `In Progress`, `Done` (see the
scheme for the dropped case). PR review state is carried by the linked PR, not Status.
`item-edit` by name takes `--url <issue-url>` + `--field`/`--value`; `--field` is
refused when addressing by `--id` (GraphQL `--field-id`/`--single-select-option-id`
there instead).

## 1. Build an epic

Trigger: "create/rewrite the epic", a new initiative needing multiple stories.

**Step 0 — grill the kick-off (mandatory).** Before authoring anything, interview the
dev: use the `grill-me`/`grilling` skill to walk the intent down, one question at a
time, until shared understanding (assumptions stated, vague terms clarified, the
hypothesis and metric agreed). No epic gets authored from an ungrilled kick-off. If
the grill raises questions nobody can answer, the epic stays in *Todo* and the
questions go in its Open questions table.

1. **Component label first (mandatory).** Every epic carries at least one `comp:<name>`
   label — it classifies the work (`comp:harness`, `comp:underthehood`, `comp:perso`,
   or add a new one with the user). No component, no epic.
2. **Ask for the assignee before creating**: **current user** → `--assignee "@me"`;
   **someone else** → their login; **nobody** → omit the flag.
3. **Author the body per the PDCA template** (lifecycle-scheme.md): Hypothesis (P),
   Metric & safeguards (C), Stories chained one at a time (D), Act rule, Acceptance &
   verification, Open questions.
4. **Rewriting an existing body?** Preserve the previous one **as an issue comment**
   first ("Historical intro…"), then edit the body.
5. **Status from the filling state.** Unanswered open questions or a missing
   hypothesis/metric keep the epic in *Todo*; *In Progress* only once the PDCA
   sections are filled. Board it (`gh project item-add`) and set the Status.
6. **Create exactly the first story now** (see chaining) — never a batch.

## 2. Chain the stories

Trigger: a story closing (PR merged + issue closed), or "what's next / la Story suivante".

1. **Confirm closure**: PR merged, story issue closed, PR linked on the issue.
2. **Verify the tour: "have we been around the subject?"** Re-read the story scope
   vs what was built: list the angles not covered, the gaps left open. Open gaps go
   to the debt inventory (label `debt`); a gap *in the epic's scope* becomes a
   Trajectory note or the next chained story. A story closes on evidence of the tour,
   never on the merge alone.
3. **Close on a learning.** State the takeaway explicitly — a rule learned, a
   convention set, a gotcha recorded — written into the scheme reference or the
   project knowledge folder. A story that taught nothing gets a "no new learning"
   line in the epic body, not silence.
4. **Read the epic Trajectory** (numbered increments in the body). The next story =
   the next unfinished Trajectory increment, cross-checked against unchecked
   acceptance criteria.
5. **One at a time — never a batch.** Create exactly the next story: sub-issue of the
   epic, labels `story` + inherited `comp:<name>`, summary + body derived from the
   increment, acceptance criteria of its own — and the same assignee question as §1
   asked before the create call. Board it, Status *In Progress* when picked up.
6. **Announce the handoff**: development of the new story goes to `feature-worktree`
   (issue → worktree → PR). This skill does not create worktrees, does not develop,
   does not open PRs.
7. **When no increment remains**: apply the **Act** rule — every criterion checked →
   hypothesis validated, close the epic *Done*; a partial hold → iterate (the gap is
   the next story); refuted → close the epic with an Act comment, back to the
   initiative.
8. **Update the Trajectory** in the epic body when reality diverged from the planned
   increments: append a dated line, never rewrite history silently.

## Recording

Per-story context lives in the feature folders under `projects/<repo>/` (owned by
feature-worktree); this skill only updates the epic body and the board.

## Hard rules

- **Collect before producing.** A request that opens a new subject goes to the epic
  (collect) first; stories only come out of a collected epic.
- **Always scope code work to an issue.**
- **One story in flight at a time.** Never prepare a batch.
- **Transitions and merges wait for explicit user approval.**
- An epic or story never moves to *Done* on a merge alone — the closure gate
  (confirm + tour + learning) applies every time.