![modeltex-aris logo](logo.png)

# modeltex-aris - ARIS / EPC and eEPC diagrams with TikZ

Event-driven Process Chains (EPC), Extended EPCs (eEPC), process interfaces, value-added chains, and ARIS House views. Part of the ModelTeX family of diagram packages (`modeltex-bpmn`, `modeltex-uml`, `modeltex-base`, ...); it uses [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) for shared nodes, links, routing (`straight`, `curved`, `hv`, `vh`), anchors (`id.west`), and label keys (`label pos`, `label at`, `label align`, `label rotate`).

Status: **v0.2.0**. Complete EPC and eEPC support: hexagonal events, rounded green functions, circular logical connectors (`AND` ∧, `OR` ∨, `XOR` ×), pentagonal process interfaces, yellow oval organizational units with vertical bar, blue double-bordered IT/application systems, beige information objects, wavy-bottom documents, business goals, value-added chain chevrons, and the five-view ARIS House.

Web site: https://xexeo.github.io/ModelTeX/aris/

Manual: [docs/manual.pdf](docs/manual.pdf)

Every diagram has two languages: an **easy language** (short commands) and a **TikZ language** (styles and macros on which the easy one is built).

## Examples

1. **Classic EPC** (`examples/ex-epc.tex`): order-processing flow with events, functions, XOR split/join, and end events.

![Classic EPC example](docs/ex-epc.png)

2. **Extended EPC (eEPC)** (`examples/ex-eepc.tex`): purchase requisition workflow with organizational unit, IT system, data object, documents, and assignment/input/output links.

![Extended EPC example](docs/ex-eepc.png)

3. **Process Interfaces & AND/OR branching** (`examples/ex-interface.tex`): multi-branch order fulfillment with parallel AND split/join, OR split, and process interface handoffs.

![Process interface EPC example](docs/ex-interface.png)

## Languages

- **Easy language:** `epc` / `eepc` environments, `\EpcEvent`, `\EpcFunction`, `\EpcAnd`, `\EpcOr`, `\EpcXor`, `\EpcConnector`, `\EpcInterface` (`\ArisInterface`), `\EpcFlow`, `\ArisOrg`, `\ArisSystem`, `\ArisData`, `\ArisDoc` (`\ArisDocument`), `\ArisGoal`, `\ArisChain`, `\ArisAssign`, `\ArisAssoc`, `\ArisInput`, `\ArisOutput`, and `arishouse`.
- **TikZ language:** `epc event`, `epc function`, `epc connector`, `epc interface` (`aris interface`), `epc flow`, `aris org unit`, `aris system`, `aris data`, `aris doc`, `aris goal`, `aris chain`, `aris assign`, `aris input`, `aris output`, and `aris view`.

## Source

Everything comes from `modeltex-aris.dtx` (literate program). `modeltex-aris.ins` is written by hand; `latex modeltex-aris.ins` generates `modeltex-aris.sty`, and `lualatex modeltex-aris.dtx` (twice) typesets the manual.

## Examples

![Value-added chain](docs/ex-chain.png)

```latex
\begin{epc}
  \ArisChainRow[at={(0,0)}]{v}{Procure, Produce, Sell, Service}
  \ArisSubFunctions[dir=down]{v1}{p}{Select supplier, Order goods}
  \ArisSupport[at={(4.95,-6.3)},minimum width=13.4cm]{m}{Management and support}
\end{epc}
```

![Function allocation diagram](docs/ex-fad.png)

```latex
\ArisFAD[org={o1/Sales Dept.}, goal={g1/Deliver in 48~h}, sys={s1/ERP},
         data={d1/Customer}, doc={dc1/Invoice}]{f}{Process order}
```

## Themes

![Three themes](docs/ex-themes.png)

`\begin{epc}[aris theme=express] ... \end{epc}` (or `original`, `architect`).

## Roadmap to 1.0

Version plan for this package (each step is a tagged release; the version number grows by 0.0.1 for fixes between steps):

- **0.1**: EPC: events, functions, connectors
- **0.2**: extended EPC (eEPC): organisation units, data, systems, documents, process interfaces
- **0.3** (done): function allocation (FAD), value-added chain and function tree diagrams
- **0.4** (done): notation themes (original, ARIS Express, Business Architect)
- **0.5** (done): the oval ARIS organisational chart and the ARIS House
- **0.6** (done): objective diagrams, product/service trees, product allocation and exchange
- **0.6**: complete manual and examples
- **0.9**: API freeze
- **1.0**: stable release

## Declaration of AI use

This package scaffold was written by Claude Sonnet 5.5 (claude-sonnet-5-5) through Claude Code, 2026-12-19; v0.2.0 eEPC extensions, standalone examples, and bilingual documentation were completed with AI assistance, 2026-12-19; human review pending.

License: LPPL 1.3c.
