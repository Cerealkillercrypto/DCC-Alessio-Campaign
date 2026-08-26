#!/usr/bin/env python3
from __future__ import annotations
import argparse, shutil, json, hashlib, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MUTABLE = ["00_Campaign","01_Characters","03_Sessions"]

def file_hash(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(65536), b""): h.update(chunk)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("session")
    p.add_argument("--floor", type=int, required=True)
    a=p.parse_args()
    target=ROOT/"05_Snapshots"/f"Session_{int(a.session):03d}"
    if target.exists(): raise SystemExit(f"Snapshot esiste già: {target}")
    target.mkdir(parents=True)
    copied=[]
    for name in MUTABLE:
        src=ROOT/name
        dst=target/name
        shutil.copytree(src,dst)
        copied.append(name)
    manifest={"session":int(a.session),"floor":a.floor,
              "created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "copied":copied,"files":{}}
    for f in target.rglob("*"):
        if f.is_file():
            manifest["files"][str(f.relative_to(target))]=file_hash(f)
    (target/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
    print(target)

if __name__=="__main__": main()
