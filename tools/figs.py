"""Render every figure of one week to PNG for visual checks (macOS Quick Look, no installs).

Usage: python3 tools/figs.py 3 OUTDIR [light|dark]
Writes OUTDIR/w3_<n>_<src>.png (one per figure-bearing question) plus the matching .html.
"""
import importlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
week, out = int(sys.argv[1]), sys.argv[2]
mode = sys.argv[3] if len(sys.argv) > 3 else "light"
os.makedirs(out, exist_ok=True)
tpl = open(os.path.join(ROOT, "src", "template.html"), encoding="utf-8").read()
css = re.search(r"<style>(.*?)</style>", tpl, re.S).group(1)
mod = importlib.import_module(f"w{week}")
theme = ' data-theme="dark"' if mode == "dark" else ' data-theme="light"'
for i, q in enumerate(mod.Q):
    if not q.get("fig"):
        continue
    name = f"w{week}_{i:02d}_" + re.sub(r"\W+", "", q["src"])
    html = (f"<!DOCTYPE html><html{theme}><head><meta charset=utf-8><style>{css} body{{padding:10px;width:600px}} figure{{max-width:580px}}</style></head>"
            f"<body><b>{q['src']}</b>{q['fig']}</body></html>")
    p = os.path.join(out, name + ".html")
    open(p, "w", encoding="utf-8").write(html)
    subprocess.run(["qlmanage", "-t", "-s", "900", "-o", out, p], capture_output=True)
    if os.path.exists(p + ".png"):
        os.replace(p + ".png", os.path.join(out, name + ".png"))
    print(os.path.join(out, name + ".png"))
