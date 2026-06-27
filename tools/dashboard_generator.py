#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, html
from pathlib import Path

def rows(path):
    return list(csv.DictReader(path.open(newline="", encoding="utf-8"))) if path.exists() else []

def make_table(name, data):
    if not data: return f"<section><h2>{html.escape(name)}</h2><p>No rows.</p></section>"
    heads=list(data[0].keys())[:6]
    out=[f"<section><h2>{html.escape(name)}</h2><table><tr>"]
    out += [f"<th>{html.escape(h)}</th>" for h in heads] + ["</tr>"]
    for r in data[:10]:
        out.append("<tr>"+"".join(f"<td>{html.escape(str(r.get(h,'')))[:200]}</td>" for h in heads)+"</tr>")
    out.append("</table></section>"); return "".join(out)

def build(inputs, output):
    groups=[(p.name, rows(p)) for p in inputs]
    total=sum(len(g) for _,g in groups)
    priority=sum(1 for _,g in groups for r in g if "alert" in str(r).lower() or "high" in str(r).lower())
    css="body{font-family:Arial;margin:32px;background:#f6f8fb}section,.card{background:white;border:1px solid #ddd;border-radius:14px;padding:16px;margin:16px 0}table{width:100%;border-collapse:collapse}td,th{border-bottom:1px solid #eee;padding:8px;text-align:left}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.value{font-size:34px;font-weight:700;color:#163b5f}"
    parts=[f"<!doctype html><html><head><meta charset='utf-8'><title>Blue Team Dashboard</title><style>{css}</style></head><body><h1>Blue Team Findings Dashboard</h1><div class='grid'>",
    f"<div class='card'><h2>Total rows</h2><p class='value'>{total}</p></div>",
    f"<div class='card'><h2>Sources</h2><p class='value'>{len(groups)}</p></div>",
    f"<div class='card'><h2>Priority words</h2><p class='value'>{priority}</p></div></div>"]
    for name,g in groups: parts.append(make_table(name,g))
    parts.append("</body></html>"); output.parent.mkdir(parents=True, exist_ok=True); output.write_text("\n".join(parts), encoding="utf-8")

def main():
    ap=argparse.ArgumentParser(description="Create a standalone defensive findings dashboard.")
    ap.add_argument("inputs", nargs="+", type=Path); ap.add_argument("--output", type=Path, default=Path("output/dashboard.html"))
    a=ap.parse_args(); build(a.inputs,a.output); print(f"Wrote {a.output}")
if __name__ == "__main__": main()
