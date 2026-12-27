# `examples/` — Standalone Examples for ModelTeX-block

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rasterized to PNG at 180 DPI for the web gallery in `../docs/`:

- `ex-feedback.tex` — Canonical closed-loop feedback control system with reference $R(s)$, summing junctions, controller $C(s)$, disturbance $D(s)$, first-order plant $G(s)$, take-off point, sensor $H(s)$, and output $Y(s)$.
- `ex-nonlinear-cascade.tex` — Cascade PID controller with actuator saturation (`\BlockNonlinear[kind=sat]`), directional gain triangles (`dir=right` and `dir=left`), plant transfer function, measurement noise $N(s)$, and dashed subsystem grouping (`\BlockSubsystem`).
- `ex-simulation-minimal.tex` — Step source, integrator and scope.
- `ex-simulation.tex` — Black-and-white model with sources, mux, lookup table, delay, integrator, demux and scope.
- `ex-monochrome.tex` — Strict pure black-and-white (`[monochrome]`) unity-feedback control loop with gain triangle, relay and deadzone nonlinear blocks, disturbance $d(t)$, and orthogonal `\BlockFeedback`.
