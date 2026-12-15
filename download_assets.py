"""Download and verify ML Final assets using Python 3.9+ standard library."""
import argparse, hashlib, http.client, json, os, shutil, sys, tempfile, time
import urllib.request as web
from pathlib import Path
from zipfile import ZipFile, BadZipFile

ROOT = Path(__file__).resolve().parent
SPEC = json.loads((ROOT / "assets_manifest.json").read_text(encoding="utf8"))

def valid(path, meta):
    if not path.is_file() or path.stat().st_size != meta["bytes"]:
        return False
    h = hashlib.sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest() == meta["sha256"]

def fetch(url, meta, cache, offline):
    target = cache / meta["name"]
    if valid(target, meta):
        return target
    if offline:
        raise ValueError(f"缺少文件或校验失败 {target}")
    if target.exists():
        raise ValueError(f"缓存文件与清单不符，请先移走 {target}")
    cache.mkdir(parents=True, exist_ok=True)
    part = target.with_suffix(target.suffix + ".part")
    for trial in range(5):
        try:
            offset = part.stat().st_size if part.exists() else 0
            if offset >= meta["bytes"]:
                if valid(part,meta):
                    part.replace(target)
                    return target
                offset = 0
            headers = {"User-Agent":"ML-Final-Assets/1.0","Accept-Encoding":"identity"}
            if offset:
                headers["Range"] = f"bytes={offset}-"
            print(f"下载 {target.name}，起点 {offset:,} 字节", flush=True)
            with web.urlopen(web.Request(url, headers=headers), timeout=90) as res:
                if res.status == 200:
                    offset = 0
                elif res.status != 206 or not res.headers.get("Content-Range","").startswith(f"bytes {offset}-"):
                    raise IOError("服务器返回的分段不正确")
                with part.open("ab" if offset else "wb") as f:
                    start = offset
                    while True:
                        block = res.read(1024*1024)
                        if not block:
                            break
                        if f.tell()+len(block)>meta["bytes"]:
                            raise IOError("下载长度超出清单")
                        f.write(block)
                        if f.tell()-start >= 64*1024*1024:
                            start=f.tell()
                            print(f"{target.name} {start/meta['bytes']:.0%}",flush=True)
            if not valid(part,meta):
                raise IOError("大小或 SHA-256 不符")
            part.replace(target)
            return target
        except (OSError,http.client.HTTPException) as exc:
            if trial==4:
                raise
            print(f"下载中断，准备重试 ({type(exc).__name__})",flush=True)
            time.sleep(2**trial)

def output_path(root, name):
    path = root / name
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"路径越界 {name}")
    return path

def install(stream, dest, meta):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        t=Path(tmp)/"asset"
        with t.open("wb") as out:
            shutil.copyfileobj(stream,out,1024*1024)
        if not valid(t,meta):
            raise ValueError(f"文件校验失败 {dest}")
        if dest.exists():
            raise ValueError(f"文件已存在 {dest}")
        t.replace(dest)

def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module",choices=["all","expansion",*SPEC["packs"]],default="all")
    parser.add_argument("--verify",action="store_true",help="仅校验，不下载")
    parser.add_argument("--offline",type=Path,help="手动下载的 ZIP 和原始 HDF5 所在目录")
    parser.add_argument("--dest",type=Path,default=ROOT,help="课程项目的代码目录")
    parser.add_argument("--cache",type=Path,default=ROOT/".asset-cache")
    args=parser.parse_args()
    cache=args.offline or args.cache
    errors=[]
    for group,pack in SPEC["packs"].items():
        if args.module not in ("all",group) and not (args.module=="expansion" and group in ("obstacle","transfer","multi")):
            continue
        try:
            files=dict(pack["files"])
            raw=SPEC["source"] if group=="lift" else None
            if raw:
                files[raw["path"]]=raw
            missing={}
            for name,meta in files.items():
                dest=output_path(args.dest,name)
                if not valid(dest,meta):
                    if dest.exists():
                        raise ValueError(f"同名文件内容不同，请先备份并移走 {dest}")
                    missing[name]=dest
            if args.verify and missing:
                raise ValueError(f"缺少 {len(missing)} 个文件，例如 {next(iter(missing))}")
            source=missing.pop(raw["path"],None) if raw else None
            if missing:
                archive=fetch(SPEC["release"]+pack["name"],pack,cache,args.offline)
                with ZipFile(archive) as z:
                    if sorted(z.namelist())!=sorted(pack["files"]):
                        raise ValueError("压缩包目录与清单不一致")
                    for name,dest in missing.items():
                        with z.open(name) as stream:
                            install(stream,dest,files[name])
            if source:
                with fetch(raw["url"],raw,cache,args.offline).open("rb") as stream:
                    install(stream,source,raw)
            print(f"{group} 已校验 {len(files)} 个文件",flush=True)
        except (ValueError,OSError,BadZipFile,http.client.HTTPException) as e:
            errors.append(f"{group} {e}")
    if errors:
        sys.exit("\n".join(errors))

if __name__=="__main__":
    run()
