# `examples/` — Standalone Examples for ModelTeX-queueing

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rendered to 180 DPI PNGs for the web gallery in `../docs/`:

- `ex-jackson-open.tex` — Open Jackson network (`\QueueSource` external Poisson arrival $\lambda$, Front-End $M/M/1$ `\QueueStation`, probabilistic routing $p_1, p_2$ to an $M/M/c$ `\QueueStation` with `servers=3` and a separate `\QueueBuffer` + `\QueueServer` Cache/DB branch, curved feedback loop $q$, and `\QueueSink` departure $1-q$).
- `ex-central-server.tex` — Closed Central-Server computer system network (Kleinrock, 1976): $K$ jobs cycling across an infinite-server think-time `\QueueDelay` center ($M/G/\infty$), a processor-sharing CPU `\QueueStation`, and two I/O disk stations with orthogonal and curved return flows.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready $M/M/1$ tandem & feedback queueing model combining `\QueueSource`, `\QueueBuffer`, `\QueueServer`, `\QueueStation`, `\QueueSink`, and `\QueueFlow` with zero colored inks.
