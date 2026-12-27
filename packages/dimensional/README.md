<p align="center"><img src="logo.svg" alt="ModelTeX-dimensional logo" width="440"></p>

# ModelTeX-dimensional

**v0.2.1**

Dimensional models for data warehouses in LaTeX and TikZ, with the [ModelTeX](https://xexeo.github.io/ModelTeX/) OMG DD 1.1 core.

A single model generates Kimball stars, snowflakes, fact constellations, bus matrices, basic DFM views, and BEAM* enhanced stars, story tables, event matrices, hierarchy charts, and timelines. A workshop detail can declare the dimensional relationship used in the schema and matrices.

BEAM* hierarchy charts use level ticks and alternate rollup paths. Event matrices group workshop details by question and distinguish creation, reference, ownership, and interest. The order table shows verbs and prepositions, a separate question and code row, and a closing double rule.

The examples adapt the customer-order and joint-account cases in Geraldo Xexéo's *Data Warehouse*. The [manual](docs/manual.pdf), [English site](https://xexeo.github.io/ModelTeX-dimensional/), and [Brazilian Portuguese site](https://xexeo.github.io/ModelTeX-dimensional/pt/) show the compiled views. The BEAM* codes and story themes follow the [authors' reference card](https://modelstorming.com/s/BEAM_Reference_Card.pdf), with localized codes retained as written.

## OLAP cubes (v0.2.0)

`\DimMember`, `\DimCube` and `\DimCell` describe a cube over the same dimensions and levels as the stars; `\DimView[cube=id]{cube}` draws it with a true projection (view angles, optional perspective, hidden faces). `\OlapSlice`, `\OlapDice`, `\OlapDrillDown`, `\OlapRollUp` and `\OlapPivot` return new cubes, and `expand={m/m/m=cube}` replaces any cell by a minicube. Keys: `view az`, `view el`, `perspective`, `see through`, `ghost`, `values`, `divisions`, `cell fill`, `expand order`, `monochrome`, plus `fork` (textbook-style brackets around each axis, off by default) and `label style=outside|attached|sloped|inline`. The manual shows all eight minicube positions and a black-and-white example; the concept hierarchies use the existing `hierarchy` view. Tests: `modeltex-dimensional-olap-tests.tex`.

## Build and verify

Install `modeltex-base` v0.6.5 or newer. Extract the package and run the tests from this directory.

~~~sh
pdflatex -halt-on-error modeltex-dimensional.ins
pdflatex -halt-on-error modeltex-dimensional-tests.tex
lualatex -halt-on-error modeltex-dimensional-tests.tex
pdflatex -halt-on-error modeltex-dimensional-olap-tests.tex
lualatex -halt-on-error modeltex-dimensional-olap-tests.tex
~~~

Compile `modeltex-dimensional.dtx` twice to build the manual. The extracted `dimensional-kimball.tex`, `dimensional-beam.tex`, and `dimensional-gallery.tex` use the same model files. Both test engines check the projections, invalid references, cycles, malformed example rows, and state isolation.

Geraldo Xexéo · COPPE/UFRJ · LPPL 1.3c
