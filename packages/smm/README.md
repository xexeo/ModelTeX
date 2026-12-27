<p align="center"><img src="logo.svg" alt="ModelTeX-smm logo" width="440"></p>

# ModelTeX-smm (`v0.1.0`)

**Estado:** repositório de preparação.
**Norma de referência:** [SMM 1.2](https://www.omg.org/spec/SMM/1.2).

## Features

1. **Definition Layer (Measure Library)**: Characteristics (`\SMMCharacteristic`), Scopes (`\SMMScope`), Measures (`\SMMMeasure` supporting `direct`, `collective`, `binary`, `ratio`, `grade`, and `ranking` kinds), Units of Measure (`\SMMUnit`), and Operations/Accumulators (`\SMMOperation`).
2. **Observation Layer (Concrete Measurements)**: Observations (`\SMMObservation` with `timestamp=`, `observer=`, and `tool=`), visually distinct double-bordered Measurements (`\SMMMeasurement` with `value=` and `unit=`), and Measurands (`\SMMMeasurand`).
3. **SMM Relationships**: `\SMMTraitLink`, `\SMMScopeLink`, `\SMMUnitLink`, `\SMMBaseMeasureLink`, `\SMMOperationLink`, `\SMMObservedIn`, `\SMMInstanceOf`, and `\SMMMeasures` with phase-1 endpoint validation.
4. **OMG DD 1.1 & Print-Ready Monochrome**: Domain-element binding (`model=`), semantic ports, scoped `\ModelTeXSetStyle`, strict pure black-and-white `[monochrome]` output, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

## Specification & Dependencies

A primeira entrega terá escopo documentado, estilos TikZ e comandos de alto nível quando aplicáveis, fonte DocStrip, exemplo compilável em pdfLaTeX e LuaLaTeX e documentação do build. O README registrará a cobertura da especificação, a versão da dependência compartilhada e a licença usada na publicação.
