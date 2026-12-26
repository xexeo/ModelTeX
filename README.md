# ModelTeX-opdesign

<p align="center">
  <img src="logo.svg" alt="ModelTeX-opdesign logo" width="260">
</p>

**Operational Design & Strategic/Cyber Analysis Diagrams** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1, v0.7.1+).

- **Web page (EN):** https://xexeo.github.io/ModelTeX-opdesign/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX-opdesign/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Highlights

- **JP 5-0 Operational Approach:** `\OpCurrentState`, `\OpEndState`, and `\OpLOE` (Lines of Effort with Decisive Points and Objectives).
- **Center of Gravity Analysis (Strange & Iron / JP 5-0):** `\OpCOG`, `\OpCC`, `\OpCR`, `\OpCV`, and `\OpLink`.
- **Boyd's OODA Loop:** `\OODALoop` with Orientation factors, Implicit Guidance & Control, and environmental feedback loops.
- **Cyber Kill Chain (Hutchins et al., 2011):** `\KillChain[break=..., coa=...]` across all 7 stages with disruption callouts.
- **Diamond Model of Intrusion Analysis (Caltagirone et al., 2013):** `\DiamondModel` with Adversary, Capability, Infrastructure, Victim, Socio-Political/Technology axes, and Meta-features.
- **Strict `[monochrome]` print mode** verified on both `pdfLaTeX` and `LuaLaTeX`.
