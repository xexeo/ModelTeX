<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-ishikawa logo" width="120">
</p>

# ModelTeX-ishikawa

**Ishikawa** (*Fishbone / Cause-and-Effect*) quality diagrams in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/ishikawa/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/ishikawa/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **Declarative Fishbone Layout:** `\begin{ishikawadiagram}[effect=..., spine length=..., bone height=..., slant=..., tail]` automatically draws the spine, effect head box, and optional fish tail.
- **Category Ribs & Causes:** `\IshikawaBone[side=top|bottom, pos=0..1]`, `\IshikawaCause[bone=..., level=0..1, length=..., root]`, and tertiary `\IshikawaSubCause[cause=..., pos=..., side=up|down, root]` for 5-Whys breakdown.
- **Standard Taxonomies:** Ready for 6M Manufacturing, 4S Services, 8P Marketing, and Software/SRE post-mortem root-cause analysis.
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-ishikawa}` or `\begin{ishikawadiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-ishikawa.ins
pdflatex modeltex-ishikawa.dtx
pdflatex modeltex-ishikawa.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all four standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
