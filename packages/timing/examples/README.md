# `examples/` — Standalone Examples for ModelTeX-timing

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and converted to PNGs for the web gallery in `../docs/`:

- `ex-bus-read.tex` — Synchronous bus read cycle with `CLK` rising-edge arrows, active-low `CS_n` and `RD_n` strobes, `ADDR[15:0]` and `DATA[7:0]` hexagonal buses (`z`, hatched `x`, `0x4A`, `0x9F`), causal triggers (`\TimingTrigger`), and propagation delay `$t_{\text{pd}}$` (`\TimingMeasure`).
- `ex-setup-hold.tex` — Flip-flop setup, hold, and clock-to-Q timing with `CLK`, `D`, and `Q` (including hatched `x`), `$t_{\text{su}}$`, `$t_{\text{h}}$`, and `$t_{\text{cq}}$` brackets, and causal trigger arrow.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready SPI / handshake protocol with `CLK`, `REQ`, `ACK`, `DATA`, hatched `x`, mid-rail `z`, causal triggers, and timing measurement.
