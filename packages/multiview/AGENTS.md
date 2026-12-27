> **Monorepository precedence.** Read [../../AGENTS.md](../../AGENTS.md) and [../../OMGDD.md](../../OMGDD.md) in the current checkout. This directory is the package module. Keep package-specific technical rules below; any legacy instruction to create a separate Git repository, push to an old repository, or deploy individual GitHub Pages is superseded by the root rules.

# Development instructions

Follow the current family rules in [ModelTeX/AGENTS.md](../../AGENTS.md) and [OMGDD.md](../../OMGDD.md).

- Keep diagram selection, temporal deltas, composition and comparison orthogonal to OMG DD. Do not modify ModelTeX-base or require notation packages to know Multiview.
- Use only the public base API for drawing. Document any internal PGF compatibility checks.
- Do not implement automatic layout.
- Use the MV public command prefix, modeltex-multiview package namespace and local state except the explicitly persistent per-document model registry.
- Keep the four-part manual, code, examples and tests in the .dtx; extract with .ins. Test both engines and visual regressions before updating generated files, manual and gallery.
- Maintain the English and Brazilian Portuguese sites and the shared ModelTeX header/footer.
