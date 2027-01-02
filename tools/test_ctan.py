#!/usr/bin/env python3
"""Test .build/ctan/modeltex.zip as a user would receive it.

Checks the archive layout, installs it by hand (modeltex.ins) and from the TDS
archive, compares both trees, and compiles one document per package from the
installed files only. Usage: test_ctan.py [pdflatex|lualatex|ot1 ...]
"""
import concurrent.futures as cf
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

from build_ctan import JOBS, OUT, tex_env

TEST = OUT.parent / "ctan-test"
TEXT = (".md", ".txt", ".dtx", ".ins", ".sty", ".def", ".lua", ".tex")


def layout(z):
    errors, names = [], z.namelist()
    tops = {n.split("/")[0] for n in names}
    if tops != {"modeltex", "modeltex.tds.zip"}:
        errors.append(f"unexpected top level: {sorted(tops)}")
    for need in ("modeltex/README.md", "modeltex/doc/modeltex.pdf", "modeltex/source/modeltex.ins"):
        if need not in names:
            errors.append(f"missing {need}")
    if len({n.lower() for n in names}) != len(names):
        errors.append("names that differ only in case")
    for i in z.infolist():
        data = z.read(i)
        if not re.fullmatch(r"[A-Za-z0-9._/+-]+", i.filename) or "/." in i.filename:
            errors.append(f"bad name: {i.filename}")
        if i.external_attr >> 16 != 0o100644:
            errors.append(f"bad mode: {i.filename}")
        if not data:
            errors.append(f"empty file: {i.filename}")
        if i.filename.endswith(TEXT):
            if b"\r" in data:
                errors.append(f"CR line ending: {i.filename}")
            if data.startswith(b"\xef\xbb\xbf"):
                errors.append(f"BOM: {i.filename}")
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                errors.append(f"not UTF-8: {i.filename}")
        if re.search(r"\.(aux|log|toc|out|sty|def|synctex\.gz|bak)$", i.filename) \
                and "/tex/" not in i.filename:
            errors.append(f"generated file: {i.filename}")
    return errors


def main():
    cases = sys.argv[1:] or ["pdflatex", "lualatex", "ot1"]
    shutil.rmtree(TEST, ignore_errors=True)
    TEST.mkdir(parents=True)
    with zipfile.ZipFile(OUT / "modeltex.zip") as z:
        errors = layout(z)
        z.extractall(TEST / "zip")
    print("layout:", errors or "ok", flush=True)

    with zipfile.ZipFile(TEST / "zip/modeltex.tds.zip") as z:
        z.extractall(TEST / "tds")
    auto = TEST / "tds/tex/latex/modeltex"
    src, hand = TEST / "zip/modeltex/source", TEST / "hand/tex/latex/modeltex"
    hand.mkdir(parents=True)
    for ins in ("modeltex.ins", "modeltex-manual.ins"):
        r = subprocess.run(["pdftex", "-interaction=nonstopmode", ins], cwd=src,
                           capture_output=True, stdin=subprocess.DEVNULL)
        if r.returncode:
            errors.append(f"{ins}: " + r.stdout[-400:].decode(errors="replace"))
    for f in [*src.iterdir(), *(TEST / "zip/modeltex/tex").iterdir()]:
        if re.search(r"(\.(sty|def|lua)|\.code\.tex)$", f.name):
            shutil.copy(f, hand)
    a, b = ({f.name: f.read_bytes().replace(b"\r\n", b"\n") for f in d.iterdir()} for d in (auto, hand))
    differ = sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))
    if differ:
        errors.append(f"hand and TDS installs differ: {differ[:8]}")
    print("installed files:", len(a), "by TDS,", len(b), "by hand; differing:", len(differ), flush=True)

    env = dict(tex_env(), TEXINPUTS=os.pathsep.join([".", auto.as_posix() + "//", ""]))
    figs = sorted(src.glob("fig-*.tex"))

    def compile_one(case, fig):
        d = TEST / case / fig.stem
        d.mkdir(parents=True)
        text = fig.read_text(encoding="utf-8")
        if case == "ot1":
            text = text.replace("\\usepackage[T1]{fontenc}\n", "")
        (d / fig.name).write_text(text, encoding="utf-8", newline="\n")
        r = subprocess.run(["pdflatex" if case == "ot1" else case, "-interaction=nonstopmode",
                            "-halt-on-error", "-no-shell-escape", fig.name], cwd=d, env=env,
                           capture_output=True, stdin=subprocess.DEVNULL)
        log = (d / f"{fig.stem}.log").read_text(encoding="utf-8", errors="replace")
        # MiKTeX wraps log lines, so look at the joined text.
        outside = [m for m in re.findall(r"\(([^()]*?modeltex-[\w-]+\.sty)", log.replace("\n", ""))
                   if "ctan-test" not in m]
        bad = re.search(r"(?m)^(! .*(?:\n.*){0,2})", log)
        if r.returncode:
            return f"{case} {fig.stem}: {bad[1] if bad else 'failed'}"
        return f"{case} {fig.stem}: loaded outside the install: {outside[0]}" if outside else None

    for case in cases:
        with cf.ThreadPoolExecutor(JOBS) as ex:
            failed = [x for x in ex.map(lambda f: compile_one(case, f), figs) if x]
        errors += failed
        print(f"{case}: {len(figs) - len(failed)}/{len(figs)} documents", flush=True)
    print(*errors, sep="\n")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
