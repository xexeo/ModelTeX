# `examples/` — Standalone Examples for ModelTeX-hasse

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and converted to PNGs at 180 DPI for the web gallery in `../docs/`:

- `ex-boolean.tex` — Boolean Algebra $B_3 = (\mathcal{P}(\{a,b,c\}), \subseteq)$ with rank labels (`\HasseRankLabel`), highlighted maximal chain (`\HasseChain`), and join-irreducible atoms (`role=joinirr`).
- `ex-divisibility.tex` — Divisibility Lattice $(D_{30}, \mid)$ with principal filter $\uparrow 2$ (`\HasseSubregion[kind=filter]`), antichain enclosure (`\HasseSubregion[kind=antichain]`), and top/bottom bounds.
- `ex-monochrome.tex` — Strict pure black-and-white (`[monochrome]`) side-by-side characterization of the forbidden sublattices $M_3$ (non-distributive modular diamond) and $N_5$ (non-modular pentagon) with a highlighted chain and principal ideal $\downarrow c$.
