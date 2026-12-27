# `examples/` — Standalone Examples for ModelTeX-kg

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rendered to 180 DPI PNGs for the web gallery in `../docs/`:

- `ex-rdf-graph.tex` — W3C RDF 1.1 and RDF-star (RDF 1.2) Knowledge Graph featuring `\RDFResource` ovals, language-tagged and datatyped `\RDFLiteral` boxes, an `\RDFBlank` node, a nested `\RDFQuotedTriple` container inside an `\RDFNamedGraph`, solid `\RDFPredicate` arcs, and a dashed `\RDFAnnotates` provenance arc.
- `ex-lpg-graph.tex` — Labeled Property Graph (Neo4j Arrows / ISO/IEC 39075 GQL style) featuring two-compartment `\LPGNode` cards (`:Person`, `:Paper`, `:Institution`, `:Venue`) with `{key: value}` properties and `\LPGRel` directed relationships carrying `[:TYPE]` pills and edge `props=`.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready Knowledge Graph demonstrating geometric and line-style differentiation without color.
