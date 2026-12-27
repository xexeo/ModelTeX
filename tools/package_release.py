#!/usr/bin/env python3
"""Export independent, version-qualified module source snapshots. Does not publish tags or CTAN."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

p=argparse.ArgumentParser()
p.add_argument("slug")
p.add_argument("--version",required=True,help="Explicit release version, e.g. 0.8.2")
p.add_argument("--ref",default="HEAD")
p.add_argument("--output",default=".build/dist")
a=p.parse_args()
root=Path(__file__).resolve().parent.parent
m=json.loads((root/"packages.yml").read_text(encoding="utf-8"))
match=next((x for x in m["packages"] if x["slug"]==a.slug),None)
if not match:raise SystemExit("Unknown module")
if not re.fullmatch(r"[0-9]+\.[0-9]+(?:\.[0-9]+)?(?:[-.][A-Za-z0-9.]+)?",a.version):raise SystemExit("Invalid version")
def git(*args):
    return subprocess.check_output(["git","-C",str(root),*args],text=True).strip()
commit=git("rev-parse",a.ref+"^{commit}")
tree=git("rev-parse",commit+":"+match["path"])
dest=(root/a.output).resolve()
dest.mkdir(parents=True,exist_ok=True)
name="modeltex-"+a.slug+"-"+a.version
out=dest/(name+".zip")
record=dest/(name+".json")
if out.exists() or record.exists():raise SystemExit("Refuse to overwrite an existing release")
with out.open("xb") as f:
    subprocess.run(["git","-C",str(root),"archive","--format=zip","--prefix="+name+"/",tree],stdout=f,check=True)
rec={"module":a.slug,"release_version":a.version,"tag":a.slug+"-v"+a.version,
     "commit":commit,"tree":tree,"archive":out.name,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
     "products":match.get("products",[]),"candidate_module_dependencies":match.get("candidate_module_dependencies",[]),
     "scope":"Module source snapshot; verify tests, license, generated versions, dependencies, CTAN/TDS layout before publication."}
record.write_text(json.dumps(rec,indent=2)+"\n",encoding="utf-8")
print(json.dumps(rec,indent=2))
