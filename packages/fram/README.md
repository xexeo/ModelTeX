<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-fram logo" width="120"/>
</p>

# ModelTeX-fram

Erik Hollnagel's **FRAM** (Functional Resonance Analysis Method) hexagonal socio-technical safety diagrams for LaTeX/TikZ, built on `modeltex-base`.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX/fram/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **Normative 6-Aspect Hexagons (`\FRAMFunc`):** Flat-topped hexagons exposing named vertex ports `I` (Input), `T` (Time), `C` (Control), `O` (Output), `R` (Resource), and `P` (Precondition), with `human`, `tech`, `org`, and `background` profiles plus optional performance variability wave markers.
- **Aspect Couplings & Resonance (`\FRAMLink`):** Straight and curved couplings connecting any Output to downstream `I/P/R/C/T` ports, with `resonant=true` highlighting.
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-fram}`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
