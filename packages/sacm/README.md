<p align="center"><img src="logo.svg" alt="ModelTeX-sacm logo" width="440"></p>

# ModelTeX-sacm (`v0.1.0`)

**Estado:** repositório de preparação.
**Norma de referência:** [SACM 2.3](https://www.omg.org/spec/SACM/2.3).

## Features

1. **Core Argumentation Elements** ([OMG SACM 2.3](https://www.omg.org/spec/SACM/2.3)): Claims (`\SACMClaim`) with all six assertion statuses (`asserted`, `needsSupport`, `assumed`, `axiomatic`, `defeated`, `asCited`), ArgumentReasoning / Strategy parallelograms (`\SACMReasoning`), folded-corner ArtifactReferences (`\SACMArtifact`), and folder-tab AssuranceCasePackage containers (`\SACMPackage`).
2. **Asserted Relationships**: AssertedInference (`\SACMInference`, supporting single or multiple sub-claims via a filled circular junction), AssertedEvidence (`\SACMEvidence`), AssertedContext (`\SACMContext`), AssertedCounter (`\SACMCounter`), and Reasoning attachments (`\SACMReasoningLink`).
3. **OMG DD 1.1 & Print-Ready Monochrome**: Phase-1 validation, domain binding (`model=`), semantic ports, scoped `\ModelTeXSetStyle`, strict `[monochrome]` black-and-white output, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

## Build & Verify

A primeira entrega terá escopo documentado, estilos TikZ e comandos de alto nível quando aplicáveis, fonte DocStrip, exemplo compilável em pdfLaTeX e LuaLaTeX e documentação do build. O README registrará a cobertura da especificação, a versão da dependência compartilhada e a licença usada na publicação.
