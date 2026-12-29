# GodProject

A personal AI engineering harness: the orchestration workspace that sits above personal projects. It produces no application code — agent sessions started here orchestrate, configure and review **target projects**, each an independent git repo with its own rules.

Public template: the target list in `bin/repos` and the skill selection in `.opencode/skills/` are personal — clone this repo and replace them with yours.

## How it works

```text
GodProject/                        ← sessions start here (or in any target below)
├── AGENTS.md                      ← the umbrella rules (orchestration, lifecycle, how-to-code, guardrails)
├── CLAUDE.md → AGENTS.md          ← same rules, readable by Claude Code
├── opencode.json                  ← project config: permissions baseline
├── .github/workflows/             ← CI: PR titles must follow conventional commits
├── .opencode/skills/              ← your own + vendored skills (one folder per skill,
│                                    each vendored skill carries an UPSTREAM.md)
├── .opencode/agent/               ← dedicated subagents: code-spike, feature-implementer, reviewer, simplify-pass
├── .opencode/agents.md            ← agents ledger (spot recurring agent kinds)
├── bin/repos                      ← target clones: status, clone (first install), update
├── projects/                      ← working knowledge per target (context, decisions, retex)
└── repos/                         ← gitignored: target clones
    └── perso/<repo>               ← personal projects (add groups as your life needs them)
```

Layering, top to bottom: these rules load in every session under this folder; a target project's own `AGENTS.md`/`CLAUDE.md` overrides them inside that project. OpenCode discovers ancestor skill folders automatically, so every skill in `.opencode/skills/` is visible in every session under this workspace — no wiring needed.

## Lifecycle — epics and stories on GitHub

Delivery runs on **GitHub Issues + Projects** (no external tracker): **epic** and **story** issues (`epic` / `story` / `comp:<component>` labels), stories chained as sub-issues of their epic, the board on the « GodProject » project (native `Status` field: Todo / In Progress / Done). One story in flight at a time, each derived from the epic Trajectory; PRs open as drafts with conventional-commit titles (`type(scope): subject (#n)` — CI-validated), `Closes #n` closes the story. `main` is protected: PR-only merges, no direct push, no force-push, no deletion. The `epic-lifecycle` and `feature-worktree` skills drive the whole cycle — scheme in [`.opencode/skills/epic-lifecycle/references/lifecycle-scheme.md`](.opencode/skills/epic-lifecycle/references/lifecycle-scheme.md).

## Install

Clone (anywhere works; use the same path if you plan to use the optional global layer below):

```bash
git clone git@github.com:Pauldatcom/GodProject.git ~/Documents/private/GodProject
```

Then clone your targets:

```bash
bin/repos status        # what is cloned, missing, ahead/behind
bin/repos clone         # interactive, one confirm per repo
bin/repos update        # fetch + fast-forward (stops if a clone is dirty)
bin/epic-export <epic>   # export an epic's full context to projects/exports/epic-<n>.md
```

Make the list yours: edit `REPOS` in `bin/repos` (`"<group> <name> <git-url>"`, group = folder under `repos/`). Start an OpenCode session anywhere inside the repo — rules and skills load automatically.

## Skills

- **Your own**: flat in `.opencode/skills/<name>/SKILL.md`, tracked in this repo.
- **Vendored from external packs**: copied verbatim into `.opencode/skills/<name>/` with an `UPSTREAM.md` recording the source repo, commit, license and update procedure (mirrors the provenance discipline of a good harness: what came from where, how to refresh it). Currently vendored: `grilling`, `grill-me`, `grill-with-docs`, `domain-modeling`, `codebase-design`, `diagnosing-bugs`, `tdd`, `code-review`, `writing-for-agents` (mattpocock/skills), `emil-design-eng`, `animate`, `animation-performance`, `fix-layout-shift` (emilkowalski/skills), `security-audit` (cloudflare), `unslop` (heydamir), `reverse-api-engineer` (kalil0321), `ddia-systems`, `working-with-legacy-code` (wondelai/skills), plus the generated `hf-cli`.
- **Keep the list small**: every skill description is injected into every session, so a bloated selection dilutes discovery and costs context.
- **Heavy tool-skills** (bundled app runtimes, e.g. [archify](https://github.com/tt-a1i/archify)) are not vendored — install them out-of-band if you want them (for example into `~/.agents/skills/`, which OpenCode picks up everywhere).
- **Home-grown**: `epic-lifecycle` (build and chain epics on GitHub Issues + Projects), `feature-worktree` (develop one story end-to-end: worktree → gates → draft PR → merge).

## Optional: load this harness in every session on your machine

By default these rules apply only to sessions started under this folder. To layer them above everything (every project, every client), point your global OpenCode config at this clone — in `~/.config/opencode/opencode.json`:

```json
{
  "skills": { "paths": ["~/Documents/private/GodProject/.opencode/skills"] },
  "instructions": ["~/Documents/private/GodProject/AGENTS.md"]
}
```

Project configs and project skill folders keep priority over this global layer, so a project with its own harness stays in control.

## License

MIT — see [LICENSE](LICENSE).
