#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, re
from pathlib import Path
from urllib.parse import urlparse

URL_RE=re.compile(r"https?://[^\s\"'<>]+", re.I)
DOMAIN_RE=re.compile(r"\b(?:[a-zA-Z0-9-]{1,63}\.)+[A-Za-z]{2,24}\b")
LURE=["login","verify","secure","update","bonus","invoice","free"]
TLD={"zip","xyz","top","click"}

def domain_of(value):
    value=value.strip().rstrip(".,);]")
    if value.startswith("http"): return (urlparse(value).hostname or "").lower()
    return value.lower()

def score(domain):
    s=0; reasons=[]
    if domain.split(".")[-1] in TLD: s+=25; reasons.append("review TLD")
    if any(w in domain for w in LURE): s+=20; reasons.append("lure wording")
    if len(domain)>55: s+=15; reasons.append("long domain")
    return s, "; ".join(reasons) if reasons else "no simple flag"

def collect(path: Path):
    rows={}
    for no,line in enumerate(path.read_text(errors="replace").splitlines(),1):
        for url in URL_RE.findall(line):
            d=domain_of(url); s,r=score(d); rows[(d,"url")]={"indicator":d,"kind":"url_domain","line":no,"score":s,"reason":r,"raw":url}
        for dom in DOMAIN_RE.findall(line):
            d=domain_of(dom); s,r=score(d); rows.setdefault((d,"domain"),{"indicator":d,"kind":"domain","line":no,"score":s,"reason":r,"raw":dom})
    return list(rows.values())

def main():
    ap=argparse.ArgumentParser(description="Collect URL and DNS evidence from text.")
    ap.add_argument("input_text", type=Path); ap.add_argument("--output", type=Path, default=Path("output/url_dns_evidence.csv"))
    args=ap.parse_args(); args.output.parent.mkdir(parents=True, exist_ok=True)
    rows=collect(args.input_text)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=["indicator","kind","line","score","reason","raw"]); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} indicators to {args.output}")
if __name__ == "__main__": main()
