# Submissão do ModelTeX ao CTAN

Gere o arquivo com o comando abaixo; o resultado é `.build/ctan/modeltex.zip`.

    pwsh tools/build_ctan.ps1          # Windows: gera e testa
    python3 tools/build_ctan.py        # outros sistemas
    python3 tools/test_ctan.py

Envio em https://ctan.org/upload (feito pelo autor).

## Campos do formulário (em inglês, como o CTAN pede)

| Campo | Valor |
|---|---|
| Id of your contribution | `modeltex` |
| Version | `1.0.0` |
| Maintainer | `Geraldo Xexéo` |
| Your name / Your email | preencher no envio; use sempre o mesmo e-mail nas próximas versões |
| Suggested CTAN directory | `/macros/latex/contrib/modeltex` |
| Licenses | `The LaTeX Project Public License 1.3c` e `MIT License` |
| Home page | https://xexeo.github.io/ModelTeX/ |
| Bug tracker | https://github.com/xexeo/ModelTeX/issues |
| Repository | https://github.com/xexeo/ModelTeX |
| Archive file | `modeltex.zip` |

**Summary**

    TikZ packages for software, business, games and systems modelling diagrams

**Description**

    ModelTeX is a family of LaTeX/TikZ packages for drawing models and diagrams
    inside the document source: UML, SysML, BPMN, ArchiMate, entity-relationship
    and data flow diagrams, project charts, safety and risk analysis diagrams,
    game pieces and many other notations. Each notation is a separate package,
    modeltex-<name>, over a shared core based on the ideas of OMG Diagram
    Definition 1.1. Diagrams are described with high-level commands, and most
    packages offer a monochrome mode for print. The general manual gives one
    section and example per package; the full documentation is on the web site.

**Announcement**

    First CTAN release of ModelTeX (version 1.0.0), a family of 140 LaTeX/TikZ packages for
    modelling diagrams in software engineering, business processes, enterprise
    architecture, project management and related fields. Load only the packages
    you need. Documentation and examples: https://xexeo.github.io/ModelTeX/

**Administrative notes**

    New bundle. pdftex source/modeltex.ins unpacks all runtime
    files; modeltex.tds.zip is included. Sixteen packages
    are MIT licensed, the rest LPPL 1.3c (see LICENSE.txt). The numeral outlines
    in the modeltex-3ddice data files derive from DejaVu Sans Mono Bold; the font
    notice is in LICENSE.txt. The generated data files mtd-*.def and net-*.def
    belong to modeltex-3ddice. This upload was prepared with generative AI
    assistance; see "Use of generative AI" in the README.

**Declaração de uso de IA** (também no `README.md` do zip e no manual)

    This bundle was developed with substantial help from generative AI tools,
    under the direction of the author: Claude (Anthropic), ChatGPT and Codex
    (OpenAI) and Antigravity (Google) wrote or revised package code, examples,
    documentation and web pages. The general manual, the master installation
    file and the CTAN packaging were prepared by Claude. Several packages have
    not yet had a full human review. The examples are checked for compilation;
    that does not certify conformance to the standards they cite.

A lista de ferramentas vem do que o repositório registra. Confirme se está
completa antes de enviar.

## O que foi verificado

- `tools/test_ctan.py`, no Windows com MiKTeX: a instalação pelo `modeltex.tds.zip` e a feita à mão com `pdftex modeltex.ins` dão os mesmos arquivos.
- As 141 figuras do manual (140 exemplos e a capa) compilam com pdfLaTeX, com LuaLaTeX e sem `fontenc` T1, usando só os arquivos instalados.
- A primeira versão do ZIP foi gerada no TeX Live 2023. Esta não foi testada em TeX Live.
- No MiKTeX, o programa `tex` grava letras acentuadas como `^^c3^^a9`; por isso as instruções pedem `pdftex`.

## Não verificado ou pendente

- O texto das seções do manual foi escrito por IA e não teve revisão humana.
- Nem todo comando de cada pacote foi exercitado; os testes `*-tests.tex` não foram reexecutados nesta preparação.
- Manuais individuais (`.dtx`) de `aris`, `base`, `multiview`, `quadrants` e `ppmn` pedem imagens ou arquivos que não estão no zip; `tables` e a referência rápida de `boardgame` falharam ao compilar. Vários outros exigem fvextra 1.8 ou posterior.
- Corrigidos em 02/01/2027: falha com a codificação OT1 (`base` 0.10.0, `bowtie`, `devs` e `digital` 0.2.0, `essence` 1.1.0), cor no modo `monochrome` de `cloud` 0.3.0 e `ffbd` 0.2.0, sobreposições nas figuras de `usecasemap`, `ppmn` e `pipeline`.
