<p align="center"><img src="logo.svg" alt="ModelTeX-research logo" width="120"></p>

# ModelTeX-research

**PRISMA 2020 (multi-pathway), PRISMA-ScR, ROSES, CONSORT 2025, and STROBE** research flow diagrams natively in LaTeX/TikZ over `modeltex-base` (OMG Diagram Definition 1.1).

- **Multi-pathway PRISMA 2020:** Supports 1-, 2-, and 3-pathway systematic reviews (previous studies, databases/registers, and other methods) converging into the final included synthesis.
- **PRISMA Derivatives & Clinical Trials:** Built-in profiles for `prisma2020`, `prismascr`, `roses`, `consort2025`, `strobe`, and print-ready `[monochrome]`.
- **Compile-Time Conservation Checks:** `\ResearchCheckDiff` and `\ResearchCheckSum` verify that exclusion and multi-arm totals reconcile at compile time.

## Build & Verify

```bash
tex modeltex-research.ins
pdflatex -halt-on-error modeltex-research-tests.tex
lualatex -halt-on-error modeltex-research-tests.tex
pdflatex modeltex-research.dtx
```

## Author & License

**Geraldo Xexéo** — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.  
Licensed under the MIT License.
