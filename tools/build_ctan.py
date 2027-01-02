#!/usr/bin/env python3
"""Assemble the CTAN upload (.build/ctan/modeltex.zip). Does not upload anything.

Steps: write the master modeltex.ins from the per-package .ins files, stage the
sources, unpack them in a clean tree, check the generated runtime files against
the per-package .ins output, build the general manual, and zip.
"""
import concurrent.futures as cf
import os
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parent.parent
PKGS = ROOT / "packages"
OUT = ROOT / ".build" / "ctan"
TOP = OUT / "stage" / "modeltex"
RUNTIME = re.compile(r"(\.(sty|def|cfg|lua|py|py3)|\.code\.tex)$")
TOKEN = re.compile(
    r"\\preamble\b(?P<pre>.*?)\\endpreamble|(?P<none>\\nopreamble)"
    r"|\\file\{(?P<name>[^}]+)\}\s*\{(?P<src>(?:\s*\\from\{[^}]+\}\{[^}]+\})+)\s*\}",
    re.S)


def letters(n):
    return "".join("abcdefghij"[int(d)] for d in str(n))


def entries():
    """Yield (slug, preamble text or None or '', file name, \\from list)."""
    for d in sorted(p for p in PKGS.iterdir() if p.is_dir()):
        text = (d / f"modeltex-{d.name}.ins").read_text(encoding="utf-8")
        text = re.sub(r"(?m)^%.*$", "", text)
        preamble = None  # None: docstrip default; "": \nopreamble
        for m in TOKEN.finditer(text):
            if m["pre"] is not None:
                preamble = m["pre"]
            elif m["none"]:
                preamble = ""
            elif RUNTIME.search(m["name"]):
                yield d.name, preamble, m["name"], " ".join(m["src"].split())


def master_ins():
    out = [r"%% modeltex.ins -- unpacks every ModelTeX runtime file: tex modeltex.ins",
           r"\input docstrip.tex", r"\keepsilent", r"\askforoverwritefalse",
           r"\usedir{tex/latex/modeltex}"]
    declared, groups = {}, []
    for slug, pre, name, src in entries():
        if pre and pre not in declared:
            declared[pre] = "mtxpre" + letters(len(declared))
            out += [rf"\declarepreamble\{declared[pre]}" + pre.rstrip() + "\n" + r"\endpreamble"]
        key = (slug, pre)
        if not groups or groups[-1][0] != key or len(groups[-1][1]) == 10:
            groups.append((key, []))
        groups[-1][1].append(rf"  \file{{{name}}}{{{src}}}")
    for (slug, pre), files in groups:
        if pre is None:
            out += [r"\usepreamble\defaultpreamble", r"\usepostamble\defaultpostamble"]
        elif pre == "":
            out += [r"\nopreamble", r"\nopostamble"]
        else:
            out += [rf"\usepreamble\{declared[pre]}", r"\usepostamble\defaultpostamble"]
        out += [r"\generate{"] + files + ["}"]
    return "\n".join(out + [r"\endbatchfile", ""])


def run(cwd, *cmd, env=None):
    r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, timeout=1800)
    if r.returncode:
        raise SystemExit(f"FAILED in {cwd}: {' '.join(cmd)}\n" + r.stdout[-2500:].decode(errors="replace"))


def body(path):
    return [l for l in path.read_text(encoding="utf-8", errors="replace").splitlines()
            if not l.startswith(("%%", "--%%", "\\endinput"))]


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    src, tex, doc = TOP / "source", TOP / "tex", TOP / "doc"
    for d in (src, tex, doc):
        d.mkdir(parents=True)
    for f in ("README.md", "LICENSE.txt"):
        shutil.copy(ROOT / "ctan" / f, TOP / f)
    for f in ("modeltex.dtx", "modeltex-manual.ins"):
        shutil.copy(ROOT / "ctan" / f, src / f)
    (src / "modeltex.ins").write_text(master_ins(), encoding="utf-8")
    slugs = []
    for d in sorted(p for p in PKGS.iterdir() if p.is_dir()):
        shutil.copy(d / f"modeltex-{d.name}.dtx", src)
        slugs.append(d.name)
    for f in ("modeltex-doc.sty", "modeltex-quickref.sty"):
        shutil.copy(PKGS / "base" / f, tex / f)

    # 1. Clean unpack with the master batch file only.
    work = OUT / "work"
    shutil.copytree(src, work)
    run(work, "pdftex", "-interaction=nonstopmode", "-halt-on-error", "modeltex.ins")

    # 2. The master batch file must produce what the per-package ones produce.
    ref = OUT / "ref"
    for s in slugs:
        d = ref / s
        (d / "examples").mkdir(parents=True)
        for ext in ("dtx", "ins"):
            shutil.copy(PKGS / s / f"modeltex-{s}.{ext}", d)
        run(d, "pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"modeltex-{s}.ins")
    bad = []
    for s, _, name, _ in entries():
        if not (work / name).exists() or body(work / name) != body(ref / s / name):
            bad.append(name)
    if bad:
        raise SystemExit(f"master .ins differs for {len(bad)} file(s): {bad[:10]}")
    for f in tex.iterdir():
        shutil.copy(f, work)
    print("runtime files:", len(list(entries())) + 2)

    # 3. Figures and general manual, using only what was just unpacked.
    env = dict(os.environ, TEXINPUTS=".:" + os.environ.get("MTX_EXTRA_TEXINPUTS", "") + ":")
    run(work, "pdftex", "-interaction=nonstopmode", "-halt-on-error", "modeltex-manual.ins")
    figs = sorted(work.glob("fig-*.tex"))
    with cf.ThreadPoolExecutor(os.cpu_count()) as ex:
        list(ex.map(lambda f: run(work, "pdflatex", "-interaction=nonstopmode",
                                  "-halt-on-error", "-no-shell-escape", f.name, env=env), figs))
    print("figures:", len(figs))
    for _ in range(3):
        run(work, "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
            "-no-shell-escape", "modeltex.dtx", env=env)
    shutil.copy(work / "modeltex.pdf", doc)

    archive = OUT / "modeltex.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(TOP.rglob("*")):
            if f.is_file():
                f.chmod(0o644)
                z.write(f, f.relative_to(TOP.parent))
    print(archive, f"{archive.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
