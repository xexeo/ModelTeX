# ModelTeX-markov

<p align="center">
  <img src="logo.svg" alt="ModelTeX-markov logo" width="260">
</p>

**Markov Models (DTMC, CTMC, Birth–Death, HMM, MDP & POMDP)** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1, v0.7.1+).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/markov/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/markov/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Highlights

- **State & Node Primitives:** `\MarkovState` (`initial`, `absorbing`, `failed`, `hidden`, `belief`), `\MarkovAction` (MDP/POMDP decision diamonds), and `\MarkovObs` (HMM/POMDP observation blocks).
- **Transitions, Self-Loops & Emissions:** `\MarkovTrans` (`prob=`, `rate=`, `reward=`, `action=`, `loop above|below|left|right`, `bend left|right`, `dashed`) and `\MarkovEmit` (dashed emission arrows).
- **One-Line Birth–Death Generator:** `\BirthDeathChain[states={...}, births={...}, deaths={...}, ellipsis]{prefix}` for queueing and reliability chains.
- **Strict `[monochrome]` print mode** verified on both `pdfLaTeX` and `LuaLaTeX`.
