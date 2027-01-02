#!/usr/bin/env python3
"""Assemble the CTAN upload (.build/ctan/modeltex.zip). Does not upload anything.

Steps: write the master modeltex.ins from the per-package .ins files, stage the
sources, unpack them in a clean tree, check the generated runtime files against
the per-package .ins output, build the general manual, and zip.
"""
import concurrent.futures as cf
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parent.parent
PKGS = ROOT / "packages"
OUT = ROOT / ".build" / "ctan"
CACHE = ROOT / ".build" / "ctan-figures"
JOBS = max(1, (os.cpu_count() or 2) - 1)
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


def is_script(name):
    return name.endswith((".py", ".py3"))


def master_ins(scripts=False):
    """Scripts get their own batch file: TeX on Windows refuses to write .py files,
    and that must not stop the installation of the packages."""
    what = "modeltex-scripts.ins -- unpacks the optional Python tools" if scripts \
        else "modeltex.ins -- unpacks every ModelTeX runtime file: pdftex modeltex.ins"
    out = ["%% " + what,
           r"\input docstrip.tex", r"\keepsilent", r"\askforoverwritefalse",
           r"\usedir{tex/latex/modeltex}",
           # MiKTeX's plain `tex` writes accented letters as ^^c3^^a9.
           r"\ifx\pdftexversion\undefined\ifx\directlua\undefined",
           r"  \Msg{*** Use pdftex: the tex program of some systems garbles accented letters.}",
           r"\fi\fi"]
    declared, groups = {}, []
    for slug, pre, name, src in entries():
        if is_script(name) != scripts:
            continue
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


def tex_env():
    """On Windows TeX refuses to write files whose extension is in PATHEXT.

    Some packages generate .py helpers, so drop those extensions for TeX runs.
    """
    env = dict(os.environ)
    if os.name == "nt":
        env["PATHEXT"] = ".COM;.EXE;.BAT;.CMD"
    return env


def run(cwd, *cmd, env=None):
    r = subprocess.run(cmd, cwd=cwd, env=env or tex_env(), capture_output=True,
                       stdin=subprocess.DEVNULL, timeout=1800)
    if r.returncode:
        raise SystemExit(f"FAILED in {cwd}: {' '.join(cmd)}\n" + r.stdout[-2500:].decode(errors="replace"))


def body(path):
    return [l for l in path.read_text(encoding="utf-8", errors="replace").splitlines()
            if not l.startswith(("%%", "--%%", "\\endinput"))]


def stage(source, target):
    """Copy a text file with LF line endings, as CTAN asks."""
    target.write_bytes(source.read_bytes().replace(b"\r\n", b"\n"))


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    src, tex, doc = TOP / "source", TOP / "tex", TOP / "doc"
    for d in (src, tex, doc):
        d.mkdir(parents=True)
    for f in ("README.md", "LICENSE.txt"):
        stage(ROOT / "ctan" / f, TOP / f)
    for f in ("modeltex.dtx", "modeltex-manual.ins"):
        stage(ROOT / "ctan" / f, src / f)
    shutil.copy(ROOT / "logo.png", src / "modeltex-logo.png")
    (src / "modeltex.ins").write_bytes(master_ins().encode("utf-8"))
    (src / "modeltex-scripts.ins").write_bytes(master_ins(True).encode("utf-8"))
    slugs = []
    for d in sorted(p for p in PKGS.iterdir() if p.is_dir()):
        stage(d / f"modeltex-{d.name}.dtx", src / f"modeltex-{d.name}.dtx")
        slugs.append(d.name)
    for f in ("modeltex-doc.sty", "modeltex-quickref.sty"):
        stage(PKGS / "base" / f, tex / f)

    # 1. Clean unpack with the master batch file only.
    work = OUT / "work"
    shutil.copytree(src, work)
    for ins in ("modeltex.ins", "modeltex-scripts.ins"):
        run(work, "pdftex", "-interaction=nonstopmode", "-halt-on-error", ins)

    # 2. The master batch file must produce what the per-package ones produce.
    ref = OUT / "ref"

    def unpack(s):
        d = ref / s
        (d / "examples").mkdir(parents=True)
        for ext in ("dtx", "ins"):
            shutil.copy(PKGS / s / f"modeltex-{s}.{ext}", d)
        run(d, "pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"modeltex-{s}.ins")

    with cf.ThreadPoolExecutor(JOBS) as ex:
        list(ex.map(unpack, slugs))
    bad = []
    for s, _, name, _ in entries():
        if not (work / name).exists() or body(work / name) != body(ref / s / name):
            bad.append(name)
    if bad:
        raise SystemExit(f"master .ins differs for {len(bad)} file(s): {bad[:10]}")
    for f in tex.iterdir():
        shutil.copy(f, work)
    print("runtime files:", len(list(entries())) + 2, flush=True)

    # 3. Figures and general manual, using only what was just unpacked.
    # The empty last entry keeps the TeX distribution search path.
    env = dict(tex_env(), TEXINPUTS=os.pathsep.join(
        [".", os.environ.get("MTX_EXTRA_TEXINPUTS", ""), ""]))
    run(work, "pdftex", "-interaction=nonstopmode", "-halt-on-error", "modeltex-manual.ins")
    figs = sorted(work.glob("fig-*.tex"))
    # A figure is recompiled when its source or any runtime file changed.
    state = hashlib.sha256()
    for f in sorted(p for p in work.iterdir() if RUNTIME.search(p.name)):
        state.update(f.name.encode() + f.read_bytes())
    CACHE.mkdir(parents=True, exist_ok=True)

    def figure(f):
        key = hashlib.sha256(state.digest() + f.read_bytes()).hexdigest()[:24]
        cached = CACHE / f"{f.stem}-{key}.pdf"
        if not cached.exists():
            run(work, "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                "-no-shell-escape", f.name, env=env)
            for old in CACHE.glob(f"{f.stem}-" + "?" * 24 + ".pdf"):
                old.unlink()
            shutil.copy(f.with_suffix(".pdf"), cached)
            return 1
        shutil.copy(cached, f.with_suffix(".pdf"))
        return 0

    with cf.ThreadPoolExecutor(JOBS) as ex:
        print("figures:", len(figs), "compiled:", sum(ex.map(figure, figs)), flush=True)
    for _ in range(3):
        run(work, "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
            "-no-shell-escape", "modeltex.dtx", env=env)
    shutil.copy(work / "modeltex.pdf", doc)

    # 4. Ready-to-unzip TDS tree, placed next to the top directory as CTAN accepts.
    tds = OUT / "tds"
    places = {tds / "doc/latex/modeltex": [TOP / "README.md", TOP / "LICENSE.txt", doc / "modeltex.pdf"],
              tds / "source/latex/modeltex": sorted(src.iterdir()),
              tds / "tex/latex/modeltex": sorted(tex.iterdir())}
    for _, _, name, _ in entries():
        kind = "scripts/modeltex" if is_script(name) else "tex/latex/modeltex"
        places.setdefault(tds / kind, []).append(work / name)
    for d, files in places.items():
        d.mkdir(parents=True, exist_ok=True)
        for f in files:
            shutil.copy(f, d)
    pack(OUT / "modeltex.tds.zip", tds, sorted(tds.rglob("*")))
    pack(OUT / "modeltex.zip", TOP.parent, sorted(TOP.rglob("*")), OUT / "modeltex.tds.zip")


def pack(archive, base, files, *extra):
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for f in [*files, *extra]:
            if f.is_file():
                # Set the Unix mode in the entry itself: chmod cannot on Windows.
                name = f.name if f in extra else f.relative_to(base).as_posix()
                info = zipfile.ZipInfo.from_file(f, name)
                info.external_attr = 0o100644 << 16
                info.create_system = 3
                z.writestr(info, f.read_bytes(), zipfile.ZIP_DEFLATED)
    print(archive, f"{archive.stat().st_size / 1e6:.1f} MB", flush=True)


if __name__ == "__main__":
    main()
