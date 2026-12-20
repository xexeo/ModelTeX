![ModelTeX logo](logo.svg)

# ModelTeX

A family of open-source LaTeX/TikZ packages for software engineering, business process, enterprise architecture, and project management diagrams.

- **Website (EN):** https://xexeo.github.io/ModelTeX/
- **Website (PT-BR):** https://xexeo.github.io/ModelTeX/pt/

[Roteiro técnico da família](TODO.md) · [Plano dos diagramas UML](uml/PLANO.md)

## Overview

**ModelTeX** brings together modular LaTeX/TikZ packages for authoring technical modeling diagrams directly inside the source of papers, books, theses, and slides. Every package follows three design principles:

1. **Two integrated languages:** a concise modeling syntax written in reading order, built on a modular TikZ layer of styles and macros for full visual control.
2. **Shared core (`ModelTeX-base`):** proportional figure inclusion (`\diagram`, `\diagramfit`), straight, curved, and orthogonal routing, and consistent arrow-label placement (`label pos`, `label at`, `label align`, `label rotate`).
3. **Literate source and open licensing:** each package builds from a single `.dtx` file (code, manual, and examples), runs on both pdfLaTeX and LuaLaTeX, and releases under **LPPL 1.3c**.

## Packages in the Family

[Coverage and validation of SPEM, PPMN and SDMN](COBERTURA-OMG.md)

| Package | Focus | Status | Website |
| --- | --- | --- | --- |
| **ModelTeX-uml** | UML 2.5.1 (all 14 diagrams + XMI) | v1.0.0 | https://xexeo.github.io/ModelTeX-uml/ |
| **ModelTeX-bpmn** | OMG BPMN 2.0 (+ LuaLaTeX / Python) | Stable | https://xexeo.github.io/ModelTeX-bpmn/ |
| **ModelTeX-er** | Entity-Relationship (Chen, Crow's foot, UML) | v0.1.0 | https://xexeo.github.io/ModelTeX-er/ |
| **ModelTeX-cmmn** | OMG CMMN 1.1 case management | WIP | https://xexeo.github.io/ModelTeX-cmmn/ |
| **ModelTeX-dmn** | OMG DMN 1.6 (DRD & decision tables) | v0.1.0 | https://xexeo.github.io/ModelTeX-dmn/ |
| **ModelTeX-bmm** | OMG BMM 1.3 (Business Motivation Model) | v0.1.0 | https://xexeo.github.io/ModelTeX-bmm/ |
| **ModelTeX-essence** | OMG Essence 1.2 (SEMAT alphas & state cards) | v0.1.0 | https://xexeo.github.io/ModelTeX-essence/ |
| **ModelTeX-spem** | Software and systems processes | v0.2.0 | https://xexeo.github.io/ModelTeX-spem/ |
| **ModelTeX-ppmn** | Pedigree and provenance | v0.2.0 | https://xexeo.github.io/ModelTeX-ppmn/ |
| **ModelTeX-sdmn** | Shared data modeling | v0.2.0 | https://xexeo.github.io/ModelTeX-sdmn/ |
| **ModelTeX-tables** | Native analysis tables, multipage tables and QFD | v0.1.0 | https://xexeo.github.io/ModelTeX-tables/ |
| **ModelTeX-quadrants** | Quadrant charts and three-criterion analysis cubes | v0.1.0 | https://xexeo.github.io/ModelTeX-quadrants/ |
| **ModelTeX-automata** | Finite automata and Harel Statecharts | v0.1.0 | https://xexeo.github.io/ModelTeX-automata/ |
| **ModelTeX-base** | Shared core (figures, routing, arrow labels) | Core | https://xexeo.github.io/ModelTeX-base/ |
| **ModelTeX-dfd** | Data Flow Diagrams (Gane & Sarson, Yourdon) | WIP | https://xexeo.github.io/ModelTeX-dfd/ |
| **ModelTeX-flowchart** | ISO 5807 data, program, and system flowcharts | v0.2.0 | https://xexeo.github.io/ModelTeX-flowchart/ |
| **ModelTeX-idef** | IDEF family (IDEF0, IDEF1X, IDEF3) | WIP | https://xexeo.github.io/ModelTeX-idef/ |
| **ModelTeX-aris** | ARIS / Event-driven Process Chains (EPC) | WIP | https://xexeo.github.io/ModelTeX-aris/ |
| **ModelTeX-archimate** | ArchiMate enterprise architecture | WIP | https://xexeo.github.io/ModelTeX-archimate/ |
| **ModelTeX-sd** | System Dynamics (causal loops, stocks and flows; OASIS XMILE 1.0 reference) | WIP | https://xexeo.github.io/ModelTeX-sd/ |
| **ModelTeX-pertcpm** | PERT/CPM project scheduling networks | WIP | https://xexeo.github.io/ModelTeX-pertcpm/ |
| **ModelTeX-organogram** | Organization charts (organogramas) | WIP | https://xexeo.github.io/ModelTeX-organogram/ |
| **ModelTeX-threat** | Defensive threat modeling | WIP | https://xexeo.github.io/ModelTeX-threat/ |

## Author

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.

License: LPPL 1.3c.
