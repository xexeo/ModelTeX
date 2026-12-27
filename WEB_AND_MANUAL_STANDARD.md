# ModelTeX Web Page and Literate Manual Standard

**Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro  
**Scope:** Normative specification for every `ModelTeX-*` repository (`docs/index.html`, `docs/pt/index.html`, and `modeltex-<pkg>.dtx` / `docs/manual.pdf`).

---

## 1. Web Page Standard (`docs/index.html` and `docs/pt/index.html`)

Every ModelTeX package publishes a bilingual static site under `/docs` (`index.html` in English and `pt/index.html` in Portuguese). Both pages MUST include the following **seven ordered sections** and follow the shared ModelTeX visual chrome.

### Section 1 — Hero (`<section class="hero">`)
- Language switcher (`EN` / `PT-BR`) pointing to `./` and `pt/` (or `../` and `./` from `pt/`).
- Package logo (`logo.svg`, copied to `modeltex/docs/assets/logos/modeltex-<pkg>.svg`).
- Clear `<h1>` title and one-sentence lead summary.
- Action buttons (`cta-row`):
  1. **GitHub** (`https://github.com/xexeo/ModelTeX-<pkg>`)
  2. **Manual (PDF)** (`manual.pdf` / `../manual.pdf`)
  3. **Quick Reference** (`#quick-reference`)
  4. **ModelTeX Hub** (`https://xexeo.github.io/ModelTeX/` or `.../pt/`)
- Version, standard, and compatibility badges (e.g., `v0.1.0`, `OMG DD 1.1`, `pdfLaTeX · LuaLaTeX`, `[monochrome]`).

### Section 2 — Overview & Architecture (`#overview`)
- Concise summary of the package's OMG Diagram Definition 1.1 architecture (`Shape`, `Port`, `Edge`, `DG::Transform`) and single-source `.dtx` engineering.
- 3 to 4 structured cards covering the core element families, styling/profile options, and print-ready `[monochrome]` mode.

### Section 3 — Examples Gallery with Inline LaTeX Source (`#examples`)
- Every rendered diagram image (`.png`) MUST be paired with an expandable `<details>` block directly inside its card/figure displaying the **exact LaTeX source code** that produced the diagram:
  ```html
  <details class="code-box">
    <summary>LaTeX Code</summary>
    <pre><code>...exact standalone .tex source...</code></pre>
  </details>
  ```
  (In `docs/pt/index.html`, use `<summary>Código LaTeX</summary>`.)
- Include at least 3–5 meaningful examples, always including a pure black-and-white `[monochrome]` example.
- Also provide a direct link to the `.tex` file on GitHub (`target="_blank" rel="noopener"`).

### Section 4 — Installation, Build & Verification (`#install`)
- Prerequisites (`modeltex-base` minimum version, `pdfLaTeX` / `LuaLaTeX`).
- Exact commands to extract `.sty` from `.ins`, run the dual-engine test suite, and compile `manual.pdf` from `.dtx`.

### Section 5 — Quick Reference (`#quick-reference`)
- Minimal working example (MWE) snippet and summary of the primary commands, options, and named ports, linking to `manual.pdf` for exhaustive documentation.

### Section 6 — References, Standards & Tools (`#references`) — **MANDATORY**
- **No ModelTeX web page may lack `#references`.**
- List the normative standards, foundational academic papers/books, OMG specifications (always including OMG Diagram Definition 1.1), and related open-source tools/websites.
- **Verification rule:** Every DOI MUST be verified directly against `https://doi.org/<DOI>` (`Accept: application/vnd.citationstyles.csl+json`). When a work has no DOI, state `(no DOI)` / `(sem DOI)` explicitly and link to the official publisher/specification page.
- Every external link MUST use `target="_blank" rel="noopener"`.

### Section 7 — Shared ModelTeX Chrome Scripts
Load at the end of `<body>` in this exact order:
```html
<script src="https://xexeo.github.io/assets/header.js" defer></script>
<script src="https://xexeo.github.io/ModelTeX/assets/modeltex-chrome.js" defer></script>
<script src="https://xexeo.github.io/assets/footer.js" defer></script>
```

---

## 2. Literate Manual Standard (`modeltex-<pkg>.dtx` → `docs/manual.pdf`)

Every package's `.dtx` file is the **single source of truth** for the `.sty` package, literate documentation, and manual PDF.

### 2.1 Mandatory Code-Wrapping and Continuous Line Numbering
To prevent horizontal overfull boxes in code listings while preserving exact line numbering, every `.dtx` driver MUST load `xcolor` and `fvextra` and define:

```latex
\usepackage{xcolor}
\usepackage{fvextra}
\DefineVerbatimEnvironment{modeltexmanualcode}{Verbatim}{
  fontsize=\small,
  breaklines=true,
  breakanywhere=true,
  breaksymbolleft={\textcolor{red}{\ensuremath{\hookrightarrow}}\,},
  breakindent=1.5em,
  numbers=left,
  firstnumber=last,
  xleftmargin=2.2em,
  frame=leftline,
  framerule=0.6pt,
  rulecolor=\color{black!20}
}
```

- Every wrapped continuation line displays a **red `\hookrightarrow`** indicator (`\textcolor{red}{\ensuremath{\hookrightarrow}}`) without incrementing the source line counter.
- Implementation blocks use `\begin{modeltexmanualcode}...\end{modeltexmanualcode}` (or `fvextra`-configured `macrocode`) so **zero lines ever overflow the page margin**.
- Example code listings inside the manual use `Verbatim` / `VerbatimInput` with the same `breaklines=true, breakanywhere=true, breaksymbolleft={\textcolor{red}{\ensuremath{\hookrightarrow}}\,}` settings.

### 2.2 Mandatory Sections in Every `.dtx` Manual
1. **Title & Metadata:** Package name, version, date, author (`Geraldo Xexéo`, `Programa de Engenharia de Sistemas e Computação, COPPE`, `Universidade Federal do Rio de Janeiro`), and concise abstract.
2. **Table of Contents** (`\tableofcontents`).
3. **Introduction, Domain Semantics & OMG DD 1.1 Mapping:** Explains how the notation maps to OMG DD `Shape`, `Port`, `Edge`, `Group`, and `DG::Transform`.
4. **Package Options & Global Configuration:** Complete documentation of every package option (including `[monochrome]` and any notation dialects such as `[ieee]` / `[iec]`).
5. **Complete Command, Option & Port Reference:** Exhaustive tables and prose documenting **every user command**, its key-value options, defaults, and all named ports/anchors.
6. **Rendered Usage Examples:** A significant set of real-world examples compiled and rendered directly inside the manual, each paired with its complete, auto-wrapped LaTeX source code (with red `\hookrightarrow` continuation markers).
7. **Standards and Bibliographic References:** Verified references matching the web page `#references` section (with verified DOIs or explicit `no DOI`).
8. **True Literate Programming Implementation:** Well-structured subsections documenting the **Purpose**, **Geometry / Ports / Invariants**, and **Callers** of every macro and internal helper before each `modeltexmanualcode` block.
