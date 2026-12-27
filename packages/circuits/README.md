<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-circuits logo" width="120"/>
</p>

# ModelTeX-circuits

**OMG DD 1.1** Electrical & Electronic Schematics, Microcontroller Boards (`Arduino Uno`, `ESP32`, `Raspberry Pi Pico`), and Inline Oscilloscope Signal Probes for LaTeX/TikZ — built 100% natively on `modeltex-base` v0.8.0 (`DG::Transform`) with **zero dependency on `CircuiTikZ`**.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX-circuits/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **100% OMG DD 1.1 (`Shape` + `Port` + `Edge` + `DG::Transform`):** Every component is a node exposing named ports (`a`/`b`, `B`/`C`/`E`, `G`/`D`/`S`, `plus`/`minus`/`out`, `pos`/`neg`) that track `rotate=`, `scale=`, `mirror x`, and `mirror y` automatically while keeping labels upright.
- **IEEE 315 & IEC 60617 Profiles:** Resistors (`[ieee]` zigzag / `[iec]` rectangle), capacitors (standard/polarized), inductors, diodes, Zener, LEDs, switches, BJT (NPN/PNP), MOSFET (N/P), Op-Amps, DC/AC/current sources, `VCC`, `GND`, junctions, and net tags.
- **Microcontroller Boards (`\MCUBoard`) & Signal Probes (`\SignalProbe`):** Addressable pin ports (`uno-D9`, `esp-GPIO21`, `pico-GP15`) and inline oscilloscope screens (`sine`, `pwm`, `square`, `step`, `saw`).
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-circuits}`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
