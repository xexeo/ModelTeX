#!/usr/bin/env python3
"""Read-only legacy repository backup, one shard per runner.

Capture complete advertised Git refs, verify bundles by restoring mirrors, and
export public GitHub metadata and release assets. Never edit old repositories.
API failures are recorded; a partially captured export is not deletion approval.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import urllib.request
from urllib.error import HTTPError, URLError

def run(*args, cwd=None):
    result = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError(f"{args[0]} {args[1]} failed: {result.stderr.decode(errors='replace')[-500:]}")
    return result.stdout.decode("utf-8", errors="replace")

def dump(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def refs(repo):
    return sorted(run("git","-C",str(repo),"for-each-ref","--format=%(objectname) %(refname)").splitlines())

def bundle(url, out, source=None):
    with tempfile.TemporaryDirectory() as td:
        mirror=Path(td)/"mirror.git"
        restored=Path(td)/"restore.git"
        before=run("git","ls-remote","--refs",url)
        run("git","clone","--mirror",url,str(mirror))
        original=refs(mirror)
        advertised=sorted(" ".join(x.split()) for x in before.splitlines())
        if original!=advertised:
            # Ref changed during capture or server advertises additional refs.
            raise RuntimeError("Advertised refs differ from cloned refs; repeat the backup")
        run("git","-C",str(mirror),"fsck","--full")
        run("git","-C",str(mirror),"bundle","create",str(out),"--all")
        run("git","-C",str(mirror),"bundle","verify",str(out))
        run("git","clone","--mirror",str(out),str(restored))
        if refs(restored)!=original:
            raise RuntimeError("Restored bundle ref map differs")
        run("git","-C",str(restored),"fsck","--full")
        head=run("git","-C",str(mirror),"symbolic-ref","HEAD").strip()
        # git bundle contains the refs, not symbolic HEAD metadata. Record HEAD.
        r={"refs":original,"head":head,"sha256":digest(out),"bytes":out.stat().st_size}
        if source:
            r["imported_head"]=source["source_commit"]
            r["current_head"]=run("git","-C",str(mirror),"rev-parse","refs/heads/"+source["default_branch"]).strip()
            r["head_changed"]=r["current_head"]!=r["imported_head"]
        try:
            lfs=run("git","-C",str(mirror),"lfs","ls-files","--all","--long")
            r["lfs_pointers"]=lfs.splitlines()
            if lfs.strip():
                run("git","-C",str(mirror),"lfs","fetch","--all")
                obj=mirror/"lfs/objects"
                if not obj.is_dir():raise RuntimeError("LFS object store missing")
                dest=out.parent/"lfs-objects"
                shutil.copytree(obj,dest)
                # Verify all advertised SHA-256 LFS object identifiers.
                hashes={p.name for p in dest.rglob("*") if p.is_file() and re.fullmatch(r"[0-9a-f]{64}",p.name) and digest(p)==p.name}
                expected={line.split()[0] for line in lfs.splitlines() if line.strip()}
                if not expected.issubset(hashes):
                    raise RuntimeError("Missing LFS objects: "+str(sorted(expected-hashes)))
            r["lfs_complete"]=True
        except Exception as e:
            r["lfs_complete"]=False
            r["lfs_error"]=str(e)
        return r

def api(path, paginate=False):
    args=["gh","api","--method","GET"]
    if paginate: args+=["--paginate","--slurp"]
    raw=run(*args,path)
    obj=json.loads(raw)
    if paginate:
        if not isinstance(obj,list):raise RuntimeError("Unexpected paginated result")
        return [x for page in obj for x in page]
    return obj

def fetch_asset(url, target):
    # Public asset URLs. Do not forward GitHub credentials to download hosts.
    if not url.startswith("https://github.com/"):
        raise RuntimeError("Unexpected release asset URL")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"ModelTeX-legacy-backup"}),timeout=120) as res, target.open("wb") as f:
        shutil.copyfileobj(res,f)

def metadata(e, folder, result):
    repo=e["repository"]; prefix=f"repos/{repo}"
    errors=[]
    def capture(name,path, paginate=False):
        try:
            data=api(path,paginate)
            dump(folder/(name+".json"),data)
            return data
        except Exception as ex:
            errors.append({"scope":name,"error":str(ex)})
            return None
    info=capture("repository",prefix)
    issues=capture("issues",prefix+"/issues?state=all&per_page=100",True)
    releases=capture("releases",prefix+"/releases?per_page=100",True)
    capture("labels",prefix+"/labels?per_page=100",True)
    capture("milestones",prefix+"/milestones?state=all&per_page=100",True)
    if issues:
        capture("issue-comments",prefix+"/issues/comments?per_page=100",True)
        for issue in issues:
            n=issue["number"]
            capture(f"issue-{n}-timeline",prefix+f"/issues/{n}/timeline?per_page=100",True)
        if any("pull_request" in i for i in issues):
            pulls=capture("pull-requests",prefix+"/pulls?state=all&per_page=100",True)
            capture("pull-review-comments",prefix+"/pulls/comments?per_page=100",True)
            for pr in pulls or []:
                capture(f"pull-{pr['number']}-reviews",prefix+f"/pulls/{pr['number']}/reviews?per_page=100",True)
    if releases:
        assets=folder/"release-assets"
        assets.mkdir()
        for release in releases:
            for asset in release.get("assets",[]):
                try:
                    name=Path(asset["name"]).name
                    dest=assets/(str(asset["id"])+"-"+name)
                    fetch_asset(asset["browser_download_url"],dest)
                    if dest.stat().st_size!=asset["size"]:raise RuntimeError("Size mismatch")
                    expected=asset.get("digest")
                    if expected and expected.startswith("sha256:") and digest(dest)!=expected[7:]:
                        raise RuntimeError("SHA-256 mismatch")
                except Exception as ex:errors.append({"scope":"release-asset-"+str(asset["id"]),"error":str(ex)})
    # These old sites are public, but GitHub's pages/settings endpoint may
    # require repository-scoped administrative permission. Keep uncertainty explicit.
    try:
        pages=api(prefix+"/pages")
        dump(folder/"pages.json",pages)
        result["pages_exported"]=True
    except Exception as ex:
        result["pages_exported"]=False
        result["pages_error"]=str(ex)
    if info and info.get("has_wiki"):
        try:
            wiki=bundle(f"https://github.com/{repo}.wiki.git",folder/"wiki.bundle")
            dump(folder/"wiki-refs.json",wiki);result["wiki"]="verified"
        except Exception as ex:
            result["wiki"]="not accessible or uninitialized"
            result["wiki_error"]=str(ex)
    elif info:
        result["wiki"]="disabled"
    else:
        result["wiki"]="unknown"
    result["metadata_errors"]=errors
    result["metadata_complete"]=not errors
    result["issue_count"]=len(issues) if issues is not None else None
    result["release_count"]=len(releases) if releases is not None else None

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--shard",type=int,required=True)
    ap.add_argument("--shards",type=int,default=6)
    ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args()
    entries=json.loads(Path("migration/source-lock.json").read_text())["packages"]
    out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
    results=[]
    for e in entries[a.shard::a.shards]:
        slug=e["slug"];repo=e["repository"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*",slug) or not repo.startswith("xexeo/ModelTeX-"):
            raise RuntimeError("Unexpected migration source")
        folder=out/slug;folder.mkdir()
        result={"slug":slug,"repository":repo}
        try:
            result["git"]=bundle(f"https://github.com/{repo}.git",folder/(slug+".bundle"),e)
            result["git_verified"]=True
        except Exception as ex:
            result["git_verified"]=False;result["git_error"]=str(ex)
        try: metadata(e,folder,result)
        except Exception as ex:
            result["metadata_complete"]=False;result["metadata_errors"]=[{"scope":"metadata","error":str(ex)}]
        dump(folder/"backup.json",result);results.append(result)
        print(f"{slug}: git_verified={result['git_verified']}, metadata_complete={result.get('metadata_complete')}, refs={len(result.get('git',{}).get('refs',[]))}",flush=True)
    dump(out/"manifest.json",results)
    with (out/"SHA256SUMS").open("w",encoding="utf-8") as f:
        for p in sorted(out.rglob("*")):
            if p.is_file() and p.name!="SHA256SUMS":
                f.write(f"{digest(p)}  {p.relative_to(out).as_posix()}\n")
    if not all(x["git_verified"] for x in results):
        print("WARNING: Some Git mirrors failed; preserved available files, do not retire repositories.",flush=True)

if __name__=="__main__":
    main()
