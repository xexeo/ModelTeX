![ModelTeX-flowchart](logo.svg)

# ModelTeX-flowchart

**ISO 5807:1985 traditional flowcharts for LaTeX and TikZ**, built natively on the **OMG Diagram Definition 1.1** architecture of [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) v0.6.5 or later.

- **Version:** `0.2.0`
- **Standard:** ISO 5807:1985 (all 23 Data, Process, and Special symbols + 3 Line symbols)
- **Author:** Geraldo Xexéo (Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro)
- **Website:** [English](https://xexeo.github.io/ModelTeX/flowchart/) · [Português](https://xexeo.github.io/ModelTeX/flowchart/pt/)
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **License:** LPPL 1.3c or later

## Highlights

- **All 23 ISO 5807 symbols:**
  - **Data (Clause 6):** `\FlowData`, `\FlowStoredData`, `\FlowDocument`, `\FlowMultiDocument`, `\FlowManualInput`, `\FlowDatabase` (`\FlowDirectAccess`), `\FlowSequentialStorage`, `\FlowInternalStorage`, `\FlowDisplay`, `\FlowCard`.
  - **Process (Clause 7):** `\FlowProcess`, `\FlowPredefined`, `\FlowManualOp`, `\FlowPreparation`, `\FlowDecision`, `\FlowLoopStart`, `\FlowLoopEnd`, `\FlowParallel`.
  - **Special (Clause 9):** `\FlowTerminator`, `\FlowConnector`, `\FlowOffPage`, `\FlowAnnotation`, `\FlowDelay`.
  - **Lines (Clause 8):** `\FlowLine`, `\FlowDashed`, `\FlowCommLink` (zigzag).
- **OMG DD 1.1 native:** forward references inside `\begin{flowchart}[kind=program|system|data]`, semantic ports (`\FlowPort`), containment groups (`\FlowGroup`), `\ModelTeXModelElement` + `model=`, DC `bounds={x,y,w,h}`, DI `waypoints=`, scoped DG styles & markers, and immediate TikZ compatibility.
- **4-phase literate `.dtx`:** single source generating `modeltex-flowchart.sty`, 5 live examples, and the 6-test executable suite `modeltex-flowchart-tests.tex` verified on both pdfLaTeX and LuaLaTeX.

## Build and Test

```bash
latex modeltex-flowchart.ins
pdflatex -halt-on-error modeltex-flowchart-tests.tex
lualatex -halt-on-error modeltex-flowchart-tests.tex
lualatex modeltex-flowchart.dtx
```
