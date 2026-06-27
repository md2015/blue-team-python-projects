#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, re
from collections import Counter, defaultdict
from pathlib import Path

PATTERNS = [
    re.compile(r"Failed password for (?:invalid user )?(?P<user>[A-Za-z0-9._-]+) from (?P<ip>(?:\d{1,3}\.){3}\d{1,3})", re.I),
    re.compile(r"authentication failure.*rhost=(?P<ip>(?:\d{1,3}\.){3}\d{1,3}).*user=(?P<user>[A-Za-z0-9._-]+)", re.I)
]

def parse(path: Path):
    rows=[]
    for line in path.read_text(errors="replace").splitlines():
        for p in PATTERNS:
            m=p.search(line)
            if m:
                rows.append({"ip":m.group("ip"),"user":m.group("user"),"raw":line})
                break
    return rows

def detect(path: Path, threshold: int):
    attempts=parse(path); by_ip=Counter(a["ip"] for a in attempts); users=defaultdict(set)
    for a in attempts: users[a["ip"]].add(a["user"])
    out=[]
    for ip,count in by_ip.most_common():
        verdict="Alert" if count>=threshold else "Watch"
        out.append({"source_ip":ip,"failed_count":count,"unique_users":len(users[ip]),"verdict":verdict,"reason":"Repeated failed logins" if verdict=="Alert" else "Below threshold"})
    return out

def main():
    ap=argparse.ArgumentParser(description="Group failed logins by IP and create alert rows.")
    ap.add_argument("auth_log", type=Path); ap.add_argument("--threshold", type=int, default=5)
    ap.add_argument("--output", type=Path, default=Path("output/failed_login_findings.csv"))
    args=ap.parse_args(); args.output.parent.mkdir(parents=True, exist_ok=True)
    rows=detect(args.auth_log,args.threshold)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["source_ip","failed_count","unique_users","verdict","reason"])
        w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} rows to {args.output}")
if __name__ == "__main__": main()
