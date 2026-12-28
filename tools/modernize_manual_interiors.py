#!/usr/bin/env python3
"""Modernize the interior pages of all ModelTeX .dtx manuals using
modeltex-doc.sty ([interior] mode), recompile docs/manual.pdf, and
re-apply the standardized book-style cover via build_manual_covers.py.

Uses safe per-package temporary driver compilation (or clean driver injection
with automatic rollback on failure) so zero packages are broken.
"""
from __future__ import annotations

import concurrent.futures
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE_DIR = ROOT / "packages" / "base"
TABLES_DIR = ROOT / "packages" / "tables"
UML_DIR = ROOT / "packages" / "uml"
CIRCUITS_DIR = ROOT / "packages" / "circuits"
PALETTE_DIR = ROOT / "packages" / "palette"


def tex_escape(s: str) -> str:
    s = re.sub(r"\s+", " ", s or "").strip()
    s = s.replace("\\", "\x00BS\x00")
    for k, v in (
        ("{", r"\{"), ("}", r"\}"), ("&", r"\&"), ("%", r"\%"),
        ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
        ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}"),
        ("—", "---"), ("–", "--"),
    ):
        s = s.replace(k, v)
    return s.replace("\x00BS\x00", r"\textbackslash{}")


def build_modern_manual(entry: dict) -> tuple[str, bool, str]:
    slug = entry["slug"]
    pkg_dir = ROOT / "packages" / slug
    dtx = pkg_dir / f"modeltex-{slug}.dtx"
    manual_pdf = pkg_dir / "docs" / "manual.pdf"
    if not dtx.is_file() or not manual_pdf.is_file():
        return (slug, True, "skipped (no dtx/manual)")

    en = entry.get("catalog", {}).get("en", {})
    accent = (en.get("accent") or "#1F6FB2").lstrip("#").upper()
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", accent):
        accent = "1F6FB2"
    status = en.get("status") or entry.get("catalog_status") or "v0.1.0"
    m_ver = re.search(r"v\d+\.\d+\.\d+", status)
    version = m_ver.group(0) if m_ver else "v0.1.0"
    short_desc = en.get("short") or en.get("description") or f"ModelTeX-{slug} Diagrams in LaTeX & TikZ"
    if len(short_desc) > 95:
        short_desc = short_desc[:92].rsplit(" ", 1)[0] + "..."

    orig_text = dtx.read_text(encoding="utf-8", errors="replace")
    # Find \begin{document} inside the %<*driver> block
    m_drv = re.search(r"(%<\*driver>.*?)(\\begin\{document\})", orig_text, re.S)
    if not m_drv:
        return (slug, False, "no <*driver> block found")

    inject = (
        f"\\usepackage[interior]{{modeltex-doc}}\n"
        f"\\ModelTeXDocSetup{{package={slug},accent={accent},version={{{version}}},"
        f"subtitle={{{tex_escape(short_desc)}}}}}\n"
    )
    if "modeltex-doc" in m_drv.group(1):
        new_text = orig_text
    else:
        new_text = orig_text[:m_drv.start(2)] + inject + orig_text[m_drv.start(2):]

    with tempfile.TemporaryDirectory(prefix=f"mtxint_{slug}_") as tmp:
        tmp_path = pathlib.Path(tmp)
        # Write modified dtx into temp dir so we don't mutate repo until verified
        tmp_dtx = tmp_path / f"modeltex-{slug}.dtx"
        tmp_dtx.write_text(new_text, encoding="utf-8")

        env = os.environ.copy()
        texinputs = ";".join([
            tmp_path.as_posix(),
            pkg_dir.as_posix(),
            (pkg_dir / "examples").as_posix(),
            BASE_DIR.as_posix(),
            TABLES_DIR.as_posix(),
            UML_DIR.as_posix(),
            CIRCUITS_DIR.as_posix(),
            PALETTE_DIR.as_posix(),
            env.get("TEXINPUTS", ""),
        ])
        env["TEXINPUTS"] = texinputs

        for _ in range(2):
            res = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tmp_dtx.name],
                cwd=tmp,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                errors="replace",
            )
            if res.returncode != 0:
                tail = "\n".join(res.stdout.splitlines()[-12:])
                return (slug, False, f"pdflatex failed:\n{tail}")

        out_pdf = tmp_path / f"modeltex-{slug}.pdf"
        if not out_pdf.is_file() or out_pdf.stat().st_size < 5000:
            return (slug, False, "no valid PDF produced")

        shutil.copyfile(out_pdf, manual_pdf)
    return (slug, True, "ok")


def main() -> int:
    data = json.loads((ROOT / "packages.yml").read_text(encoding="utf-8"))
    entries = data["packages"]
    if len(sys.argv) > 1:
        wanted = set(sys.argv[1:])
        entries = [e for e in entries if e["slug"] in wanted]

    ok_slugs = []
    failed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for slug, success, msg in ex.map(build_modern_manual, entries):
            if success:
                ok_slugs.append(slug)
            else:
                failed.append((slug, msg))
                print(f"FAIL {slug}: {msg.splitlines()[0]}", flush=True)

    print(f"INTERIORS_DONE: ok={len(ok_slugs)} failed={len(failed)}", flush=True)
    if ok_slugs:
        # Re-apply book covers onto all newly modernized manuals
        rc = subprocess.call([sys.executable, str(ROOT / "tools" / "build_manual_covers.py"), *ok_slugs])
        if rc != 0:
            return rc
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
