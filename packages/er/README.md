![modeltex-er logo](logo.png)

# modeltex-er - Entity-relationship diagrams with TikZ

Chen, crow's foot, UML and IDEF1X notations from one description. Part of the ModelTeX family of diagram packages (modeltex-bpmn, modeltex-uml, modeltex-base, ...); it uses [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) for what every package does the same way: nodes, links, routing (straight, curved, orthogonal) and the label keys `label pos`, `label at`, `label align`, `label rotate`.

Status: version 0.3.0 (icons, n-ary relationships, IDEF1X cardinalities, total participation, ISA).

Web site: https://xexeo.github.io/ModelTeX/er/

Every diagram has two languages: an **easy language** (short commands) and a **TikZ language** (styles and macros on which the easy one is built).

## Examples

![Crow's foot with icons](docs/ex-icons.png)

```latex
\usepackage[crow,icons]{modeltex-er}
\begin{ermodel}
  \Entity[at={(0,0)}]{cli}{Customer}{*!id, !name, email, ~age}
  \Entity[at={(6.4,0)}]{ord}{Order}{*!id, @!customer\_id, placed\_at, +tags}
  \Relationship{cli}{1}{ord}{0..N}{places}
\end{ermodel}
```

Attribute prefixes: `*` primary key, `@` foreign key, `!` not null, `+` multivalued, `~` derived; they combine (`*!id`).

![Chen ternary relationship](docs/ex-nary.png)

```latex
\NaryRelationship[total={prj}]{sp}{supplies}{sup/N, prj/M, prt/P}
```

![UML in Color archetypes](docs/ex-umlincolor.png)

`profile=uml in color` (or the package option `umlincolor`) adds the four archetypes of UML in Color, with the names and colours of ModelTeX-uml: `\MomentInterval`, `\Role`, `\PartyPlaceThing`, `\Description`, and `\ArchetypeLegend`.

## Source

Everything comes from `modeltex-er.dtx` (literate program). `modeltex-er.ins` is written by hand; `latex modeltex-er.ins` generates `modeltex-er.sty`, and `lualatex modeltex-er.dtx` typesets the manual.

## Roadmap to 1.0

Version plan for this package (each step is a tagged release; the version number grows by 0.0.1 for fixes between steps):

- **0.2** (done): IDEF1X cardinalities (P, Z), Chen total participation, ISA
- **0.3** (done): icons (`\erkey`, `\erfk`, `\erattr`, `\ernull`, option `icons=true`) and `\NaryRelationship`
- **0.4**: weak and identifying relationships with their own attributes; attributes on relationships
- **0.5**: subtype clusters and crow's foot variants
- **0.6**: complete manual and examples
- **0.7**: test matrix: pdfLaTeX, LuaLaTeX, MiKTeX
- **0.9**: API freeze
- **1.0**: stable release

## Declaration of AI use

This package was written by Claude Sonnet 5.5 (claude-sonnet-5-5) through Claude Code, 2026-12-19; human review pending.

License: LPPL 1.3c.
