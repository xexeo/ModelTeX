#!/usr/bin/env python3
"""Normalize repository and Pages links in Markdown guidance, preserving local rules."""
import json
import os
from pathlib import Path
import re

root=Path(__file__).resolve().parent.parent
os.chdir(root)
manifest=json.loads(Path("packages.yml").read_text(encoding="utf-8"))
slugs={p["slug"] for p in manifest["packages"]}
alt="|".join(re.escape(x) for x in sorted(slugs,key=len,reverse=True))
page=re.compile(r'https://xexeo\.github\.io/ModelTeX-('+alt+r')(?=[/\s)\]"\'<>?#]|$)',re.I)
repo=re.compile(r'https://github\.com/xexeo/ModelTeX-('+alt+r')(?=[/\s)\]"\'<>?#]|$)(?:/(blob|tree)/([^/\s)\]"\'<>?#]+))?',re.I)
paths=[Path("TODO.md"),Path("TODOLIST.md"),Path("README.md")]
for p in manifest["packages"]:
    folder=Path(p["path"])
    for f in folder.rglob("*.md"):
        if f.name.lower() in ("readme.md","agents.md"):paths.append(f)
modified=[]
for f in paths:
    if not f.is_file():continue
    raw=f.read_bytes()
    try: text=raw.decode("utf-8"); recode=False
    except UnicodeDecodeError:
        try: text=raw.decode("cp1252"); recode=True
        except UnicodeDecodeError:
            print("SKIP unknown encoding",f); continue
        print("Convert Windows-1252 to UTF-8:",f)
    s=page.sub(lambda m:"https://xexeo.github.io/ModelTeX/"+m[1].lower(),text)
    s=repo.sub(lambda m:"https://github.com/xexeo/ModelTeX/"+(m[2] or "tree")+"/main/packages/"+m[1].lower(),s)
    if f.name=="AGENTS.md" and f.parts[0]=="packages" and "Monorepository precedence" not in s:
        base=Path(os.path.relpath("AGENTS.md",f.parent)).as_posix()
        omg=Path(os.path.relpath("OMGDD.md",f.parent)).as_posix()
        s=f"> **Monorepository precedence.** Read [{base}]({base}) and [{omg}]({omg}) in the current checkout. This directory is the package module. Keep package-specific technical rules below; any legacy instruction to create a separate Git repository, push to an old repository, or deploy individual GitHub Pages is superseded by the root rules.\n\n"+s
        s=s.replace("https://github.com/xexeo/ModelTeX/blob/main/AGENTS.md",base).replace("https://github.com/xexeo/ModelTeX/blob/main/OMGDD.md",omg)
    if s!=text or recode:
        f.write_text(s,encoding="utf-8")
        modified.append(str(f))
print("Normalized",len(modified),"Markdown files:")
print("\n".join(modified))
