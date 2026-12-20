# ModelTeX declared diagram views

Use the `omgdd` branch of [ModelTeX-base](https://github.com/xexeo/ModelTeX-base/tree/omgdd) as the shared implementation. The reference implementation is [this commit](https://github.com/xexeo/ModelTeX-base/commit/06a653943918e5339ef84fc1b70b6f1593a1a7df). It provides the declared-view API and generates `modeltex-basic.sty` as the general-purpose front end. The [manual](https://github.com/xexeo/ModelTeX-base/blob/omgdd/docs/manual.pdf) explains the contracts and shows source beside its compiled drawings. The [reference index](https://github.com/xexeo/ModelTeX-base/blob/omgdd/refs/OMG-DD-1.1.md) links to the official OMG specification and normative XMI artifacts.

## Assign each responsibility to its owner

| Responsibility | Shared core | Notation package |
| --- | --- | --- |
| Domain model | A view can reference declared objects through occurrences and typed callbacks. | Own the meaning, element types, relationship roles, cardinalities and domain validation. |
| Diagram view | Own local IDs, endpoints, groups, port aliases, deferred reference validation and layout execution. | Select what the figure shows and define geometry requirements specific to the notation. |
| Visual notation | Supply drawing primitives for nodes, routes, anchors and labels. | Map domain objects to the notation's shapes, markers, styles and labels. |
| Interchange | A typed view can receive geometry through node and edge keys. | Keep the parser and any lossless import or export logic with the notation that defines the format. |

For ER, one relationship can render as a Chen diamond with multiple participant links or as a crow's-foot connector. For IDEF0, the direction of an ICOM arrow carries meaning. Keep these decisions in their packages. Reuse the common collection and drawing operations where their contracts apply.

## Migrate one diagram type through its public entry point

Read the package's `.dtx` and identify the supported markup, all entrance paths, and the reusable renderers. Treat existing documents as regression fixtures. Compare arrangements, labels, anchors and compound shapes. Use `modeltexcollect` inside an existing TikZ environment when the package owns picture setup, such as styles or coordinate units.

Use `\ModelTeXViewNode` and `\ModelTeXViewEdge` with package-prefixed types when the shared arguments fit. Use `\ModelTeXStageNode` and `\ModelTeXStageEdge` for a specialized renderer or an n-ary connection. Supply every participant to the staging check and let the callback draw the notation's representation. Use `\ModelTeXIfCollectingTF` to adapt an existing command so its renderer can also be used in an immediate TikZ context.

```latex
\NewDocumentCommand\PackageStep{O{} m m}{%
  \ModelTeXIfCollectingTF
    {\ModelTeXStageNode{#2}{\PackageStep[#1]{#2}{#3}}}
    {\modeltexMake{package step}{#1}{#2}{#3}}}
```

When the callback runs, collection is inactive. The original renderer receives the original option and content tokens. Install types or notation-specific styles in a suitable TeX group and make their names distinct from other packages. Use a layout callback when the view has enough information to place nodes. Preserve imported geometry or explicit positions where the public contract requires it.

## Write and verify the literate source

1. In the `.dtx`, specify the view and renderer contracts before the implementation. Explain purpose, callers, dependencies, inputs, results, state lifetime and use for each new routine or tightly related group.
2. In the same manual, show a minimal and a complex example for each diagram type, with both compilable source and its resulting drawing. Add intermediate examples for features that need a shorter explanation.
3. Write the explained test section and extract its executable `.tex` with a dedicated DocStrip guard. Exercise the old baseline first. Assert the effect that matters, including reference resolution, geometry, data preservation or state isolation where relevant.
4. Implement in the `.dtx`. Extract the runtime packages and examples. Check pdfLaTeX and LuaLaTeX, the existing authoring path and any alternate renderer or import path affected by the change.
5. Update the corresponding web gallery and its downloadable source from the compiled examples. Use the generated output for the documented inputs.

The `omgdd` branches provide the place to make these migrations. Creating a branch alone does not indicate that its package has been migrated.
