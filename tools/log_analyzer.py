#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, re
from pathlib import Path

IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
USER_RE = re.compile(r"(?:user|for|account)\s+['\"]?([A-Za-z0-9._-]{2,64})", re.I)
TIME_RE = re.compile(r"(\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}|[A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})")
KEYWORDS = ["failed password","invalid user","sudo","root","denied","malware","powershell","webshell"]

def analyze(path: Path):
    rows=[]
    for line_no, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        ips = sorted(set(IP_RE.findall(line)))
        lower = line.lower()
        hits = [k for k in KEYWORDS if k in lower]
        if ips or hits or "fail" in lower or "error" in lower:
            rows.append({
                "line_number": line_no,
                "timestamp": TIME_RE.search(line).group(1) if TIME_RE.search(line) else "",
                "ips": "; ".join(ips),
                "username": USER_RE.search(line).group(1) if USER_RE.search(line) else "",
                "keywords": "; ".join(hits),
                "message": line
            })
    return rows

def main():
    ap=argparse.ArgumentParser(description="Analyze logs and write defensive findings to CSV.")
    ap.add_argument("log", type=Path)
    ap.add_argument("--output", type=Path, default=Path("output/log_findings.csv"))
    args=ap.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    rows=analyze(args.log)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        writer=csv.DictWriter(f, fieldnames=["line_number","timestamp","ips","username","keywords","message"])
        writer.writeheader(); writer.writerows(rows)
    print(f"Wrote {len(rows)} findings to {args.output}")
if __name__ == "__main__": main()
