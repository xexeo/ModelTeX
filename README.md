<p align="center">
  <img src="logo.svg" alt="ModelTeX-cloud logo" width="320">
</p>

# ModelTeX-cloud

**Network Topology & Cloud Architecture Diagrams (Generic, AWS, Google Cloud, Microsoft Azure, Kubernetes)** in LaTeX/TikZ, built on top of **ModelTeX-base** (OMG Diagram Definition 1.1).

- **Documentation & Live Gallery (EN):** https://xexeo.github.io/ModelTeX-cloud/
- **Documentação e Galeria (PT-BR):** https://xexeo.github.io/ModelTeX-cloud/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Family Hub:** https://xexeo.github.io/ModelTeX/

## Highlights

- **Self-contained vector icons:** Crisp geometric TikZ icons for routers, switches, firewalls, load balancers, servers, serverless functions, databases, object storage, queues, CDNs, analytics, API gateways, and Kubernetes clusters — zero external image dependencies, identical output on `pdfLaTeX` and `LuaLaTeX`.
- **Major cloud providers out of the box:** Dedicated shorthand commands and official-inspired palettes for **Amazon Web Services (AWS)**, **Google Cloud (GCP)**, and **Microsoft Azure**, plus an extensible `\CloudService` macro for custom services.
- **Auto-fitted containment zones:** `\CloudZone` draws labeled VPCs, Subnets, Availability Zones, Regions, VNets, Resource Groups, DMZs, and On-Premises boundaries around validated member nodes.
- **Print-ready `[monochrome]` mode:** Pure black-and-white vector output with explicit provider/service tags for academic papers and theses.
- **OMG DD 1.1 validation:** Built directly on `modeltex-base`, validating link endpoints and zone memberships.

## Quick Example

```latex
\begin{cloudarch}[name=simple-aws]
  \CloudClient[at={(0,1.6)}]{usr}{Browser}
  \AWSAPIGateway[at={(4.1,1.6)}]{api}{Public API}
  \AWSLambda[at={(8.2,1.6)}]{fn}{Handler}
  \CloudZone[kind=vpc,provider=aws,label={AWS VPC},members={api,fn}]{z1}
  \CloudLink[encrypted]{usr}{api}{HTTPS}
  \CloudLink{api}{fn}{invoke}
\end{cloudarch}
```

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
