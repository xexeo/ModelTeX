<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-iec61499 logo" width="120"/>
</p>

# ModelTeX-iec61499

**IEC 61499** Distributed Function Block Networks and Execution Control Charts (ECC) for LaTeX/TikZ, built on `modeltex-base`.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX/iec61499/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **Normative waisted Function Blocks (`\FBBlock`):** Distinct Event Head and Data Body with auto-named Event Input/Output (`ei`/`eo`) and Data Input/Output (`di`/`do`) pin anchors.
- **Typed Event & Data Routing:** `\FBEventFlow` (crimson) and `\FBDataFlow` (blue) with straight, orthogonal (`hvh`, `hv`, `vh`), and curved routing.
- **Execution Control Charts (ECC):** `\ECCState` (with `initial` double-border), paired `[Algorithm | Output Event]` action boxes (`\ECCAction`), and guarded transitions (`\ECCTrans`).
- **Distributed Architecture:** Layered `\FBDevice` and `\FBResource` deployment frames, plus `[monochrome]` print mode.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
