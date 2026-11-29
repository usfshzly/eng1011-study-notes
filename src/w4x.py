"""Week 4: extra truss practice questions.

Each step is [heading, working, formula ids, plain-English reason]; the reasons go to explain.py's table.
"""
from common import *
from svg import Fig
from w4 import truss, draw, tc, X, Y
import explain

r2, r3 = sqrt(2), sqrt(3)
T_ = lambda m, s, d=4: f"F_{m} = {n(s[m], d)} kN ({'T' if s[m] > 0 else 'C'})"
PR = lambda a, b: [(a, a + "x", X), (a, a + "y", Y), (b, b + "y", Y)]        # pin at a, roller at b
PP = lambda a, b: [(a, a + "x", X), (a, a + "y", Y), (b, b + "x", X), (b, b + "y", Y)]

# 1: four small trusses
sq = {"A": (0, 0), "B": (2, 0), "C": (2, 2), "D": (0, 2)}
side = ["AB", "BC", "CD", "DA"]
N1d = {"A": (0, 0), "B": (2, 0), "C": (4, 0), "D": (1, r3), "E": (3, r3)}
SET1 = [(sq, side + ["AC"], PR("A", "B")), (sq, side, PR("A", "B")), (sq, side + ["AC", "BD"], PR("A", "B")),
        (N1d, ["AB", "BC", "AD", "DB", "BE", "EC", "DE"], [(k, k + "y", Y) for k in "ABC"])]
# 7: same counts, different stability
N7 = {"A": (0, 0), "B": (2, 0), "C": (4, 0), "D": (0, 2), "E": (2, 2), "F": (4, 2)}
b7 = ["AB", "BC", "DE", "EF", "AD", "BE", "CF", "AE"]
SET7 = [(N7, b7 + ["BD"], PR("A", "C")), (N7, b7 + ["BF"], PR("A", "C"))]

# 2
N2 = {"A": (0, 0), "B": (3, 0), "C": (6, 0), "D": (9, 0), "E": (3, 4), "F": (6, 4)}
M2 = ["AB", "BC", "CD", "AE", "EF", "FD", "BE", "CF", "EC"]
s2 = truss(N2, M2, PR("A", "D"), {"B": (0, -12), "C": (0, -6)})[0]
# 3
N3 = {"A": (0, 0), "B": (0, 3), "C": (4, 3), "D": (4, 0), "E": (8, 0)}
M3 = ["BC", "CE", "AD", "DE", "CD", "BD"]
s3 = truss(N3, M3, PP("A", "B"), {"D": (0, -9), "E": (0, -6)})[0]
# 4
N4 = {"A": (0, 0), "B": (4, 0), "C": (8, 0), "D": (2, 2), "E": (6, 2)}
M4 = ["AB", "BC", "AD", "DB", "BE", "EC", "DE"]
s4 = truss(N4, M4, PR("A", "C"), {"D": (0, -10), "E": (6, 0)})[0]
# 5
N5 = {"A": (0, 0), "B": (2, 0), "C": (4, 0), "D": (6, 0), "E": (8, 0), "F": (2, 2), "G": (4, 2), "H": (6, 2)}
M5 = ["AB", "BC", "CD", "DE", "FG", "GH", "AF", "BF", "FC", "CG", "CH", "DH", "HE"]
s5 = truss(N5, M5, PR("A", "E"), {"B": (0, -6), "C": (0, -12)})[0]
# 6
N6 = {"E": (0, 0), "D": (4, 0), "C": (8, 0), "B": (4, 4 / r3), "A": (0, 8 / r3)}
M6 = ["AB", "BC", "CD", "DE", "EB", "BD"]
s6 = truss(N6, M6, PP("A", "E"), {"B": (0, -5), "C": (0, -3)})[0]
# 8
N8 = {"A": (0, 0), "B": (3, 0), "C": (6, 0), "D": (9, 0), "E": (12, 0), "F": (3, 4), "G": (6, 4), "H": (9, 4)}
M8 = ["AB", "BC", "CD", "DE", "FG", "GH", "AF", "BF", "BG", "CG", "DG", "DH", "HE"]
s8 = truss(N8, M8, PR("A", "E"), {k: (0, -8) for k in "BCD"})[0]


def rank(nodes, members, reactions):
    """Rank of the joint-equilibrium matrix. Stable exactly when it equals 2j, whatever m + r says."""
    names, cols = list(nodes), []
    for m in members:
        (x1, y1), (x2, y2) = nodes[m[0]], nodes[m[1]]
        L = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        c = [0.0] * (2 * len(names))
        for k, sg in ((m[0], 1), (m[1], -1)):
            i = 2 * names.index(k)
            c[i], c[i + 1] = sg * (x2 - x1) / L, sg * (y2 - y1) / L
        cols.append(c)
    for nd, _, u in reactions:
        c = [0.0] * (2 * len(names))
        c[2 * names.index(nd)], c[2 * names.index(nd) + 1] = u
        cols.append(c)
    rk = 0
    for col in range(2 * len(names)):
        p = next((i for i in range(rk, len(cols)) if abs(cols[i][col]) > 1e-9), None)
        if p is None:
            continue
        cols[rk], cols[p] = cols[p], cols[rk]
        for i in range(rk + 1, len(cols)):
            f = cols[i][col] / cols[rk][col]
            cols[i] = [a - f * b for a, b in zip(cols[i], cols[rk])]
        rk += 1
    return rk


def check():
    for s, want, what in (
            (s2, dict(AB=7.5, BC=7.5, CD=6, AE=-12.5, EF=-6, FD=-10, BE=12, CF=8, EC=-2.5), "X2"),
            (s3, dict(BC=8, CE=10, AD=-28, DE=-8, CD=-6, BD=25), "X3"),
            (s4, dict(AB=12, BC=4, AD=-8.4853, DB=-5.6569, BE=5.6569, EC=-5.6569, DE=-2), "X4"),
            (s5, dict(AF=-14.8492, FC=6.364, BF=6), "X5"),
            (s6, dict(AB=11, BC=6, CD=-5.1962, DE=-5.1962, EB=-5), "X6"),
            (s8, dict(AF=-15, BG=-5, CG=8, FG=-9), "X8")):
        for m, v in want.items():
            same(s[m], v, rel=2e-5, what=f"W4 {what} {m}")
    assert sorted(m for m in M5 if abs(s5[m]) < 1e-9) == ["CG", "DH"]
    assert abs(s6["BD"]) < 1e-9
    # overall equilibrium, not used by the joint solver
    assert abs(s2["Ay"] + s2["Dy"] - 18) < 1e-9 and abs(9 * s2["Ay"] - 12 * 6 - 6 * 3) < 1e-9
    assert abs(3 * s3["Bx"] + 9 * 4 + 6 * 8) < 1e-9
    assert abs(8 * s4["Ay"] - 10 * 6 + 6 * 2) < 1e-9 and abs(s4["Ax"] + 6) < 1e-9
    assert abs(8 * s5["Ay"] - 6 * 6 - 12 * 4) < 1e-9
    assert abs(s6["Ax"] * (8 / r3) + 5 * 4 + 3 * 8) < 1e-9
    assert abs(s8["Ay"] - 12) < 1e-9 and abs(s8["DG"] - s8["BG"]) < 1e-9
    # stability: full rank means stable (counting alone misses truss 4 of X1 and truss 1 of X7)
    got = [(len(m), len(r), len(nd), rank(nd, m, r) == 2 * len(nd)) for nd, m, r in SET1 + SET7]
    assert got == [(5, 3, 4, True), (4, 3, 4, False), (6, 3, 4, True), (7, 3, 5, False), (9, 3, 6, False), (9, 3, 6, True)], got


# ---------------------------------------------------------------- figures
def grid(panels, cols, w, h, cap):
    g = "".join(f'<g transform="translate({(i % cols) * w},{(i // cols) * h})">' + "".join(p.parts) + "</g>" for i, p in enumerate(panels))
    rows = -(-len(panels) // cols)
    return (f'<figure><svg viewBox="0 0 {cols*w} {rows*h}" role="img" aria-label="{cap}">{g}</svg><figcaption>{cap}</figcaption></figure>')


def small(nodes, mem, sup, labels, title, box, W, H):
    f = Fig(*box, W=W, maxH=H, pad=28)
    draw(f, nodes, mem, labels, sup)
    f.raw(f._t(W / 2, 14, title))
    return f


def fig1():
    lab = {"A": (-14, -4), "B": (14, -4), "C": (12, -8), "D": (-12, -8)}
    pr = [("pin", "A"), ("roller", "B")]
    ps = [small(sq, m, pr, lab, f"Truss {i}", (-0.2, 2.2, -0.5, 2.1), 170, 180)
          for i, m in ((1, SET1[0][1]), (2, SET1[1][1]), (3, SET1[2][1]))]
    ps.append(small(N1d, SET1[3][1], [("roller", k) for k in "ABC"],
                    {"A": (-12, -8), "B": (0, -22), "C": (12, -8), "D": (-10, -8), "E": (10, -8)}, "Truss 4", (-0.1, 4.1, -1.2, 2.2), 170, 180))
    return grid(ps, 2, 172, 180, "Trusses 1 to 3 have a pin at A and a roller at B. Truss 4 sits on three rollers on level ground. Crossing diagonals are not joined.")


def fig7():
    lab = {"A": (-14, -4), "B": (0, 18), "C": (14, -4), "D": (-12, -8), "E": (0, -12), "F": (12, -8)}
    ps = [small(N7, m, [("pin", "A"), ("roller", "C")], lab, f"Truss {i}", (-0.3, 4.3, -0.4, 2.4), 340, 200) for i, (_, m, _r) in enumerate(SET7, 1)]
    for p in ps:
        p.H = 200
    return grid(ps, 1, 340, 210, "Both trusses: pin at A, roller at C, joints A, B, C along the bottom and D, E, F above them. Crossing diagonals are not joined.")


def hang(f, p, lab, L=1.2, dx=26):
    return f.arrow((p[0], p[1] - 0.05), (p[0], p[1] - L), lab, dx=dx, dy=6)


def fig2():
    f = Fig(-1, 10.6, -3.2, 4.4, maxH=270)
    draw(f, N2, M2, {"A": (-14, -4), "B": (-10, 16), "C": (-10, 16), "D": (14, -6), "E": (-10, -8), "F": (10, -8)}, [("pin", "A"), ("roller", "D")])
    hang(f, N2["B"], "12 kN", 1.6); hang(f, N2["C"], "6 kN", 1.6, 22)
    for i in range(3):
        f.dim((3 * i, -2.4), (3 * i + 3, -2.4), "3 m", off=0)
    f.dim((10.1, 0), (10.1, 4), "4 m", off=0, dx=14)
    return f.svg("Truss with a pin at A and a roller at D; 12 kN hangs at B and 6 kN at C.")


def fig3():
    f = Fig(-0.8, 9.4, -2.8, 3.8, maxH=260)
    draw(f, N3, M3, {"A": (14, -10), "B": (14, -10), "C": (4, -12), "D": (-12, 14), "E": (14, -6)}, [("wall", "A", "left"), ("wall", "B", "left")])
    hang(f, N3["D"], "9 kN", 1.4, 22); hang(f, N3["E"], "6 kN", 1.4, 22)
    f.dim((0, -2.1), (4, -2.1), "4 m", off=0).dim((4, -2.1), (8, -2.1), "4 m", off=0).dim((9.0, 0), (9.0, 3), "3 m", off=0, dx=14)
    return f.svg("Wall truss pinned at A and B (B 3 m above A); 9 kN hangs at D and 6 kN at E.")


def fig4():
    f = Fig(-0.8, 9.4, -2.1, 3.8, maxH=240)
    draw(f, N4, M4, {"A": (-14, -4), "B": (0, 18), "C": (14, -6), "D": (-14, -4), "E": (4, -12)}, [("pin", "A"), ("roller", "C")])
    f.arrow((2, 3.5), (2, 2.1)).text((2, 3.5), "10 kN", dy=-12)
    f.arrow((6.1, 2), (7.5, 2)).text((7.5, 2), "6 kN", dx=14, dy=-12)
    for i in range(4):
        f.dim((2 * i, -1.5), (2 * i + 2, -1.5), "2 m", off=0)
    f.dim((9.0, 0), (9.0, 2), "2 m", off=0, dx=14)
    return f.svg("Truss with a pin at A and a roller at C; 10 kN down at D and 6 kN to the right at E.")


def fig5():
    f = Fig(-0.8, 9.4, -2.6, 2.6, W=460)
    draw(f, N5, M5, {"A": (-14, -4), "B": (-10, 16), "C": (-10, 16), "D": (0, 18), "E": (14, -6), "F": (-10, -8), "G": (0, -12), "H": (10, -8)}, [("pin", "A"), ("roller", "E")])
    hang(f, N5["B"], "6 kN", 1.2, 22); hang(f, N5["C"], "12 kN", 1.2, 26)
    for i in range(4):
        f.dim((2 * i, -2.0), (2 * i + 2, -2.0), "2 m", off=0)
    f.dim((9.0, 0), (9.0, 2), "2 m", off=0, dx=14)
    return f.svg("Truss with a pin at A and a roller at E; 6 kN hangs at B and 12 kN at C.")


def fig6():
    f = Fig(-0.8, 9.0, -2.7, 5.0, maxH=280)
    draw(f, N6, M6, {"E": (12, 16), "D": (0, 18), "C": (14, -6), "B": (14, -8), "A": (14, -8)}, [("wall", "A", "left"), ("wall", "E", "left")])
    f.arrow((4, 4.0), (4, 2.42)).text((4, 4.0), "5 kN", dy=-12)
    hang(f, N6["C"], "3 kN", 1.3, 22)
    f.angle((0, 0), 0, 30, r=34, label="30°", lr=54).angle((8, 0), 150, 180, r=34, label="30°", lr=54)
    f.dim((0, -2.1), (4, -2.1), "4 m", off=0).dim((4, -2.1), (8, -2.1), "4 m", off=0)
    return f.svg("Wall truss pinned at A and E; A, B and C lie on one line. 5 kN acts down at B and 3 kN hangs at C.")


def fig8():
    f = Fig(-1, 13.8, -3.6, 4.6, W=460)
    draw(f, N8, M8, {"A": (-14, -4), "B": (-10, 16), "C": (-10, 16), "D": (-10, 16), "E": (14, -6), "F": (-10, -8), "G": (0, -12), "H": (10, -8)}, [("pin", "A"), ("roller", "E")])
    for k in "BCD":
        hang(f, N8[k], "8 kN", 1.9, 22)
    for i in range(4):
        f.dim((3 * i, -2.9), (3 * i + 3, -2.9), "3 m", off=0)
    f.dim((13.3, 0), (13.3, 4), "4 m", off=0, dx=14)
    return f.svg("Bridge truss with a pin at A and a roller at E; 8 kN hangs at each of B, C and D.")


# ---------------------------------------------------------------- questions
OK = "Matches the sheet."
TENS = "Draw every unknown member pulling away from the joint: a negative answer then means compression."
Q = [
    {"src": "Practice Extra Q1", "title": "Four trusses: stable, determinate or not",
     "text": "Classify each of the four trusses: is it stable or unstable? If it is stable, is it statically determinate or indeterminate? Show m, r and j for each.\nTrusses 1 to 3 are a square ABCD on a pin at A and a roller at B, with one diagonal, no diagonal and two crossing diagonals. Truss 4 is three triangles in a row on rollers at A, B and C.",
     "fig": fig1(),
     "steps": [
        ["Rule", "Compare m + r with 2j, then check that the shape is triangulated and the supports stop every movement.", ["TR1", "RB3"], "Having enough members and reactions is necessary but not sufficient, so always look at the layout too."],
        ["Truss 1", "m = 5, r = 3, j = 4:  m + r = 8 = 2j. Two triangles, properly supported → stable and determinate.", ["TR1"], "The single diagonal turns the square into two triangles, which can't change shape."],
        ["Truss 2", "m = 4, r = 3, j = 4:  m + r = 7 < 2j = 8 → unstable.", ["TR1"], "A pinned square with no diagonal leans over into a parallelogram."],
        ["Truss 3", "m = 6, r = 3, j = 4:  m + r = 9 > 2j = 8 → stable, indeterminate to degree 1.", ["TR1"], "One diagonal is already enough, so the second is one more unknown than the equations can find."],
        ["Truss 4", "m = 7, r = 3, j = 5:  m + r = 10 = 2j, but all three reactions are vertical → unstable.", ["TR1", "RB3"], "The count looks fine, but nothing resists a sideways push, so the whole truss rolls away. This is improper constraint."],
     ],
     "ans": "Truss 1: stable, determinate. Truss 2: unstable. Truss 3: stable, indeterminate (degree 1). Truss 4: unstable (parallel reactions).", "check": OK},

    {"src": "Practice Extra Q2", "title": "Every member of a three-panel truss",
     "text": "A truss has a pin at A and a roller at D. Bottom joints A, B, C, D are 3 m apart; E and F are 4 m above B and C. Members: AB, BC, CD, AE, EF, FD, BE, CF, EC. Loads: 12 kN down at B and 6 kN down at C. Find every member force by the method of joints and state tension or compression. First check whether any member can be found before the reactions.",
     "fig": fig2(),
     "steps": [
        ["Before the reactions: BE", f"At B, BE is the only vertical member.\nΣFy: F_BE − 12 = 0   →   {T_('BE', s2)}", ["E1", "TR2"], "AB and BC are both horizontal, so only BE can hold up the load at B."],
        ["Reactions", f"ΣM_A: 9D_y − 12(3) − 6(6) = 0 → D_y = {n(s2['Dy'],0)} kN\nΣFy: A_y = 18 − 8 = {n(s2['Ay'],0)} kN;  Aₓ = 0", ["E1", "E2"], "The other members need a joint with only two unknowns, and A becomes one once A_y is known."],
        ["Joint A", f"AE is a 3-4-5 line.\nΣFy: 10 + 0.8F_AE = 0 → {T_('AE', s2)}\nΣFx: F_AB + 0.6F_AE = 0 → {T_('AB', s2)}", ["E1", "TR2"], TENS],
        ["Joint B, horizontally", f"ΣFx: F_BC = F_AB = {n(s2['BC'],1)} kN (T)", ["E1"], "BE is vertical, so AB and BC must balance each other."],
        ["Joint D", f"ΣFy: 8 + 0.8F_FD = 0 → {T_('FD', s2)}\nΣFx: −F_CD − 0.6F_FD = 0 → {T_('CD', s2)}", ["E1", "TR2"], "D is like A: one reaction and two unknown members."],
        ["Joint F", f"ΣFx: −F_EF + 0.6F_FD = 0 → {T_('EF', s2)}\nΣFy: −F_CF − 0.8F_FD = 0 → {T_('CF', s2)}", ["E1", "TR2"], "FD pushes up and left on F, so EF pushes back and CF pulls down."],
        ["Joint C", f"ΣFy: F_CF + 0.8F_EC − 6 = 0 → {T_('EC', s2)}", ["E1", "TR2"], "CF pulls up with 8 kN against a 6 kN load, so EC has to push down with the extra 2 kN."],
        ["Check at joint E (ΣFy, not used)", "−0.8(−12.5) − 12 − 0.8(−2.5) = 10 − 12 + 2 = 0 ✓", ["E1"], "Joint E wasn't needed, so it checks three forces found by different routes."],
     ],
     "ans": ", ".join(f"{m} {tc(s2[m])}" for m in M2), "check": OK},

    {"src": "Practice Extra Q3", "title": "Wall truss without finding reactions",
     "text": "A truss is pinned to a wall at A and at B, 3 m above A. C is 4 m to the right of B; D and E are 4 m and 8 m to the right of A. Members: BC, CE, AD, DE, CD, BD. Loads: 9 kN down at D and 6 kN down at E. Can you solve it without the reactions? Name your starting joint, then find every member force and state tension or compression.",
     "fig": fig3(),
     "steps": [
        ["Starting joint", "Start at E: it has only two members, CE and DE, and a known load. No reactions are needed.", ["TR2"], "A joint gives two equations, so begin where there are just two unknowns. Cantilever trusses usually start at the tip."],
        ["Joint E", f"CE runs 4 left and 3 up.\nΣFy: 0.6F_CE − 6 = 0 → {T_('CE', s3)}\nΣFx: −F_DE − 0.8F_CE = 0 → {T_('DE', s3)}", ["E1", "TR2"], "Only CE has a vertical part, so it alone holds the load. DE then pushes back against its horizontal pull."],
        ["Joint C", f"ΣFx: −F_BC + 0.8F_CE = 0 → {T_('BC', s3)}\nΣFy: −F_CD − 0.6F_CE = 0 → {T_('CD', s3)}", ["E1", "TR2"], "C has no load. CE pulls it down and right, so BC pulls it left and CD pushes it up."],
        ["Joint D", f"ΣFy: F_CD + 0.6F_BD − 9 = 0 → 0.6F_BD = 15 → {T_('BD', s3)}\nΣFx: F_DE − F_AD − 0.8F_BD = 0 → {T_('AD', s3)}", ["E1", "TR2"], "BD must hold up the 9 kN load and the 6 kN that CD pushes down with."],
        ["Check with ΣM about A (whole truss)", f"The wall pulls B left with F_BC + 0.8F_BD = 8 + 20 = 28 kN.\n28(3) − 9(4) − 6(8) = 84 − 36 − 48 = 0 ✓", ["E2"], "Overall moments weren't used at any joint, so this is an independent check."],
     ],
     "ans": ", ".join(f"{m} {tc(s3[m])}" for m in M3) + ". Start at joint E.", "check": OK},

    {"src": "Practice Extra Q4", "title": "Truss with a vertical and a horizontal load",
     "text": "A truss has a pin at A and a roller at C, 8 m apart, with B midway. D and E are 2 m above the bottom line, 2 m and 6 m from A. Members: AB, BC, AD, DB, BE, EC, DE. Loads: 10 kN down at D and 6 kN to the right at E. Find every member force and state tension or compression.",
     "fig": fig4(),
     "steps": [
        ["Reactions", f"ΣFx: Aₓ = {n(s4['Ax'],0)} kN (left)\nΣM_A: 8C_y − 10(2) − 6(2) = 0 → C_y = {n(s4['Cy'],0)} kN\nΣFy: A_y = {n(s4['Ay'],0)} kN", ["E1", "E2"], "The 6 kN acts 2 m above A, so it also turns the truss clockwise. Don't leave it out of the moment equation."],
        ["Joint A", f"AD is at 45°.\nΣFy: 6 + F_AD/√2 = 0 → {T_('AD', s4)}\nΣFx: −6 + F_AB + F_AD/√2 = 0 → {T_('AB', s4)}", ["E1", "TR2"], "Include Aₓ here: AB balances both the pin's 6 kN and the horizontal push from AD."],
        ["Joint C", f"ΣFy: 4 + F_EC/√2 = 0 → {T_('EC', s4)}\nΣFx: −F_BC − F_EC/√2 = 0 → {T_('BC', s4)}", ["E1", "TR2"], "The roller gives only a vertical force, so C is simpler than A."],
        ["Joint D", f"ΣFy: −10 − F_AD/√2 − F_DB/√2 = 0 → {T_('DB', s4)}\nΣFx: F_DE + F_DB/√2 − F_AD/√2 = 0 → {T_('DE', s4)}", ["E1", "TR2"], "AD supports 6 kN of the 10 kN load, so DB supports the other 4 kN."],
        ["Joint B", f"ΣFy: F_DB/√2 + F_BE/√2 = 0 → {T_('BE', s4)}", ["E1", "TR2"], "B has no load, so the vertical parts of DB and BE cancel: one pushes and the other pulls."],
        ["Check at joint E (not used)", "ΣFx: 6 − (−2) − 4 + (−4) = 0 ✓   ΣFy: −4 + 4 = 0 ✓", ["E1"], "All the members at E were found from other joints, so this tests them together."],
     ],
     "ans": ", ".join(f"{m} {tc(s4[m], 4)}" for m in M4), "check": OK + " The sheet gives decimals: 6√2 = 8.4853 and 4√2 = 5.6569."},

    {"src": "Practice Extra Q5", "title": "Zero-force members, then three forces",
     "text": "A truss has a pin at A and a roller at E. Bottom joints A, B, C, D, E are 2 m apart; F, G, H are 2 m above B, C, D. Members: AB, BC, CD, DE, FG, GH, AF, BF, FC, CG, CH, DH, HE. Loads: 6 kN down at B and 12 kN down at C.\n(a) Identify the zero-force members by inspection and justify each one.\n(b) Find AF, FC and BF by the method of joints and state tension or compression.",
     "fig": fig5(),
     "steps": [
        ["(a) Joint G", "No load at G; FG and GH are collinear, so CG = 0.", ["TR3"], "CG is the only member at G with a vertical part, so nothing could balance it."],
        ["(a) Joint D", "No load at D; CD and DE are collinear, so DH = 0.", ["TR3"], "Same reasoning: DH is the only vertical member at an unloaded joint."],
        ["(a) Why not BF?", "Joint B carries the 6 kN load, so the rule does not apply there.", ["TR3"], "The zero-force rule only works at an unloaded joint. B has the same shape as D, but its load changes the answer."],
        ["(b) Joint B", f"ΣFy: F_BF − 6 = 0 → {T_('BF', s5)}", ["E1", "TR2"], "BF alone holds the load at B."],
        ["(b) Reaction at A", f"ΣM_E: −8A_y + 6(6) + 12(4) = 0 → A_y = {n(s5['Ay'],1)} kN", ["E2"], "Moments about E remove the roller, giving A_y in one line."],
        ["(b) Joint A", f"ΣFy: 10.5 + F_AF/√2 = 0 → {T_('AF', s5)}", ["E1", "TR2"], "AB is horizontal, so AF alone balances A_y."],
        ["(b) Joint F", f"ΣFy: −F_AF/√2 − F_BF − F_FC/√2 = 0\n10.5 − 6 = F_FC/√2 → {T_('FC', s5)}", ["E1", "TR2"], "AF pushes F up with 10.5 kN, BF pulls it down with 6 kN, and FC pulls down the remaining 4.5 kN."],
     ],
     "ans": "(a) CG and DH. (b) " + ", ".join(f"{m} {tc(s5[m], 4)}" for m in ("AF", "FC", "BF")), "check": OK + " The sheet gives decimals: 21√2/2 = 14.8492 and 9√2/2 = 6.3640."},

    {"src": "Practice Extra Q6", "title": "Wall truss using a rotated axis",
     "text": "A truss is pinned to a wall at A and E. E, D and C lie on a horizontal line at 4 m spacing. EB and CB make 30° with the horizontal and meet at B above D; A, B and C are collinear. Members: AB, BC, CD, DE, EB, BD. Loads: 5 kN down at B and 3 kN down at C. Find every member force and state tension or compression. At B, try an x-axis along line AC.",
     "fig": fig6(),
     "steps": [
        ["Joint C", f"ΣFy: F_BC sin 30° − 3 = 0 → {T_('BC', s6)}\nΣFx: −F_CD − F_BC cos 30° = 0 → {T_('CD', s6)}", ["E1", "TR2"], "C is the tip, with two unknowns, so no reactions are needed to start."],
        ["Joint D", f"No load at D; CD and DE are collinear, so BD = 0 and {T_('DE', s6)}", ["TR3", "E1"], "BD is the only member at D with a vertical part. CD simply passes its force on to DE."],
        ["Joint B, perpendicular to AC", f"AB and BC have no part in this direction. EB meets line AC at 60°; the load is 30° from the perpendicular.\n−F_EB sin 60° − 5 cos 30° = 0 → {T_('EB', s6)}", ["E1", "TR2"], "Turning the axes removes AB and BC, so one equation gives EB without solving two together."],
        ["Joint B, along AC (down-right positive)", f"−F_AB + F_BC − F_EB cos 60° + 5 sin 30° = 0\nF_AB = 6 + 2.5 + 2.5 → {T_('AB', s6)}", ["E1", "TR2"], "AB holds BC's pull plus the parts of EB's push and the load that act down the line."],
        ["Check with ΣM about E (whole truss)", "A is 8/√3 m above E and the wall pulls it left with 11 cos 30° kN.\n(11√3/2)(8/√3) = 44 and 5(4) + 3(8) = 44 ✓", ["E2"], "Overall moments weren't used, so this independently confirms AB."],
     ],
     "ans": ", ".join(f"{m} {tc(s6[m], 4)}" for m in M6), "check": OK + " The sheet gives decimals: 3√3 = 5.1962."},

    {"src": "Practice Extra Q7", "title": "When m + r = 2j is not enough",
     "text": "Two trusses both satisfy m + r = 2j. Each has bottom joints A, B, C, top joints D, E, F above them, a pin at A and a roller at C, with members AB, BC, DE, EF, AD, BE, CF and AE. Truss 1 also has BD; truss 2 has BF instead. Is each one stable? If not, explain where and why it fails, and suggest one change that fixes it without changing m.",
     "fig": fig7(),
     "steps": [
        ["Count", "Both: m = 9, r = 3, j = 6, so m + r = 12 = 2j.", ["TR1"], "The count says there are enough members in total. It says nothing about whether they are in the right places."],
        ["Truss 1: look at each panel", "Panel ABED has two diagonals (AE and BD). Panel BCFE has none.", ["TR1"], "Check triangulation panel by panel. One is over-braced while the other isn't braced at all."],
        ["Truss 1: how it fails", "Unstable: panel BCFE folds into a parallelogram. The second diagonal in ABED is redundant and cannot help.", ["TR1"], "A pinned rectangle has no shape stiffness, and extra bracing next door does not reach it."],
        ["Truss 1: the fix", "Move one diagonal across: replace BD with BF. m is still 9 and every panel is triangulated.", ["TR1"], "Each panel needs exactly one diagonal. CE would work just as well as BF."],
        ["Truss 2", "AE braces the left panel and BF the right, with a pin and a roller → stable and determinate.", ["TR1", "RB3"], "Built entirely from triangles and properly supported, so the count now means what it says."],
     ],
     "ans": "Truss 1: unstable; panel BCFE has no diagonal (fix: replace BD with BF). Truss 2: stable and determinate.", "check": OK + " The build also confirms it by the rank of the joint equations."},

    {"src": "Practice Extra Q8", "title": "Bridge truss by joints only",
     "text": "A bridge truss has a pin at A and a roller at E. Bottom joints A to E are 3 m apart; F, G, H are 4 m above B, C, D. Members: AB, BC, CD, DE, FG, GH, AF, BF, BG, CG, DG, DH, HE. 8 kN acts down at each of B, C and D. Using the method of joints only, find AF, BG, CG and FG and state tension or compression.",
     "fig": fig8(),
     "steps": [
        ["Reactions", f"By symmetry A_y = E_y = 24/2 = {n(s8['Ay'],0)} kN;  Aₓ = 0", ["E1"], "The truss and its loads are symmetric, so each support takes half."],
        ["Joint C", f"CG is the only vertical member.\nΣFy: F_CG − 8 = 0 → {T_('CG', s8)}", ["E1", "TR2"], "BC and CD are horizontal, so CG alone holds the load at C."],
        ["Joint A", f"ΣFy: 12 + 0.8F_AF = 0 → {T_('AF', s8)}", ["E1", "TR2"], "AF is a 3-4-5 line and the only member at A with a vertical part."],
        ["Joint F", f"ΣFx: F_FG − 0.6F_AF = 0 → {T_('FG', s8)}\nΣFy: −F_BF − 0.8F_AF = 0 → {T_('BF', s8)}", ["E1", "TR2"], "BF wasn't asked for, but you need it to get to BG."],
        ["Joint B", f"ΣFy: F_BF + 0.8F_BG − 8 = 0 → {T_('BG', s8)}", ["E1", "TR2"], "BF pulls up with 12 kN against an 8 kN load, so BG pushes down with the extra 4 kN."],
        ["Check at joint G (ΣFy)", "By symmetry F_DG = F_BG:  −8 − 2(0.8)(−5) = −8 + 8 = 0 ✓", ["E1"], "Joint G wasn't used. The two diagonals push it up exactly as hard as CG pulls it down."],
     ],
     "ans": ", ".join(f"{m} {tc(s8[m])}" for m in ("AF", "BG", "CG", "FG")), "check": OK},
]

for _q in Q:
    explain.EXPLAIN[4][_q["src"]] = [s.pop() for s in _q["steps"]]
