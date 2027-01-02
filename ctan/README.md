# ModelTeX

A family of LaTeX/TikZ packages for diagrams in software engineering, business
process, enterprise architecture, project management and related fields. Each
diagram type is a separate package, `modeltex-<name>`, over a shared core,
`modeltex-base`.

- Version: 2027-01-02
- Author and maintainer: Geraldo Xexéo (PESC/COPPE, Universidade Federal do Rio de Janeiro)
- Licence: LPPL 1.3c or later; sixteen packages are under the MIT License (see LICENSE.txt)
- Home page (the complete, current documentation): https://xexeo.github.io/ModelTeX/
- Repository and issues: https://github.com/xexeo/ModelTeX

## Contents

- `doc/modeltex.pdf` -- general manual: one section and example per package
- `source/` -- the `.dtx` sources and `modeltex.ins`
- `tex/` -- `modeltex-doc.sty` and `modeltex-quickref.sty`, used to typeset the
  documentation inside each `.dtx`

## Installation

Use your TeX distribution's package manager when available. By hand, in `source/`:

    tex modeltex.ins

and move the generated `.sty`, `.def`, `.lua` and `.code.tex` files, plus the
contents of `tex/`, to `tex/latex/modeltex/` in your TeX tree. Then load only
what you need, for example `\usepackage{modeltex-flowchart}`.

## Documentation

The web site is the reference. To rebuild the general manual:

    tex modeltex-manual.ins
    for f in fig-*.tex; do pdflatex "$f"; done
    pdflatex modeltex.dtx
    pdflatex modeltex.dtx

Each package `.dtx` also carries its own detailed manual. Some of those include
images kept only in the repository, and their code listings need fvextra 1.8 or
later.

## Use of generative AI

This bundle was developed with substantial help from generative AI tools,
under the direction of the author: Claude (Anthropic), ChatGPT and Codex
(OpenAI) and Antigravity (Google) wrote or revised package code, examples,
documentation and web pages. The general manual, the master installation file
and this CTAN packaging were prepared by Claude. Several packages have not yet
had a full human review, and their authorship notes say so. The examples are
checked for compilation; that does not certify conformance to the standards they
cite. Please report errors in the issue tracker.
