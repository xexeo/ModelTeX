#!/usr/bin/env python3
"""Safely retire the 110 legacy xexeo/ModelTeX-* GitHub repositories.

Per migration/LEGACY_BACKUP.md:
- NEVER touches xexeo/ModelTeX (the canonical monorepo hub).
- Operates ONLY on repositories listed in migration/source-lock.json.
- For each legacy repo:
    1. Disables legacy GitHub Pages (DELETE /repos/{owner}/{repo}/pages) if active.
    2. Updates description & homepage to point to https://xexeo.github.io/ModelTeX/.
    3. Archives the repository (PATCH /repos/{owner}/{repo} archived=true).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOCK = ROOT / "migration" / "source-lock.json"


def gh_api(method: str, endpoint: str, fields: dict[str, object] | None = None) -> tuple[int, str]:
    cmd = ["gh", "api", "-X", method, endpoint]
    if fields:
        for k, v in fields.items():
            if isinstance(v, bool):
                cmd += ["-F", f"{k}={'true' if v else 'false'}"]
            else:
                cmd += ["-f", f"{k}={v}"]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
    return res.returncode, res.stdout.strip()


def retire_one(repo_full: str, slug: str, dry_run: bool) -> tuple[str, bool, str]:
    if repo_full.lower() == "xexeo/modeltex" or not repo_full.startswith("xexeo/ModelTeX-"):
        return (repo_full, False, "SAFETY REFUSAL: not a legacy ModelTeX-* repo")
    if dry_run:
        return (repo_full, True, "dry-run: would disable Pages, set redirect desc, and archive")

    # 1. Disable legacy GitHub Pages (404 if already disabled — harmless)
    gh_api("DELETE", f"repos/{repo_full}/pages")

    # 2. Point description & homepage to the canonical monorepo before archiving
    desc = f"[ARCHIVED — moved to xexeo/ModelTeX] Legacy repository for modeltex-{slug}. Canonical source: https://github.com/xexeo/ModelTeX/tree/main/packages/{slug}"
    homepage = f"https://xexeo.github.io/ModelTeX/{slug}/"
    rc, out = gh_api("PATCH", f"repos/{repo_full}", {
        "description": desc,
        "homepage": homepage,
        "archived": True,
    })
    if rc != 0:
        return (repo_full, False, f"PATCH failed: {out[:200]}")
    return (repo_full, True, "archived + pages disabled")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--execute", action="store_true", help="Actually archive legacy repos (default is dry-run)")
    args = ap.parse_args()

    lock_data = json.loads(LOCK.read_text(encoding="utf-8"))
    items = []
    if isinstance(lock_data, dict) and "packages" in lock_data:
        entries = lock_data["packages"]
        if isinstance(entries, dict):
            for slug, info in entries.items():
                repo = info.get("repository") or f"xexeo/ModelTeX-{slug}"
                items.append((repo, slug))
        elif isinstance(entries, list):
            for info in entries:
                slug = info["slug"]
                repo = info.get("repository") or f"xexeo/ModelTeX-{slug}"
                items.append((repo, slug))
    print(f"Found {len(items)} legacy repos in migration/source-lock.json (execute={args.execute})")
    if not items:
        return 1

    ok = 0
    failed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(retire_one, repo, slug, not args.execute) for repo, slug in items]
        for fut in concurrent.futures.as_completed(futs):
            repo, success, msg = fut.result()
            if success:
                ok += 1
            else:
                failed.append((repo, msg))
                print(f"FAIL {repo}: {msg}", flush=True)
    print(f"RETIRE_DONE: ok={ok} failed={len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
