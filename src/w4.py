"""Week 4: Trusses."""
from common import *
from svg import Fig

F = [
    ["TR1", "Truss determinacy", "m + r = 2j  → determinate;   m + r > 2j  → indeterminate;   m + r < 2j  → unstable (m members, r reactions, j joints)",
     "W4 Workshop Questions sheet: Key points 6; W4 Pre-Workshop slides 4.1 Static determinacy and constraints", 4],
    ["TR2", "Two-force members (method of joints)", "Each member carries one axial force along its line. Draw it pulling away from the joint (tension +); a negative answer means compression. At each joint ΣFx = 0, ΣFy = 0.",
     "W4 Workshop Questions sheet: Key points 5 and 7; W4 Pre-Workshop slides 4.3 Method of joints", 4],
    ["TR3", "Zero-force members", "Unloaded joint with two non-collinear members: both are zero. Unloaded joint with three members, two collinear: the third is zero.",
     "W4 Pre-Workshop slides 4.5 Zero-force members", 4],
]


# ---------------------------------------------------------------- solver
def truss(nodes, members, reactions, loads):
    """Solve a statically determinate truss by the method of joints (all joints at once).
    members: list of 'AB'; reactions: list of (node, name, (ux, uy)); loads: {node: (fx, fy)}.
    Returns dict of member forces (tension +) and reaction values (along the given unit vectors)."""
    names = list(nodes)
    unk = members + [r[1] for r in reactions]
    A = [[0.0] * len(unk) for _ in range(2 * len(names))]
    b = [0.0] * (2 * len(names))
    for k, m in enumerate(members):
        p, q = m[0], m[1]
        (x1, y1), (x2, y2) = nodes[p], nodes[q]
        L = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        i, j = names.index(p), names.index(q)
        A[2 * i][k] += ux; A[2 * i + 1][k] += uy
        A[2 * j][k] -= ux; A[2 * j + 1][k] -= uy
    for k, (nd, _, (ux, uy)) in enumerate(reactions):
        i = names.index(nd)
        A[2 * i][len(members) + k] += ux; A[2 * i + 1][len(members) + k] += uy
    for nd, (fx, fy) in loads.items():
        i = names.index(nd)
        b[2 * i] -= fx; b[2 * i + 1] -= fy
    assert len(unk) == len(b), "not determinate"
    x = solve(A, b)
    return dict(zip(unk, x)), A, b


def tc(v, d=2, unit="kN"):
    if abs(v) < 1e-9:
        return f"0 {unit}"
    return f"{n(abs(v), d)} {unit} ({'T' if v > 0 else 'C'})"


X, Y = (1, 0), (0, 1)

# Workshop Q1 / Practice Q2
N1 = {"A": (0, 0), "B": (4, 0), "C": (8, 0), "D": (4, 4)}
M1 = ["AB", "BC", "AD", "BD", "CD"]
R1_ = [("A", "Ay", Y), ("C", "Cx", X), ("C", "Cy", Y)]
s1, A1, b1 = truss(N1, M1, R1_, {"D": (-4.5, 0)})

# Workshop Q2
N2 = {"A": (0, 0), "B": (3, 0), "C": (6, 0), "D": (9, 0), "G": (3, 3), "E": (6, 3)}
M2 = ["AB", "BC", "CD", "AG", "BG", "GE", "GC", "EC", "ED"]
s2, _, _ = truss(N2, M2, [("A", "Ax", X), ("A", "Ay", Y), ("D", "Dy", Y)], {"C": (0, -12)})

# Workshop Q3 (P = 1 kN gives the coefficients)
h3 = 2 * sqrt(3)
N3 = {"A": (0, 0), "E": (4, 0), "D": (8, 0), "B": (2, h3), "C": (6, h3)}
M3 = ["AB", "AE", "BE", "BC", "EC", "CD", "ED"]
s3, _, _ = truss(N3, M3, [("A", "Ax", X), ("A", "Ay", Y), ("E", "Ey", Y)], {"D": (0, -1)})
lim3 = {m: (15 if s3[m] > 0 else 10) / abs(s3[m]) for m in ("BC", "EC", "ED")}
P3max = min(lim3.values())

# Practice Q3
N5 = {"D": (0, 0), "C": (2, 1.5), "B": (4, 3), "A": (4, 0)}
M5 = ["DC", "DA", "AC", "CB", "AB"]
s5, _, _ = truss(N5, M5, [("A", "Ax", X), ("B", "Bx", X), ("B", "By", Y)], {"D": (0, -3)})

# Practice Q4
r3 = sqrt(3)
N6 = {"E": (0, 0), "D": (3, 0), "C": (6, 0), "B": (3, r3), "A": (0, 2 * r3)}
M6 = ["AB", "CB", "CD", "DB", "DE", "EB"]
s6, _, _ = truss(N6, M6, [("A", "Ax", X), ("A", "Ay", Y), ("E", "Ex", X), ("E", "Ey", Y)], {"D": (0, -4), "C": (0, -4)})

# Practice Q5 / Q6
N7 = {"G": (0, 2), "F": (2, 2), "E": (4, 2), "A": (0, 0), "B": (2, 0), "C": (4, 0), "D": (6, 0)}
M7 = ["GF", "FE", "AB", "BC", "CD", "AF", "BF", "CF", "EC", "DE"]
s7, _, _ = truss(N7, M7, [("G", "Gx", X), ("G", "Gy", Y), ("A", "Ax", X), ("A", "Ay", Y)],
                 {"B": (0, -30), "C": (0, -30), "D": (0, -40)})

# Practice Q7 / Q8 (N)
N8 = {"A": (0, 0), "L": (2, 0), "K": (4, 0), "J": (6, 0), "I": (8, 0), "H": (10, 0), "G": (12, 0),
      "B": (2, 1), "C": (4, 2), "D": (6, 3), "E": (8, 2), "F": (10, 1)}
M8 = ["AB", "BC", "CD", "DE", "EF", "FG", "AL", "LK", "KJ", "JI", "IH", "HG",
      "BL", "CK", "DJ", "EI", "FH", "BK", "CJ", "EJ", "FI"]
s8, _, _ = truss(N8, M8, [("A", "Ax", X), ("A", "Ay", Y), ("G", "Gy", Y)], {"C": (0, -300), "D": (0, -400)})
zero8 = sorted(m for m in M8 if abs(s8[m]) < 1e-9)

# Practice Q9
N9 = {"A": (0, 0), "B": (2, 0), "C": (4, 0), "D": (6, 0), "F": (3, r3), "G": (1.5, r3 / 2), "E": (4.5, r3 / 2)}
M9 = ["AG", "GF", "FE", "ED", "AB", "BC", "CD", "GB", "BF", "CF", "CE"]
s9, _, _ = truss(N9, M9, [("A", "Ax", X), ("A", "Ay", Y), ("D", "Dy", Y)], {"B": (0, -30), "C": (0, -30)})

# Practice Q10
N10 = {"F": (0, 0), "G": (2, 0), "H": (4, 0), "C": (6, 0), "E": (2, 1.5), "D": (4, 1.5),
       "I": (4, -1.5), "B": (6, -1.5), "A": (4, -3)}
M10 = ["FE", "FG", "EG", "ED", "EH", "DH", "DC", "GH", "HC", "HI", "CI", "CB", "IB", "IA", "BA"]
s10, _, _ = truss(N10, M10, [("F", "Fy", Y), ("A", "Ax", X), ("A", "Ay", Y)],
                  {"E": (0, -40), "D": (0, -50), "C": (-30, 0), "B": (-40, 0)})


def check():
    w4x.check()
    # Workshop Q1 (reactions given on the sheet) and Practice Q2 (sheet answers)
    same(s1["Ay"], 2.25, what="WQ1 Ay"); same(s1["Cx"], 4.5, what="Cx"); same(s1["Cy"], -2.25, what="Cy")
    same(s1["AD"], -3.1820, rel=2e-5, what="AD"); same(s1["AB"], 2.25, what="AB"); assert abs(s1["BD"]) < 1e-9
    same(s1["BC"], 2.25, what="BC"); same(s1["CD"], 3.1820, rel=2e-5, what="CD")
    # Workshop Q2 (no workshop solution file; checked by sections + joints)
    same(s2["GE"], -8, what="WQ2 GE"); same(s2["BC"], 4, what="WQ2 BC"); same(s2["GC"], 4 * sqrt(2), what="GC")
    same(s2["Dy"], 8, what="Dy"); same(s2["Ay"], 4, what="Ay")
    # Workshop Q3
    same(s3["BC"], 2 / sqrt(3), what="BC"); same(s3["EC"], -2 / sqrt(3), what="EC"); same(s3["ED"], -1 / sqrt(3), what="ED")
    same(P3max, 10 * sqrt(3) / 2, what="Pmax")
    assert all(abs(v) <= abs(s3["BC"]) + 1e-9 for k, v in s3.items() if k in M3)
    # Practice Q3
    same(s5["DC"], 5, what="PQ3 DC"); same(s5["DA"], -4, what="DA"); same(s5["CB"], 5, what="BC")
    assert abs(s5["AC"]) < 1e-9 and abs(s5["AB"]) < 1e-9
    # Practice Q4
    for m, v in {"AB": 12, "CB": 8, "CD": -6.9282, "DB": 4, "DE": -6.9282, "EB": -4}.items():
        same(s6[m], v, rel=2e-5, what="PQ4 " + m)
    # Practice Q5 / Q6
    for m, v in {"GF": 210, "AF": -141.421, "AB": -110, "BF": 30, "BC": -110, "DE": 56.5685, "CD": -40,
                 "EC": -40, "FE": 40, "CF": 98.9950}.items():
        same(s7[m], v, rel=2e-5, what="PQ5 " + m)
    assert abs(s7["DE"] - 56.5684) > 5e-5  # sheet prints 56.5684 (40√2 = 56.5685)
    # Practice Q7 / Q8
    assert zero8 == sorted(["BL", "BK", "CK", "FH", "FI", "EI", "EJ"]), zero8
    same(s8["JI"], 600, what="PQ8 JI"); same(s8["DE"], -670.820, rel=2e-6, what="DE")
    # Practice Q9
    same(s9["FE"], -60, what="PQ9 EF"); same(s9["BC"], 34.6410, rel=2e-6, what="BC"); same(s9["CF"], 34.6410, rel=2e-6, what="CF")
    # Practice Q10
    same(s10["GH"], 76.6667, rel=2e-6, what="PQ10 GH"); same(s10["ED"], -100, what="ED"); same(s10["EH"], 29.1667, rel=2e-6, what="EH")
    same(s10["Fy"], 57.5, what="Fy")
    # substitution into equations not used in the worked steps
    assert abs(s1["Cx"] - 4.5) < 1e-12 and abs(s1["CD"] / sqrt(2) + s1["Cy"]) < 1e-9       # joint C, y
    assert abs(s2["Ay"] * 9 - 12 * 3) < 1e-9                                                 # ΣM about D
    assert abs(-s7["Gx"] * 2 - 30 * 2 - 30 * 4 - 40 * 6) < 1e-6                              # ΣM about A
    assert abs(s9["Ay"] - s9["Dy"]) < 1e-9 and abs(s9["GB"]) < 1e-9                             # symmetry
    assert abs(s10["Ax"] - 70) < 1e-9                                                         # ΣFx overall


# ---------------------------------------------------------------- figures
def draw(f, nodes, members, labels, supports=(), loads=(), cut=None):
    for m in members:
        f.line(nodes[m[0]], nodes[m[1]])
    for kind, nd, *rest in supports:
        p = nodes[nd]
        if kind == "pin":
            f.pin(p)
        elif kind == "roller":
            f.roller(p)
        elif kind == "wall":   # pin on a wall to the left/right
            f.wall((p[0] - 0.12 if rest[0] == "left" else p[0] + 0.12, p[1]), rest[0], h=26).hinge(p)
    for nd, (dx, dy) in labels.items():
        f.node(nodes[nd], r=3, label=nd, dx=dx, dy=dy)
    for nd, vec, lab, dx, dy in loads:
        p = nodes[nd]
        f.arrow((p[0] - vec[0], p[1] - vec[1]), p, lab, dx=dx, dy=dy)
    if cut:
        f.dash(*cut)
    return f


def fig_q1():
    f = Fig(-0.8, 9.6, -1.6, 5.4, maxH=250)
    draw(f, N1, M1, {"A": (-14, -4), "B": (0, 22), "C": (14, -6), "D": (-12, -6)},
         [("roller", "A"), ("pin", "C")], [("D", (-1.6, 0), "4.5 kN", 50, 4)])
    f.dim((0, 4.8), (4, 4.8), "4 m", off=0).dim((4, 4.8), (8, 4.8), "4 m", off=0).dim((8.9, 0), (8.9, 4), "4 m", off=0, dx=14)
    return f.svg("Truss ABCD: roller at A, pin at C, 4.5 kN acting left at D. AD and CD are at 45°.")


def fig_q2(cut=None, cap="Truss with a pin at A, a roller at D and 12 kN down at C."):
    f = Fig(-1.3, 9.8, -2.8, 3.8, maxH=240)
    draw(f, N2, M2, {"A": (-14, -4), "B": (-10, 18), "C": (12, -8), "D": (14, -6), "G": (-10, -8), "E": (10, -8)},
         [("pin", "A"), ("roller", "D")], [], cut)
    f.arrow((6, -0.05), (6, -1.5), "12 kN", dx=26, dy=4)      # hangs down from C
    for i in range(3):
        f.dim((3 * i, -2.2), (3 * i + 3, -2.2), "3 m", off=0)
    f.dim((-1.0, 0), (-1.0, 3), "3 m", off=0, dx=-14)
    return f.svg(cap)


def fig_q3():
    f = Fig(-0.8, 9.0, -2.7, 4.4, maxH=240)
    draw(f, N3, M3, {"A": (-14, -4), "E": (0, 34), "D": (14, -8), "B": (-10, -8), "C": (10, -8)},
         [("pin", "A"), ("pin", "E")], [])
    f.arrow((8, -0.05), (8, -1.5), "P", dx=12, dy=4)          # hangs down from D
    f.angle((0, 0), 0, 60, r=26, label="60°", lr=40).angle((8, 0), 120, 180, r=26, label="60°", lr=40)
    f.dim((2, 4.1), (6, 4.1), "4 m", off=0).dim((0, -2.2), (4, -2.2), "4 m", off=0).dim((4, -2.2), (8, -2.2), "4 m", off=0)
    return f.svg("Truss on supports at A and E with the load P hanging at D. All triangles are equilateral (60°), sides 4 m.")


def fig_p1():
    W = 560
    out = []

    def panel(ox, nodes, mem, sup, title, s=1.0):
        f = Fig(*sup["box"], W=180, maxH=170, pad=18)
        for a, b in mem:
            f.line(nodes[a], nodes[b])
        for nd in nodes:
            f.node(nodes[nd], r=2.5)
        for kind, nd in sup["s"]:
            getattr(f, kind)(nodes[nd])
        f.text((sum(sup["box"][:2]) / 2, sup["box"][3]), title, dy=-2)
        return f
    import math
    pent = {k: (math.cos(math.radians(90 + 72 * i)), math.sin(math.radians(90 + 72 * i)) + 1)
            for i, k in enumerate("DCABE")}
    p1 = panel(0, pent, [("A", "B"), ("B", "E"), ("E", "D"), ("D", "C"), ("C", "A")],
               {"box": (-1.3, 1.3, -0.3, 2.4), "s": [("pin", "A"), ("roller", "B")]}, "Truss 1")
    b2 = {"L": (0, 0), "B": (1, 0), "b2": (2, 0), "b3": (3, 0), "C": (4, 0), "R": (5, 0), "t1": (1, 1), "A": (2.5, 1.35), "t3": (4, 1)}
    p2 = panel(0, b2, [("L", "B"), ("B", "b2"), ("b2", "b3"), ("b3", "C"), ("C", "R"), ("L", "t1"), ("t1", "A"), ("A", "t3"), ("t3", "R"),
                       ("t1", "B"), ("t3", "C"), ("t1", "b2"), ("B", "A"), ("A", "b2"), ("A", "b3"), ("A", "C"), ("t3", "b3")],
               {"box": (-0.3, 5.3, -0.5, 2.2), "s": [("pin", "L"), ("roller", "R")]}, "Truss 2")
    b3 = {"p": (0, 0.6), "q": (1, 1.6), "r": (2, 1.6), "s": (3, 0.6), "u": (1, 0), "v": (2, 0)}
    p3 = panel(0, b3, [("p", "q"), ("q", "r"), ("r", "s"), ("p", "r"), ("q", "s"), ("p", "v"), ("u", "s"), ("q", "u"), ("r", "v")],
               {"box": (-0.3, 3.3, -0.4, 2.3), "s": [("pin", "u"), ("roller", "v")]}, "Truss 3")
    parts = []
    for i, p in enumerate((p1, p2, p3)):
        parts.append(f'<g transform="translate({i*186},0)">' + "".join(p.parts) + "</g>")
    return (f'<figure class="wide"><svg viewBox="0 0 {W} 175" role="img" aria-label="Three trusses">' + "".join(parts) +
            "</svg><figcaption>Truss 1: five members round a pentagon on a pin and a roller. Truss 2: bridge truss, 17 members, 9 joints. "
            "Truss 3: six joints joined by 9 crossing members (crossings are not joints). Loads omitted.</figcaption></figure>")


def fig_p3():
    f = Fig(-0.8, 5.0, -1.6, 3.4, maxH=240)
    draw(f, N5, M5, {"D": (-12, -8), "C": (-6, -12), "B": (-12, -6), "A": (-10, 16)},
         [("wall", "A", "right"), ("wall", "B", "right")])
    f.arrow((0, -0.1), (0, -1.2), "3 kN", dx=-24, dy=6)
    f.dim((0, -0.6), (2, -0.6), "2 m", off=0).dim((2, -0.6), (4, -0.6), "2 m", off=0).dim((4.5, 0), (4.5, 3), "3 m", off=0, dx=14)
    return f.svg("Wall truss: B is a pin, A a roller against the wall; 3 kN hangs at D. DCB is a straight line rising 3 m over 4 m.")


def fig_p4():
    f = Fig(-0.8, 7.0, -2.2, 4.0, maxH=250)
    draw(f, N6, M6, {"E": (12, 16), "D": (10, -8), "C": (12, -8), "B": (0, -10), "A": (12, -6)},
         [("wall", "A", "left"), ("wall", "E", "left")], [])
    f.arrow((3, -0.05), (3, -1.2), "P₁", dx=-14).arrow((6, -0.05), (6, -1.2), "P₂", dx=12)
    f.angle((0, 0), 0, 30, r=34, label="30°", lr=50).angle((6, 0), 150, 180, r=34, label="30°", lr=50)
    f.dim((0, -1.8), (3, -1.8), "3 m", off=0).dim((3, -1.8), (6, -1.8), "3 m", off=0)
    return f.svg("Wall-mounted truss pinned at A and E; P₁ at D and P₂ at C, both 4 kN. EB and CB are at 30° to the horizontal.")


def fig_p5(cut=None, cap="Cantilever truss pinned to a wall at G and A, loaded 30 kN at B and C and 40 kN at D."):
    f = Fig(-0.8, 7.0, -2.6, 3.0, maxH=230)
    draw(f, N7, M7, {"G": (12, -10), "F": (0, -10), "E": (0, -10), "A": (12, 16), "B": (-10, 18), "C": (-10, 18), "D": (12, -8)},
         [("wall", "G", "left"), ("wall", "A", "left")],
         [], cut)
    for x, lab in ((2, "30 kN"), (4, "30 kN"), (6, "40 kN")):
        f.arrow((x, -0.05), (x, -1.2), lab, dx=24, dy=4)   # label right of the arrow; node letters sit on the left
    f.dim((0, -2.2), (2, -2.2), "2 m", off=0).dim((2, -2.2), (4, -2.2), "2 m", off=0).dim((4, -2.2), (6, -2.2), "2 m", off=0)
    f.dim((6.6, 0), (6.6, 2), "2 m", off=0, dx=14)
    return f.svg(cap)


def fig_p7(cut=None, cap="Pratt roof truss: pin at A, roller at G, 300 N at C and 400 N at D. Six 2 m panels, 3 m rise."):
    f = Fig(-0.8, 13.4, -2.2, 5.0, maxH=240, W=420)
    lab = {k: (0, 18) for k in "ALKJIHG"}
    lab.update({"B": (-10, -8), "C": (-10, -8), "D": (12, -8), "E": (10, -8), "F": (10, -8)})
    lab["A"] = (-12, -6); lab["G"] = (12, -6)
    draw(f, N8, M8, lab, [("pin", "A"), ("roller", "G")],
         [("C", (0, -1.2), "300 N", 0, -26), ("D", (0, -1.2), "400 N", 0, -26)], cut)   # vec = force direction: down
    f.dim((0, -1.8), (12, -1.8), "12 m (6 @ 2 m)", off=0)
    f.dim((13.1, 0), (13.1, 3), "3 m", off=0, dx=14)
    return f.svg(cap)


def fig_p9():
    f = Fig(-0.8, 6.8, -2.0, 2.4, maxH=230)
    draw(f, N9, M9, {"A": (-14, -4), "B": (-8, 18), "C": (-8, 18), "D": (14, -6), "F": (0, -10), "G": (-10, -8), "E": (10, -8)},
         [("pin", "A"), ("roller", "D")], [], (( 3.4, 2.1), (3.4, -0.5)))
    f.arrow((2, -0.05), (2, -1.0), "30 kN", dx=26, dy=8).arrow((4, -0.05), (4, -1.0), "30 kN", dx=26, dy=8)
    f.angle((0, 0), 0, 30, r=30, label="30°", lr=46).angle((6, 0), 150, 180, r=30, label="30°", lr=46)
    f.dim((0, -1.5), (2, -1.5), "2 m", off=0).dim((2, -1.5), (4, -1.5), "2 m", off=0).dim((4, -1.5), (6, -1.5), "2 m", off=0)
    return f.svg("Roof truss, top chords at 30°. GB ⟂ AF and CE ⟂ FD. 30 kN at B and C. The dashed line is the section through EF, CF and BC.")


def fig_p10():
    f = Fig(-0.6, 8.8, -3.6, 3.6, maxH=270)
    draw(f, N10, M10, {"F": (-12, -6), "G": (0, 18), "H": (-12, 16), "C": (8, -10), "E": (-10, -8), "D": (10, -8),
                       "I": (-12, 4), "B": (-10, 16), "A": (-12, 4)},
         [("roller", "F"), ("pin", "A")], [("E", (0, -0.8), "40 kN", 0, -23), ("D", (0, -0.8), "50 kN", 0, -23)], ((3.0, 2.4), (3.0, -0.6)))
    f.arrow((7.2, 0), (6.05, 0), "30 kN", dx=4, dy=16).arrow((7.2, -1.5), (6.05, -1.5), "40 kN", dx=4, dy=16)
    f.dim((0, 3.2), (2, 3.2), "2 m", off=0).dim((2, 3.2), (4, 3.2), "2 m", off=0).dim((4, 3.2), (6, 3.2), "2 m", off=0)
    f.dim((7.8, 1.5), (7.8, 0), "1.5 m", off=0, dx=20).dim((7.8, 0), (7.8, -1.5), "1.5 m", off=0, dx=20).dim((7.8, -1.5), (7.8, -3), "1.5 m", off=0, dx=20)
    return f.svg("Truss with a roller at F and a pin at A. The dashed line is the section through ED, EH and GH.")


# ---------------------------------------------------------------- questions
d45 = 1 / sqrt(2)
Q = [
    {"src": "Workshop Q1", "title": "Joints A and B with tension and compression assumed",
     "text": "Truss ABCD has a roller at A, a pin at C, bottom joints A, B, C 4 m apart, and D 4 m above B. A 4.5 kN force acts to the left at D. The reactions are given: A_y = 2.25 kN, Cₓ = 4.5 kN, C_y = −2.25 kN (positive up or right).\n"
             "A. Assume members in tension: (a) FBD of joint A with AD and AB in tension; (b) solve and state T or C; (c) FBD of joint B with BD and BC in tension.\n"
             "B. Repeat assuming every member is in compression.",
     "fig": fig_q1(),
     "steps": [
        ["A(a) FBD of joint A, tension assumed", "Forces on joint A: A_y = 2.25 kN up; F_AB pulling away from A (to the right); F_AD pulling away from A along AD (up-right at 45°).", ["TR2"]],
        ["A(b) Joint A equations", f"ΣFy: 2.25 + F_AD sin 45° = 0   →   F_AD = {n(s1['AD'],4)} kN\nΣFx: F_AB + F_AD cos 45° = 0   →   F_AB = {n(s1['AB'],2)} kN", ["E1", "TR2"]],
        ["A(b) Interpret", f"F_AD is negative, so AD is in compression ({n(abs(s1['AD']),4)} kN). F_AB is positive, so AB is in tension (2.25 kN).", ["TR2"]],
        ["A(c) FBD and equations at joint B", f"Forces on B: F_BA pulling left (= {n(s1['AB'],2)} kN), F_BC pulling right, F_BD pulling up.\nΣFy: F_BD = 0\nΣFx: F_BC − {n(s1['AB'],2)} = 0   →   F_BC = {n(s1['BC'],2)} kN (T)", ["E1", "TR2"]],
        ["B(a)(b) Compression assumed at A", f"Now F_AB and F_AD push into joint A (AB to the left, AD down-left).\nΣFy: 2.25 − F_AD sin 45° = 0 → F_AD = +{n(abs(s1['AD']),4)} kN → positive, so compression as assumed.\nΣFx: −F_AB − F_AD cos 45° = 0 → F_AB = −2.25 kN → negative, so AB is really in tension.", ["E1", "TR2"]],
        ["B(c) Joint B, compression assumed", "F_BA = −2.25 kN (pushes on B, i.e. it actually pulls). F_BD pushes down, F_BC pushes to the left.\nΣFy: F_BD = 0\nΣFx: F_BA − F_BC = 0 … with F_BA = −2.25 → F_BC = −2.25 kN → tension.", ["E1", "TR2"]],
        ["Lesson", "Either assumption gives the same physical answer; only the sign of the number changes. Assuming tension everywhere is convenient because then positive = tension and negative = compression.", []],
        ["Check at joint C (not used above)", f"Joint C: ΣFx: −F_BC − F_CD cos 45° + Cₓ = −2.25 − 2.25 + 4.5 = 0 ✓   ΣFy: F_CD sin 45° + C_y = 2.25 − 2.25 = 0 ✓\n(F_CD = {n(s1['CD'],4)} kN, T)", ["E1"]],
     ],
     "ans": f"AD {tc(s1['AD'],4)}, AB {tc(s1['AB'])}, BD 0, BC {tc(s1['BC'])} (CD {tc(s1['CD'],4)})",
     "check": "No workshop solution file for Week 4; checked by substitution at joint C. The same truss is Practice Q2, whose answers it matches."},

    {"src": "Workshop Q2", "title": "Section through GE, GC and BC from either side",
     "text": "A truss spans 9 m on a pin at A and a roller at D. Bottom joints A, B, C, D are 3 m apart; top joints G and E sit 3 m above B and C. Members: AB, BC, CD, AG, BG, GE, GC, EC, ED. 12 kN acts down at C. Find the forces in GE and BC using (i) the part left of a cut through GE, GC, BC and (ii) the part right of it, and say if they are in tension or compression. Comment on the two results. Bonus: find the force in GC.",
     "fig": fig_q2(((4.5, 3.6), (4.5, -0.6)), "Truss with a pin at A, a roller at D and 12 kN down at C. The dashed line cuts GE, GC and BC."),
     "steps": [
        ["Reactions (whole truss)", f"ΣM_A: 9D_y − 12(6) = 0 → D_y = {n(s2['Dy'],0)} kN\nΣFy: A_y = 12 − 8 = {n(s2['Ay'],0)} kN;  Aₓ = 0", ["E1", "E2", "RB1"]],
        ["Left FBD: BC from ΣM about G", f"Cut members drawn in tension. Taking moments about G (3, 3) removes GE and GC:\n−A_y(3) + F_BC(3) = 0   →   F_BC = {n(s2['BC'],0)} kN (T)", ["E2", "TR2"]],
        ["Left FBD: GE from ΣM about C", f"About C (6, 0) GC and BC have no moment:\n−A_y(6) − F_GE(3) = 0   →   F_GE = {n(s2['GE'],0)} kN → {n(-s2['GE'],0)} kN (C)", ["E2", "TR2"]],
        ["Right FBD: same members", f"Right part (C, D, E) with D_y = 8 kN and the 12 kN at C.\nΣM about G: 8(6) − 12(3) − 3F_BC = 0 → F_BC = {n(s2['BC'],0)} kN\nΣM about C: 8(3) + 3F_GE = 0 → F_GE = {n(s2['GE'],0)} kN", ["E2"]],
        ["Comment", "Both FBDs give the same forces: each part of a truss in equilibrium is itself in equilibrium. The left side has fewer forces, so it is quicker.", []],
        ["Bonus: GC from ΣFy (left FBD)", f"A_y − F_GC sin 45° = 0   →   F_GC = 4/sin 45° = {n(s2['GC'],3)} kN (T)", ["E1", "TR2"]],
        ["Check", f"ΣM about D for the whole truss: −A_y(9) + 12(3) = −36 + 36 = 0 ✓", ["E2"]],
     ],
     "ans": f"GE {tc(s2['GE'],0)}, BC {tc(s2['BC'],0)}, GC {tc(s2['GC'],3)}",
     "check": "No workshop solution file for Week 4; both FBDs agree and the reactions satisfy ΣM about D."},

    {"src": "Workshop Q3", "title": "Largest load P on a triangulated truss",
     "text": "A truss of equilateral triangles (sides 4 m) has bottom joints A, E, D and top joints B, C. It sits on a pin at A and a support at E, with D overhanging 4 m beyond E; a load P acts down at D. Members: AB, AE, BE, BC, EC, CD, ED. The largest member force is in BC, EC or ED. Each member can carry 10 kN in compression and 15 kN in tension. Find the largest P, working through the problem-solving procedure.",
     "fig": fig_q3(),
     "steps": [
        ["Objective and constraints", "Largest P such that no member exceeds 10 kN (C) or 15 kN (T). Only BC, EC and ED need checking (given).", []],
        ["Model and assumptions", "Pin-jointed, weightless two-force members, load only at joints; every member assumed in tension. Work with P as a symbol; joint D and joint C need no reactions.", ["TR2"]],
        ["Joint D", f"Members DC (up-left at 60°) and DE (left).\nΣFy: F_DC sin 60° − P = 0 → F_DC = {n(s3['CD'],4)}P (T)\nΣFx: −F_DE − F_DC cos 60° = 0 → F_DE = {n(s3['ED'],4)}P (C)", ["E1", "TR2"]],
        ["Joint C", f"Members CD (down-right), CE (down-left), CB (left).\nΣFy: −F_CD sin 60° − F_CE sin 60° = 0 → F_CE = −F_CD = {n(s3['EC'],4)}P (C)\nΣFx: F_CD cos 60° − F_CE cos 60° − F_CB = 0 → F_BC = {n(s3['BC'],4)}P (T)", ["E1", "TR2"]],
        ["Apply each limit", f"BC (T): {n(s3['BC'],4)}P ≤ 15 → P ≤ {n(lim3['BC'],2)} kN\nEC (C): {n(abs(s3['EC']),4)}P ≤ 10 → P ≤ {n(lim3['EC'],2)} kN\nED (C): {n(abs(s3['ED']),4)}P ≤ 10 → P ≤ {n(lim3['ED'],2)} kN", []],
        ["Behaviour and values", f"P_max = {n(P3max,2)} kN, set by EC in compression. Check: reactions E_y = 2P up, A_y = P down (from ΣM_A: 4E_y = 8P), and no other member exceeds {n(abs(s3['BC']),3)}P ✓", ["E2"]],
     ],
     "ans": f"P_max = {n(P3max,2)} kN (EC reaches 10 kN in compression)",
     "check": "No workshop solution file for Week 4; joint results checked with a full method-of-joints solve and overall moments."},

    {"src": "Practice Q1", "title": "Stable or unstable, determinate or not",
     "text": "For each of the three trusses, decide whether it is stable. If stable, is it statically determinate or indeterminate? Truss 1: pentagon of 5 members on a pin and a roller. Truss 2: bridge truss on a pin and a roller (count members and joints). Truss 3: six joints joined by 9 crossing members on a pin and a roller.",
     "fig": fig_p1(),
     "steps": [
        ["Rule", "Count members m, reactions r (pin 2 + roller 1 = 3 for each truss) and joints j, then compare m + r with 2j.", ["TR1", "RB3"]],
        ["Truss 1", "m = 5, r = 3, j = 5:  m + r = 8 < 2j = 10  →  unstable (a pentagon is not triangulated and folds).", ["TR1"]],
        ["Truss 2", "m = 17, r = 3, j = 9:  m + r = 20 > 2j = 18  →  stable but indeterminate (two redundant members, the crossed diagonals).", ["TR1"]],
        ["Truss 3", "m = 9, r = 3, j = 6:  m + r = 12 = 2j  →  stable and statically determinate. Crossing members do not create joints.", ["TR1"]],
     ],
     "ans": "Truss 1: unstable. Truss 2: stable, indeterminate. Truss 3: stable, determinate.",
     "check": "Matches the sheet."},

    {"src": "Practice Q2", "title": "Member forces in truss ABCD",
     "text": "Use the truss of Workshop Q1 (roller at A, pin at C, 4.5 kN acting left at D, 4 m panels and 4 m height). Find the force in every member by the method of joints and state tension or compression.",
     "fig": fig_q1(),
     "steps": [
        ["Reactions", f"ΣFx: Cₓ − 4.5 = 0 → Cₓ = 4.5 kN\nΣM_C: −A_y(8) + 4.5(4) = 0 → A_y = {n(s1['Ay'],2)} kN\nΣFy: C_y = −{n(s1['Ay'],2)} kN (down)", ["E1", "E2", "RB1"]],
        ["Joint A", f"ΣFy: 2.25 + F_AD/√2 = 0 → F_AD = {n(s1['AD'],4)} kN\nΣFx: F_AB + F_AD/√2 = 0 → F_AB = {n(s1['AB'],2)} kN", ["E1", "TR2"]],
        ["Joint B", "B is unloaded; AB and BC are collinear, so BD is a zero-force member.\nΣFx: F_BC = F_AB = 2.25 kN", ["TR3", "E1"]],
        ["Joint D", f"ΣFx: −4.5 − F_AD/√2 + F_CD/√2 = 0 → F_CD = {n(s1['CD'],4)} kN", ["E1", "TR2"]],
        ["Check at joint C", "ΣFy: F_CD/√2 + C_y = 2.25 − 2.25 = 0 ✓", ["E1"]],
     ],
     "ans": f"AD {tc(s1['AD'],4)}, AB {tc(s1['AB'])}, BD 0, BC {tc(s1['BC'])}, CD {tc(s1['CD'],4)}",
     "check": "Matches the sheet."},

    {"src": "Practice Q3", "title": "Wall bracket truss",
     "text": "A bracket truss is fixed to a wall by a pin at B and a roller at A (3 m below B). D is 4 m out from A at the same level, C is halfway along the straight member DB (2 m out, 1.5 m up). Members: DC, CB, DA, AC, AB. A 3 kN load hangs at D. Find all member forces.",
     "fig": fig_p3(),
     "steps": [
        ["Joint D (2 unknowns, no reactions needed)", f"DC slope 3/5 up, 4/5 left-to-right.\nΣFy: 0.6F_DC − 3 = 0 → F_DC = {n(s5['DC'],0)} kN (T)\nΣFx: 0.8F_DC + F_DA = 0 → F_DA = {n(s5['DA'],0)} kN (C)", ["E1", "TR2"]],
        ["Joint C", "C is unloaded; DC and CB are collinear, so AC is a zero-force member and F_CB = F_DC = 5 kN (T).", ["TR3"]],
        ["Joint A", f"The wall roller at A gives a horizontal force Aₓ only.\nΣFy: F_AB + 0.6F_AC = 0 with F_AC = 0 → F_AB = 0\nΣFx: −F_DA + Aₓ = 0 → Aₓ = {n(s5['Ax'],0)} kN (the wall pushes A to the left)", ["E1", "RB3"]],
        ["Check at joint B", f"B carries F_CB = 5 kN: Bₓ = 4 kN toward the wall, B_y = 3 kN up; together with Aₓ: ΣFx = 4 − 4 = 0 ✓, ΣFy = 3 − 3 = 0 ✓", ["E1"]],
     ],
     "ans": f"DC {tc(s5['DC'],0)}, DA {tc(s5['DA'],0)}, AC 0, AB 0, BC {tc(s5['CB'],0)}",
     "check": "Matches the sheet."},

    {"src": "Practice Q4", "title": "Wall truss with two loads",
     "text": "A truss is pinned to a wall at A and at E (A above E). E, D and C lie on a horizontal line at 3 m spacing. EB and CB make 30° with the horizontal and meet at B above D; A, B and C are collinear. Members: AB, BC, CD, DE, EB, DB. P₁ = 4 kN acts down at D and P₂ = 4 kN down at C. Find all member forces.",
     "fig": fig_p4(),
     "steps": [
        ["Joint C", f"CB rises up-left at 30°.\nΣFy: F_CB sin 30° − 4 = 0 → F_CB = {n(s6['CB'],0)} kN (T)\nΣFx: −F_CB cos 30° − F_CD = 0 → F_CD = {n(s6['CD'],4)} kN (C)", ["E1", "TR2"]],
        ["Joint D", f"ΣFy: F_DB − 4 = 0 → F_DB = {n(s6['DB'],0)} kN (T)\nΣFx: F_DC − F_DE = 0 → F_DE = F_DC = {n(s6['DE'],4)} kN (C)", ["E1", "TR2"]],
        ["Joint B", f"Unknowns F_AB (up-left at 30°) and F_EB (down-left at 30°).\nΣFx: −F_AB cos 30° − F_EB cos 30° + F_CB cos 30° = 0\nΣFy: F_AB sin 30° − F_EB sin 30° − F_CB sin 30° − F_DB = 0\n→ F_AB = {n(s6['AB'],0)} kN (T), F_EB = {n(s6['EB'],0)} kN (C)", ["E1", "TR2"]],
        ["Check with the wall reactions", f"At E: Eₓ = {n(s6['Ex'],3)} kN, E_y = {n(s6['Ey'],3)} kN; at A: Aₓ = {n(s6['Ax'],3)} kN, A_y = {n(s6['Ay'],3)} kN.\nΣFx = 0 ✓, ΣFy = 8 kN ✓, ΣM_E: −2√3·Aₓ − 4(3) − 4(6) = 0 ✓", ["E1", "E2"]],
     ],
     "ans": f"AB {tc(s6['AB'],0)}, CB {tc(s6['CB'],0)}, CD {tc(s6['CD'],4)}, DB {tc(s6['DB'],0)}, DE {tc(s6['DE'],4)}, EB {tc(s6['EB'],0)}",
     "check": "Matches the sheet."},

    {"src": "Practice Q5", "title": "Cantilever truss, all members",
     "text": "A cantilever truss is pinned to a wall at G (top) and A (bottom), 2 m apart. Top joints G, F, E and bottom joints A, B, C, D are at 2 m spacing (D is the tip). Members: GF, FE, AB, BC, CD, AF, BF, CF, EC, DE. Loads: 30 kN down at B and C, 40 kN down at D. Find every member force.",
     "fig": fig_p5(),
     "steps": [
        ["Joint D", f"ΣFy: F_DE sin 45° − 40 = 0 → F_DE = {n(s7['DE'],4)} kN (T)\nΣFx: −F_DC − F_DE cos 45° = 0 → F_DC = {n(s7['CD'],0)} kN (C)", ["E1", "TR2"]],
        ["Joint E", f"ΣFx: −F_EF + F_ED cos 45° = 0 → F_EF = {n(s7['FE'],0)} kN (T)\nΣFy: −F_EC − F_ED sin 45° = 0 → F_EC = {n(s7['EC'],0)} kN (C)", ["E1", "TR2"]],
        ["Joint C", f"ΣFy: F_CE + F_CF sin 45° − 30 = 0 → F_CF = {n(s7['CF'],4)} kN (T)\nΣFx: F_CD − F_CB − F_CF cos 45° = 0 → F_BC = {n(s7['BC'],0)} kN (C)", ["E1", "TR2"]],
        ["Joint B", f"ΣFy: F_BF − 30 = 0 → F_BF = {n(s7['BF'],0)} kN (T)\nΣFx: F_AB = F_BC = {n(s7['AB'],0)} kN (C)", ["E1", "TR2"]],
        ["Joint F", f"ΣFy: −F_FB − F_FC sin 45° − F_FA sin 45° = 0 → F_AF = {n(s7['AF'],3)} kN (C)\nΣFx: −F_FG + F_FE + F_FC cos 45° − F_FA cos 45° = 0 → F_GF = {n(s7['GF'],0)} kN (T)", ["E1", "TR2"]],
        ["Check with ΣM about A (whole truss)", f"−2Gₓ − 30(2) − 30(4) − 40(6) = 0 → Gₓ = {n(s7['Gx'],0)} kN: the wall pulls G left with 210 kN, the same as GF (T) ✓", ["E2"]],
     ],
     "ans": f"GF {tc(s7['GF'],0)}, AF {tc(s7['AF'],3)}, AB {tc(s7['AB'],0)}, BF {tc(s7['BF'],0)}, BC {tc(s7['BC'],0)}, DE {tc(s7['DE'],4)}, DC {tc(s7['CD'],0)}, EC {tc(s7['EC'],0)}, EF {tc(s7['FE'],0)}, CF {tc(s7['CF'],4)}",
     "check": "Matches the sheet. DE = 40√2 = 56.5685 kN; the sheet's 56.5684 is a last-digit rounding difference."},

    {"src": "Practice Q6", "title": "Same cantilever truss by sections",
     "text": "For the truss of Practice Q5, find the forces in BC, CF and FE using the method of sections.",
     "fig": fig_p5(((3.0, 2.6), (3.0, -0.5)), "Section cut through FE, CF and BC; keep the right part (C, D, E), which needs no wall reactions."),
     "steps": [
        ["Choose the cut", "Cut FE, CF and BC and keep the right-hand part, so the wall reactions are not needed. Draw the cut members in tension.", ["TR2"]],
        ["BC from ΣM about F (2, 2)", f"FE and CF pass through F.\nF_BC acts left at C, 2 m below F; the loads are 2 m and 4 m right of F:\n−2F_BC − 30(2) − 40(4) = 0 → F_BC = {n(s7['BC'],0)} kN (C)", ["E2", "RB1"]],
        ["FE from ΣM about C (4, 0)", f"F_FE acts left at E, 2 m above C: 2F_FE − 40(2) = 0 → F_FE = {n(s7['FE'],0)} kN (T)", ["E2", "RB1"]],
        ["CF from ΣFy", f"F_CF sin 45° − 30 − 40 = 0 → F_CF = {n(s7['CF'],4)} kN (T)", ["E1"]],
        ["Check with ΣFx (not used)", f"−F_FE − F_BC − F_CF cos 45° = −40 + 110 − 70 = 0 ✓", ["E1"]],
     ],
     "ans": f"BC {tc(s7['BC'],0)}, CF {tc(s7['CF'],4)}, FE {tc(s7['FE'],0)}",
     "check": "Matches the sheet and the joint results of Practice Q5."},

    {"src": "Practice Q7", "title": "Zero-force members in a Pratt roof truss",
     "text": "A Pratt roof truss spans 12 m in six 2 m panels with a 3 m rise. Bottom joints A, L, K, J, I, H, G; top joints B, C, D, E, F above L, K, J, I, H. Verticals BL, CK, DJ, EI, FH; diagonals BK, CJ, EJ, FI. Pin at A, roller at G; 300 N down at C and 400 N down at D. Identify the zero-force members by inspection and justify each with a joint FBD.",
     "fig": fig_p7(),
     "steps": [
        ["Joint L", "Unloaded; AL and LK are collinear, so the third member BL is zero.", ["TR3"]],
        ["Joint B", "With BL = 0, B is unloaded and has AB and BC collinear, so BK is zero.", ["TR3"]],
        ["Joint K", "With BK = 0, K is unloaded with LK and KJ collinear, so CK is zero.", ["TR3"]],
        ["Joint H", "Unloaded; IH and HG collinear, so FH is zero.", ["TR3"]],
        ["Joint F", "With FH = 0, F is unloaded with EF and FG collinear, so FI is zero.", ["TR3"]],
        ["Joints I and E", "With FI = 0, I has JI and IH collinear, so EI = 0. Then E is unloaded with DE and EF collinear, so EJ = 0.", ["TR3"]],
        ["Check", "A full method-of-joints solve of the truss gives exactly these seven members as zero.", ["TR2"]],
     ],
     "ans": "BL, BK, KC, HF, FI, IE, EJ",
     "check": "Matches the sheet."},

    {"src": "Practice Q8", "title": "Pratt roof truss by sections",
     "text": "For the Pratt roof truss of Practice Q7 (pin A, roller G, 300 N at C, 400 N at D), find the forces in DE, EJ and JI by the method of sections.",
     "fig": fig_p7(((7.0, 3.6), (7.0, -0.4)), "Section through DE, EJ and JI; keep the right-hand part."),
     "steps": [
        ["Reactions", f"ΣM_A: 12G_y − 300(4) − 400(6) = 0 → G_y = {n(s8['Gy'],0)} N", ["E2", "RB1"]],
        ["JI from ΣM about E (8, 2)", f"DE and EJ pass through E. Right part: G_y at 4 m right of E; F_JI acts left, 2 m below E.\n300(4) − 2F_JI = 0 → F_JI = {n(s8['JI'],0)} N (T)", ["E2", "RB1"]],
        ["DE from ΣM about J (6, 0)", f"EJ and JI pass through J. F_DE at E toward D: direction (−2, 1)/√5.\nMoment about J: 2(F_DE/√5) − 2(−2F_DE/√5) = 6F_DE/√5\n6F_DE/√5 + 300(6) = 0 → F_DE = {n(s8['DE'],3)} N → {n(-s8['DE'],3)} N (C)", ["E2", "RB1"]],
        ["EJ", "E is a joint with EI = 0 and DE, EF collinear, so EJ = 0 (Practice Q7). The section gives the same from ΣFy.", ["TR3", "E1"]],
        ["Check with ΣFx on the right part", f"−F_JI − F_DE(2/√5) = −600 + 600 = 0 ✓", ["E1"]],
     ],
     "ans": f"JI {tc(s8['JI'],0,'N')}, EJ 0, DE {tc(s8['DE'],3,'N')}",
     "check": "Matches the sheet."},

    {"src": "Practice Q9", "title": "Roof truss by sections",
     "text": "A roof truss spans 6 m on a pin at A and a roller at D, with bottom joints A, B, C, D at 2 m spacing and top chords at 30°. Apex F is above the middle; G on AF and E on FD are the feet of the perpendiculars from B and C. Members: AG, GF, FE, ED, AB, BC, CD, GB, BF, CF, CE. 30 kN acts down at B and at C. Find EF, CF and BC by the method of sections.",
     "fig": fig_p9(),
     "steps": [
        ["Geometry and reactions", f"F = (3, {n(r3,3)}), E = (4.5, {n(r3/2,3)}). By symmetry A_y = D_y = {n(s9['Dy'],0)} kN.", ["E1"]],
        ["Cut and keep the right part", "Section through EF, CF and BC; right part holds C, E, D. Cut members in tension.", ["TR2"]],
        ["EF from ΣM about C (4, 0)", f"F_EF acts at E toward F, direction (−cos 30°, sin 30°); r = (0.5, {n(r3/2,3)}).\nMoment = 0.5(0.5F_EF) + {n(r3/2,3)}({n(cos(30),3)}F_EF) = 1.0F_EF\nF_EF + 30(2) = 0 → F_EF = {n(s9['FE'],0)} kN (C)", ["E2", "RB1"]],
        ["BC from ΣM about F", f"−√3·F_BC + D_y(3) − 30(1) = 0 → F_BC = 60/√3 = {n(s9['BC'],4)} kN (T)", ["E2", "RB1"]],
        ["CF from ΣFy", f"F_CF sin 60° + F_EF sin 30° + 30 − 30 = 0 → F_CF = {n(s9['CF'],4)} kN (T)", ["E1"]],
        ["Check with ΣFx (not used)", f"−F_BC − F_CF cos 60° − F_EF cos 30° = −20√3 − 10√3 + 30√3 = 0 ✓", ["E1"]],
     ],
     "ans": f"EF {tc(s9['FE'],0)}, BC {tc(s9['BC'],4)}, CF {tc(s9['CF'],4)}",
     "check": "Matches the sheet."},

    {"src": "Practice Q10", "title": "Irregular truss: ED, EH and GH",
     "text": "A truss has a roller at F and a pin at A. Top joints E (2, 1.5) and D (4, 1.5); middle row F (0, 0), G (2, 0), H (4, 0), C (6, 0); lower joints I (4, −1.5), B (6, −1.5) and A (4, −3) (metres, F at the origin). Members: FE, FG, EG, ED, EH, DH, DC, GH, HC, HI, CI, CB, IB, IA, BA. Loads: 40 kN down at E, 50 kN down at D, 30 kN to the left at C and 40 kN to the left at B. Find the forces in ED, EH and GH.",
     "fig": fig_p10(),
     "steps": [
        ["Reaction at F (ΣM about A)", f"Moments about A (4, −3), counter-clockwise +:\n−4F_y + 40(2) + 50(0) + 30(3) + 40(1.5) = 0 → F_y = {n(s10['Fy'],1)} kN", ["E2", "RB1", "RB3"]],
        ["Cut through ED, EH, GH; keep the left part (F, G, E)", "Members drawn in tension.", ["TR2"]],
        ["GH from ΣM about E (2, 1.5)", f"−F_y(2) + 1.5F_GH = 0 → F_GH = {n(s10['GH'],4)} kN (T)", ["E2", "RB1"]],
        ["EH from ΣFy", f"F_y − 40 − 0.6F_EH = 0 → F_EH = {n(s10['EH'],4)} kN (T)", ["E1"]],
        ["ED from ΣFx", f"F_ED + F_GH + 0.8F_EH = 0 → F_ED = {n(s10['ED'],0)} kN (C)", ["E1"]],
        ["Check", f"Overall ΣFx: Aₓ = 30 + 40 = {n(s10['Ax'],0)} kN to the right, and a full joint solve gives the same three forces ✓", ["E1"]],
     ],
     "ans": f"GH {tc(s10['GH'],4)}, ED {tc(s10['ED'],0)}, EH {tc(s10['EH'],4)}",
     "check": "Matches the sheet."},
]

import w4x  # extra practice sheet
Q += w4x.Q
