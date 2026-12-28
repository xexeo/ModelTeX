#!/usr/bin/env python3
"""Shared loader for per-package ModelTeX manifests (packages/<slug>/package.json).

Reads each package's local package.json, extracts the authoritative version
directly from its .dtx/.sty (\\ProvidesPackage or \\ProvidesExplPackage), and
produces normalized catalog entries for static HTML generation and catalog.json.
"""
from __future__ import annotations

import html
import json
import re
import unicodedata
from pathlib import Path

BASE = "https://xexeo.github.io/ModelTeX/"
GITHUB = "https://github.com/xexeo/ModelTeX"

_DEFAULT_STATUS_LABEL = {
    "en": {"ready": "Released", "stable": "Complete", "wip": "In development"},
    "pt": {"ready": "Lançado", "stable": "Completo", "wip": "Em desenvolvimento"},
}


def _strip_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def _plain_text(text: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(str(text))).strip()


def extract_dtx_version(pkg_dir: Path, slug: str) -> str | None:
    """Return 'vX.Y.Z' from the package's .dtx or .sty, preferring modeltex-<slug>."""
    primary = [pkg_dir / f"modeltex-{slug}.dtx", pkg_dir / f"modeltex-{slug}.sty"]
    others = [
        p
        for p in sorted(pkg_dir.glob("*.dtx")) + sorted(pkg_dir.glob("*.sty"))
        if p not in primary
    ]
    candidates = [p for p in primary if p.is_file()] + others

    exact_pkg = re.escape(f"modeltex-{slug}")
    patterns = [
        # Prefer exact \ProvidesPackage{modeltex-<slug>}[... vX.Y.Z ...]
        re.compile(
            rf"\\ProvidesPackage\{{{exact_pkg}\}}\[[^\]]*?\b(v?\d+\.\d+(?:\.\d+)?)\b"
        ),
        # Prefer exact \ProvidesExplPackage{modeltex-<slug>}{date}{X.Y.Z}{...}
        re.compile(
            rf"\\ProvidesExplPackage\{{{exact_pkg}\}}\{{[^}}]+\}}\{{(v?\d+\.\d+(?:\.\d+)?)\}}"
        ),
        # Fallback: any \ProvidesPackage / \ProvidesExplPackage in primary file
        re.compile(r"\\ProvidesPackage\{[^}]+\}\[[^\]]*?\b(v?\d+\.\d+(?:\.\d+)?)\b"),
        re.compile(
            r"\\ProvidesExplPackage\{[^}]+\}\{[^}]+\}\{(v?\d+\.\d+(?:\.\d+)?)\}"
        ),
    ]

    for pat in patterns:
        for cand in candidates:
            txt = cand.read_text(encoding="utf-8", errors="ignore")
            m = pat.search(txt)
            if m:
                ver = m.group(1)
                return ver if ver.startswith("v") else f"v{ver}"
    return None


def _build_query(slug: str, lang_meta: dict, categories: list[str], state: str, keywords: list[str]) -> str:
    parts = [
        f"modeltex-{slug}",
        lang_meta.get("title", ""),
        lang_meta.get("description", ""),
        " ".join(lang_meta.get("tags", [])),
        " ".join(keywords),
        state,
        " ".join(categories),
    ]
    raw = _strip_accents(_plain_text(" ".join(parts)).lower())
    raw = re.sub(r"[^a-z0-9./+\- ]+", " ", raw)
    return re.sub(r"\s+", " ", raw).strip()


def _normalize_manifest(root: Path, pkg_dir: Path, raw: dict) -> dict:
    slug = raw["slug"]
    rel_path = pkg_dir.relative_to(root).as_posix()
    version = extract_dtx_version(pkg_dir, slug) or raw.get("version") or "v0.1.0"
    state = raw.get("state", "ready")
    categories = list(raw.get("category", ["software"]))
    accent = raw.get("accent", "#1B2540")
    short = raw.get("short", slug.upper())
    keywords = list(raw.get("keywords", []))

    catalog_langs = {}
    for lang in ("en", "pt"):
        lm = raw[lang]
        label = lm.get("status_label") or _DEFAULT_STATUS_LABEL[lang].get(state, "Released")
        status = f"{version} · {label}" if version else label
        logo_rel = (
            f"../assets/logos/modeltex-{slug}.svg"
            if lang == "pt"
            else f"assets/logos/modeltex-{slug}.svg"
        )
        query = lm.get("query") or _build_query(slug, lm, categories, state, keywords)
        catalog_langs[lang] = {
            "title": lm.get("title", f"ModelTeX-{slug}"),
            "description": lm["description"],
            "tags": list(lm.get("tags", [])),
            "status": status,
            "state": state,
            "query": query,
            "accent": accent,
            "logo": logo_rel,
        }

    return {
        "slug": slug,
        "version": version,
        "repository": raw.get("repository", f"xexeo/ModelTeX-{slug}"),
        "default_branch": "main",
        "visibility": "public",
        "archived": False,
        "category": categories,
        "catalog_status": catalog_langs["en"]["status"],
        "path": rel_path,
        "manual_source": raw.get("manual_source", "manual.pdf"),
        "products": list(raw.get("products", [f"modeltex-{slug}"])),
        "declared_runtime_modeltex_products": list(
            raw.get("declared_runtime_modeltex_products", ["modeltex-base"])
        ),
        "candidate_module_dependencies": list(
            raw.get("dependencies", raw.get("candidate_module_dependencies", ["base"]))
        ),
        "unresolved_literal_products": [],
        "catalog": {
            "en": catalog_langs["en"],
            "pt": catalog_langs["pt"],
            "short": short,
        },
    }


def load_packages(root: Path) -> list[dict]:
    """Load all packages from packages/*/package.json (sorted by slug).

    Falls back to packages.yml only if no package.json files exist yet.
    """
    pkgs_dir = root / "packages"
    manifests = sorted(pkgs_dir.glob("*/package.json"))
    if not manifests:
        yml = root / "packages.yml"
        if yml.is_file():
            return sorted(
                json.loads(yml.read_text(encoding="utf-8"))["packages"],
                key=lambda p: p["slug"],
            )
        return []

    entries = []
    seen = set()
    for mf in manifests:
        raw = json.loads(mf.read_text(encoding="utf-8"))
        slug = raw.get("slug") or mf.parent.name
        if slug != mf.parent.name:
            raise RuntimeError(
                f"{mf}: slug '{slug}' does not match directory '{mf.parent.name}'"
            )
        if slug in seen:
            raise RuntimeError(f"Duplicate package slug: {slug}")
        seen.add(slug)
        raw["slug"] = slug
        entries.append(_normalize_manifest(root, mf.parent, raw))

    return sorted(entries, key=lambda p: p["slug"])


def build_public_catalog(entries: list[dict], out_dir: Path, counts: dict) -> dict:
    """Build the clean, dynamic-friendly catalog.json payload."""
    items = []
    for p in entries:
        slug = p["slug"]
        has_quickref = (out_dir / slug / "quickref.pdf").is_file()
        has_pt = (out_dir / slug / "pt" / "index.html").is_file()
        items.append(
            {
                "slug": slug,
                "short": p["catalog"]["short"],
                "title": p["catalog"]["en"]["title"],
                "version": p.get("version", ""),
                "state": p["catalog"]["en"]["state"],
                "category": p["category"],
                "accent": p["catalog"]["en"]["accent"],
                "logo": f"assets/logos/modeltex-{slug}.svg",
                "url": f"{BASE}{slug}/",
                "pt_url": f"{BASE}{slug}/pt/" if has_pt else None,
                "github_url": f"{GITHUB}/tree/main/packages/{slug}",
                "manual_url": f"{BASE}{slug}/manual.pdf",
                "quickref_url": f"{BASE}{slug}/quickref.pdf" if has_quickref else None,
                "en": {
                    "description": _plain_text(p["catalog"]["en"]["description"]),
                    "tags": [_plain_text(t) for t in p["catalog"]["en"]["tags"]],
                    "status": p["catalog"]["en"]["status"],
                },
                "pt": {
                    "description": _plain_text(p["catalog"]["pt"]["description"]),
                    "tags": [_plain_text(t) for t in p["catalog"]["pt"]["tags"]],
                    "status": p["catalog"]["pt"]["status"],
                },
            }
        )
    return {
        "schema": 2,
        "source": "packages/*/package.json",
        "count": len(items),
        "counts": dict(counts),
        "packages": items,
    }
