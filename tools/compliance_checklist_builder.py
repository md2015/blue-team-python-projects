#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv
from pathlib import Path

def build(controls_path, evidence_path):
    evidence={r["control_id"]:r for r in csv.DictReader(evidence_path.open(newline="", encoding="utf-8"))}
    rows=[]
    for c in csv.DictReader(controls_path.open(newline="", encoding="utf-8")):
        e=evidence.get(c["control_id"],{})
        status=e.get("status","Missing")
        rows.append({"control_id":c["control_id"],"control_name":c["control_name"],"framework":c.get("framework","Internal"),"owner":c.get("owner","Unassigned"),"status":status,"gap":"No" if status.lower() in {"complete","implemented"} else "Yes","next_step":e.get("next_step","Collect evidence or assign owner")})
    return rows

def main():
    ap=argparse.ArgumentParser(description="Build a compliance checklist from controls and evidence.")
    ap.add_argument("--controls", type=Path, required=True); ap.add_argument("--evidence", type=Path, required=True)
    ap.add_argument("--output", type=Path, default=Path("output/compliance_checklist.csv"))
    a=ap.parse_args(); a.output.parent.mkdir(parents=True, exist_ok=True)
    rows=build(a.controls,a.evidence)
    with a.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["control_id","control_name","framework","owner","status","gap","next_step"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} compliance rows")
if __name__ == "__main__": main()
