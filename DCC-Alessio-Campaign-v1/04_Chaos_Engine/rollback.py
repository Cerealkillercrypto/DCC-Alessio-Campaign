#!/usr/bin/env python3
from __future__ import annotations
import argparse, shutil, datetime
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MUTABLE=["00_Campaign","01_Characters","03_Sessions"]

def main():
    p=argparse.ArgumentParser(); p.add_argument("session"); a=p.parse_args()
    snap=ROOT/"05_Snapshots"/f"Session_{int(a.session):03d}"
    if not snap.exists(): raise SystemExit(f"Snapshot non trovato: {snap}")
    stamp=datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup=ROOT/"05_Snapshots"/"_pre_rollback"/stamp
    backup.mkdir(parents=True)
    for name in MUTABLE:
        cur=ROOT/name
        if cur.exists(): shutil.copytree(cur,backup/name)
    for name in MUTABLE:
        src=snap/name; dst=ROOT/name
        if dst.exists(): shutil.rmtree(dst)
        shutil.copytree(src,dst)
    print(f"Rollback completato da {snap}. Backup precedente in {backup}")

if __name__=="__main__": main()
