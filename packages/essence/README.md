![ModelTeX-essence](logo.svg)

# ModelTeX-essence

Alphas, work products, activities, activity spaces, competencies, states, practices and printable state cards for Essence diagrams in LaTeX. Part of [ModelTeX](https://github.com/xexeo/ModelTeX).

**Status:** v0.2.0. Symbols follow the notation of the standard; the kernel catalogue, interchange and advanced card layouts are still planned.
**Reference:** [OMG Essence 1.2, clause 9](https://www.omg.org/spec/Essence/1.2).
**Engines:** pdfLaTeX and LuaLaTeX.
**Depends on:** [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base).

## Example

```latex
\usepackage{modeltex-essence}
\begin{essencediagram}
  \EssenceAlpha[at={(0,0)}]{req}{Requirements}
  \EssenceWorkProduct[right=18mm of req]{spec}{Specification}
  \EssenceContains{req}{spec}{1..*}
  \EssenceState[below=12mm of req]{a}{Conceived}
  \EssenceState[right=12mm of a]{b}{Bounded}
  \EssenceSuccessor{a}{b}
\end{essencediagram}

\EssenceStateCard{Requirements}{Bounded}{2/6}{
 \EssenceCheckpoint{Scope agreed}
 \EssenceCheckpoint{Stakeholders identified}}
```

## Commands

| Command | Shape | Purpose |
|---|---|---|
| `\EssenceAlpha[opts]{id}{name}` | Rectangle with the name inside, coloured by kernel area (`area=customer|solution|endeavor`) | Essence alpha |
| `\EssenceWorkProduct[opts]{id}{name}` | Page with cut upper-left corner | Work product |
| `\EssenceActivity[opts]{id}{name}` | Pentagon pointing right | Activity |
| `\EssenceActivitySpace[opts]{id}{name}` | Same pentagon, dashed | Activity space |
| `\EssenceCompetency[opts]{id}{name}` | Circle with a person, name below | Competency |
| `\EssenceState[opts]{id}{name}` | Rounded rectangle | State of an alpha |
| `\EssencePractice[opts]{id}{name}` | Hexagon | Practice |
| `\EssenceContains{a}{b}{mult}` | Line with filled diamond at the super-alpha end | Containment |
| `\EssenceSuccessor{a}{b}` | Arrow | Successor between states |
| `\EssenceAssociation{a}{b}{label}` | Line | Association |
| `\EssenceDepends{a}{b}{label}` | Dashed line | Dependency |
| `\EssenceStateCard[width]{alpha}{state}{order}{checklist}` | Printable state card with header, checklist and footer | State card |
| `\EssenceCheckpoint{text}` | Checklist item | Item inside a state card |

Node options such as `at=`, `right=... of`, and `below=... of` are passed through to TikZ.

## Two integrated languages

Use the concise commands above inside `essencediagram`, or the underlying TikZ styles: `essence alpha`, `essence work product`, `essence activity`, `essence activity space`, `essence competency`, `essence state`, `essence practice`, `essence containment`, `essence successor`, `essence association` and `essence dependency`. Placement is explicit; routing and arrow labels use the shared core from modeltex-base.

## Examples

Source files are in `examples/`:

- `examples/ex-alpha.tex`: alphas, containment and states.
- `examples/ex-activity.tex`: activity spaces, activities, work products, competencies and relations.
- `examples/ex-card.tex`: a printable state card.

## Build and install

Install [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) first.

```sh
pdflatex modeltex-essence.ins          # generates the package
pdflatex modeltex-essence.dtx          # builds the manual (or lualatex)
pdflatex examples/demo.tex             # run the example from the package root
```

## Links

- Documentation: https://xexeo.github.io/ModelTeX/essence/
- ModelTeX hub: https://github.com/xexeo/ModelTeX

## Declaration of AI use

Initial implementation generated with ChatGPT on 19 December 2026; human review pending.

License: LPPL 1.3c or later.
