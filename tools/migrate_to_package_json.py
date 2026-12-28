#!/usr/bin/env python3
"""Migrate central packages.yml into per-package packages/<slug>/package.json files,
or regenerate packages.yml from packages/*/package.json for backward compatibility.
"""
from __future__ import annotations

import argparse
import html
import json
import re
from datetime import date
from pathlib import Path

from catalog_loader import extract_dtx_version, load_packages


def _extract_status_label(status: str, fallback: str) -> str:
    parts = [x.strip() for x in status.split("·", 1)]
    return parts[1] if len(parts) == 2 and parts[1] else fallback


def export_package_jsons(root: Path, overwrite: bool = False) -> int:
    data = json.loads((root / "packages.yml").read_text(encoding="utf-8"))
    count = 0
    for p in sorted(data["packages"], key=lambda x: x["slug"]):
        slug = p["slug"]
        pkg_dir = root / p["path"]
        out = pkg_dir / "package.json"
        if out.exists() and not overwrite:
            continue
        en = p["catalog"]["en"]
        pt = p["catalog"]["pt"]
        dtx_ver = extract_dtx_version(pkg_dir, slug)
        m_ver = re.search(r"v\d+\.\d+(?:\.\d+)?", en.get("status", ""))
        fallback_ver = m_ver.group(0) if m_ver else "v0.1.0"

        manifest = {
            "slug": slug,
            "short": p["catalog"]["short"],
            "category": p["category"],
            "accent": en["accent"],
            "state": en["state"],
            "manual_source": p.get("manual_source", "manual.pdf"),
            "products": p.get("products", [f"modeltex-{slug}"]),
            "dependencies": p.get("candidate_module_dependencies", ["base"]),
            "en": {
                "title": html.unescape(en["title"]),
                "description": html.unescape(en["description"]),
                "tags": [html.unescape(t) for t in en["tags"]],
                "status_label": _extract_status_label(en["status"], "Released"),
            },
            "pt": {
                "title": html.unescape(pt["title"]),
                "description": html.unescape(pt["description"]),
                "tags": [html.unescape(t) for t in pt["tags"]],
                "status_label": _extract_status_label(pt["status"], "Lançado"),
            },
        }
        # Only store version fallback if .dtx/.sty lacks \ProvidesPackage
        if not dtx_ver:
            manifest["version"] = fallback_ver

        out.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        count += 1
    return count


def sync_packages_yml(root: Path) -> int:
    yml_path = root / "packages.yml"
    old = json.loads(yml_path.read_text(encoding="utf-8")) if yml_path.is_file() else {}
    entries = load_packages(root)
    # Strip internal-only 'version' key if needed? Keeping schema clean & compatible:
    out_pkgs = []
    for p in entries:
        q = dict(p)
        q.pop("version", None)
        out_pkgs.append(q)
    payload = {
        "schema": old.get("schema", 1),
        "source": old.get("source", "xexeo/ModelTeX"),
        "inventory_date": str(date.today()),
        "generated_from": "packages/*/package.json",
        "hub_base_commit": old.get("hub_base_commit", ""),
        "packages": out_pkgs,
    }
    yml_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return len(out_pkgs)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--overwrite", action="store_true", help="Overwrite existing package.json files")
    ap.add_argument("--sync-yml", action="store_true", help="Regenerate packages.yml from packages/*/package.json")
    args = ap.parse_args()
    root = Path(__file__).resolve().parent.parent
    if args.sync_yml:
        n = sync_packages_yml(root)
        print(f"SYNCED packages.yml from {n} package.json manifests")
    else:
        n = export_package_jsons(root, overwrite=args.overwrite)
        print(f"EXPORTED {n} package.json manifests")


if __name__ == "__main__":
    main()
