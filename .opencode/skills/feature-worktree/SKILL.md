---
name: feature-worktree
description: Develop a story or issue end-to-end on a dedicated git worktree — from issue to pull request. Creates the worktree and branch from main, implements (itself or through the feature-implementer agent), runs the target project's gates, opens a draft PR with a conventional-commit title and Closes #n, waits for explicit approval to mark ready, merges (squash lands the PR title on main) and cleans up. Use when the user says "implemente/développe cette story", "work on #12", "worktree pour cette issue", or when epic-lifecycle hands off a story.
---

# Feature worktree

One story, one worktree, one PR. The dev flow of the lifecycle:

1. **Read before acting**: this file's sibling rules in `AGENTS.md`, the story issue
   (`gh issue view <n>` — scope, acceptance criteria), and the target project's own
   `AGENTS.md`/`CLAUDE.md` under `repos/<group>/<repo>` — its rules win.
2. **Worktree** (never develop on a shared checkout):

   ```bash
   git -C repos/<group>/<repo> worktree add .worktrees/<n>-<slug> -b <n>-<slug> main
   ```

   Branch name = `<issue-number>-<short-slug>` (e.g. `12-skill-archify`).
3. **Implement** — itself on small changes, or delegate to the `feature-implementer`
   agent on a brief (goal, files, constraints, decisions made, what is ruled out).
   Subagents never commit: the parent stages and commits by explicit path.
4. **Gates**: run the target project's own checks (lint, typecheck, tests) and
   iterate until green. No gates exist? Say so and state what stayed unverified.
5. **Commit**: conventional commits (`feat(scope): …`, `fix: …`, `docs: …`).
   Never amend pushed history; never force-push.
6. **PR — draft by default**:

   ```bash
   gh pr create --repo Pauldatcom/<repo> --draft \
     --title "type(scope): subject (#n)" --body "Closes #n

   <what, why, how to verify>"
   ```

   Title validated by the `pr-title` workflow. Link the PR on the story issue.
   Mark **ready for review only on explicit approval**.
7. **Merge on approval**: squash (lands the PR title on main) or merge-commit when
   the user asks for the commit structure to be preserved. `main` is protected —
   merging happens through the PR, never a direct push.
8. **Cleanup**: `Closes #n` closes the story; remove the worktree
   (`git worktree remove`), then delete the local branch with
   `git branch -D <branch>` — a squash merge rewrites the commits, so git sees
   the branch as unmerged. The remote branch is auto-deleted on merge by the
   repo setting `delete_branch_on_merge` (no manual step). A deleted branch is
   restorable if ever needed: GitHub "Restore branch" on the merged PR for the
   remote, `git reflog` for the local commit. Rule: a merged branch is never
   left open. Update the board (`gh project item-edit … --field Status --value
   Done` only through the closure gate), and hand back to `epic-lifecycle` for
   the next chained story.

## Hard rules

- One story in flight at a time; one PR per story.
- Draft PRs by default; ready-for-review and merges wait for explicit approval.
- Never push directly to `main` (protected: PR-only, no force-push, no deletion).
- The target project's conventions win over these defaults.