#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv
from datetime import datetime
from pathlib import Path

def read_csv(path): 
    return list(csv.DictReader(path.open(newline="", encoding="utf-8"))) if path.exists() else []

def markdown_table(rows, limit=8):
    if not rows: return "No rows provided.\n"
    heads=list(rows[0].keys())[:5]
    lines=["| "+" | ".join(heads)+" |","| "+" | ".join(["---"]*len(heads))+" |"]
    for r in rows[:limit]:
        lines.append("| "+" | ".join(str(r.get(h,"")).replace("|","/")[:80] for h in heads)+" |")
    return "\n".join(lines)+"\n"

def report(title, timeline, findings, output):
    lines=[f"# {title}", f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", "## Executive summary", "Summarize the validated facts, impact, and current status.", "## Scope", "List affected users, hosts, services, and time window.", "## Timeline", markdown_table(read_csv(timeline), 12), "## Findings"]
    for f in findings:
        lines += [f"### {f.name}", markdown_table(read_csv(f), 8)]
    lines += ["## Containment actions", "Record actions, approvals, and times.", "## Lessons learned", "Record what detection worked and what should improve."]
    output.parent.mkdir(parents=True, exist_ok=True); output.write_text("\n\n".join(lines), encoding="utf-8")

def main():
    ap=argparse.ArgumentParser(description="Generate a Markdown incident report from findings.")
    ap.add_argument("--title", default="Security Incident Report"); ap.add_argument("--timeline", type=Path, required=True)
    ap.add_argument("--finding", action="append", type=Path, default=[]); ap.add_argument("--output", type=Path, default=Path("output/incident_report.md"))
    a=ap.parse_args(); report(a.title,a.timeline,a.finding,a.output); print(f"Wrote {a.output}")
if __name__ == "__main__": main()
