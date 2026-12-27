<p align="center"><img src="logo.svg" alt="ModelTeX-ovm logo" width="440"></p>

# ModelTeX-ovm

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Orthogonal Variability Models (OVM)** following **Pohl, Böckle & van der Linden (2005)** and **ISO/IEC 26550:2015** (mandatory/optional Variation Point triangles, Variant rectangles, dashed base-artifact nodes with dotted traceability links, mandatory/optional/alternative `[min..max]` dependencies, `requires`/`excludes` constraints, and print-ready `[monochrome]` output), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1). Complements `ModelTeX-feature`.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/ovm/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/ovm/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/ovm

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-ovm.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-ovm-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-ovm-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-ovm.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-ovm.dtx
```

## References

- K. Pohl, G. Böckle, and F. van der Linden, *Software Product Line Engineering: Foundations, Principles and Techniques*, Springer Berlin Heidelberg, 2005. DOI: [`10.1007/3-540-28901-1`](https://doi.org/10.1007/3-540-28901-1).
- ISO/IEC 26550:2015, *Software and systems engineering — Reference model for product line engineering and management*, International Organization for Standardization, 2015 (no DOI assigned; [ISO catalog](https://www.iso.org/standard/69529.html)).

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
