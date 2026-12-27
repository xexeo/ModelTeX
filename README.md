<p align="center"><img src="logo.svg" alt="ModelTeX-raaml logo" width="440"></p>

# ModelTeX-raaml (`v0.1.0`)

**Estado:** repositório de preparação.
**Norma de referência:** [RAAML 1.1](https://www.omg.org/spec/RAAML/1.1).

## Features

1. **Fault Tree Analysis (FTA)** (`raamlfta`, `raamldiagram`): Top Event (`\RAAMLTopEvent`), Intermediate Event (`\RAAMLIntermediateEvent`), Basic Event (`\RAAMLBasicEvent`), Undeveloped Event (`\RAAMLUndevelopedEvent`), Dormant Event (`\RAAMLDormantEvent`), Conditional Event (`\RAAMLConditionalEvent`), logic gates (`\RAAMLAndGate`, `\RAAMLOrGate`, `\RAAMLXorGate`, `\RAAMLInhibitGate`, `\RAAMLPriorityAndGate`), and causal/conditioning links (`\RAAMLCausalLink`, `\RAAMLInhibitCondition`).
2. **Situation / Hazard / Loss / Control Chains** (`raamldiagram`): Stereotyped blocks (`\RAAMLSituation`, `\RAAMLHazard`, `\RAAMLLoss`, `\RAAMLFailure`, `\RAAMLEffect`, `\RAAMLMitigation`) connected by `\RAAMLCauses` and `\RAAMLMitigates`.
3. **FMEA Traceability Tables** (`raamlfmea`, `\RAAMLFMEARow`): Clean native `booktabs`/`tabularx` tables tracing Failure Mode, Cause, Effect, Severity, Occurrence, Detection, automatically calculated RPN ($S \times O \times D$), and Mitigation/Control.
4. **OMG DD 1.1 & Print-Ready Monochrome**: Phase-1 validation, domain binding (`model=`), semantic ports, scoped `\ModelTeXSetStyle`, strict `[monochrome]` black-and-white output, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

## Build & Verify

A primeira entrega terá escopo documentado, estilos TikZ e comandos de alto nível quando aplicáveis, fonte DocStrip, exemplo compilável em pdfLaTeX e LuaLaTeX e documentação do build. O README registrará a cobertura da especificação, a versão da dependência compartilhada e a licença usada na publicação.
