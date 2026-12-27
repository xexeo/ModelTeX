# ModelTeX-boardgame

<p align="center">
  <img src="logo.svg" alt="ModelTeX-boardgame logo" width="260">
</p>

**Board Game Diagram Definition (BGDD)** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1), grounded in the Ludii Board-Graph / Cellular Tiling formalism (Piette et al., ECAI 2020, DOI `10.3233/FAIA200120`).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/boardgame/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/boardgame/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.2.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later (pure clean-room TikZ; contains no CC BY-SA SVG code)

## Highlights

- **5 Board Topologies:** `\BoardGrid` (Chess, Checkers, Shogi; optional `transparent`), `\BoardIntersections` (Go, Gomoku with *hoshi*), `\BoardHexGrid` (`layout=offset|rhombus`, optional `transparent`, algebraic coordinates), `\BoardSite`/`\BoardEdge` + `\BoardMorris` (Nine Men's Morris 24-node graph), and `\BoardMancala` (pits & symmetric stores).
- **Wargame Counters (NATO APP-6 — Army, Navy & Air Force):** `\BoardCounter[player=..., frame=land|air|sea|subsurface|space, nato=..., echelon=..., stats=..., tl=..., tr=..., bl=..., br=..., left=..., right=..., hq=true, ghost=dashed]{site}` with 30+ clean-room NATO APP-6 icons across Land, Air, Maritime Surface, Subsurface, and Space domains.
- **Terrain Backgrounds & Paths:** `\BoardTerrain[type=clear|forest|hills|mountain|water|swamp|desert|city|fortress]{sites}` (clipped to square cells or hexes) and `\BoardPath[kind=road|rail|river]{sites}`.
- **Modifiable Imported PNG Map Backgrounds:** `\BoardBackground[width=..., opacity=..., lighten=..., darken=..., tint=..., tint opacity=..., rotate=..., trim=..., clip]{map.png}` on the `background` layer under transparent hex/square grids.
- **Real Chess Font (`chessfss`) & Fairy Chess:** `rotate=` key on `\BoardDefinePiece` / `\BoardPiece` for standard rotated Fairy Chess pieces (Grasshopper, Nightrider, Archbishop, Chancellor, Berolina Pawn).
- **Multi-Player Palettes:** `\BoardDefinePlayer[bg=...,fg=...,draw=...]` with built-in `white`, `black` (black background + white symbol), `red`, `blue`, `green`, and `amber`.
- **Custom Fonts & Auto-Macros:** `\BoardDefinePiece[player=...,shape=circle|box|simple|seeds,code=K,font=\myfont]{wK}{...}` automatically creates `\wK` (works both inside boards as `\wK{e1}` and inline in prose as `\wK`).
- **Generalized FEN (`\BoardPosition`):** Supports Chess FEN, Go intersection FEN, braced multi-char IDs (`{wK}`), **Paco Sako two-color unions** (`{R+n}` and `\BoardUnion`), and Mancala counts (`mode=counts`).
- **Ghost Pieces & Turned Move Arrows:** `ghost=dashed|dotted`, `\BoardMove[route=straight|curved|hv|vh|hvh|vhv,kind=move|capture|union|threat]`, and numbered `\BoardChain`.
- **Strict `[monochrome]` print mode:** Pure black & white output preserving white-vs-black pieces, split unions, ghost borders, and turned arrows.
