# `examples/` — Standalone Examples for ModelTeX-ontology

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rendered to 180 DPI PNGs for the web gallery in `../docs/`:

- `ex-university-vowl.tex` — University domain ontology in W3C OWL 2 / VOWL 2.0 featuring `\OWLThing` (`owl:Thing`), `\OWLClass` (`Person`, `Professor`, `Student`, `Course`), `\OWLSubClassOf`, `\OWLDisjoint`, blue `\OWLObjectProp` label boxes with `card=`, and yellow `\OWLDatatype` boxes (`xsd:string`, `xsd:integer`) connected via green `\OWLDatatypeProp` boxes.
- `ex-axioms-vowl.tex` — OWL 2 class variants and set operators featuring `equivalent`, `external`, and `deprecated` `\OWLClass` options, `\OWLOperator` nodes (`union`, `intersection`, `complement`, `disjoint`), `\OWLEquivalent`, `\OWLDisjoint`, and `inverse=` stacked property boxes.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready VOWL 2.0 ontology distinguishing object properties (solid rectangular boxes) from datatype properties (dashed rectangular boxes), alongside `equivalent`, `external`, `\OWLLiteral`, and `\OWLDatatype` shapes without color.
