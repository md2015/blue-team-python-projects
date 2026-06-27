#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv
from pathlib import Path
EVENTS={
"4624":("Successful logon","Medium","Review with source and time context."),
"4625":("Failed logon","Medium","Useful for brute force and password spray review."),
"4672":("Special privileges assigned","High","Privileged logon deserves attention."),
"4688":("Process creation","Medium","Review command line and parent process if available."),
"4720":("User account created","High","Confirm change approval."),
"4728":("Added to privileged group","High","Escalate if unexpected."),
"1102":("Audit log cleared","High","Investigate immediately."),
"7045":("Service installed","High","Can indicate persistence or admin work.")
}
def triage(path: Path):
    out=[]
    for r in csv.DictReader(path.open(newline="", encoding="utf-8")):
        eid=str(r.get("EventID") or r.get("event_id") or "").strip()
        if eid in EVENTS:
            meaning,severity,action=EVENTS[eid]
            out.append({"timestamp":r.get("TimeCreated",""),"host":r.get("Computer",""),"event_id":eid,"meaning":meaning,"severity":severity,"action":action,"account":r.get("AccountName",""),"message":r.get("Message","")[:500]})
    return out
def main():
    ap=argparse.ArgumentParser(description="Triage Windows event CSV exports.")
    ap.add_argument("events_csv", type=Path); ap.add_argument("--output", type=Path, default=Path("output/windows_triage.csv"))
    a=ap.parse_args(); a.output.parent.mkdir(parents=True, exist_ok=True)
    rows=triage(a.events_csv)
    with a.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["timestamp","host","event_id","meaning","severity","action","account","message"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} Windows event rows to {a.output}")
if __name__ == "__main__": main()
