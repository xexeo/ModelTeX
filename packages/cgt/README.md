# ModelTeX-cgt

<p align="center">
  <img src="logo.svg" alt="ModelTeX-cgt logo" width="260">
</p>

**Combinatorial Game Theory (CGT) Diagrams** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/cgt/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/cgt/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Highlights

- **Nim (`\NimHeap`, `\NimXorNote`):** Vertical stone stacks with removed-stone markers, binary notation, and XOR nim-sum ($\oplus$) callouts.
- **Kayles & Circular Kayles Bowling Graphs (`\KaylesRow`, `\KaylesCircle`):** Linear bowling pin rows with knocked-down pins and disjunctive-sum braces ($K_n \to K_a + K_b$), plus **Circular Kayles** bowling rings ($C_n \to K_{n-2}$).
- **Blue–Red–Green Hackenbush (`\HackenbushGround`, `\HackenbushNode`, `\HackenbushEdge`):** Hatched ground line, colored stalks/trees/loops (straight or curved), and `cut` edge markers.
- **Conway Thermographs (`\ThermographAxes`, `\ThermoSimple`):** Inverted horizontal value axis (Left $+$), vertical temperature $t$ axis, left/right scaffolds, and mean-value mast.
- **Tron Lightcycle Grid & Voronoi (`\TronGrid`, `\TronVoronoi`, `\TronWall`, `\TronTrail`, `\TronChoke`):** Discrete grids, continuous colored lightcycle trails, Voronoi territory shading, obstacle walls, and articulation/choke points.
- **Domineering, Toads & Frogs, and Chomp (`\Domino`, `\ToadsFrogs`, `\ChompGrid`):** Vertical/horizontal dominoes, $1 \times n$ directed strips, and chocolate-bar grids with poisoned square and bitten regions.
- **Strict `[monochrome]` print mode** verified on both `pdfLaTeX` and `LuaLaTeX`.
