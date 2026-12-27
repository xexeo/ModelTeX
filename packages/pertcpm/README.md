![modeltex-pertcpm logo](logo.png)

# modeltex-pertcpm — PERT/CPM network diagrams with TikZ

PERT and CPM project scheduling diagrams in both **Activity-on-Node / Precedence Diagram Method (AON/PDM)** and **Activity-on-Arrow (AOA)** notations, with automatic forward/backward pass computation, total slack, milestones, PDM dependencies (`FS`, `SS`, `FF`, `SF` with lags), and critical path highlighting.

Part of the ModelTeX family of diagram packages; built on [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) for shared node/link macros, routing (`straight`, `curved`, `hv`, `vh`), and arrow-label positioning (`label pos`, `label at`, `label align`, `label rotate`).

Version: **v0.2.0** (2026-12-19)

Web site & manual: https://xexeo.github.io/ModelTeX/pertcpm/

Every diagram supports two layers: an **easy language** (`pertnet`, `pertaoa`) for concise declarative modeling and a **TikZ language** (`pert box`, `pert box 6`, `pert milestone`, `pert event`, `pert critical`, `pert dummy`, etc.) for full visual control.

## Features

- **AON / PDM (`pertnet`)**: `\PertActivity`, `\Milestone`, and `\PertDepends` with 7-cell (`ES | Dur | EF` / `Name` / `LS | Slack | LF`) and 6-cell (`pert box 6`) activity boxes, automatic critical path detection, and `FS`/`SS`/`FF`/`SF` precedence links with positive or negative lags.
- **AOA (`pertaoa`)**: `\PertEvent` (3-compartment PERT circles showing ID, earliest $E_i$, and latest $L_i$, or `simple` circles), `\PertArrow`, and `\PertDummy` dashed dummy activities with automatic critical path highlighting.
- **Backward compatibility**: 100% compatible with v0.1.0 (`ex-pert.tex`, `pertnet`, `\PertActivity`, `\PertDepends`, `pert box`, `pert critical`).

## Examples

### AON / PDM software project network (`examples/ex-aon.tex`)

![AON/PDM network example](docs/ex-aon.png)

### Classic PERT Activity-on-Arrow network (`examples/ex-aoa.tex`)

![AOA PERT network example](docs/ex-aoa.png)

### Schedule network with milestones and SS/FF lags (`examples/ex-milestones.tex`)

![Milestones and PDM lags example](docs/ex-milestones.png)

## Source & build

Everything comes from `modeltex-pertcpm.dtx` (literate source). Run `latex modeltex-pertcpm.ins` to generate `modeltex-pertcpm.sty`, and `lualatex modeltex-pertcpm.dtx` (two passes) to typeset the manual (`modeltex-pertcpm.pdf`, published at `docs/manual.pdf`).

## Roadmap to 1.0

- **0.1**: activity-on-node network with ES, EF, LS, LF and slack (done)
- **0.2**: activity-on-arrow network, milestones, PDM dependencies (`FS`/`SS`/`FF`/`SF` + lags), full manual and examples (done)
- **0.3**: critical path computed in Lua
- **0.4**: PERT three-point estimates
- **0.5**: Gantt chart from the same data
- **0.6**: extended manual and gallery
- **0.9**: API freeze
- **1.0**: stable release

## Author & AI disclosure

By **Geraldo Xexéo**, Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.

Declaration of AI use: package and documentation developed with AI assistance (2026-12-19); human review pending.

License: LPPL 1.3c.
