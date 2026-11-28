"""Contact sheet of one week's figures: python3 tools/sheet.py WEEK OUTDIR [start] [count] [light|dark]"""
import importlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
w, out = int(sys.argv[1]), sys.argv[2]
a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
c = int(sys.argv[4]) if len(sys.argv) > 4 else 6
mode = sys.argv[5] if len(sys.argv) > 5 else "light"
css = re.search(r"<style>(.*?)</style>", open(os.path.join(ROOT, "src/template.html"), encoding="utf-8").read(), re.S).group(1)
qs = [q for q in importlib.import_module(f"w{w}").Q if q.get("fig")][a:a + c]
cells = "".join(f"<div><b>{q['src']}</b>{q['fig']}</div>" for q in qs)
html = (f'<!DOCTYPE html><html data-theme="{mode}"><head><meta charset=utf-8><style>{css} body{{width:1500px;padding:8px}}'
        f'.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}} figure{{max-width:none}} figcaption{{display:none}}</style></head>'
        f'<body><div class=g>{cells}</div></body></html>')
os.makedirs(out, exist_ok=True)
p = os.path.join(out, f"sheet_w{w}_{a}_{mode}.html")
open(p, "w", encoding="utf-8").write(html)
subprocess.run(["qlmanage", "-t", "-s", "1500", "-o", out, p], capture_output=True)
print(p + ".png")
