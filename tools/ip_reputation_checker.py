#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, ipaddress
from pathlib import Path

def load_feed(path: Path):
    if not path.exists(): return {}
    with path.open(newline="", encoding="utf-8") as f:
        return {r["ip"]: r for r in csv.DictReader(f)}

def classify(ip_text: str, feed):
    try:
        ip=ipaddress.ip_address(ip_text)
    except ValueError:
        return {"ip":ip_text,"scope":"invalid","feed_hit":"No","risk_score":0,"reason":"Invalid IP"}
    scope = "private" if ip.is_private else "public"
    score = 5 if ip.is_private else 20
    reason = "Private address. Check asset ownership." if ip.is_private else "Public address. Review with logs."
    hit=feed.get(ip_text)
    if hit:
        score=max(score, int(hit.get("score",70)))
        reason=hit.get("note","Matched local feed")
    return {"ip":ip_text,"scope":scope,"feed_hit":"Yes" if hit else "No","risk_score":score,"reason":reason}

def main():
    ap=argparse.ArgumentParser(description="Enrich IPs with local reputation context.")
    ap.add_argument("ip_list", type=Path); ap.add_argument("--feed", type=Path, default=Path("data/local_threat_feed.csv"))
    ap.add_argument("--output", type=Path, default=Path("output/ip_reputation_findings.csv"))
    args=ap.parse_args(); args.output.parent.mkdir(parents=True, exist_ok=True)
    feed=load_feed(args.feed)
    ips=[x.strip() for x in args.ip_list.read_text().splitlines() if x.strip() and not x.startswith("#")]
    rows=[classify(ip,feed) for ip in ips]
    with args.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["ip","scope","feed_hit","risk_score","reason"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} IP reputation rows to {args.output}")
if __name__ == "__main__": main()
