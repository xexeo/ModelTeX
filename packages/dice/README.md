<p align="center"><img src="logo.svg" alt="ModelTeX-dice logo" width="440"></p>

# ModelTeX-dice (v0.2.0)

`modeltex-dice` is a native LaTeX/TikZ package providing flat 2D RPG & unusual dice (D3–D30, D100), historical & cultural randomizers (Pasa, Barrel, Westerwanna, Teetotum, Dreidel, Pirinola, Astragali, Yut sticks, Cowrie shells, Spinners), coins, multi-shape tokens, traditional casino poker chips ($1–$5000), Piecepack components, Icehouse / Looney Pyramids, and standard tabletop pieces over `modeltex-base` (OMG Diagram Definition 1.1).

## Overview

- **RPG & Unusual Dice:** Standard polyhedral dice (D3, D4, D5, D6, D8, D10, D12, D20, D24, D30, D100) with accurate face layouts and custom value rendering.
- **Historical & Cultural Randomizers:** Ancient and traditional dice and game pieces including Pasa, Barrel dice, Westerwanna dice, Teetotums, Dreidels, Pirinolas, Astragali (knucklebones), Yut sticks, and Cowrie shells.
- **Piecepack & Icehouse Pieces (`v0.2.0`):** Universal Piecepack coins (front rank/spiral + reverse suit + directional tick), dice, directional pawns, and Icehouse / Looney Pyramids (1–3 pips, side and concentric top-down stacks).
- **Spinners & Coins:** Polygons, wheel spinners, and currency coins (heads/tails, values).
- **Casino Poker Chips & Tokens:** Traditional casino poker chips ($1, $5, $25, $100, $500, $1000, $5000) with edge markings, and multi-shape game tokens (pawns, meeples, cubes, discs, cylinders, pyramids, hourglasses, detectives).
- **OMG DD 1.1 & Print-Ready:** Full integration with `modeltex-base` DC/DI/DG contracts, supporting strict monochrome output for academic and print publications.

## Build Commands

```bash
latex -interaction=nonstopmode -halt-on-error modeltex-dice.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-dice-quickref.tex
pdflatex -interaction=nonstopmode -halt-on-error modeltex-dice.dtx
pdflatex -interaction=nonstopmode -halt-on-error modeltex-dice.dtx
```

## Author & Affiliation

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro  

## License

Released under the [LaTeX Project Public License (LPPL) 1.3c](https://www.latex-project.org/lppl/).
