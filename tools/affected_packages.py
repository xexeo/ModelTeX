#!/usr/bin/env python3
"""Compute conservative affected module set using the manifest dependency candidates."""
import json
from pathlib import Path
import subprocess
import sys
root=Path(__file__).resolve().parent.parent
packages=json.loads((root/"packages.yml").read_text(encoding="utf-8"))["packages"]
known={p["slug"] for p in packages}
if len(sys.argv)!=3:raise SystemExit("Usage: affected_packages.py BASE HEAD")
paths=subprocess.check_output(["git","-C",str(root),"diff","--name-only","--no-renames",sys.argv[1],sys.argv[2]],text=True).splitlines()
affected=set()
for f in paths:
    parts=f.split("/")
    if len(parts)>2 and parts[0]=="packages" and parts[1] in known:
        affected.add(parts[1])
    else:affected=known.copy();break
if "base" in affected:affected=known.copy()
while True:
    dependents={p["slug"] for p in packages if affected.intersection(p.get("candidate_module_dependencies",[]))}
    new=affected|dependents
    if new==affected:break
    affected=new
print(json.dumps(sorted(affected)))
