<p align="center"><img src="logo.svg" alt="ModelTeX-vsm logo" width="440"></p>

# ModelTeX-vsm

**Version:** `v0.1.0` (Released · 2026-12-21)

`modeltex-vsm` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Value Stream Mapping (VSM)** (*Learning to See*, Rother & Shook, 1999), built over `modeltex-base` (OMG Diagram Definition 1.1).

## Implemented Scope

1. **Entities & Processes**: Sawtooth Supplier/Customer factory icons (`\VSMSupplier`, `\VSMCustomer`), Production Control (`\VSMControl`), Process & Data Boxes (`\VSMProcess` with `C/T`, `C/O`, `Uptime`, operator glyph, and `shared` double frame).
2. **Inventory & Pull Control**: Inventory Triangles (`\VSMInventory`), Safety/Buffer Stock (`\VSMSafetyStock`), open-sided Supermarkets (`\VSMSupermarket`), and FIFO Lanes (`\VSMFifo`).
3. **Material, Information & Kanban Flows**: Striped Push arrows (`\VSMPush`), curved Pull withdrawals (`\VSMPull`), Truck/Milk-Run shipments (`\VSMTruck`, `\VSMFinishedGoods`), manual and zig-zag electronic information flows (`\VSMManualInfo`, `\VSMElectronicInfo`), Production/Withdrawal/Signal Kanbans (`\VSMKanban`), Kanban Post (`\VSMKanbanPost`), Go-See eyeglasses (`\VSMGoSee`), and Heijunka `OXOX` boxes (`\VSMHeijunka`).
4. **Kaizen & Timeline Ladder**: Kaizen starbursts (`\VSMKaizen`), bottom stepped Lead-Time / Value-Added Timeline Ladder (`\VSMTimeline`), scoped `\ModelTeXSetStyle` customization, and strict pure black-and-white `[monochrome]` mode.

## Build & Verify

```powershell
latex -interaction=nonstopmode -halt-on-error modeltex-vsm.ins
$env:TEXINPUTS = ".;D:\GitHub\ModelTeX-base;"
pdflatex -interaction=nonstopmode -halt-on-error modeltex-vsm-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-vsm-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-vsm.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-vsm.dtx
```

## Documentation & Examples

- Website (EN): https://xexeo.github.io/ModelTeX-vsm/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-vsm/pt/
- Reference Manual: [`docs/manual.pdf`](docs/manual.pdf)
- Standalone Examples: [`examples/`](examples/) (`ex-current.tex`, `ex-future.tex`, `ex-monochrome.tex`)

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
