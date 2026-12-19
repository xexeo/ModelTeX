![ModelTeX logo](logo.svg)

# ModelTeX

A family of open-source LaTeX/TikZ packages for software engineering, business process, enterprise architecture, and project management diagrams.

- **Website (EN):** https://xexeo.github.io/modeltex/
- **Website (PT-BR):** https://xexeo.github.io/modeltex/pt/

## Overview

**ModelTeX** brings together modular LaTeX/TikZ packages for authoring technical modeling diagrams directly inside the source of papers, books, theses, and slides. Every package follows three design principles:

1. **Two integrated languages:** a concise modeling syntax written in reading order, built on a modular TikZ layer of styles and macros for full visual control.
2. **Shared core (`base-magic`):** proportional figure inclusion (`\diagram`, `\diagramfit`), straight, curved, and orthogonal routing, and consistent arrow-label placement (`label pos`, `label at`, `label align`, `label rotate`).
3. **Literate source and open licensing:** each package builds from a single `.dtx` file (code, manual, and examples), runs on both pdfLaTeX and LuaLaTeX, and releases under **LPPL 1.3c**.

## Packages in the Family

| Package | Focus | Status | Website |
| --- | --- | --- | --- |
| **uml-magic** | UML 2.5.1 (all 14 diagrams + XMI) | v1.0.0 | https://xexeo.github.io/uml-magic/ |
| **bpmnx** | OMG BPMN 2.0 (+ LuaLaTeX / Python) | Stable | https://xexeo.github.io/bpmnx/ |
| **er-magic** | Entity-Relationship (Chen, Crow's foot, UML) | v0.1.0 | https://xexeo.github.io/er-magic/ |
| **base-magic** | Shared core (figures, routing, arrow labels) | Core | https://xexeo.github.io/base-magic/ |
| **dfd-magic** | Data Flow Diagrams (Gane & Sarson, Yourdon) | WIP | https://xexeo.github.io/dfd-magic/ |
| **idef-magic** | IDEF family (IDEF0, IDEF1X, IDEF3) | WIP | https://xexeo.github.io/idef-magic/ |
| **aris-magic** | ARIS / Event-driven Process Chains (EPC) | WIP | https://xexeo.github.io/aris-magic/ |
| **archmate-magic** | ArchiMate enterprise architecture | WIP | https://xexeo.github.io/archmate-magic/ |
| **pertcpm-magic** | PERT/CPM project scheduling networks | WIP | https://xexeo.github.io/pertcpm-magic/ |
| **organograma-magic** | Organization charts (organogramas) | WIP | https://xexeo.github.io/organograma-magic/ |

## Author

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.

License: LPPL 1.3c.
