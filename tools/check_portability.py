#!/usr/bin/env python3
"""Reject literal host-specific TeX input paths and non-self-contained Git objects.

References (refs/, references/) and documentation prose may point outside the
repository. The executable check is intentionally syntactic: it does not
expand TeX macros. Isolated compilation complements it.
"""
from pathlib import Path
import json
import os
import re
import subprocess

root = Path(__file__).resolve().parent.parent
def git(*args):
    return subprocess.check_output(["git", "-C", str(root), *args])

tracked = [os.fsdecode(x) for x in git("ls-files", "-z").split(b"\0") if x]
failures = []
checked = 0
for entry in git("ls-files", "--stage", "-z").split(b"\0"):
    if entry.startswith(b"160000 "):
        failures.append("Git submodule: " + os.fsdecode(entry.split(b"\t", 1)[1]))

file_call = re.compile(
    r"\\(?:input|include|includegraphics|lstinputlisting|verbatiminput|"
    r"InputIfFileExists|IfFileExists|graphicspath|addbibresource|bibliography)\*?"
    r"\s*(?:\[[^\]\n]*\]\s*)?\{+\s*([^{}\n]+)"
)
bare_input = re.compile(r"\\input\s+((?:[A-Za-z]:[/\\]|/|~/)[^\s{}]+)")
host_path = re.compile(r"^(?:[A-Za-z]:[/\\]|/|~/|\\\\)")
for name in tracked:
    path = root / name
    if path.is_symlink():
        resolved = path.resolve()
        if not resolved.is_relative_to(root) or not resolved.exists():
            failures.append(f"{name}: external or missing symlink")
        continue
    if not path.is_file() or not name.startswith("packages/"):
        continue
    if set(path.relative_to(root).parts) & {"refs", "references"}:
        continue
    with path.open("rb") as stream:
        if stream.read(128).startswith(b"version https://git-lfs.github.com/spec/v1"):
            failures.append(f"{name}: Git LFS pointer; content unavailable in ordinary checkout")
    if path.suffix.lower() not in {".tex", ".dtx", ".sty", ".ins", ".def", ".cfg", ".cls"}:
        continue
    checked += 1
    for line, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        active = re.split(r"(?<!\\)%", raw, maxsplit=1)[0]
        for value in [m.group(1).strip() for m in file_call.finditer(active)] + [
            m.group(1) for m in bare_input.finditer(active)
        ]:
            if host_path.match(value):
                failures.append(f"{name}:{line}: host-specific file input {value}")
            elif value.startswith("../") and "\\" not in value:
                if not (path.parent / value).resolve().is_relative_to(root):
                    failures.append(f"{name}:{line}: input escapes checkout {value}")

manifest = json.loads((root / "packages.yml").read_text(encoding="utf-8"))
owners = {}
for p in manifest["packages"]:
    for style in (root / p["path"]).glob("*.sty"):
        if style.stem in owners:
            failures.append(f"Duplicate style ownership: {style.stem}")
        owners[style.stem] = p["slug"]
for p in manifest["packages"]:
    for product in p.get("declared_runtime_modeltex_products", []):
        if product not in owners:
            failures.append(f"{p['slug']}: unavailable ModelTeX product {product}")
print(f"Portability audit: {checked} TeX sources, {len(owners)} local style products, "
      f"{len(tracked)} tracked paths, {len(failures)} finding(s).")
for failure in failures:
    print("FAIL", failure)
if failures:
    raise SystemExit(1)
