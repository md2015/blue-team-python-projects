#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, re
from pathlib import Path
ASCII_RE=re.compile(rb"[\x20-\x7e]{4,}")
FLAG_RE=re.compile(r"(https?://|powershell|cmd\.exe|base64|token|password|api[_-]?key|rundll32|regsvr32)", re.I)

def extract(path: Path, minimum: int):
    rows=[]
    for i,m in enumerate(ASCII_RE.finditer(path.read_bytes()),1):
        s=m.group().decode(errors="replace")
        if len(s) < minimum: continue
        verdict="Review" if FLAG_RE.search(s) or len(s)>120 else "Normal"
        reason="Indicator style string" if verdict=="Review" else "Readable string"
        rows.append({"index":i,"verdict":verdict,"reason":reason,"string":s[:500]})
    return rows

def main():
    ap=argparse.ArgumentParser(description="Extract printable strings from a file without executing it.")
    ap.add_argument("sample", type=Path); ap.add_argument("--minimum", type=int, default=4)
    ap.add_argument("--output", type=Path, default=Path("output/strings_findings.csv"))
    a=ap.parse_args(); a.output.parent.mkdir(parents=True, exist_ok=True)
    rows=extract(a.sample,a.minimum)
    with a.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["index","verdict","reason","string"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} string rows to {a.output}")
if __name__ == "__main__": main()
