# Central tools

Run from the monorepository with Python 3 and Git.

| Tool | Usage and scope |
| --- | --- |
| `import_packages.py` | One-time full-history migration; `--verify-only` checks exact import trees and ancestor commits, reporting later changes separately. |
| `normalize_guidance.py` | Normalize Markdown links to the monorepo, local AGENTS precedence and legacy Windows-1252 Markdown to UTF-8. |
| `audit_packages.py` | Inventories style ownership and literal runtime dependency candidates. Static scan requires manual review. |
| `check_source_drift.py` | Read-only check of old default-branch heads against source lock before migration cutover. |
| `affected_packages.py BASE HEAD` | Conservative affected module calculation including dependent modules; shared changes trigger all modules. |
| `verify_packages.py --engine pdflatex --only petri multiview` | Isolated verification: DocStrip, root standalone documents/tests, manuals; supports LuaLaTeX and shards; both DFD book drivers now compile without an external book checkout. |
| `check_portability.py` | Audit tracked TeX file inputs for host-specific absolute paths, escaping paths, Git submodules, external symlinks, LFS pointers, and missing ModelTeX products (reference directories excluded). Compile separately to catch dynamically built dependencies. |
| `build_site.py --output .build/preview/ModelTeX --preview --strict` | Build integrated HTML from the hub, package docs and manifest; use `python -m http.server 8765 --directory .build/preview`. |
| `check_site_browser.cjs` | Chromium smoke tests on the generated preview with playwright-core. |
| `package_release.py petri --version 0.1.0` | Export an independently versioned module source ZIP and SHA-256 provenance manifest; does not publish a tag or a CTAN release. |
| `build_ctan.py` | Build the CTAN upload `.build/ctan/modeltex.zip` (master `.ins`, general manual, TDS archive); does not upload. See `ctan/SUBMISSION.md`. |
| `build_ctan.ps1` | Run `build_ctan.py` on Windows, then `test_ctan.py`. |
| `test_ctan.py` | Test that ZIP as a user would: layout, installation by hand and from the TDS archive, and one document per package with pdfLaTeX, LuaLaTeX and OT1 fonts. |

Future PR checks choose affected modules and both engines. The unified Pages workflow is manual-only on main until explicitly enabled in the repository settings. The source-lock and migration scripts should not be rerun to overwrite modules after normal development starts.

See [migration specification](../migration/MIGRACAO_MONOREPO.md).
