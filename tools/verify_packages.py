#!/usr/bin/env python3
"""Isolated DocStrip and dual-engine baseline verification over manifest shards."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--shard",type=int,default=0)
    ap.add_argument("--shards",type=int,default=1)
    ap.add_argument("--engine", choices=["pdflatex","lualatex"],required=True)
    ap.add_argument("--only",nargs="+",help="Restrict to named modules for focused retests")
    args=ap.parse_args()
    root=Path(__file__).resolve().parent.parent
    entries=sorted(json.loads((root/"packages.yml").read_text(encoding="utf-8"))["packages"],key=lambda x:x["slug"])
    selected=[p for p in entries if p["slug"] in args.only] if args.only else entries[args.shard::args.shards]
    report={}
    with tempfile.TemporaryDirectory(prefix="modeltex-verify-") as td:
        td=Path(td); styles=td/"styles"; styles.mkdir()
        # Use exactly the committed .sty artifacts as dependency baseline. Extraction
        # below verifies the selected package's own .dtx/.ins in its isolated copy.
        owners={}
        for p in entries:
            for src in sorted({f for pattern in ("*.sty","tikzlibrary*.code.tex","*.lua","*.def","*.cfg") for f in (root/p["path"]).glob(pattern)}):
                if src.name in owners and src.read_bytes()!=(styles/src.name).read_bytes():
                    raise RuntimeError(f"Conflicting owners: {src.name}: {owners[src.name]}, {p['slug']}")
                shutil.copy2(src, styles/src.name);owners[src.name]=p["slug"]
        env=dict(os.environ,TEXINPUTS="."+os.pathsep+str(styles)+os.pathsep+os.environ.get("TEXINPUTS",""),LUAINPUTS="."+os.pathsep+str(styles)+os.pathsep+os.environ.get("LUAINPUTS",""))
        failures=0
        for p in selected:
            slug=p["slug"]; source=root/p["path"]; work=td/slug
            shutil.copytree(source,work)
            cmds=[]; result={"extraction":[],"documents":[],"failures":[],"excluded":[]}
            def run(file,expected_fail=False,exe=args.engine):
                command=[exe,"-interaction=nonstopmode","-halt-on-error","-no-shell-escape",file.name]
                try:
                    r=subprocess.run(command,cwd=work,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=240)
                    ok=(r.returncode!=0 if expected_fail else r.returncode==0)
                    log=r.stdout.decode("utf-8","replace")
                    # Negative fixture must fail with a package diagnostic, not missing dependencies.
                    if expected_fail: ok=ok and "Package " in log and " Error:" in log
                    if not ok: print(f"FAIL {slug}/{file.name}: {log[-2200:]}",flush=True)
                    return ok
                except subprocess.TimeoutExpired:
                    print(f"FAIL {slug}/{file.name}: timeout",flush=True);return False
            ins=sorted(work.glob("*.ins"))
            if not ins: result["failures"].append("No root .ins found")
            for f in ins:
                ok=run(f,exe="pdflatex");result["extraction"].append([f.name,ok])
                if not ok:result["failures"].append(f.name)
            # Compile only standalone source documents; input-only fragments are not test drivers.
            docs=[]
            for f in sorted(work.glob("*.tex")):
                txt=f.read_text(encoding="utf-8",errors="replace")
                if "\\documentclass" in txt:docs.append(f)
            if not docs:result["failures"].append("No standalone TeX sources found")
            for f in docs:
                if slug=="dfd" and f.name in ("ex-gane.tex","ex-yourdon.tex"):
                    reason="Legacy book wrapper needs author-owned input D:/GitHub/Livros/Diagramas; not a self-contained test"
                    result["excluded"].append([f.name,reason])
                    print(f"EXCLUDED {slug}/{f.name}: {reason}",flush=True)
                    continue
                negative=bool("negative-" in f.name)
                ok=run(f,expected_fail=negative)
                result["documents"].append([f.name,ok])
                if not ok:result["failures"].append(f.name)
            for f in sorted(work.glob("*.dtx")):
                # Many manuals depend on figures built by the examples above.
                if "\\documentclass" in f.read_text(encoding="utf-8",errors="replace"):
                    ok=run(f) and run(f)
                    result["documents"].append([f.name,ok])
                    if not ok:result["failures"].append(f.name)
            report[slug]=result
            failures+=len(result["failures"])
            print(f"{slug}: {len(result['extraction'])} extraction(s), {len(result['documents'])} docs/test(s), {len(result['failures'])} failure(s)",flush=True)
        print(json.dumps(report,indent=2))
        if failures:raise SystemExit(1)
if __name__=="__main__":main()
