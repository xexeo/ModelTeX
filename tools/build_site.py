#!/usr/bin/env python3
"""Build a standalone integrated ModelTeX site; source docs are never modified."""
import argparse
from collections import Counter
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
import shutil
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalog_loader import build_public_catalog, load_packages

BASE = "https://xexeo.github.io/ModelTeX/"
GITHUB = "https://github.com/xexeo/ModelTeX"
def esc(x): return html.escape(html.unescape(str(x)), quote=True)

def card(p, lang):
    c = p["catalog"][lang]
    cats = " ".join([c["state"], *p["category"]])
    slug = p["slug"]
    url = f"{BASE}{slug}/" + ("pt/" if lang == "pt" else "")
    labels = ("Abrir Site", "GitHub") if lang == "pt" else ("Open Site", "GitHub")
    tags = "".join(f'<span class="pkg-tag">{esc(t)}</span>' for t in c["tags"])
    return (f'<article class="pkg-card" style="--card-accent:{esc(c["accent"])}" data-cats="{esc(cats)}" data-q="{esc(c["query"])}">'
        f'<div class="pkg-logo-box"><img src="{esc(c["logo"])}" alt="{esc(c["title"])} logo" loading="lazy"></div>'
        f'<div class="pkg-body"><div class="pkg-meta"><h3>{esc(c["title"])}</h3>'
        f'<span class="status-badge status-{esc(c["state"])}">{esc(c["status"])}</span></div>'
        f'<p>{esc(c["description"])}</p><div class="pkg-tags">{tags}</div><div class="pkg-links">'
        f'<a class="live" href="{url}" rel="noopener" target="_blank">{labels[0]} ↗</a>'
        f'<a class="src" href="{GITHUB}/tree/main/packages/{slug}" rel="noopener" target="_blank">{labels[1]} ↗</a>'
        '</div></div></article>')

class Links(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.links = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if v and k in ("href", "src", "poster"):
                self.links.append(v)
            if v and k == "srcset" and not v.startswith("data:"):
                self.links.extend(x.strip().split()[0] for x in v.split(",") if x.strip())

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--output", default=".build/site")
    a.add_argument("--preview", action="store_true", help="Use /ModelTeX/ for links in an HTTP preview")
    a.add_argument("--strict", action="store_true", help="Fail on every missing resource/internal link")
    args = a.parse_args()
    root = Path(__file__).resolve().parent.parent
    entries = load_packages(root)
    slugs = {p["slug"] for p in entries}
    if len(slugs) != len(entries): raise RuntimeError("Duplicate package slug")
    out = (root / args.output).resolve()
    if out.exists(): raise RuntimeError(f"Output already exists: {out}; select a fresh directory")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(root/"docs", out)
    logos_dir = out / "assets" / "logos"
    logos_dir.mkdir(parents=True, exist_ok=True)
    problems = []
    for p in entries:
        slug=p["slug"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug) or (out/slug).exists():
            raise RuntimeError("Invalid or colliding slug: "+slug)
        pkg_root = root / p["path"]
        source = pkg_root / "docs"
        if not source.is_dir():
            problems.append(f"{slug}: absent docs/"); continue
        shutil.copytree(source, out/slug)
        # Auto-publish package logo into central assets/logos/ so no manual copy is needed.
        for logo_src in (source / "logo.svg", pkg_root / "logo.svg"):
            if logo_src.is_file():
                shutil.copy2(logo_src, logos_dir / f"modeltex-{slug}.svg")
                break
        manual=p.get("manual_source","manual.pdf")
        if Path(manual).name!=manual:raise RuntimeError("Invalid manual filename: "+manual)
        if manual!="manual.pdf" and (source/manual).is_file():
            shutil.copy2(source/manual,out/slug/"manual.pdf")
            if (source/manual).read_bytes()!=(out/slug/"manual.pdf").read_bytes():
                raise RuntimeError("Manual copy differs: "+slug)
        for filename in ("index.html","pt/index.html","manual.pdf"):
            if not (out/slug/filename).is_file(): problems.append(f"{slug}: missing {filename}")
    # Central manifest controls all catalog data, including category/status counts and navigation.
    counts=Counter({k:0 for k in ("all","ready","wip","software","business","management")})
    for p in entries: counts.update(["all",p["catalog"]["en"]["state"],*p["category"]])
    for lang, path in (("en",out/"index.html"),("pt",out/"pt/index.html")):
        s=path.read_text(encoding="utf-8")
        matches=list(re.finditer(r'<article class="pkg-card"[\s\S]*?</article>',s))
        if not matches: raise RuntimeError("Missing hub card template: "+str(path))
        s=s[:matches[0].start()]+"\n".join(card(p,lang) for p in entries)+s[matches[-1].end():]
        s=re.sub(r'(data-filter="(all|ready|wip|software|business|management)">[^<]*?)\(\d+\)',
                 lambda m:f"{m[1]}({counts[m[2]]})",s)
        s=re.sub(r'(Explore All |Explorar os )\d+( Packages| Pacotes)',lambda m:m[1]+str(counts["all"])+m[2],s)
        s=re.sub(r'(<div class="stat"><strong>)\d+(</strong><span>(?:Packages in Catalog|Pacotes no Catálogo))',
                 lambda m:m[1]+str(counts["all"])+m[2],s)
        path.write_text(s,encoding="utf-8")
    chrome=out/"assets/modeltex-chrome.js"
    s=chrome.read_text(encoding="utf-8")
    navigation=[dict(slug=p["slug"],short=p["catalog"]["short"],full="modeltex-"+p["slug"],
                     url=BASE+p["slug"]+"/",hasPt=(out/p["slug"]/"pt/index.html").is_file()) for p in entries]
    s,n=re.subn(r'var packages = \[[\s\S]*?\];', "var packages = "+json.dumps(navigation,ensure_ascii=False,indent=2)+";",s,count=1)
    if n != 1: raise RuntimeError("Shared chrome package template not found")
    s=s.replace("return loc.indexOf('/' + p.slug + '/') !== -1 || loc.endsWith('/' + p.slug);",
                "return loc.indexOf('/modeltex/' + p.slug + '/') !== -1 || loc.endsWith('/modeltex/' + p.slug);")
    chrome.write_text(s,encoding="utf-8")
    # Normalize old project Pages URLs and all direct references to package repositories.
    alt="|".join(re.escape(k) for k in sorted(slugs,key=len,reverse=True))
    pagepat=re.compile(r'https?://xexeo\.github\.io/ModelTeX-('+alt+r')(?=[/\s"\'?#<]|$)',re.I)
    urlpat=re.compile(r'https?://github\.com/xexeo/ModelTeX-('+alt+r')(?=[/\s"\'?#<]|$)(?:/(blob|tree)/([^/\s"\'?#<]+))?',re.I)
    rawpat=re.compile(r'https?://raw\.githubusercontent\.com/xexeo/ModelTeX-('+alt+r')/[^/\s"\']+',re.I)
    for path in out.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in (".html",".htm",".js",".css"): continue
        s=path.read_text(encoding="utf-8")
        s=pagepat.sub(lambda m:BASE+m[1].lower(),s)
        s=urlpat.sub(lambda m:f'{GITHUB}/{m[2] or "tree"}/main/packages/{m[1].lower()}',s)
        s=rawpat.sub(lambda m:f'https://raw.githubusercontent.com/xexeo/ModelTeX/main/packages/{m[1].lower()}',s)
        if args.preview: s=s.replace(BASE, "/ModelTeX/")
        else:
            s=s.replace(BASE+"assets/modeltex-chrome.js","/ModelTeX/assets/modeltex-chrome.js")
            s=s.replace(BASE+"assets/package-page.css","/ModelTeX/assets/package-page.css")
        path.write_text(s,encoding="utf-8")
    # Validate physical internal targets; external URLs and fragments are separate checks.
    for path in sorted(out.rglob("*.html")):
        rel=path.relative_to(out).as_posix()
        parser=Links()
        parser.feed(path.read_text(encoding="utf-8"))
        for link in parser.links:
            spl=urlsplit(link)
            if spl.scheme and spl.scheme not in ("http","https"):continue
            if spl.netloc and spl.netloc.lower() != "xexeo.github.io":continue
            target=unquote(spl.path)
            if not target:continue
            if target.startswith("/ModelTeX/"): target=target[len("/ModelTeX/"):]
            elif target.startswith("/") or spl.netloc:continue
            else: target=posixpath.normpath(posixpath.join(posixpath.dirname(rel),target))
            if target.startswith("../"):continue
            f=out/target
            if f.is_dir():f=f/"index.html"
            if not f.is_file():problems.append(f"{rel}: broken {link} -> {target}")
    # Emit dynamic-friendly catalog.json alongside statically rendered HTML pages.
    catalog_payload = build_public_catalog(entries, out, counts)
    (out / "catalog.json").write_text(
        json.dumps(catalog_payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    report={"packages":len(entries),"counts":dict(counts),"issues":problems,
            "html_pages":len(list(out.rglob("*.html"))),
            "pdfs":len(list(out.rglob("*.pdf"))),
            "catalog_json":True}
    (out.parent/"site-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2,ensure_ascii=False))
    if args.strict and problems: raise SystemExit(1)

if __name__=="__main__": main()
