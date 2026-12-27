# Central tools

- `import_packages.py`: one-time complete Git import; `--verify-only` checks trees and ancestry before changes to imported package contents.
- `build_site.py`: builds integrated HTML output from the hub, package docs and `packages.yml`; `--strict` fails on missing links/resources; `--preview` makes the links local to the `/ModelTeX/` prefix.
- `verify_packages.py`: isolated DocStrip/dual-engine compilation baseline; choose an engine and zero-based shard. Reports all detected failures; it does not regenerate tracked files.

See [migration specification](../migration/MIGRACAO_MONOREPO.md).
