<p align="center"><img src="logo.svg" alt="ModelTeX-utp2 logo" width="440"></p>

# ModelTeX-utp2 (`v0.1.0`)

**Estado:** repositório de preparação.
**Norma de referência:** [UTP2 2.2](https://www.omg.org/spec/UTP2/2.2).

- **Reference standard:** [OMG UTP2 2.2](https://www.omg.org/spec/UTP2/2.2)
- **Shared dependency:** `modeltex-base` (OMG DD 1.1)
- **Task:** [MT-008](https://github.com/xexeo/ModelTeX/blob/main/TODO.md)

## Features & Specification Coverage

1. **Test Architecture & Context (`utpdiagram`):**
   - Test Context (`\UTPTestContext`, `<<TestContext>>`) in both standalone classifier mode and validated container frame mode (`members={...}`).
   - System Under Test (`\UTPSUT`, `<<SUT>>`), Test Component (`\UTPTestComponent`, `<<TestComponent>>`), Arbiter (`\UTPArbiter`, `<<Arbiter>>`), Test Data / Pool (`\UTPDataPool`, `<<DataPool>>`), and Test Case (`\UTPTestCase`, `<<TestCase>>`).
2. **Test Behavior & Verdict Flow:**
   - Stimulus (`\UTPStimulus`), Observation (`\UTPObservation`), Validation Action / Oracle (`\UTPValidation`), and Verdict badges (`\UTPVerdict` with `status=pass|fail|inconclusive|error`).
   - Typed connectors: `\UTPConfigLink`, `\UTPStimulusLink`, `\UTPObserveLink`, `\UTPVerdictLink`, and `\UTPVerifies` (`<<verifies>>`).
3. **OMG DD 1.1 & Print-Ready Monochrome:**
   - Two-phase collection and phase-1 validation (duplicate IDs, unknown endpoints, group membership), domain-model binding (`model=`), semantic ports (`\ModelTeXViewPort`), scoped `\ModelTeXSetStyle`, strict `[monochrome]` black-and-white rendering, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

A primeira entrega terá escopo documentado, estilos TikZ e comandos de alto nível quando aplicáveis, fonte DocStrip, exemplo compilável em pdfLaTeX e LuaLaTeX e documentação do build. O README registrará a cobertura da especificação, a versão da dependência compartilhada e a licença usada na publicação.
