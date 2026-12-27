# Verification

Run `bash scripts/verify.sh` from this repository using a complete TeX environment with pdfLaTeX, LuaLaTeX, ModelTeX-base, ModelTeX-basic, ModelTeX-petri and Poppler.
The script extracts all generated sources, compiles the examples and assertions, checks six negative tests, compares the raster of legacy diagrams with and without the package, builds the manual twice with each engine, and refreshes the published PDF and gallery.
Logs and engine-specific PDFs are written under .build/verification.
