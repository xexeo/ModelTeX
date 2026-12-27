<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-ifml logo" width="120">
</p>

# ModelTeX-ifml

**OMG IFML 1.0** (*Interaction Flow Modeling Language*) and **WebML** (*Web Modeling Language*) diagrams in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG Diagram Definition 1.1).

**Estado:** repositório de preparação.
**Norma de referência:** [IFML 1.0](https://www.omg.org/spec/IFML/1.0).

## Coverage

- **OMG IFML 1.0 Core:** ViewContainers (`\IFMLContainer`, with `window`, `modal`, `xor`, `landmark`, `default` modifiers and automatic `fit=`), ViewComponents (`\IFMLComponent` — `list`, `details`, `form`, `custom` with `binding=`, `cond=`, `fields=`), ViewComponentParts (`\IFMLPart`), boundary Events (`\IFMLEvent` — `view`, `select`, `submit`, `system`, `timer`, `action`), hexagonal Actions (`\IFMLAction`), NavigationFlows (`\IFMLNavFlow`), DataFlows (`\IFMLDataFlow`) with `params=` ParameterBinding boxes, Modules (`\IFMLModule`), Ports (`\IFMLPort`), and Notes (`\IFMLNote`).
- **WebML Profile:** Site Views (`\WebMLSiteView`), Areas (`\WebMLArea`), Pages (`\WebMLPage` with `[H]`/`[L]`/`[D]` badges), Content and Operation Units (`\WebMLUnit` — `data`, `index`, `multidata`, `scroller`, `entry`, `hierindex`, `create`, `modify`, `delete`, `connect`, `disconnect`, `login`, `logout`), and typed links (`\WebMLLink` — `normal`, `auto`, `transport`, `ok`, `ko`).
- **Print-ready Monochrome Mode:** `\usepackage[monochrome]{modeltex-ifml}` or `\begin{ifmldiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

A primeira entrega terá escopo documentado, estilos TikZ e comandos de alto nível quando aplicáveis, fonte DocStrip, exemplo compilável em pdfLaTeX e LuaLaTeX e documentação do build. O README registrará a cobertura da especificação, a versão da dependência compartilhada e a licença usada na publicação.
