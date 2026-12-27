![ModelTeX-sysml](logo.svg)

# ModelTeX-sysml

SysML 1.7 diagrams in LaTeX/TikZ: block definition, internal block, requirement and parametric diagrams, on top of [modeltex-uml](https://github.com/xexeo/ModelTeX/tree/main/packages/uml).

[Português](README-pt-br.md) · [Manual](docs/manual.pdf) · [Site](https://xexeo.github.io/ModelTeX/sysml/)

```latex
\usepackage[T1]{fontenc}
\usepackage[colors]{modeltex-sysml}
\begin{sysmldiagram}[kind=bdd,name=Irrigation]
  \SysBlock[at={(0,0)},values={capacity : Liters}]{sys}{IrrigationSystem}
  \SysBlock[at={(0,-3.5)}]{ctl}{Controller}
  \SysComposition[uml vertical]{sys.south}{ctl.north}{controller}{1}
\end{sysmldiagram}
```

## Coverage of SysML 1.7

| Diagram | Status |
|---|---|
| Block definition | blocks, constraint blocks, value types, interface blocks, free compartments, composition, aggregation, reference, association, generalization |
| Internal block | parts, reference parts, ports, flow ports (in/out/inout), connectors, item flows, binding |
| Requirement | requirements with text/id/risk/verify method, sub-kinds, satisfy, verify, refine, deriveReqt, trace, copy, containment, allocate |
| Parametric | constraint properties, value properties, parameters, binding |
| Package | model, library, profile, subsystem, import, access, view, viewpoint, conform, expose, stereotype, extension |
| Activity, state machine, sequence, use case | the UML commands inside `sysmldiagram` (the kind chooses the environment and the heading) |
| Activity extensions | control operator, noBuffer, overwrite, optional, continuous and discrete flows, probability, allocation partitions and callouts |
| Frame | heading with `[diagramName]`, `«usage»`, description note (version, description, status, reference) |
| Other nodes and paths | constraint note, stakeholder, element group, realization, instance, actor part, proxy and full ports, unidirectional connector, multibranch composition, requirement callouts, profile application |
| Annotations | rationale, problem, comment, callouts, allocation compartments |

## Shared structural views

Use `collect` in bdd, ibd, par, req and pkg diagrams to enable deferred
validation and rendering. Add `monochrome` for black-and-white printing.
The [gallery](https://xexeo.github.io/ModelTeX/sysml/) shows a composition
declared before its blocks and includes the source.

## Build

Requires `modeltex-uml` 1.1.0 and `modeltex-base` 0.6.4 or later and the T1 font encoding. Run `latex modeltex-sysml.ins` to generate the package and `lualatex modeltex-sysml.dtx` twice for the manual. Works with pdfLaTeX and LuaLaTeX. `modeltex-sysml.dtx` is the single source.

Licence: LPPL 1.3c or later. Copyright 2026 Geraldo Xexéo.
