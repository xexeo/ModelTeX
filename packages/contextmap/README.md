<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-contextmap logo" width="120"/>
</p>

# ModelTeX-contextmap

Domain-Driven Design (**DDD**) Strategic **Context Maps** (Eric Evans / Vaughn Vernon / Context Mapper) for LaTeX/TikZ, built on `modeltex-base`.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX-contextmap/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **Bounded Contexts & Subdomains:** Core, Supporting, Generic, and External Bounded Contexts (`\BoundedContext`), irregular Big Ball of Mud legacy boundaries (`\BigBallOfMud`), and Subdomain containers (`\Subdomain`).
- **All 9 Strategic DDD Patterns:** Upstream/Downstream (`\ContextRel` with automatic `U`/`D` endpoint badges and `OHS`, `PL`, `ACL`, `CF`, `C`/`S` pills), Partnership (`\ContextPartnership`), Shared Kernel (`\ContextSharedKernel`), and Separate Ways (`\ContextSeparateWays`).
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-contextmap}`.
- **Dual-engine verified:** Compiles cleanly under both `pdfLaTeX` and `LuaLaTeX`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
