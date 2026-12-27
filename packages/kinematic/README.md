<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-kinematic logo" width="120"/>
</p>

# ModelTeX-kinematic

**ISO 3952** Kinematic Diagrams and Planar/Spatial Mechanisms for LaTeX/TikZ, built on `modeltex-base`.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX/kinematic/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **ISO 3952 Kinematic Pairs:** Fixed ground frames (`\KinGround`), revolute pin joints with optional grounded pedestals (`\KinRevolute`), sliding prismatic joints with fixed guideways (`\KinPrismatic`), and ball-and-socket spherical joints (`\KinSpherical`).
- **Links & Mechanical Elements:** Binary rigid bars (`\KinLink`), shaded ternary links (`\KinTernaryLink`), pitch-circle gear pairs (`\KinGear`), coil springs (`\KinSpring`), viscous dampers (`\KinDamper`), and motion arcs (`\KinMotion`).
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-kinematic}`.
- **Dual-engine verified:** Compiles cleanly under both `pdfLaTeX` and `LuaLaTeX`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
