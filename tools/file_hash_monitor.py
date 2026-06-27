#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, hashlib
from pathlib import Path

def sha256(path: Path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""): h.update(chunk)
    return h.hexdigest()

def inventory(folder: Path):
    out={}
    for p in sorted(folder.rglob("*")):
        if p.is_file():
            rel=p.relative_to(folder).as_posix()
            out[rel]={"path":rel,"size":p.stat().st_size,"sha256":sha256(p)}
    return out

def write(rows, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["path","status","note"])
        w.writeheader(); w.writerows(rows)

def baseline(folder, output): write(list(inventory(folder).values()), output)

def check(folder, baseline_path, output):
    old={r["path"]:r for r in csv.DictReader(baseline_path.open())}
    new=inventory(folder); rows=[]
    for path in sorted(set(old)|set(new)):
        if path not in old: rows.append({"path":path,"status":"added","note":"New file appeared"})
        elif path not in new: rows.append({"path":path,"status":"removed","note":"File missing"})
        elif old[path]["sha256"] != new[path]["sha256"]: rows.append({"path":path,"status":"changed","note":"Content hash changed"})
    write(rows, output)

def main():
    ap=argparse.ArgumentParser(description="Create or compare SHA256 file baselines.")
    sub=ap.add_subparsers(dest="cmd", required=True)
    c=sub.add_parser("create"); c.add_argument("folder", type=Path); c.add_argument("--output", type=Path, default=Path("output/baseline.csv"))
    k=sub.add_parser("check"); k.add_argument("folder", type=Path); k.add_argument("--baseline", type=Path, required=True); k.add_argument("--output", type=Path, default=Path("output/file_changes.csv"))
    a=ap.parse_args()
    baseline(a.folder,a.output) if a.cmd=="create" else check(a.folder,a.baseline,a.output)
if __name__ == "__main__": main()
