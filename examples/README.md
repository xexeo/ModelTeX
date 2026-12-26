# ModelTeX-pipeline Examples

Five standalone `.tex` examples illustrating processor pipelines and datapaths (Hennessy & Patterson):

| File | Architecture Topic | Preview |
|---|---|---|
| `ex-load-use-forward.tex` | 5-Stage RISC-V pipeline with Load-Use stall bubble and `MEM->EX` / `EX->EX` forwarding | [`docs/ex-load-use-forward.png`](../docs/ex-load-use-forward.png) |
| `ex-branch-flush.tex` | Control hazard, branch misprediction, and squashed `FLUSH` cycles | [`docs/ex-branch-flush.png`](../docs/ex-branch-flush.png) |
| `ex-superscalar.tex` | 2-Way dual-issue superscalar pipeline with forwarding | [`docs/ex-superscalar.png`](../docs/ex-superscalar.png) |
| `ex-datapath-5stage.tex` | 5-Stage pipelined RISC datapath (`IF/ID`, `ID/EX`, `EX/MEM`, `MEM/WB`, ALU, Forwarding Unit) | [`docs/ex-datapath-5stage.png`](../docs/ex-datapath-5stage.png) |
| `ex-monochrome.tex` | Pure B&W Print Edition (`[monochrome]`) | [`docs/ex-monochrome.png`](../docs/ex-monochrome.png) |
