<p align="center"><img src="logo.svg" alt="ModelTeX-faulttree logo" width="440"></p>

# ModelTeX-faulttree

**Status:** In development (`v0.1.0-dev`)

`modeltex-faulttree` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Fault Tree Analysis (FTA)** following **IEC 61025:2006** and the **NASA / NRC Fault Tree Handbooks**, built over `modeltex-base` (OMG Diagram Definition 1.1).

## Planned Scope

1. **Standard FTA Events**: Top and Intermediate Events (rectangles with optional code/probability/rate badges), Basic Events (circles), Undeveloped Events (diamonds), House/External Events (pentagon houses), Conditioning Events (ovals), and Transfer-In / Transfer-Out triangles.
2. **Normative IEC 61025 Logic Gates**: AND (arched top, flat bottom), OR (pointed top, concave bottom), Priority AND (PAND), Exclusive OR (XOR), Voting ($k/n$), and Inhibit (hexagon with side conditioning oval).
3. **Bus Connectors & Print Support**: Clean top-down orthogonal bus connections (`\FTConnect`), strict `[monochrome]` pure black-and-white mode, and dual-engine compatibility (`pdfLaTeX` & `LuaLaTeX`).

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-faulttree/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-faulttree/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
