<p align="center">
  <img src="logo.svg" alt="ModelTeX-cloud logo" width="320">
</p>

# ModelTeX-cloud (`v0.2.0`)

**Network Topology & Cloud Architecture Diagrams (Cisco/Network, AWS, Google Cloud, Microsoft Azure, Kubernetes)** in LaTeX/TikZ, built on top of **ModelTeX-base** (OMG Diagram Definition 1.1).

- **Documentation & Live Gallery (EN):** https://xexeo.github.io/ModelTeX-cloud/
- **Documentação e Galeria (PT-BR):** https://xexeo.github.io/ModelTeX-cloud/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Family Hub:** https://xexeo.github.io/ModelTeX/

## Highlights (`v0.2.0`)

- **Five visual profiles (`profile=`):**
  - `card` *(default)* — unified horizontal cards for multi-cloud comparisons;
  - `aws` — **AWS Architecture Icons** square category-colored tiles with centered labels below;
  - `gcp` — **Google Cloud Product Cards** with blue hexagonal icon badges;
  - `azure` — **Microsoft Azure Architecture Center** flat standalone icons with centered labels below;
  - `cisco` *(alias `network`)* — **Cisco / Enterprise Network Topology** unboxed equipment symbols (Router, Switch, Spine/Leaf, Firewall, Wi-Fi AP) with interface port labels (`src port=`, `dst port=`).
- **Numbered flow steps & orthogonal routing:** `\CloudLink[step=1,route=hvh,encrypted]{a}{b}{HTTPS}` draws circular flow-step callout badges (`1`, `2`, `3`…) matching AWS, GCP, and Azure reference architecture conventions.
- **Multi-level nested zones (`level=1|2|3`):** `\CloudZone` auto-fits around validated member nodes for `AWS Cloud > VPC > AZ > Public/Private Subnet > ASG`, `Azure Subscription > Resource Group > VNet > Subnet`, `GCP Project > Region > Zone`, and `Data Center Spine-Leaf Fabric` / `DMZ`.
- **Self-contained vector icons & `[monochrome]` print mode:** Zero external SVG/PNG dependencies; identical vector output on `pdfLaTeX` and `LuaLaTeX`.

## Building from Source

```bash
latex modeltex-cloud.ins
pdflatex modeltex-cloud-tests.tex
lualatex modeltex-cloud-tests.tex
pdflatex modeltex-cloud.dtx
```

## Author & License

**Geraldo Xexéo** — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.

Licensed under the LaTeX Project Public License (LPPL) 1.3c.
