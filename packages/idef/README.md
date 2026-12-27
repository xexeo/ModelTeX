![modeltex-idef logo](logo.png)

# modeltex-idef - IDEF diagrams (IDEF0, IDEF1, IDEF1X, IDEF3, IDEF5) with TikZ

The IDEF collection for LaTeX and TikZ. Part of the ModelTeX family of diagram packages (`modeltex-bpmn`, `modeltex-uml`, `modeltex-base`, ...); it builds on [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) for nodes, links, routing (`straight`, `curved`, `hv`, `vh`), and label placement (`label pos`, `label at`, `label align`, `label rotate`).

Status: v0.2.0. Complete support for **IDEF0** (function boxes, node numbers, ICOM arrows, call arrows, tunneled arrows, and orthogonal flows), **IDEF3** (UOBs, synchronous/asynchronous AND/OR/XOR junctions, precedence, relational and object-flow links, referents, and states), **IDEF5** (circle/oval kinds, individuals, labeled and boxed relations, subkind and part-of links, state transitions), and **IDEF1/IDEF1X** via `modeltex-er`.

Web site: https://xexeo.github.io/ModelTeX/idef/

Every diagram has two languages: an **easy language** (short declarative commands) and a **TikZ language** (modular styles and primitives on which the easy language is built).

## Examples

### IDEF0 (`examples/ex-idef0.tex`)

A0 decomposition with activities `A1`–`A3`, full ICOM arrows, inter-activity outputs-to-inputs/controls, call arrow, and tunneled control/mechanism arrows:

![IDEF0 example](docs/ex-idef0.png)

### IDEF3 (`examples/ex-idef3.tex`)

Process flow with Units of Behavior (UOBs), AND/XOR junctions (asynchronous and synchronous), precedence and relational links, and an object referent:

![IDEF3 example](docs/ex-idef3.png)

### IDEF5 (`examples/ex-idef5.tex`)

Ontology schematic with circle and oval kinds, an individual, subkind inheritance, part-of link, labeled and boxed relations, and a state transition:

![IDEF5 example](docs/ex-idef5.png)

## Languages

* **Easy language:**
  * **IDEF0 (`idefzero`):** `\IdefFunction`, `\IdefInput`, `\IdefControl`, `\IdefOutput`, `\IdefMechanism`, `\IdefCall`, `\IdefFlow` (with `route=hv|vh|hvh|vhv|straight|curved`, `tunnel`, `from shift`, `to shift`).
  * **IDEF3 (`idefthree`):** `\IdefUob`, `\IdefJunction` (`type=and|or|xor`, `sync`, `number`), `\IdefReferent`, `\IdefState`, `\IdefPrecedence`, `\IdefRelational`, `\IdefObjectFlow`.
  * **IDEF5 (`idefive`):** `\IdefKind` (`oval`), `\IdefIndividual`, `\IdefRelation` (`box`), `\IdefRelationBox`, `\IdefRelLink`, `\IdefSubkind`, `\IdefPartOf` (`open`), `\IdefState`, `\IdefTransition` (`strong`).
  * **IDEF1 / IDEF1X (`idefone`, `idefonex`):** wrappers around `ermodel[notation=idef1x]` from `modeltex-er`.
* **TikZ language:** `idef box`, `idef arrow`, `idef call`, `idef tunnel source/target/both`, `idef uob`, `idef junction`, `idef sync`, `idef referent`, `idef kind`, `idef kind oval`, `idef individual`, `idef relation`, `idef relation box`, `idef subkind`, `idef partof`, `idef state`, `idef transition`.

## Source

Everything comes from `modeltex-idef.dtx` (literate program). `modeltex-idef.ins` is written by hand; `latex modeltex-idef.ins` generates `modeltex-idef.sty`, and `lualatex modeltex-idef.dtx` (twice) typesets `modeltex-idef.pdf` (`docs/manual.pdf`).

## Roadmap to 1.0

- **0.1**: IDEF0: boxes with ICOM arrows, node numbering
- **0.2**: Complete IDEF0 (calls, tunnels, orthogonal flows), IDEF3 (UOBs, junctions, referents), and IDEF5 (kinds, relations, subkinds, part-of, transitions)
- **0.3**: IDEF0 node tree diagrams and decomposition bundles
- **0.4**: Full IDEF1X / IDEF1 examples and key-migration helpers
- **0.6**: Extended manual and test suite
- **0.9**: API freeze
- **1.0**: stable release

## Declaration of AI use

This package scaffold was written by Claude Sonnet 5.5 (claude-sonnet-5-5) through Claude Code, 2026-12-19; v0.2.0 extensions, examples, and documentation were completed with AI assistance, 2026-12-19; human review pending.

License: LPPL 1.3c.
