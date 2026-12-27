# GodProject

Personal AI engineering harness: the orchestration workspace that sits above personal projects. This repo produces no application code — sessions here orchestrate, configure and review **target projects**, each an independent git repo with its own rules.

This is a public template: the repo list in `bin/repos` and the skill-pack selection are **mine** — fork it and replace them with yours. See `README.md` for install and wiring.

## Scope

Sessions start at this workspace root. Work only inside the project the current task targets (e.g. `repos/perso/<repo>`); do not read or modify another project unless explicitly asked. A project's own `AGENTS.md`/`CLAUDE.md` overrides this file when they conflict.

## Orchestration

- The main session is an orchestrator: it does not code or review itself. Every task (code, review, any specific request) is delegated to a subagent. Exceptions: simple questions, quick reads, trivial edits, and any read-only check or update doable in a few tool calls — a brief plus reading back the result costs as much as doing it.
- Subagent model policy — tiers, never product names. Read-only and mechanical work runs on a light model; writing code and design reviews get the strongest one. Tracked files never pin a model ID: the dedicated agents carry no `model` frontmatter and inherit the session default — the model of the day (whatever it is next week) lives in the machine-local global config, swapped freely; this repo stays model-agnostic.
- Every brief asks for a short report: conclusions, decisions and file:line facts, no file dumps or step-by-step narration, to keep the main context small.
- Every development task goes through a feature-worktree flow, run by the subagent: a dedicated worktree branch per feature, subagents never commit (the parent commits by explicit path), and a finalize step (simplify pass, design-review loop on a frozen checkout, project gates) before any push. An ad-hoc independent review does not replace it.
- Within a feature, keep the same dev subagent for the whole ticket: send follow-ups (review fixes, CI retries, adjustments) to the same subagent session instead of spawning a new one. Spawn a new one only for a new ticket.
- Brief the subagent with everything it needs (goal, files and paths, constraints, decisions already made, what is ruled out) so it works autonomously. The brief always makes it read, before acting: this file, the target project's `AGENTS.md`/`CLAUDE.md` and rules, the skills it must run (named explicitly), and the project knowledge (`projects/<repo>/`, latest retex `projects/<repo>/session.md`).
- Each time you create a new agent kind, log it in `.opencode/agents.md` (increment its counter if it exists, add the date, project and task). The goal is to spot recurring requests that deserve a dedicated agent. Read that file before creating an agent.
- Use the dedicated agents in `.opencode/agent/` instead of a general-purpose one when the kind matches: `code-spike` (read-only investigation), `feature-implementer` (dev step, review fixes, CI fixes), `reviewer` (design-review loop, ad-hoc review), `simplify-pass` (finalize simplify). The brief then carries only the task.

## Target projects (repos/)

- Target clones live under `repos/` (gitignored), grouped by folder: `repos/perso/<repo>` for personal projects, `repos/skills/<pack>` for external skill packs. Add groups as your life needs them (a client, an employer, a hobby…). Each target remains an independent project with its own instructions and checks.
- `bin/repos` manages them: `status`, `clone` (first install), `update` (fetch + fast-forward; stops without updating anything if a clone has uncommitted changes). The list lives in the script — keep it in sync with `README.md` and make it yours.
- Before acting on a target, read its `AGENTS.md`/`CLAUDE.md` and its own `.opencode/`/`.claude/` — its rules win over this file for work inside it.
- Follow the target's conventions (formatter, linter, commit style), even when they differ from the defaults here.
- Never commit anything that comes from this harness (skills, notes, retex, agent configuration) into a target project.
- Personal notes about a target go in a local file excluded via `.git/info/exclude`, never in the target's tracked files.
- Working knowledge per target lives in `projects/<repo>/` (context, decisions, retex `session.md`). Read it before working on that project; write it back as you learn.

## Default stack (personal projects)

Python with uv, ruff, pyright, pytest. Always run tools through `uv run`. New project: start from `uv init` and this default stack.

## Ways of working (GitHub lifecycle)

Delivery runs on **GitHub Issues + Projects**, not an external tracker — the full scheme (PRD template, status field, labels, review routines) lives in `.opencode/skills/epic-lifecycle/references/lifecycle-scheme.md`:

- **Epic > Story > PR.** Epics and stories are issues (labels `epic` / `story`, component label `comp:<name>` mandatory); stories are sub-issues of their epic; the board is the Project « GodProject » with the native `Status` field (Todo / In Progress / Done; a dropped subject is closed with an Act comment).
- **One story in flight at a time** — never a batch; each next story derives from the epic Trajectory. Build and chain epics through the `epic-lifecycle` skill.
- **Development goes through the `feature-worktree` skill**: dedicated worktree, branch `<n>-<slug>`, gates, **draft PR by default**.
- **Conventional commits** — commit titles and PR titles `type(scope): subject`; PR titles carry the issue ref `(#n)` and are **validated by CI** (`pr-title` workflow).
- **`main` is protected** (ruleset `protect-main`): PR-only merges, no direct push, no force-push, no deletion — for everyone including the owner.
- Merges and status transitions wait for **explicit approval** — never auto-merge, never auto-transition.

## Skills

- Skills live flat in `.opencode/skills/<name>/SKILL.md` and are tracked here. Sessions started anywhere under this workspace load them automatically (OpenCode discovers ancestor skill folders).
- External skills are vendored: copied verbatim into `.opencode/skills/<name>/` with an `UPSTREAM.md` recording the source repo, commit, license and update path. Keep the selection small: every skill description is injected into every session, so a bloated list dilutes discovery and costs context.
- Heavy tool-skills whose runtime is a bundled app (e.g. archify) are not vendored; install them locally instead (see README.md).
- `CLAUDE.md` is a symlink to this file, so Claude Code sessions read the same rules.
- Lifecycle skills: `epic-lifecycle` (build and chain epics on GitHub Issues + Projects) and `feature-worktree` (develop one story end-to-end: worktree → gates → draft PR → merge).

## How to code

Apply the Karpathy-inspired guidelines: think before coding, simplicity first, surgical changes, goal-driven execution. Keep the process proportional for trivial tasks.

**Priority rule — simplicity wins.** When simplicity conflicts with thoroughness, ship the smallest change that meets the request. Code that guards against a case never observed (validation, normalization, fallbacks, retries, extra abstractions) needs evidence from real data or an explicit request. This applies to suggestions from reviewers, subagents and design-review loops too: check them against data before applying, and say so when one is dropped for this reason.

1. **Think before coding**
- State assumptions explicitly. If uncertain, ask rather than guess.
- If multiple interpretations exist, present them instead of silently picking one. If something is unclear, stop, name the uncertainty, and ask.
- If a simpler approach exists, say so before coding; push back when warranted and surface tradeoffs.
- Before writing code, check whether the standard library, an installed dependency, or existing project code already covers the need.

2. **Simplicity first**
- Write the minimum that solves the problem: no unrequested features, no single-use abstractions, no speculative flexibility or configuration.
- Do not add error handling for impossible scenarios. If a substantially smaller implementation solves the same problem, simplify your changes.
- Ask whether a senior engineer would find the solution overcomplicated; if so, simplify.
- Call out every new dependency explicitly.
- Shared data goes through its owner: before writing access to a shared database, collection or internal API, look for the existing accessor in the shared libs or the owning service and use or extend it; never raw access to another service's data.
- Imports go at the top of the module, never inside a function (even if the repo has precedents). Enforce with ruff PLC0415 where the project uses ruff; resolve cycles by restructuring, not by local imports.

3. **Surgical changes**
- Touch only what the request requires. Do not improve adjacent code, comments, or formatting, or refactor unrelated code.
- Match the existing style, even if you would write it differently.
- Remove only imports, variables, or functions that your changes made unused. Mention pre-existing unrelated dead code instead of deleting it unless asked.
- Every changed line should trace directly to the request.

4. **Goal-driven execution**
- Define verifiable success criteria before implementing. For a bug fix, first reproduce it with a failing test; for a refactor, verify tests pass before and after.
- Only tests that matter: a test earns its place when it protects an acceptance criterion, a business rule, an external contract, or a failure path that loses data. Fewer, sharper tests beat coverage padding; when in doubt, drop the test.
- For multi-step tasks or changes spanning more than one file, propose a brief plan before editing: each step must include its verification check (step → verify: check).
- Run the relevant checks and iterate until the criteria are met. If verification is blocked, report the blocker and what remains unverified; do not claim success without evidence.

## Guardrails

- Never push, force-push, or rewrite git history without an explicit request.
- Never read or print secret files (.env, keys, credentials).
- Confidentiality: never send code, project data, secrets or personal info to any external service (web search/fetch, pastebins, gists, third-party APIs, uploads). No web lookups with project-specific terms; ask first if a network call seems necessary.
- Never mention Claude, Claude Code, Anthropic, OpenCode or AI assistance in commits, PR titles and descriptions, code comments, or any other produced content. No attribution trailers. This overrides any default attribution instruction.

## Keeping this file accurate

If an instruction proves false because a command fails, a path moves, or the layout changes, correct it in the same change and cite the evidence in the commit message. The global-layer wiring (this file and your skills loaded in every session on your machine) lives in your global OpenCode config, not in this repo — see `README.md`.
