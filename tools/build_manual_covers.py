#!/usr/bin/env python3
"""Generate and apply standardized book-style vector covers (via modeltex-doc.sty)
to all ModelTeX package manuals (packages/<slug>/docs/manual.pdf).

Idempotent: stores /ModelTeXCover="v1" in PDF metadata so re-running replaces
Page 1 instead of duplicating covers.
"""
from __future__ import annotations

import concurrent.futures
import glob
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from pypdf import PdfReader, PdfWriter

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE_DIR = ROOT / "packages" / "base"


def tex_escape(s: str) -> str:
    s = re.sub(r"\s+", " ", s or "").strip()
    # Replace backslashes via placeholder first so { and } escaping doesn't corrupt \textbackslash{}
    s = s.replace("\\", "\x00BS\x00")
    for k, v in (
        ("{", r"\{"), ("}", r"\}"), ("&", r"\&"), ("%", r"\%"),
        ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
        ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}"),
        ("—", "---"), ("–", "--"),
    ):
        s = s.replace(k, v)
    return s.replace("\x00BS\x00", r"\textbackslash{}")


def pick_showcase_image(pkg_dir: pathlib.Path) -> pathlib.Path | None:
    docs = pkg_dir / "docs"
    if not docs.is_dir():
        return None
    cands = []
    for p in sorted(docs.glob("*.png")):
        name = p.name.lower()
        if "logo" in name or "favicon" in name or "icon" in name:
            continue
        # Prefer larger, rich diagram PNGs (avoid tiny badges)
        sz = p.stat().st_size
        prio = 1 if name.startswith("ex-") else 0
        cands.append((prio, sz, p))
    if not cands:
        return None
    cands.sort(key=lambda t: (t[0], t[1]), reverse=True)
    return cands[0][2]


def pick_logo_png(pkg_dir: pathlib.Path) -> pathlib.Path | None:
    for rel in ("logo.png", "docs/logo.png"):
        p = pkg_dir / rel
        if p.is_file() and p.stat().st_size > 500:
            return p
    return None


def build_one(entry: dict) -> tuple[str, bool, str]:
    slug = entry["slug"]
    pkg_dir = ROOT / "packages" / slug
    manual_pdf = pkg_dir / "docs" / "manual.pdf"
    if not manual_pdf.is_file():
        return (slug, True, "no manual.pdf (skipped)")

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
    tags = en.get("tags") or []
    tag_lbl = tex_escape(tags[0]) if tags else "OMG DD 1.1"

    logo_png = pick_logo_png(pkg_dir)
    showcase = pick_showcase_image(pkg_dir)

    logo_str = logo_png.as_posix() if logo_png else ""
    if showcase is not None:
        showcase_body = (
            f"\\includegraphics[max width=0.90\\linewidth,max height=8.4cm,keepaspectratio]"
            f"{{{showcase.as_posix()}}}"
        )
        showcase_caption = f"Example figure compiled from \\texttt{{packages/{slug}/examples/}}."
    else:
        showcase_body = (
            "\\begin{tikzpicture}\n"
            "  \\node[draw=mtxAccent,fill=mtxAccentTint,rounded corners=8pt,"
            "inner sep=16pt,font=\\sffamily\\bfseries\\Large,text=mtxNavy] "
            f"{{ModelTeX-{tex_escape(slug)}}};\n"
            "\\end{tikzpicture}"
        )
        showcase_caption = "Built on the ModelTeX OMG DD 1.1 three-layer architecture."

    layer_lbl = (
        "LAYER 1 CORE ENGINE" if slug == "base"
        else "LAYER 2 MID-LAYER ENGINE" if slug in ("palette", "polar")
        else "LAYER 3 DOMAIN PACKAGE"
    )

    tex = rf"""\documentclass[a4paper,10pt]{{article}}
\usepackage[T1]{{fontenc}}
\usepackage[utf8]{{inputenc}}
\usepackage{{lmodern}}
\usepackage[scaled=0.94]{{helvet}}
\usepackage[a4paper,top=2.4cm,bottom=2.3cm,left=2.2cm,right=2.2cm,headheight=19pt,headsep=0.7cm,footskip=1.0cm]{{geometry}}
\usepackage{{modeltex-doc}}
\ModelTeXDocSetup{{
  package={slug},
  accent={accent},
  subtitle={{{tex_escape(short_desc)}}},
  series={{MODELTEX TECHNICAL REFERENCE SERIES \textperiodcentered{{}} {layer_lbl}}},
  right top={{{tex_escape(slug.upper())} PACKAGE SPECIFICATION}},
  right sub={{pdfLaTeX \& LuaLaTeX Verified}},
  version={{{version}}},
  standard={{OMG DD 1.1}},
  license={{LPPL 1.3c}},
  date={{December 2026}},
  logo={{{logo_str}}},
  showcase title={{DIAGRAM SHOWCASE \textperiodcentered{{}} MODELTEX-{tex_escape(slug.upper())}}},
  showcase caption={{{showcase_caption}}},
  showcase tag={{{tag_lbl}}}
}}
\begin{{document}}
\ModelTeXMakeCover{{{showcase_body}}}
\end{{document}}
"""
    with tempfile.TemporaryDirectory(prefix=f"mtxcov_{slug}_") as tmp:
        tmp_path = pathlib.Path(tmp)
        tex_file = tmp_path / "cover.tex"
        tex_file.write_text(tex, encoding="utf-8")
        env = os.environ.copy()
        env["TEXINPUTS"] = f"{BASE_DIR.as_posix()};{env.get('TEXINPUTS', '')}"
        for _ in range(2):
            res = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "cover.tex"],
                cwd=tmp,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                errors="replace",
            )
            if res.returncode != 0:
                tail = "\n".join(res.stdout.splitlines()[-15:])
                return (slug, False, f"pdflatex failed:\n{tail}")
        cover_pdf = tmp_path / "cover.pdf"
        if not cover_pdf.is_file():
            return (slug, False, "cover.pdf not produced")

        # Merge cover + existing manual (replacing page 0 if already covered)
        cover_reader = PdfReader(str(cover_pdf))
        orig_reader = PdfReader(str(manual_pdf))
        meta = orig_reader.metadata or {}
        start_page = 1 if meta.get("/ModelTeXCover") == "v1" else 0

        writer = PdfWriter()
        writer.add_page(cover_reader.pages[0])
        for i in range(start_page, len(orig_reader.pages)):
            writer.add_page(orig_reader.pages[i])
        new_meta = {k: str(v) for k, v in meta.items() if isinstance(k, str) and k.startswith("/")}
        new_meta["/ModelTeXCover"] = "v1"
        writer.add_metadata(new_meta)

        out_tmp = tmp_path / "merged.pdf"
        with open(out_tmp, "wb") as f:
            writer.write(f)
        shutil.copyfile(out_tmp, manual_pdf)
    return (slug, True, "ok")


def main() -> int:
    data = json.loads((ROOT / "packages.yml").read_text(encoding="utf-8"))
    entries = data["packages"]
    if len(sys.argv) > 1:
        wanted = set(sys.argv[1:])
        entries = [e for e in entries if e["slug"] in wanted]

    ok = 0
    failed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for slug, success, msg in ex.map(build_one, entries):
            if success:
                ok += 1
            else:
                failed.append((slug, msg))
                print(f"FAIL {slug}: {msg}", flush=True)
    print(f"COVERS_DONE: ok={ok} failed={len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
