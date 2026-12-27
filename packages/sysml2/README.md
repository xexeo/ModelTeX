<p align="center"><img src="logo.svg" alt="ModelTeX-sysml2 logo" width="440"></p>

# ModelTeX-sysml2 (`v0.1.0`)

**Estado:** repositório de preparação da etapa final do roteiro.
**Norma de referência:** [SysML 2.0](https://www.omg.org/spec/SysML/2.0).

## Features

1. **Normative Definition vs. Usage Distinction**: Sharp-cornered rectangles for definitions (`\SysMLTwoPartDef`, `\SysMLTwoPortDef`, `\SysMLTwoReqDef`, `\SysMLTwoActionDef`) and rounded-corner rectangles for usages (`\SysMLTwoPart`, `\SysMLTwoPort`, `\SysMLTwoReq`, `\SysMLTwoAction`), with optional typing (`: Def`), multiplicity (`[n]`), requirement IDs, and compartments.
2. **General View & Interconnection View (`sysmltwodiagram`)**: Boundary-mounted directional ports (`in`, `out`, `inout`), packages (standalone or fitted containers via `members=`), and SysML v2 / KerML connectors: feature typing (`\SysMLTwoDefinedBy`), specialization (`\SysMLTwoSpecializes`), composite ownership (`\SysMLTwoCompose`), interconnection links (`\SysMLTwoConnect`), item flows (`\SysMLTwoFlow`), and requirement traceability (`\SysMLTwoSatisfy`, `\SysMLTwoVerify`).
3. **OMG DD 1.1 & Print-Ready Monochrome**: Two-phase validation, domain binding (`model=`), semantic ports, scoped `\ModelTeXSetStyle`, strict `[monochrome]` black-and-white output, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

> **Scope note:** Textual SysML v2 notation import/parsing is intentionally scoped for a subsequent stage of the ModelTeX roadmap.

A primeira entrega terá escopo documentado, estilos TikZ e comandos de alto nível quando aplicáveis, fonte DocStrip, exemplo compilável em pdfLaTeX e LuaLaTeX e documentação do build. O README registrará a cobertura da especificação, a versão da dependência compartilhada e a licença usada na publicação.
