#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv
from datetime import datetime
from pathlib import Path
KEYS=["timestamp","TimeCreated","time","first_seen","last_seen","date"]

def pick(row):
    for k in KEYS:
        if row.get(k): return row[k]
    return ""

def sort_key(value):
    for fmt in ["%Y-%m-%d %H:%M:%S","%Y-%m-%dT%H:%M:%S","%Y-%m-%d","%b %d %H:%M:%S"]:
        try: return datetime.strptime(value,fmt).isoformat()
        except ValueError: pass
    return value or "9999"

def build(folder: Path):
    rows=[]
    for p in sorted(folder.glob("*.csv")):
        for r in csv.DictReader(p.open(newline="", encoding="utf-8")):
            ts=pick(r)
            summary=" | ".join(str(v) for v in list(r.values())[:5] if v)
            rows.append({"timestamp":ts,"source_file":p.name,"summary":summary,"context":r.get("message") or r.get("context") or r.get("raw") or ""})
    return sorted(rows, key=lambda r: sort_key(r["timestamp"]))

def main():
    ap=argparse.ArgumentParser(description="Build a SIEM style timeline from finding CSVs.")
    ap.add_argument("findings_folder", type=Path); ap.add_argument("--output", type=Path, default=Path("output/incident_timeline.csv"))
    a=ap.parse_args(); a.output.parent.mkdir(parents=True, exist_ok=True)
    rows=build(a.findings_folder)
    with a.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["timestamp","source_file","summary","context"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} timeline rows to {a.output}")
if __name__ == "__main__": main()
