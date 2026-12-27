<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-expressg logo" width="120"/>
</p>

# ModelTeX-expressg

ISO 10303-11 (STEP) **EXPRESS-G** graphical data modeling diagrams for LaTeX, built on `modeltex-base` and TikZ.

- **Documentation & Live Gallery:** <https://xexeo.github.io/ModelTeX-expressg/>
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **ModelTeX Hub:** <https://xexeo.github.io/modeltex/>

## Features

- **Definition symbols:** Entities (`\ExpressEntity`, including `abstract`), Simple Data Types with right double bar (`\ExpressSimpleType`), Defined Types (`\ExpressDefinedType`), Enumeration Types (`\ExpressEnumType`), Select Types with left double bar (`\ExpressSelectType`), Off-Page Reference Connectors (`\ExpressPageRef`), and Schema boxes/containers (`\ExpressSchema`).
- **Relationship lines (ISO 10303-11 open-circle directionality):** Mandatory attributes (`\ExpressAttr`), optional attributes (`\ExpressOptAttr`), thick supertype/subtype inheritance (`\ExpressSubtype`), and schema interfaces (`\ExpressUseFrom`, `\ExpressRefFrom`).
- **Print-ready monochrome mode:** `\usepackage[monochrome]{modeltex-expressg}`.
- **Dual-engine verified:** Compiles cleanly under both `pdfLaTeX` and `LuaLaTeX`.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

MIT License.
