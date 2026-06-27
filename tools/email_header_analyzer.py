#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, re
from email import policy
from email.parser import BytesParser
from pathlib import Path
IP_RE=re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

def auth_value(msg, key):
    text=" ".join(str(v) for v in msg.get_all("Authentication-Results", [])).lower()
    m=re.search(rf"{key}=([a-z]+)", text)
    return m.group(1) if m else "not found"

def analyze(path: Path):
    msg=BytesParser(policy=policy.default).parse(path.open("rb"))
    received=msg.get_all("Received", []) or []
    ips=sorted(set(ip for hop in received for ip in IP_RE.findall(str(hop))))
    return [
        {"field":"From","value":str(msg.get("From","")),"meaning":"Visible sender. Compare with authentication."},
        {"field":"Reply-To","value":str(msg.get("Reply-To","")),"meaning":"Review when different from visible sender."},
        {"field":"Return-Path","value":str(msg.get("Return-Path","")),"meaning":"Bounce path. Check domain alignment."},
        {"field":"SPF","value":auth_value(msg,"spf"),"meaning":"Allowed sending server check."},
        {"field":"DKIM","value":auth_value(msg,"dkim"),"meaning":"Header signature check."},
        {"field":"DMARC","value":auth_value(msg,"dmarc"),"meaning":"Alignment and domain policy check."},
        {"field":"Received hop count","value":str(len(received)),"meaning":"Long or strange routing may need review."},
        {"field":"Received IPs","value":"; ".join(ips),"meaning":"Validate with trusted mail gateway logs."}
    ]

def main():
    ap=argparse.ArgumentParser(description="Analyze email headers without opening attachments.")
    ap.add_argument("message", type=Path); ap.add_argument("--output", type=Path, default=Path("output/email_header_findings.csv"))
    args=ap.parse_args(); args.output.parent.mkdir(parents=True, exist_ok=True)
    rows=analyze(args.message)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["field","value","meaning"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote email header findings to {args.output}")
if __name__ == "__main__": main()
