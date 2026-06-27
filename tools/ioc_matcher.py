#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv
from pathlib import Path

def load_iocs(path):
    return [r for r in csv.DictReader(path.open(newline="", encoding="utf-8")) if r.get("indicator")]

def scan(folder: Path, iocs):
    rows=[]
    for p in sorted(folder.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in {".log",".txt",".csv",".json"}: continue
        for no,line in enumerate(p.read_text(errors="replace").splitlines(),1):
            lower=line.lower()
            for ioc in iocs:
                ind=ioc["indicator"].lower()
                if ind and ind in lower:
                    rows.append({"file":p.as_posix(),"line":no,"indicator":ioc["indicator"],"type":ioc.get("type","unknown"),"severity":ioc.get("severity","medium"),"context":line[:400]})
    return rows

def main():
    ap=argparse.ArgumentParser(description="Match approved IOCs against text evidence.")
    ap.add_argument("evidence_folder", type=Path); ap.add_argument("--iocs", type=Path, required=True)
    ap.add_argument("--output", type=Path, default=Path("output/ioc_matches.csv"))
    a=ap.parse_args(); a.output.parent.mkdir(parents=True, exist_ok=True)
    rows=scan(a.evidence_folder, load_iocs(a.iocs))
    with a.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["file","line","indicator","type","severity","context"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} IOC matches to {a.output}")
if __name__ == "__main__": main()
