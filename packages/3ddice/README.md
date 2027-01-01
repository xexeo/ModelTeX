<p align="center"><img src="logo.svg" alt="ModelTeX-3ddice" width="440"></p>

# ModelTeX-3ddice · 0.1.0 WIP

Orthographic TikZ views and glue-tab nets for 60 dice and top variants.
See [the illustrated Portuguese guide](docs/manual.pdf). Place the sty and all def files in the TeX input path. The dtx is the authoritative source of the style, tests and quick reference. Run latex modeltex-3ddice.ins to extract them. Runtime rendering needs no shell escape.

~~~latex
\documentclass{article}
\usepackage{modeltex-3ddice}
\begin{document}
\DiceThreeD[x=-50,y=28,z=0,hidden lines,hidden faces,
  background=white,foreground=black,hidden=gray,
  face colors={1=red!20,2=blue!20}]{d6}
\DiceThreeD[blank]{d20}
\DiceThreeD[monochrome]{dreidel}
\DiceNet[width=12cm]{d4t}
\end{document}
~~~

The face keys use one-based polygon IDs in the generated mtd files. The cube uses -X, -Y, -Z, +Z, +Y, +X. Set shading=false to preserve flat colors. Custom face drawings replace stock artwork and should stay within the local polygon. Use transform shape for text nodes. Hidden faces superimpose the back markings and a tint. Hidden lines add dashed back edges. Each top consists of two convex parts, so the hidden overlay is local to each part.

Use d2 through d30, d100, d4t, d6t, d8t, d12r, d24t, d2r and dNr for odd N from 3 to 29. Also pontos, cores, fate, pomar, piao, pirinola, dreidel, acoes, frase, israel.
Paper models are illustrations. Enlarge narrow faces, especially d100. Solid lines are cuts, dashed lines are folds. Join matching small seam numbers and center the handle on top. Blank nets keep seam guides.

The package is experimental. It does not modify modeltex-dice or register objects in a shared DI diagram. The supplied PDF illustrates the reference geometry generated independently of TeX.

LPPL 1.3c or later for the LaTeX code. Numeral outlines generated from DejaVu Sans Mono Bold. Game glyphs are schematic original drawings.


See [sources](REFERENCIAS.md) and [the offline viewer](docs/atlas.html).
The default view of every numeric Dn places n on top, including blank views with the same orientation. D4 reads at a vertex and odd barrels at a ridge. Set x, y and z to override the generated Euler angles. Nets retain their original numbering.

## Named views

Use `view=typical` (default), `reading`, `isometric`, `top`, `front`, `right`, `left`, `back` or `bottom`. The frame has the maximum reading at +Z and the front toward -Y. Explicit angles override the chosen components. The typical views are editorial choices for this catalogue. The isometric view gives equal projected lengths to all three local unit axes. Use reading for the value on a tetrahedron or a barrel, where a top-down projection can obscure the convention.
