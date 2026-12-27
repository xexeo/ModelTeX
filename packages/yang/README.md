<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-yang logo" width="120"/>
</p>

# ModelTeX-yang

IETF **RFC 8340** YANG Module Tree Diagrams for LaTeX/TikZ, built on `modeltex-base`.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX-yang/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **Vector-aligned RFC 8340 trees:** Automatic orthogonal parent-to-child tree connectors (no fragile ASCII art), semantic status glyphs (`+`, `x`, `o`), and color-coded flag badges (`rw`, `ro`, `-w`, `-x`, `-n`, `-u`, `mp`).
- **Full YANG 1.1 node grammar:** Containers (`\YangContainer`, `presence` `!`), keyed lists (`\YangList`), leaves (`\YangLeaf`, `opt` `?`), leaf-lists (`\YangLeafList`), choices & cases (`\YangChoice`, `\YangCase`), RPCs (`\YangRPC`), notifications (`\YangNotif`), `augment` / section dividers (`\YangSection`), and `{if-feature}` pills.
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-yang}`.
- **Dual-engine verified:** Compiles cleanly under both `pdfLaTeX` and `LuaLaTeX`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
