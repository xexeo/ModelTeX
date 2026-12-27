# Verification — 2026-12-27

Version 0.1.0 was extracted from the literate source and tested locally with
pdfTeX 1.40.26 / LuaHBTeX 1.18.0 (TeX Live 2025/dev, LaTeX2e 2024-11-01).
Dependencies were retrieved from the GitHub repositories and left unchanged:

| Dependency | Git blob SHA |
| --- | --- |
| ModelTeX-base | `79fb7389f09a3da032c6181311ac6eeb2b263012` |
| ModelTeX-basic | `783cee72ed895843dff77ffc22ba93495c02e15a` |
| ModelTeX-petri | `ffa17c92cdc2caed1261a242eacb12449559538b` |

Before the implementation, the extracted positive suite failed with
`Environment MVModel undefined`. After the implementation, the following
checks succeeded independently under both engines:

- Minimal, complex and mixed Basic/Petri standalone examples.
- Combined assertion suite: selection dimensions, induced edge filtering,
  out-of-order rendering, stable identity, changed renderer and label,
  explicit positions and scale, cross-panel correspondence, comparison,
  model lifetime, isolated compositions and UTF-8 labels.
- Intentional failures: duplicate ID, invalid endpoint, hidden anchor,
  inverted interval, duplicate panel and unsupported anchor.
- Raster regression: the same Basic and Petri diagrams compiled with and
  without Multiview produced byte-identical PPM image data at 150 dpi.
- Manual compiled twice under each engine; pdfLaTeX reference examples and
  manual form the distributed website gallery.

The local Lua installation lacked luaotfload and luatex85. Its built-in
OT1/font fallback was used, with Latin Modern Type 1 fonts. For that environment,
examples used the article class instead of standalone, with the same diagrams;
the Lua manual embedded the cropped pdfLaTeX reference figures. No semantic
or graphical comparison between engines is claimed. Full OpenType/fontspec
testing and the full distribution's standalone/LuaLaTeX integration remain
additional validation targets. The PGF shape-name existence check warrants
retesting when updating PGF.

Run `bash scripts/verify.sh` in a full TeX installation to reproduce these checks.
