#!/usr/bin/env python3
"""Check source heads against the one-time import lock; do not change source repos."""
import json
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent.parent
lock=json.loads((root/"migration/source-lock.json").read_text(encoding="utf-8"))
changes=[]
for entry in lock["packages"]:
    url="https://github.com/"+entry["repository"]+".git"
    ref="refs/heads/"+entry["default_branch"]
    r=subprocess.run(["git","ls-remote","--exit-code",url,ref],capture_output=True,text=True,check=True)
    sha=r.stdout.split()[0]
    if sha!=entry["source_commit"]:
        changes.append(dict(slug=entry["slug"],imported=entry["source_commit"],current=sha))
        print("DRIFT",entry["slug"],sha,flush=True)
print(json.dumps({"checked":len(lock["packages"]),"changed":changes},indent=2))
if changes:raise SystemExit(1)
