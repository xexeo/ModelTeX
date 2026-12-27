<p align="center"><img src="logo.svg" alt="ModelTeX-queueing logo" width="440"></p>

# ModelTeX-queueing

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Queueing Systems & Queueing Network Diagrams** (Kendall, 1953; Jackson, 1957; Kleinrock, 1975–1976) — open-left slotted buffers, single- and multi-server centers ($M/M/1$, $M/M/c$), composite stations, infinite-server delay centers ($M/G/\infty$), arrival sources, departure sinks, fork/join synchronization bars, and probabilistic routing flows — built on `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/queueing/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/queueing/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/queueing

## Features

- **Normative Queueing Shapes:** `\QueueBuffer` (open-left slotted FIFO/LIFO/PS buffer with `disc=` and `cap=`), `\QueueServer` (circular service center $\mu$ with `servers=<c>` badge), `\QueueStation` (single-call composite buffer + server with `kendall=`), `\QueueDelay` ($M/G/\infty$ dashed concentric delay center), `\QueueSource`, `\QueueSink`, `\QueueFork`, and `\QueueJoin`.
- **Flow Connectors & Ports:** `\QueueFlow` with white-pill arrival/routing labels (`route=ortho`, `route=curved`, `bend left=`, `bend right=`, `waypoints=`) and `\QueuePort` (`\ModelTeXViewPort` aliases).
- **OMG DD 1.1 & Print-Ready Output:** Scoped `\ModelTeXSetStyle`, `model=` / `bounds=` / `waypoints=` support, and strict black-and-white `[monochrome]` output (`fill=white, draw=black, text=black`).
- **Dual-Engine Verified:** Tested with `-interaction=nonstopmode -halt-on-error` under both `pdflatex` and `lualatex`.

## Build & Verify

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-queueing;D:/GitHub/ModelTeX-base;"
latex -interaction=nonstopmode -halt-on-error modeltex-queueing.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-queueing-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-queueing-tests.tex
lualatex -interaction=nonstopmode -halt-on-error -jobname=manual modeltex-queueing.dtx
lualatex -interaction=nonstopmode -halt-on-error -jobname=manual modeltex-queueing.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
