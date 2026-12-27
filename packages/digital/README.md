<p align="center"><img src="logo.svg" alt="ModelTeX-digital logo" width="440"></p>

# ModelTeX-digital

**Version:** 0.1.0

`modeltex-digital` provides a unified declarative LaTeX/TikZ modeling suite for **Digital Logic Design & Boolean Synthesis** over `modeltex-table-basic` and `modeltex-base` (OMG DD 1.1), following **IEEE Std 91-1984 / 91a-1991** (doi:10.1109/IEEESTD.1984.7896954), **IEC 60617 DB** (Binary Logic Elements), **ANSI/IEEE Std 991-1986**, **Karnaugh (1953)** (doi:10.1109/TCE.1953.6371932), **McCluskey (1956)** (doi:10.1002/j.1538-7305.1956.tb03835.x), and **Bryant (1986)** (doi:10.1109/TC.1986.1676819).

Includes:
- **`truthtable`**: auto-generated $2^n$ truth tables (multi-output, `0`/`1`/`X` or `T`/`F`, zero TikZ views).
- **`karnaughmap`**: 2-, 3-, and 4-variable Gray-code Karnaugh maps with minterm indices, don't cares, and wrap-around implicant loops (edges and 4 corners).
- **`primeimplicants`**: Quine–McCluskey prime implicant coverage charts with essential-implicant highlighting.
- **`logiccircuit`**: ANSI distinctive & IEC rectangular logic gates (`AND`, `OR`, `NOT`, `NAND`, `NOR`, `XOR`, `XNOR`, `BUF`), Flip-Flops (`D`, `JK`, `SR`, `T`), MSI blocks (`MUX`, `DEMUX`, `DEC`, `ADD`, `REG`), and orthogonal named wires.
- **`bdd`**: Binary Decision Diagrams (BDD / ROBDD) with solid `1`-edges and dashed `0`-edges.

## Build & Verify

```sh
latex modeltex-digital.ins
pdflatex -halt-on-error modeltex-digital-tests.tex
lualatex -halt-on-error modeltex-digital-tests.tex
pdflatex -halt-on-error modeltex-digital.dtx
pdflatex -halt-on-error modeltex-digital.dtx
```

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
