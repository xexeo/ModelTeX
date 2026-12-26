# ModelTeX OMG Diagram Definition 1.1 Architecture

Use `main` of [ModelTeX-base](https://github.com/xexeo/ModelTeX-base) (`v0.6.1+`) as the shared core for every notation package in the ModelTeX ecosystem. `modeltex-base` implements the three normative layers of **OMG Diagram Definition 1.1** (`formal/2015-06-01`) — **Diagram Common (DC)**, **Diagram Interchange (DI)**, and **Diagram Graphics (DG)** — directly in LaTeX3 and TikZ, and also generates `modeltex-basic.sty` as the general-purpose front end.

- **Core manual (4-phase literate PDF):** [`ModelTeX-base/docs/manual.pdf`](https://github.com/xexeo/ModelTeX-base/blob/main/docs/manual.pdf)
- **Normative OMG DD 1.1 reference index:** [`ModelTeX-base/refs/OMG-DD-1.1.md`](https://github.com/xexeo/ModelTeX-base/blob/main/refs/OMG-DD-1.1.md)
- **Literate programming workflow:** [`AGENTS.md`](AGENTS.md)

---

## 1. Architectural Theory: DC, DI, and DG in LaTeX/TikZ

OMG Diagram Definition 1.1 separates **what a model means** (Domain Model), **what a diagram shows and where** (DI + DC), and **how it is drawn** (DG). Every ModelTeX notation package builds inside this boundary rather than reimplementing diagram infrastructure:

| OMG DD 1.1 Layer | Shared Core (`modeltex-base`) | Notation Package (`modeltex-*`) |
| --- | --- | --- |
| **Domain Model** | Registers domain objects with `\ModelTeXModelElement{id}{kind}{meta}` and binds multiple DI occurrences to the same element via `model=<id>` (queried with `\ModelTeXGetModelElement`). | Owns semantic meaning, domain element kinds, relationship roles, cardinalities, and domain validation rules. |
| **DC (Diagram Common)** | Provides coordinates (`at={(x,y)}`), bounding boxes (`bounds={x,y,w,h}`), and explicit edge polylines (`waypoints={(x1,y1),(x2,y2)}`). | Supplies notation-specific default dimensions, grids, and spacing constants. |
| **DI (Diagram Interchange)** | Owns `Diagram` (`modeltexdiagram` / `modeltexview` / `modeltexcollect`), `Shape` (`\ModelTeXViewShape` / `\ModelTeXViewNode`), `Edge` (`\ModelTeXViewEdge`), containment groups (`\ModelTeXViewGroup`), semantic ports (`\ModelTeXViewPort`), `shared style=` vs. local style override, deferred validation, and layout scheduling (`\ModelTeXViewLayout`). | Declares diagram kinds (`\ModelTeXDeclareDiagramKind`), chooses which domain objects appear in a view, and owns lossless interchange parsers (XMI, BPMN DI, ArchiMate XML). |
| **DG (Diagram Graphics)** | Owns scoped `DG::Style` (`\ModelTeXDeclareStyle`) and `DG::Marker` (`\ModelTeXDeclareMarker`) registries, layered TikZ canvas (`background` → shapes → groups → edges → annotations), routes (`straight`, `curved`, `hv`, `vh`), compass anchors, and universal arrow labels. | Maps DI shapes and edges to TikZ geometry, corner icons, colors, and markers via `\ModelTeXDeclareShapeMapping` and `\ModelTeXDeclareEdgeMapping`. |

For example:
- In **ER**, a single domain relationship can render as a Chen diamond with multiple participant links or as a crow's-foot edge; `modeltex-er` owns that semantic mapping while reusing `modeltex-base` for collection, validation, markers, and routing.
- In **IDEF0**, the side of an ICOM arrow carries meaning; `modeltex-idef` maps inputs, controls, outputs, and mechanisms to semantic ports (`\ModelTeXViewPort`) and lets `modeltex-base` validate and route them.
- In **ArchiMate / BPMN / UML / SysML**, shared layer styles, arrow markers, explicit imported `bounds=` and `waypoints=`, and diagram kinds (`kind=bdd`, `kind=layered`, `kind=bpmn`) all live cleanly in the OMG DD registries.

---

## 2. Core OMG DD 1.1 API for Package Authors

### 2.1 Scoped DG Registries (install inside package or TeX group)

```latex
% Reusable DI::Style / DG::Style (local keys always override shared style)
\ModelTeXDeclareStyle{archimate/business}{draw=archiBusinessDraw,fill=archiBusinessFill}
% Global or per-diagram restyling of any registered shape or connector type:
\ModelTeXSetStyle{flowchart/process}{fill=orange!15,draw=orange!70!black}
\ModelTeXSetStyle{flowchart/flow}{draw=red,thick}

% Reusable DG::Marker (arrows.meta tip specification)
\ModelTeXDeclareMarker{archimate/realize}{Triangle[open,length=2.5mm,width=2.3mm,fill=white]}
\ModelTeXDeclareMarker{archimate/compose}{Diamond[length=2.8mm,width=1.9mm,fill=black]}

% Diagram kind initializer (invoked by \begin{modeltexdiagram}[kind=...])
\ModelTeXDeclareDiagramKind{archimate/layered}{%
  % Optional default layout or diagram frame setup
}

% DI -> DG Mappings (aliases: \ModelTeXDeclareNodeType, \ModelTeXDeclareEdgeType)
\ModelTeXDeclareShapeMapping{archimate/process}{\ArchiProcessRenderer}
\ModelTeXDeclareEdgeMapping{archimate/realization}{\ArchiRealizeRenderer}

% One-line public notation factories (register DI->DG mapping + dual-mode command)
\ModelTeXDefineShapeCommand\FlowProcess{flowchart/process}{flux process}
\ModelTeXDefineConnectorCommand\FlowLine{flowchart/flow}{end marker=flowchart/flow}
% Public port-alias resolver for specialized custom connectors:
% \ModelTeXResolveEndpoint\myTarget{node.port}
```

Every registry (`styles`, `markers`, `kinds`, `node_types`, `edge_types`, `models`) is **local to the enclosing TeX group**, preventing cross-package leakage.

### 2.2 Declaring Domain Models and DI Views

```latex
\begin{modeltexdiagram}[kind=archimate/layered,name=Claims Handling]
  % Domain model elements (one element can have multiple shape occurrences)
  \ModelTeXModelElement{proc-claim}{BusinessProcess}{Handle Claim}

  % DI Shapes with model binding, shared style, local override, and DC bounds
  \ModelTeXViewShape[model=proc-claim,shared style=archimate/business,
                     bounds={0,0,3.2cm,1.2cm}]{box}{p1}{Handle Claim}

  % DI Edges with explicit waypoints and registered DG markers
  \ModelTeXViewEdge[dashed,end marker=archimate/realize,
                    waypoints={(2.2,1.2),(4.4,1.2)},label pos=n]
                   {arrow}{r1}{p1.north}{s1.south}{realizes}
\end{modeltexdiagram}
```

### 2.3 Migrating Existing Notation Commands (Backward-Compatible Adapter Pattern)

When migrating an existing package (`ModelTeX-uml`, `ModelTeX-er`, `ModelTeX-dfd`, `ModelTeX-archimate`, etc.), keep every existing public command working both inside a declared view (`modeltexcollect` / `modeltexdiagram`) and in immediate TikZ pictures:

1. Use `modeltexcollect` inside the package's existing diagram environment when the package owns picture-level options or coordinate units.
2. Wrap shape commands with `\ModelTeXIfCollectingTF` + `\ModelTeXStageNode` (or `\ModelTeXViewShape` when shared arguments fit):

```latex
\NewDocumentCommand\PackageStep{O{} m m}{%
  \ModelTeXIfCollectingTF
    {\ModelTeXStageNode{#2}{\PackageStep[#1]{#2}{#3}}}
    {\modeltexMake{package step}{#1}{#2}{#3}}}
```

3. Wrap connection commands (including $n$-ary relations without an explicit edge ID) with `\ModelTeXStageConnection` (or `\ModelTeXStageEdge` when an ID exists), passing every participant endpoint for deferred validation:

```latex
\NewDocumentCommand\PackageLink{O{} m m m}{%
  \ModelTeXIfCollectingTF
    {\ModelTeXStageConnection{#2,#3}{\PackageLink[#1]{#2}{#3}{#4}}}
    {\modeltexLink[end marker=package/tip,#1]{#2}{#3}{#4}}}
```

During the render phase, collection is inactive (`\ModelTeXIfCollectingTF` takes the immediate branch), so the original renderer receives untouched option and content tokens.

4. **Safe Coordinate Expansion (PGF Parser Rule):** Never pass a macro storing a parenthesized coordinate (e.g., `at/.store in=\pkg@at`) directly to `\coordinate (id) at \pkg@at;` or `\begin{scope}[shift={\pkg@at}]`, because PGF's coordinate parser scans for a literal `(` without expanding macros. Always use `\ModelTeXPlaceCoordinate{\pkg@at}{id}` and `\ModelTeXBeginShiftedScope{\pkg@at} ... \ModelTeXEndShiftedScope` from `modeltex-base` (v0.7.1+).

---

## 3. Six-Phase Execution and Validation Contract

At `\end{modeltexcollect}`, `modeltex-base` executes six deterministic phases:

1. **Validation:** Checks all identifiers, duplicate IDs, port owners, edge endpoints, `model=` references, and acyclic group memberships. If *any* check fails, the view is marked invalid and phases 2–6 are skipped (preventing cascading TikZ errors).
2. **Layout:** Runs the view's `\ModelTeXViewLayout` callback (if any); `\ModelTeXPlaceViewNode` records default coordinates, always overridden by explicit `at=` or `bounds=`.
3. **Shapes:** Renders all shapes in declaration order.
4. **Groups:** Renders all containment groups in declaration order on the TikZ `background` layer using `fit`.
5. **Edges:** Resolves semantic port aliases (`\ModelTeXViewPort`) and renders all edges in declaration order (using `waypoints=` if given, otherwise `route=`).
6. **Annotations:** Executes `\ModelTeXViewAnnotation` callbacks after all node and group anchors exist.

---

## 4. Migration and Verification Workflow (`omgdd` Branch)

Follow [`AGENTS.md`](AGENTS.md) on the `omgdd` branch of each repository:

1. **Four-phase manual in `.dtx`:** (I) Package introduction & OMG DD responsibility split, (II) Diagram models with minimal, intermediate, and complex examples (source + actual rendered figures), (III) Complete reference manual + dedicated verification section, (IV) Annotated implementation.
2. **Executable test suite first:** Extract `modeltex-<pkg>-tests.tex` via a dedicated DocStrip guard (`test`). Assert render order, validation suppression, geometry, `model=` bindings, `shared style=` overrides, DG markers, waypoints, and state isolation across consecutive views and plain TikZ.
3. **Dual-engine verification:** Extract all DocStrip outputs (`latex modeltex-<pkg>.ins`), run tests with `pdflatex -halt-on-error` and `lualatex -halt-on-error`, and compile the manual and gallery examples on both engines.
4. **Web gallery sync:** Update `docs/manual.pdf` and the gallery PNGs/sources from the compiled examples.
