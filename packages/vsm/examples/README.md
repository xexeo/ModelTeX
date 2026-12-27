# `examples/` — Standalone `modeltex-vsm` Examples

Each file compiles independently with `pdflatex` or `lualatex` (with `modeltex-base.sty` and `modeltex-vsm.sty` on `TEXINPUTS`):

- [`ex-current.tex`](ex-current.tex) — Current-state push Value Stream Map (`kind=current`) with Supplier, Production Control, Customer, electronic/manual information flows, Process & Data Boxes, Inventory Triangles, Push arrows, Truck deliveries, and Timeline Ladder.
- [`ex-future.tex`](ex-future.tex) — Future-state pull Value Stream Map (`kind=future`) with Milk-Run delivery, Supermarkets, Pull withdrawals, FIFO lane, Kanbans, Heijunka (`OXOX`), Kaizen burst, and shortened Timeline Ladder.
- [`ex-monochrome.tex`](ex-monochrome.tex) — Pure black-and-white `[monochrome]` Value Stream Map with Shared Process, Safety & Buffer Stock, Go-See eyeglasses, and Timeline Ladder.

To build and rasterize an example:

```powershell
$env:TEXINPUTS = ".;..;D:\GitHub\ModelTeX-base;"
pdflatex -interaction=nonstopmode -halt-on-error ex-current.tex
pdftoppm -png -r 180 -singlefile ex-current.pdf ..\docs\ex-current
```
