# ModelTeX Web Page and Literate Manual Standard

**Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro  
**Scope:** Normative specification for every `ModelTeX-*` repository (`docs/index.html`, `docs/pt/index.html`, and `modeltex-<pkg>.dtx` / `docs/manual.pdf`).

---

## 0. Versioning Rule (`vx.y.z`)
- **Manual, quick-reference, or web page updates** (docs/site only): increment the patch revision **`vx.y.<z+1>`** (e.g., `v0.2.0` → `v0.2.1`).
- **Code updates** (macros, options, styles, or fixes in `.dtx` / `.sty`): increment the minor revision **`vx.<y+1>.0`** (or `vx.<y+1>.z`).
- Keep the version synchronized across `\ProvidesPackage`, `packages.yml`, HTML version badges, the manual cover, and `docs/quickref.pdf`.

---

## 1. Web Page Standard (`docs/index.html` and `docs/pt/index.html`)

Every ModelTeX package publishes a bilingual static site under `/docs` (`index.html` in English and `pt/index.html` in Portuguese). Both pages MUST follow the **exact canonical template** exemplified by `packages/ovm/docs/` and `packages/archimate/docs/` — **never** a dark-gradient banner header or inline ad-hoc CSS.

### Mandatory Visual & Structural Rules (Enforced on Every New or Updated Page)
1. **Sticky White Top Navigation Bar (`<header class="site-header">`):**
   - Left: `.nav-brand` with `<img src="favicon.svg">` (64×64 square icon) and `<span>ModelTeX<span class="suffix">-<pkg></span></span>`.
   - Right: `.nav-links` containing `#overview`, `#examples`, `#quick-reference`, `#references`, `manual.pdf`, `<a class="nav-hub">ModelTeX</a>`, and `<span class="lang-switch">` with US/BR flag pills (`EN` / `PT-BR`).
2. **Light Centered Hero (`<section class="hero">`):**
   - Pure light background (`#F8FAFC` → `#FFFFFF` with subtle radial tints, `border-bottom: 1px solid #DCE3EE`). **Dark-gradient hero banners are forbidden.**
   - Centered `<div class="hero-logo-wrap"><img class="hero-logo" src="logo.svg"></div>` at natural aspect ratio (`max-width: min(100%, 440px); max-height: 112px; width: auto; height: auto;`).
   - Centered `.badges` pill strip (`vX.Y.Z · OMG DD 1.1`, domain standard/scope, `pdfLaTeX & LuaLaTeX`, `LPPL 1.3c`).
   - Centered navy `<h1>` (`#1B2540`), centered muted `<p class="lead">`, and centered `.cta-row` buttons (`GitHub`, `Manual (PDF)`, `Quick Reference`, `ModelTeX`).
3. **Dedicated Canonical Stylesheet:** Use `style.css` (copied from `packages/ovm/docs/style.css` or `docs/assets/package-page.css`) declaring only package-specific `--accent`, `--accent-dark`, `--accent-soft` tokens.
4. **Seven Ordered Sections (modeled on `ModelTeX-archimate`):**
   1. **Top Bars:** Xexéo bar (`header.js`) → ModelTeX bar (`modeltex-chrome.js`) → Model bar (`<header class="site-header">`).
   2. **Title Part (`<section class="hero">`):** Centered `logo.svg`, info ovals (`.badges`: version, reference/standard, engines `pdfLaTeX & LuaLaTeX`, license `LPPL 1.3c`), `<h1>`, `<p class="lead">`, action buttons (`.cta-row`: **GitHub**, **Manual (PDF)**, **Quick Reference (PDF)** → `quickref.pdf`, **ModelTeX**), and optional characteristics/metrics strip (`.stats-strip`).
   3. **Body 1 (`#overview`):** Characteristics in structured boxes (`.cards-3`).
   4. **Examples (`#examples`):** Every drawing paired with its inline LaTeX snippet (`<details class="mtx-code-box">`).
   5. **Body 2 (optional):** Additional notation/architecture details when needed.
   6. **Quick Start & Installation (`#install`)** and **References, Standards & Tools (`#references`)** (mandatory `doi.org`-verified entries).
   7. **Footers:** ModelTeX footer (`modeltex-chrome.js`) → Xexéo footer (`footer.js`).

---

## 1.5 Quick Reference Cheat-Sheet Standard (`modeltex-quickref.sty` → `docs/quickref.pdf`)

Every package's **Quick Reference** button links to a compiled landscape cheat-sheet PDF (`docs/quickref.pdf`), generated from a `%<*quickref>` guard in `modeltex-<pkg>.dtx` using the shared `packages/base/modeltex-quickref.sty` style (compact multi-column color-coded panels inspired by SysML/BPMN/ARIS/mXrap reference cards). Every `quickref.pdf` MUST include:
1. **Complete visual catalog in color:** every node, every link/edge, and every drawing construct provided by the package, rendered live alongside its macro name.
2. **Two color-customization examples:** demonstrating palette/tone switching and scoped style or local color overrides.
3. **One `[monochrome]` example:** strict print-ready black-and-white output.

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

### 2.0 Mandatory Modern Book-Style Cover & Interior (`modeltex-doc.sty`)
**Never compile a manual with raw `ltxdoc` `\maketitle` and overwrite `docs/manual.pdf`.** Every `.dtx` driver MUST load `\usepackage[interior]{modeltex-doc}`, configure `\ModelTeXDocSetup{...}`, disable active `|` (`\DeleteShortVerb{\|}`), and render the book-style cover with `\ModelTeXMakeCover{...}`:

```latex
\usepackage[interior]{modeltex-doc}
\ModelTeXDocSetup{
  package=<slug>,
  accent=<HEX>,
  subtitle={<Concise Domain Subtitle>},
  version={vX.Y.Z},
  standard={OMG DD 1.1},
  license={LPPL 1.3c},
  date={December 2026},
  showcase title={LIVE <PKG> SHOWCASE},
  showcase caption={Compiled natively with \texttt{modeltex-<slug>} vX.Y.Z.},
  showcase tag={vX.Y.Z}
}
% Inside \begin{document}: \DeleteShortVerb{\|} \DocInput{modeltex-<slug>.dtx}
% After \GetFileInfo: \ModelTeXMakeCover{ <live diagram> }
```

Every manual MUST also:
1. Be **didactic and complete**: explain concepts clearly, show minimal → intermediate → complex examples paired with LaTeX code, include **diagram variations** and **step-by-step sequences** where relevant, render examples of **every implemented feature**, and include at least one strict **`[monochrome]`** example.
2. Include a **Complete Command Reference** table covering **every single public command and key-value option** across all versions of the package.
3. Visually verify **Page 1 (cover)** and rendered examples of `docs/manual.pdf` before committing.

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
