#!/usr/bin/env python3
"""Inventory literal runtime dependencies in distributed style products (not semantics)."""
import json
from pathlib import Path
import re
root=Path(__file__).resolve().parent.parent
m=root/"packages.yml"
manifest=json.loads(m.read_text(encoding="utf-8"))
owners={}
for p in manifest["packages"]:
    folder=root/p["path"]
    products=sorted(f.stem for f in folder.glob("*.sty"))
    p["products"]=products
    for k in products:
        if k in owners and owners[k]!=p["slug"]:
            raise RuntimeError(f"Duplicate owner of {k}: {owners[k]} and {p['slug']}")
        owners[k]=p["slug"]
for p in manifest["packages"]:
    literal=set()
    folder=root/p["path"]
    for f in folder.glob("*.sty"):
        # This is a conservative syntactic inventory, not a TeX expansion/parser.
        text=re.sub(r"(?<!\\)%[^\n]*","",f.read_text(encoding="utf-8",errors="replace"))
        for groups in re.findall(r"\\RequirePackage\s*(?:\[[^\]]*\]\s*)?\{([^{}]+)\}",text):
            literal.update(k.strip() for k in groups.split(",") if k.strip().startswith("modeltex-"))
    p["declared_runtime_modeltex_products"]=sorted(literal)
    p["candidate_module_dependencies"]=sorted({owners[k] for k in literal if k in owners and owners[k]!=p["slug"]})
    p["unresolved_literal_products"]=sorted(k for k in literal if k not in owners)
    p["dependency_audit"]="literal-requirepackage-scan; manual review required"
m.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"Audited {len(manifest['packages'])} modules and {len(owners)} uniquely owned products")
for p in manifest["packages"]:
    if p["unresolved_literal_products"]:print("UNRESOLVED",p["slug"],p["unresolved_literal_products"])
