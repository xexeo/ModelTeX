<p align="center"><img src="logo.svg" alt="ModelTeX-tiles logo" width="440"></p>

# ModelTeX-tiles (v0.2.0)

`modeltex-tiles` is a LaTeX package built on top of `modeltex-base` (OMG Diagram Definition 1.1) for rendering formal tile-based diagrams (dominoes, triominoes, mahjong tiles, blocks, hive hexagonal tiles, Piecepack square tiles, and path tiles) using PGF/TikZ in academic publications and technical documentation.

## Features

- **Dominoes & Triominoes:** Configurable pip counts, orientation, and split lines.
- **Mahjong Tiles:** Characters, bamboos, circles, winds, dragons, and flowers.
- **Blocks & Hive:** Rectangular grid blocks and hexagonal Hive game tiles.
- **Piecepack Universal Tiles (`v0.2.0`):** Canonical 4 suits (`suns`, `moons`, `crowns`, `arms`), ranks `null`, `A`, `2..5`, and `back` 2×2 square grid.
- **Path Tiles:** Directed and undirected routing tiles.
- **Strict Compliance:** Fully compliant with OMG DD 1.1 abstract syntax and concrete syntax separation.

## Build Commands

To re-extract and build documentation:
```bash
latex modeltex-tiles.ins
pdflatex modeltex-tiles-quickref.tex
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro  

## License

Released under the [LaTeX Project Public License (LPPL) 1.3c](https://www.latex-project.org/lppl/).
