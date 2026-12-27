<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-timedautomata logo" width="120"/>
</p>

# ModelTeX-timedautomata

Alur–Dill (1994) and **UPPAAL Timed Automata** for LaTeX/TikZ, built on `modeltex-base`.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX-timedautomata/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **UPPAAL Locations (`\TALoc`):** Standard, double-circle `initial`, `urgent` (`U`), and `committed` (`C`) locations with magenta clock invariants (`invariant={...}`).
- **Four-Color Semantic Edges (`\TATrans`):** Structured stack of `select` (amber), `guard` (green), channel `sync` (`ch!`/`ch?`, teal), and `update` / clock reset (blue), supporting straight, curved, and self-loop routes.
- **Process Templates (`\TATemplate`):** Background template containers with local clock declarations.
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-timedautomata}`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
