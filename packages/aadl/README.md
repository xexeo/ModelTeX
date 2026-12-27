<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-aadl logo" width="120">
</p>

# ModelTeX-aadl

**SAE AS5506 AADL** (*Architecture Analysis & Design Language*) graphical notation in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/aadl/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/aadl/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **Software Components:** Process (`\AADLProcess`, solid parallelogram), Thread (`\AADLThread`, dashed parallelogram), Thread Group (`\AADLThreadGroup`), Data (`\AADLData`), and Subprogram (`\AADLSubprogram`).
- **Execution Platform:** 3D Processor (`\AADLProcessor`), dashed 3D Virtual Processor (`\AADLVirtualProcessor`), Memory cylinder (`\AADLMemory`), Bus (`\AADLBus`) & Virtual Bus (`\AADLVirtualBus`) block arrows, and Device (`\AADLDevice`).
- **Composite & Behavioral:** System container (`\AADLSystem`), boundary Data / Event / Event-Data Ports (`\AADLPort`), immediate / delayed / bus / binding connections (`\AADLConn`), highlighted end-to-end flows (`\AADLFlow`), and Operational Modes (`\AADLMode`, `\AADLModeTrans`).
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-aadl}` or `\begin{aadldiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-aadl.ins
pdflatex modeltex-aadl.dtx
pdflatex modeltex-aadl.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all six standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
