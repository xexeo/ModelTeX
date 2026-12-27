<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-ffbd logo" width="120"/>
</p>

# ModelTeX-ffbd

NASA Systems Engineering **Functional Flow Block Diagrams (FFBD)**, Enhanced FFBDs (**EFFBD**), and **$N^2$ Interface Charts** for LaTeX/TikZ, built on `modeltex-base`.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX-ffbd/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **FFBD Primitives:** Numbered two-compartment function blocks (`\FFBDFunc`, with dashed `ref=true` external references), circular logic gates (`AND`, `OR`, `IT`, `XOR`), and `GO`/`NO-GO` control flows (`\FFBDFlow`).
- **Enhanced FFBD (EFFBD):** Data items and trigger pills (`\FFBDItem`) connected by dashed data-flow arrows (`\FFBDDataFlow`).
- **Automatic $N^2$ Charts (`ntwochart`):** Place diagonal functions (`\NTwoFunc{i}{...}`) and off-diagonal interfaces (`\NTwoInterface{from}{to}{...}`) with automatic orthogonal row-output / column-input wiring.
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-ffbd}`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
