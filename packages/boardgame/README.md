# ModelTeX-boardgame

<p align="center">
  <img src="logo.svg" alt="ModelTeX-boardgame logo" width="440">
</p>

**Board Game Diagram Definition (BGDD)** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1), grounded in the Ludii Board-Graph / Cellular Tiling formalism (Piette et al., ECAI 2020, DOI `10.3233/FAIA200120`).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/boardgame/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/boardgame/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Quick Reference (PDF):** [docs/quickref.pdf](docs/quickref.pdf)
- **Version:** `0.4.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later (pure clean-room TikZ; contains no CC BY-SA SVG code)

## Highlights

- **Grids, Intersections, Graphs & Pits:** `\BoardGrid` (Chess, Checkers, Shogi; optional `transparent`), `\BoardIntersections` (Go, Gomoku with *hoshi*), `\BoardHexGrid` (`layout=offset|rhombus`), `\BoardSite`/`\BoardEdge` + `\BoardMorris` (Nine Men's Morris 24-node graph), and `\BoardMancala` (pits & symmetric stores).
- **Walls, Fences, Doors & Carcassonne Tiles:** `\BoardWall` / `\BoardWallChain` (`solid`, `double`, `dashed`, and `open`, `closed`, `locked` doors along shared cell/polygon edges), plus incremental `\BoardTile` (`field`, `road`, `city`, `cloister`, `crossroad`, `shield`, `meeple=player@pos`, `image=`, `highlight`, `step=`) and `\BoardTileLink` internal port-to-port curves.
- **Triangular & Cairo Pentagonal Tilings:** `\BoardTriGrid[shape=rect|hex|star]` + `\BoardTriFill` / `\BoardTriRegion` (Trishogi, Blokus Trigon, Chessagon, The Genius Star), and exact equilateral Type-2 Cairo pentagonal tilings (`\BoardCairoGrid`).
- **Loops, Concentric Rings & Branching Paths:** `\BoardLoop` (24-space Monopoly Jr, 32/40-space classic loops), `\BoardConcentric[shape=square|circle]` (Talisman, Ratrace), and `\BoardTrackSpace` / `\BoardTrackLink` (Game of Life / Jogo da Vida).
- **Clue Rooms, Euro Sub-Boards, Canvases, Routes & Curved Regions:** `\BoardRoom` + `\BoardSecretPassage`, `\BoardSubBoard` + `\BoardLocation` (worker slots, cost/reward badges), `\BoardCanvas` + `\BoardMeasure` + `\BoardRange`, Pandemic `\BoardCity` / `\BoardTrack` + Ticket to Ride `\BoardSlotRoute`, and watertight curved-boundary maps via `\BoardVertex` / `\BoardBorder` / `\BoardRegion`.
- **Wargame Counters (NATO APP-6) & Map Backgrounds:** `\BoardTerrain` (9 vector terrains), `\BoardPath` (`road`, `rail`, `river`), `\BoardBackground` (modifiable PNG underlays), and `\BoardCounter` across Land, Air, Sea, Subsurface, and Space domains.
- **Pieces, Generalized FEN, Paco Sako & Monochrome:** `\BoardDefinePlayer`, `\BoardDefinePiece` (auto-creating `\wK` macros, `chessfss` & `rotate=` Fairy Chess), `\BoardPosition` (`{R+n}` Paco Sako unions), `ghost=dashed|dotted`, L-turn `\BoardMove`, `\BoardChain`, and strict `[monochrome]` print output.
