#!/usr/bin/env python3
from __future__ import annotations
import argparse, subprocess, sys
from pathlib import Path

def run(cmd):
    print("Running:", " ".join(cmd)); subprocess.run(cmd, check=True)

def main():
    ap=argparse.ArgumentParser(description="Run the safe local case study workflow.")
    ap.add_argument("--case", type=Path, default=Path("data/case_study")); ap.add_argument("--out", type=Path, default=Path("output/case_output"))
    a=ap.parse_args(); a.out.mkdir(parents=True, exist_ok=True)
    py=sys.executable; tools=Path(__file__).parent
    run([py, str(tools/"log_analyzer.py"), str(a.case/"web.log"), "--output", str(a.out/"log_findings.csv")])
    run([py, str(tools/"failed_login_detector.py"), str(a.case/"auth.log"), "--threshold", "3", "--output", str(a.out/"failed_login_findings.csv")])
    run([py, str(tools/"dns_url_collector.py"), str(a.case/"proxy.log"), "--output", str(a.out/"url_dns_evidence.csv")])
    run([py, str(tools/"ioc_matcher.py"), str(a.case), "--iocs", str(a.case/"iocs.csv"), "--output", str(a.out/"ioc_matches.csv")])
    run([py, str(tools/"siem_timeline_builder.py"), str(a.out), "--output", str(a.out/"incident_timeline.csv")])
    run([py, str(tools/"incident_report_generator.py"), "--title", "Case Study Incident Report", "--timeline", str(a.out/"incident_timeline.csv"), "--finding", str(a.out/"ioc_matches.csv"), "--output", str(a.out/"incident_report.md")])
    run([py, str(tools/"dashboard_generator.py"), str(a.out/"ioc_matches.csv"), str(a.out/"incident_timeline.csv"), "--output", str(a.out/"dashboard.html")])
    print("Case study complete.")
if __name__ == "__main__": main()
