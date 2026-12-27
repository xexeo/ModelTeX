![ModelTeX logo](logo.svg)

# ModelTeX

A family of open-source LaTeX/TikZ packages for software engineering, business process, enterprise architecture, and project management diagrams.

- **Website (EN):** https://xexeo.github.io/ModelTeX/
- **Website (PT-BR):** https://xexeo.github.io/ModelTeX/pt/

[Roteiro técnico da família](TODO.md) · [Módulo UML](packages/uml/)

## Overview

**ModelTeX** brings together modular LaTeX/TikZ packages for authoring technical modeling diagrams directly inside the source of papers, books, theses, and slides. Every package follows three design principles:

1. **Two integrated languages:** a concise modeling syntax written in reading order, built on a modular TikZ layer of styles and macros for full visual control.
2. **Shared core (`ModelTeX-base`):** proportional figure inclusion (`\diagram`, `\diagramfit`), straight, curved, and orthogonal routing, and consistent arrow-label placement (`label pos`, `label at`, `label align`, `label rotate`).
3. **Literate source and open licensing:** each package builds from a single `.dtx` file (code, manual, and examples), runs on both pdfLaTeX and LuaLaTeX, and releases under **LPPL 1.3c**.

## Packages in the family

ModelTeX maintains all packages as independent modules in [packages/](packages/), with [packages.yml](packages.yml) as the catalog inventory. The integrated websites are generated from the bilingual package documentation, not maintained separately.

- [Migration specification](migration/MIGRACAO_MONOREPO.md)
- [Development instructions](AGENTS.md) · [OMG DD architecture](OMGDD.md) · [Backlog](TODOLIST.md)
- [Build and verification tools](tools/)
- [Source provenance and migration lock](migration/source-lock.json)
- [Verified legacy archive and central Pages cutover](migration/LEGACY_BACKUP.md).

## Local development

Clone the monorepository, switch to a short feature branch, and modify only the appropriate package directory. Run the shared verification tools; each module retains its own source, tests, examples and documentation. The monorepository is the canonical source. Merge feature and fix branches only after validation and review.

```sh
python tools/build_site.py --output .build/preview/ModelTeX --preview --strict
python -m http.server 8765 --directory .build/preview
python tools/verify_packages.py --engine pdflatex
python tools/verify_packages.py --engine lualatex
```

Build preview: open `http://localhost:8765/ModelTeX/` after starting the local server (see the migration document). The production website is built and deployed automatically from main following relevant changes.

## Author

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.

License: LPPL 1.3c.
