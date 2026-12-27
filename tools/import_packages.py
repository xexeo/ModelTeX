#!/usr/bin/env python3
"""Import full default-branch histories as ordinary directories. No old repo is changed."""
import argparse
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

BRANCH = "migration/monorepo"

def git(*args, env=None, data=None, capture=True):
    r = subprocess.run(["git", *args], env=env, input=data, text=True,
                       stdout=subprocess.PIPE if capture else None, check=True)
    return r.stdout.strip() if capture else ""

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", default="packages.yml")
    p.add_argument("--verify-only", action="store_true")
    args = p.parse_args()
    root = Path(git("rev-parse", "--show-toplevel"))
    os.chdir(root)
    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    packages = manifest["packages"]
    if len(packages) != len({entry["slug"] for entry in packages}):
        raise RuntimeError("Duplicate slug")
    for entry in packages:
        slug, repo = entry["slug"], entry["repository"]
        if (not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug)
                or repo.lower() != "xexeo/modeltex-" + slug
                or entry["visibility"] != "public"
                or entry["path"] != "packages/" + slug):
            raise RuntimeError(f"Unsafe or unexpected source {entry}")
    lockpath = Path("migration/source-lock.json")
    if args.verify_only:
        lock = json.loads(lockpath.read_text(encoding="utf-8"))
        if {e["slug"] for e in lock["packages"]} != {e["slug"] for e in packages}:
            raise RuntimeError("Inventory mismatch")
        for entry in lock["packages"]:
            actual = git("rev-parse", entry["import_commit"] + ":packages/" + entry["slug"])
            if actual != entry["source_tree"]:
                raise RuntimeError(f"Tree differs: {entry['slug']}")
            git("merge-base", "--is-ancestor", entry["source_commit"], "HEAD")
            current = git("rev-parse", "HEAD:packages/" + entry["slug"])
            note = " (changed after import)" if current != actual else ""
            print(f"OK {entry['slug']} {actual}{note}", flush=True)
        print(f"Verified {len(packages)} exact import trees and default-branch histories; current changes reported separately.")
        return
    if git("branch", "--show-current") != BRANCH:
        raise RuntimeError(f"Only {BRANCH} is allowed")
    if git("status", "--porcelain") or lockpath.exists() or Path("packages").exists():
        raise RuntimeError("Require a clean initial migration branch without packages/ or lock")
    if git("rev-parse", "--is-shallow-repository") != "false":
        raise RuntimeError("Require a full, non-shallow clone")
    start = git("rev-parse", "HEAD")
    tip = start
    locked = []
    with tempfile.TemporaryDirectory(prefix="modeltex-import-") as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
        git("read-tree", start, env=env)
        for i, entry in enumerate(packages, 1):
            slug, repo, ref = entry["slug"], entry["repository"], entry["default_branch"]
            url = "https://github.com/" + repo + ".git"
            print(f"[{i}/{len(packages)}] {repo} / {ref}", flush=True)
            # Read source only; fetched commits remain local until the final branch push.
            git("fetch", "--no-tags", "--no-recurse-submodules", url,
                "refs/heads/" + ref, capture=False)
            source = git("rev-parse", "FETCH_HEAD^{commit}")
            tree = git("rev-parse", source + "^{tree}")
            entries = git("ls-tree", "-r", "-z", tree).split("\0")
            if any(e.startswith("160000 ") for e in entries):
                raise RuntimeError(f"Nested submodule in {repo}; manual review required")
            names = [e.split("\t", 1)[1] for e in entries if e]
            folded = [n.casefold() for n in names]
            if len(set(folded)) != len(folded):
                raise RuntimeError(f"Case-insensitive collision in {repo}")
            # Record all advertised refs for later retirement/backup, including tags.
            refs = git("ls-remote", "--refs", "--heads", "--tags", url)
            # Detect Git LFS pointer blobs without checking out or executing source code.
            lfs = subprocess.run(["git", "grep", "-I", "-l", "-e",
                "^version https://git-lfs.github.com/spec/v1$", source],
                stdout=subprocess.PIPE, text=True)
            if lfs.returncode not in (0, 1):
                raise RuntimeError(f"Could not audit LFS pointers in {repo}")
            if lfs.returncode == 0:
                raise RuntimeError(f"LFS pointers in {repo}: preserve assets separately before importing")
            git("read-tree", "--prefix=packages/" + slug + "/", tree, env=env)
            merged = git("write-tree", env=env)
            # Original commits retain their SHAs: the source commit is an actual second parent.
            tip = git("commit-tree", merged, "-p", tip, "-p", source,
                      "-m", f"Import {repo} at {source} under packages/{slug}")
            if git("rev-parse", tip + ":packages/" + slug) != tree:
                raise RuntimeError("Imported tree mismatch: " + slug)
            locked.append({"slug": slug, "repository": repo, "default_branch": ref,
                "source_commit": source, "source_tree": tree,
                "import_commit": tip, "remote_refs": refs.splitlines()})
        report = {"schema": 1, "starting_commit": start, "packages": locked,
                  "scope": "Exact trees and complete ancestry of imported default-branch commits; other refs inventoried, not all necessarily ancestors."}
        blob = git("hash-object", "-w", "--stdin", data=json.dumps(
            report, indent=2, ensure_ascii=False) + "\n")
        git("update-index", "--add", "--cacheinfo", "100644," + blob +
            ",migration/source-lock.json", env=env)
        tip = git("commit-tree", git("write-tree", env=env), "-p", tip,
                  "-m", f"Record exact source commits, trees and refs for {len(locked)} ModelTeX packages")
        for e in locked:
            git("merge-base", "--is-ancestor", e["source_commit"], tip)
            if git("rev-parse", tip + ":packages/" + e["slug"]) != e["source_tree"]:
                raise RuntimeError("Final tree mismatch: " + e["slug"])
    if git("rev-parse", "HEAD") != start or git("status", "--porcelain"):
        raise RuntimeError("Branch or worktree changed during import; no branch update")
    # Fast-forward locally only after ALL checks succeeded. --keep refuses conflicting changes.
    git("reset", "--keep", tip, capture=False)
    print(f"Imported {len(locked)} packages, with histories, into {BRANCH}: {tip}", flush=True)

if __name__ == "__main__":
    main()
