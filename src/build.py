"""Build physics-study-guide.html from src/template.html, src/week1.json and src/wN.py modules.

Run:  python3 src/build.py
Each wN.py defines:
  F      list of new formula rows [ID, name, formula, source, week]
  Q      list of question dicts {src, title, text, fig, steps[[title, body, refs, cite?]], ans, check}
  LEAD   optional lead sentence for the week
  check() runs the asserts (called here before anything is written)
"""
import argparse, importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
ap = argparse.ArgumentParser()
# Weeks that are finished and verified. Add a week here once its wN.py is done.
PUBLISH = "2,3,4,5,6,7,8,9,10,11"
ap.add_argument("--weeks", default=PUBLISH, help="comma list, e.g. 3,4 (default: PUBLISH)")
ap.add_argument("--out", default=os.path.join(ROOT, "physics-study-guide.html"))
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
# Videos (src/videos.py) go in the matching explanation section, as a fifth item.
import videos
for (n, head), vids in videos.VIDEOS.items():
    at = [i for i, s in enumerate(N.get(n, {}).get("sections", [])) if s[0] == head]
    assert len(at) == 1, f"videos week {n}: no section called {head!r}"
    for vid, title, channel, start in vids:
        assert re.fullmatch(r"[\w-]{11}", vid) and title and channel and start >= 0, f"videos week {n}: {vid!r}"
    sec = N[n]["sections"]
    sec[at[0]] = [*sec[at[0]][:4], vids]
# Plain-English explanation for each step (src/explain.py), one per step, shown above the working.
import explain
for q in Q:
    why = explain.EXPLAIN.get(q["w"], {}).get(q["src"])
    if why is None:
        continue
    assert len(why) == len(q["steps"]), f"explain W{q['w']} {q['src']}: {len(why)} explanations for {len(q['steps'])} steps"
    for s, t in zip(q["steps"], why):
        s += [None] * (4 - len(s)) + [t]
# Exact forms from common.n() arrive marked \ue000…\ue001. Bracket one when it touches another symbol,
# so 10/(100π), (√3/2)F and (−225√2)² read correctly, then drop the marks.
MARK = re.compile("\ue000([^\ue001]*)\ue001")
TOUCH = re.compile(r"[\w(²³√·×/^]")


def bracket(s):
    def one(m):
        e, a, b = m.group(1), s[m.start() - 1:m.start()], s[m.end():m.end() + 1]
        plain = "/" not in e and not e.startswith("−")
        tight = a == "/" or bool(TOUCH.match(b)) and not (plain and b == "·") or (("/" in e or e.startswith("−")) and a in ("·", "×", "^"))
        return f"({e})" if tight else e
    return MARK.sub(one, s)


def unmark(x):
    if isinstance(x, str):
        return bracket(x)
    if isinstance(x, list):
        return [unmark(v) for v in x]
    if isinstance(x, dict):
        return {k: unmark(v) for k, v in x.items()}
    return x


Q[:] = unmark(Q)
F[:] = unmark(F)
assert "\ue000" not in json.dumps([Q, F]), "unbracketed exact form"
assert not re.search(r'="[^"]*[√π]', json.dumps(Q, ensure_ascii=False)), "exact form inside an SVG attribute"
try:
    import B_helpers
    if B_helpers.FALLBACK:
        print(f"  {len(B_helpers.FALLBACK)} diagram labels touch their curve:", "; ".join(B_helpers.FALLBACK))
except ImportError:
    pass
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
