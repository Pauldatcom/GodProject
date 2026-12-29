# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Check vendored skills for upstream drift.

Parses every .opencode/skills/*/UPSTREAM.md for the upstream repo and the
vendored commit, asks the GitHub API for each upstream's default-branch HEAD,
and prints a markdown report of the skills that are behind. Stdlib only —
run with `uv run .github/scripts/check_upstreams.py`.

Exit code is always 0: the caller (skills-updates.yml) decides what to do
with the report. Skills without a git upstream (e.g. hf-cli, generated) are
listed as skipped. GH_TOKEN from the environment authenticates the API calls.
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / ".opencode" / "skills"
UPSTREAM_RE = re.compile(r"\*\*Upstream\*\*: https://github\.com/([^/\s]+)/([^/\s)]+)")
SHA_RE = re.compile(r"commit `([0-9a-f]{7,40})`")

headers = {"Accept": "application/vnd.github+json"}
if token := os.environ.get("GH_TOKEN"):
    headers["Authorization"] = f"Bearer {token}"


def api(url: str) -> dict:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as resp:  # noqa: S310 - https only
        return json.load(resp)


def default_branch(owner: str, repo: str) -> str:
    return api(f"https://api.github.com/repos/{owner}/{repo}")["default_branch"]


def head_sha(owner: str, repo: str, branch: str) -> str:
    return api(f"https://api.github.com/repos/{owner}/{repo}/commits/{branch}")["sha"]


def main() -> None:
    branches: dict[tuple[str, str], str] = {}
    heads: dict[tuple[str, str], str] = {}
    stale: list[tuple[str, str, str, str]] = []
    skipped: list[str] = []

    for skill in sorted(SKILLS.iterdir()):
        upstream = skill / "UPSTREAM.md"
        if not upstream.is_file():
            continue
        text = upstream.read_text(encoding="utf-8")
        match = UPSTREAM_RE.search(text)
        sha = SHA_RE.search(text)
        if not match or not sha:
            skipped.append(skill.name)
            continue
        owner, repo = match.group(1), match.group(2).removesuffix(".git")
        key = (owner, repo)
        if key not in branches:
            branches[key] = default_branch(owner, repo)
            heads[key] = head_sha(owner, repo, branches[key])
        vendored, current = sha.group(1), heads[key]
        if vendored != current and not current.startswith(vendored):
            stale.append((skill.name, f"{owner}/{repo}", vendored[:12], current[:12]))

    print("| Skill | Upstream | Vendored | Upstream HEAD |")
    print("|---|---|---|---|")
    for name, repo, vendored, current in stale:
        print(f"| {name} | {repo} | `{vendored}` | `{current}` |")
    if skipped:
        print()
        print("Skipped (no git upstream recorded): " + ", ".join(f"`{s}`" for s in skipped))
    if not stale:
        print()
        print("All vendored skills are current.")


if __name__ == "__main__":
    main()