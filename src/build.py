"""Build eng1011-study.html from src/template.html, src/week1.json and src/wN.py modules.

Run:  python3 src/build.py
Each wN.py defines:
  F      list of new formula rows [ID, name, formula, source, week]
  Q      list of question dicts {src, title, text, fig, steps[[title, body, refs, cite?]], ans, check}
  LEAD   optional lead sentence for the week
  check() runs the asserts (called here before anything is written)
"""
import argparse, importlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
ap = argparse.ArgumentParser()
# Weeks that are finished and verified. Add a week here once its wN.py is done.
PUBLISH = "2,3,4,5,6,7,8,9,10"
ap.add_argument("--weeks", default=PUBLISH, help="comma list, e.g. 3,4 (default: PUBLISH)")
ap.add_argument("--out", default=os.path.join(ROOT, "eng1011-study.html"))
args = ap.parse_args()
ONLY = {int(w) for w in args.weeks.split(",") if w}

base = json.load(open(os.path.join(HERE, "week1.json"), encoding="utf-8"))
F, Q, W = list(base["F"]), list(base["Q"]), [list(w) for w in base["W"]]
import formulas_extra
F += formulas_extra.F
STD = "Same numbers as the unit sheets, reworded, with redrawn diagrams. Try each before revealing the steps."
W[0].append(f"{len(Q)} questions. {STD}")

for n in range(2, 12):
    path = os.path.join(HERE, f"w{n}.py")
    if not os.path.exists(path) or (ONLY and n not in ONLY):
        continue
    mod = importlib.import_module(f"w{n}")
    mod.check()
    F += mod.F
    for q in mod.Q:
        q["w"] = n
        q.setdefault("fig", "")
        Q.append(q)
    W[n - 1].append(f"{len(mod.Q)} questions. " + getattr(mod, "LEAD", STD))

DESC = {
    1: "Units and dimensions, resultant forces, free-body diagrams and particle equilibrium.",
    2: "Hooke's law, springs in series and parallel, and pulley systems with mechanical advantage.",
    3: "Moments, idealised loads and supports, and reactions of rigid bodies in equilibrium.",
    4: "Pin-jointed trusses: stability, the method of joints, the method of sections and zero-force members.",
    5: "Stress, strain and Young's modulus, the stress-strain curve and how bonding sets material behaviour.",
    6: "How metals are shaped and treated: cold work, annealing, thermal strain and processing choices.",
    7: "Designing members in tension and compression, second moment of area and Euler buckling.",
    8: "Internal shear force and bending moment in beams, drawn as shear force and bending moment diagrams.",
    9: "Bending stress, centroids and second moment of area, and deflection checks for beam design.",
    10: "Frames and machines taken apart member by member: two-force members, levers and mechanical advantage.",
    11: "Harder frames and machines: cranes, clamps and multi-member frames solved piece by piece.",
}
for w in W:
    if len(w) < 4:
        w.append("")
    w.append(DESC[w[0]])

ids = [f[0] for f in F]
assert len(ids) == len(set(ids)), "duplicate formula IDs"
for q in Q:
    for s in q["steps"]:
        for r in s[2]:
            assert r in ids, f"{q['w']} {q['src']}: unknown formula {r}"
        assert 3 <= len(s) <= 4, (q["src"], s)
    for k in ("src", "title", "text", "steps", "ans", "check"):
        assert q.get(k), (q.get("src"), k)

try:
    import notes
    H = notes.HOME
    # Explanations are shown for every week, even one whose questions are not published yet.
    # Formula chips must exist, except ones defined by an unpublished week, which are dropped.
    N = notes.NOTES
    for n, v in N.items():
        for s in v["sections"]:
            for r in s[2]:
                assert r in ids or (ONLY and n not in ONLY), f"notes week {n}: unknown formula {r}"
            s[2][:] = [r for r in s[2] if r in ids]
except ImportError:
    N, H = {}, {}
# Plain-English explanation for each step (src/explain.py), one per step, shown above the working.
import explain
for q in Q:
    why = explain.EXPLAIN.get(q["w"], {}).get(q["src"])
    if why is None:
        continue
    assert len(why) == len(q["steps"]), f"explain W{q['w']} {q['src']}: {len(why)} explanations for {len(q['steps'])} steps"
    for s, t in zip(q["steps"], why):
        s += [None] * (4 - len(s)) + [t]
# Answer boxes for practice questions: the numbers the reader's typed answers are checked against.
import answers
for q in Q:
    if q["src"].startswith("Practice") and (q["w"], q["src"]) not in answers.NONE:
        q["chk"] = answers.parts(q["ans"])
print(f"  {sum(1 for q in Q if q.get('chk'))} practice questions have answer boxes")
missing = [f"W{q['w']} {q['src']}" for q in Q if len(q["steps"][0]) < 5]
if missing:
    print(f"  {len(missing)} questions without step explanations yet")

data = json.dumps({"F": F, "Q": Q, "W": W, "N": N, "H": H}, ensure_ascii=False).replace("</", "<\\/")
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/", data)
out = args.out
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out}: {len(Q)} questions, {len(F)} formulas, {len(html)//1024} KB")
for w in W:
    c = sum(1 for q in Q if q["w"] == w[0])
    print(f"  week {w[0]:>2}: {c} questions")
