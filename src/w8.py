"""Week 8: Beams, shear force and bending moment."""
from common import *
from svg import Fig

F = [
    ["BM1", "Rules for drawing a BMD from the SFD", "V = dM/dx:  V > 0 → M rises (plotted on the tension side it slopes down);  V constant → M linear;  "
     "V linear → M parabolic;  V = 0 → M is a local max/min;  ΔM = area under the SFD;  M = 0 at pin/roller end supports, free cantilever ends and points of inflexion",
     "W8 Workshop Questions sheet: Rules for drawing a BMD using the SFD (rules 1–4)", 8],
    ["BM2", "Jumps at concentrated actions", "A point load F makes V jump by F (up for an upward force);  an applied couple C makes M jump by C (up for a clockwise couple)",
     "Standard result, not on the formula sheet (follows from equilibrium of a short element; used in the W8 practice solutions)", 8],
]

LEAD = ("Sign convention (W8 Pre-Workshop slides, VIDEO 8.2 - Sign conventions for beams): shear V is positive when the forces to the left of a cut act upward, "
        "and bending moment M is positive when it sags the beam. Every SFD and BMD below is computed from these values and drawn at the same "
        "horizontal scale as the beam above it; as in the unit sheets, the BMD is plotted on the tension side (sagging below the axis).")


from B_helpers import *

# ======================================================================= numbers
# Workshop Q1
wq1_Ay, wq1_Dy = react2(9, 0, 9, pts=[(3, -40), (7, -10)], udl=[(3, 9, 15)])
wq1 = Beam(9, [(0, wq1_Ay), (3, -40), (7, -10), (9, wq1_Dy)], [(3, 9, 15)])
wq1_x0 = wq1.zeros_V()[0]
wq1_Mmax = wq1.M(wq1_x0)
wq1_V6, wq1_M6, wq1_N = wq1.V(6), wq1.M(6), 25.0

# Workshop Q2: cantilever 3 m, 5 kN/m, 4 kN up at free end
wq2, wq2_R, wq2_M0 = cantilever(3, pts=[(3, 4)], udl=[(0, 3, 5)])
wq2_x0 = wq2.zeros_V()[0]
wq2_Mpos = wq2.M(wq2_x0)
wq2_infl = wq2.zeros_M()

# Workshop Q3: equal and opposite couples Mo at L/3 and 2L/3
wq3_Mo = 80.0
wq3 = Beam(6, [(0, 0.0), (6, 0.0)], cpl=[(2, wq3_Mo), (4, -wq3_Mo)])

# Practice Q1
def ss(L, xa, xb, udl):
    Ra, Rb = react2(L, xa, xb, udl=udl)
    return Beam(L, [(xa, Ra), (xb, Rb)], udl), Ra, Rb

p1 = {"a": ss(10, 0, 10, [(0, 10, 10)]), "b": ss(10, 0, 10, [(0, 5, 10)]), "c": ss(10, 0, 5, [(0, 5, 10)]),
      "d": ss(10, 0, 5, [(5, 10, 10)]), "e": ss(10, 0, 5, [(0, 10, 10)])}
p1_M = {k: (v[0].extreme_M()) for k, v in p1.items()}

# Practice Q2: cantilevers fixed at x = 0
p2 = {"a": cantilever(5, udl=[(0, 5, 10)]), "b": cantilever(10, udl=[(0, 5, 10)]), "c": cantilever(10, udl=[(5, 10, 10)]),
      "d": cantilever(10, pts=[(10, -10)], udl=[(0, 5, 10)]), "e": cantilever(10, pts=[(10, -10)], udl=[(0, 5, 10)], cpl=[(10, -20)])}

# Practice Q3: stairs, 6 kN per metre along the stair
s30 = 2 / tan(30)
p3_x = [0, s30, s30 + 1.5, 2 * s30 + 1.5, 2 * s30 + 3.0]
p3_w = [6 / cos(30), 6.0, 6 / cos(30), 6.0]
p3_udl = [(p3_x[i], p3_x[i + 1], p3_w[i]) for i in range(4)]
p3_Ay, p3_Dy = react2(p3_x[4], 0, p3_x[3], udl=p3_udl)
p3 = Beam(p3_x[4], [(0, p3_Ay), (p3_x[3], p3_Dy)], p3_udl)
p3_M = [p3.M(x) for x in p3_x]

# Practice Q4a
p4a_Ay, p4a_By = react2(20, 0, 10, pts=[(15, -20)], udl=[(0, 10, 6)])
p4a = Beam(20, [(0, p4a_Ay), (10, p4a_By), (15, -20)], [(0, 10, 6)])
p4a_M = {x: p4a.M(x) for x in range(0, 21, 2)}

# Practice Q4b (scale reading at B = 180 kN)
p4b_Ay, p4b_Cy = react2(16, 0, 16, pts=[(8, 180), (11, -160)], udl=[(0, 8, 20)], cpl=[(16, 204)])
p4b = Beam(16, [(0, p4b_Ay), (8, 180), (11, -160), (16, p4b_Cy)], [(0, 8, 20)], [(16, 204)])

# Practice Q5
p5_By, p5_Cy = react2(9, 1, 6, pts=[(0, -10), (9, 25)], udl=[(1, 5, 40)])
p5 = Beam(9, [(0, -10), (1, p5_By), (6, p5_Cy), (9, 25)], [(1, 5, 40)])
p5_x0 = p5.zeros_V()[0]
p5_Mmax = p5.M(p5_x0)

# Practice Q6 (reactions given: B 66 kN, C 144 kN)
p6 = Beam(9, [(0, 10), (1, 66), (6, 144)], [(1, 5, 40), (6, 9, 20)])
p6_x0 = p6.zeros_V()[0]
p6_Mmax = p6.M(p6_x0)
p6_MC = p6.M(6)
p6_infl = p6.zeros_M()

# Practice Q7
p7_Ay, p7_By = react2(10, 0, 6, pts=[(3, -120)], udl=[(6, 10, 10)], cpl=[(0, 90)])
p7 = Beam(10, [(0, p7_Ay), (3, -120), (6, p7_By)], [(6, 10, 10)], [(0, 90)])
p7_MD = p7.M(3)
p7_infl = p7.zeros_M()

# Practice Q8: a = (√2 − 1) L, check numerically for L = 1, w = 1
def p8_max(a, L=1.0):
    return max(a * a / 2, abs(L * L / 2 - L * a))
p8_a = min((i / 20000 for i in range(1, 20000)), key=p8_max)

# Practice Q9 (N, m)
def p9_beams(x):
    s_ = 10 - x
    RA, RB = react2(10, 0, s_, udl=[(0, 10, 150)])
    ab = Beam(10, [(0, RA), (s_, RB)], [(0, 10, 150)])
    cd = Beam(8, [(0, RB / 2), (4, -RB), (8, RB / 2)])
    return ab, cd, RA, RB

def p9_diff(x):
    ab, cd, *_ = p9_beams(x)
    mab = max(abs(v) for v in ab.extreme_M())
    return mab - max(abs(v) for v in cd.extreme_M())

p9_ab, p9_cd, p9_RA, p9_RB = p9_beams(1.5)
lo, hi = 0.3, 1.5
for _ in range(80):
    mid = (lo + hi) / 2
    if p9_diff(lo) * p9_diff(mid) <= 0:
        hi = mid
    else:
        lo = mid
p9_x = (lo + hi) / 2
p9b_ab, p9b_cd, _, p9b_RB = p9_beams(p9_x)


def check():
    same(wq1_Ay, 58.89, rel=1e-4, what="W8 WQ1 Ay (sheet)")
    same(wq1_Dy, 81.11, rel=1e-4, what="W8 WQ1 Dy (sheet)")
    assert abs(wq1.M(9) - 0) < 1e-9 and abs(wq1.V(9)) < 1e-9          # free end of the diagram closes
    # general expression in BC checks part (b)
    Mx = lambda x: wq1_Ay * x - 40 * (x - 3) - 7.5 * (x - 3) ** 2
    same(Mx(6), wq1_M6, what="WQ1 M(6)")
    same(wq2_Mpos, 1.6, what="WQ2 Mmax")
    same(wq2_M0, -10.5, what="WQ2 MA")
    same(wq2_infl[0], 1.4, what="WQ2 inflexion")
    same(wq3.M(3), 80, what="WQ3")
    for k, v in (("a", 125), ("b", 70.3), ("c", 31.25)):
        same(p1_M[k][0], v, rel=1e-3, what=f"PQ1{k}")
    for k in "de":
        same(p1_M[k][1], -125, what=f"PQ1{k}")
    for k, v in (("a", -125), ("b", -125), ("c", -375), ("d", -225), ("e", -205)):
        same(p2[k][2], v, what=f"PQ2{k}")
    same(p3_Dy, 38.3, rel=2e-3, what="PQ3 Dy")
    same(p3_M[3], -6.75, what="PQ3 MD (sheet −6.7)")
    same(p3_M[1], 54.4, rel=2e-3, what="PQ3 MB")
    same(p3_M[2], 53.2, rel=2e-3, what="PQ3 MC")
    same(p3_M[4], 0, abs_=1e-9, what="PQ3 ME")
    same(p4a_By, 60, what="PQ4a By")
    same(p4a_M[6], 12, what="PQ4a M6")
    same(p4a_M[8], -32, what="PQ4a M8")
    same(p4b_Ay, 67.25, what="PQ4b Ay")
    for x in (2, 5, 7.9):
        same(p4b.M(x), -10 * x ** 2 + 67.25 * x, what="PQ4b(b)")
    for x in (8.5, 10):
        same(p4b.M(x), 87.25 * x - 800, what="PQ4b(c)")
    for x in (12, 15.9):
        same(p4b.M(x, False), -72.75 * x + 960, what="PQ4b(d)")
    same(p5.M(1), -10, what="PQ5 MB")
    same(p5_Mmax, 149.61, rel=1e-4, what="PQ5 Mmax")
    same(p6_Mmax, 82.2, rel=1e-3, what="PQ6 Mmax")
    same(p6_MC, -90, what="PQ6 MC")
    same(p7_By, 128.33, rel=1e-4, what="PQ7 By")
    same(p7_MD, 184.98, rel=2e-4, what="PQ7 MD (sheet rounds B_y first)")
    same(p7_MD, 185, what="PQ7 MD (Ans line)")
    same(p8_a, sqrt(2) - 1, rel=1e-3, what="PQ8")
    same(max(p9_ab.extreme_M()), 1272, rel=1e-3, what="PQ9a")
    same(p9_x, 4 - sqrt(11), rel=1e-6, what="PQ9b exact root of x² − 8x + 5 = 0")
    same(p9_x, 0.682, rel=3e-3, what="PQ9b (sheet 0.682)")
    # substitution into equations not used to find reactions: ΣFy = 0
    # every diagram: closes at the right end, M = 0 at free/pinned ends, dM/dx = V on a fine grid
    ends = {"wq1": (0, 9), "wq2": (3,), "wq3": (0, 6), "p3": (0, p3_x[4]), "p4a": (0, 20), "p4b": (0,), "p5": (0, 9),
            "p6": (0, 9), "p7": (10,)}
    for nm, e in ends.items():
        verify(globals()[nm], e)
    for k in "abcde":
        verify(p1[k][0], (0, 10))
    for k in "abcd":
        verify(p2[k][0], (p2[k][0].L,))
    verify(p2["e"][0])
    for bm in (p9_ab, p9_cd, p9b_ab, p9b_cd):
        verify(bm, (0, bm.L))
    assert abs(10 + 66 + 144 - 160 - 60) < 1e-9


# ======================================================================= figures
def F_wq1():
    f = beam_fig(9, "", sup=[(0, "pin"), (9, "roller")], loads=[(3, "down", "40 kN"), (7, "down", "10 kN"), (9, "right", "25 kN")],
                 udl=[(3, 9, "15 kN/m")], names=[(0, "A"), (3, "B"), (7, "C"), (9, "D")], dims=[0, 3, 7, 9])
    return diagrams(f, wq1, f"Reactions A_y = {n(wq1_Ay,2)} kN, D_y = {n(wq1_Dy,2)} kN. Peak moment {n(wq1_Mmax,1)} kN·m at x = {n(wq1_x0,2)} m.")


def F_wq2():
    f = beam_fig(3, "", fixed=True, loads=[(3, "up", "4 kN")], udl=[(0, 3, "5 kN/m")], names=[(0, "A"), (3, "B")], dims=[0, 3])
    return diagrams(f, wq2, f"Wall reaction {n(wq2_R,0)} kN up and {n(-wq2_M0,1)} kN·m; zero shear at x = {n(wq2_x0,1)} m.", nd=2)


def F_wq3():
    f = beam_fig(6, "", sup=[(0, "pin"), (6, "roller")], cpl=[(2, True, "Mo"), (4, False, "Mo")], dims=[0, 2, 4, 6])
    return diagrams(f, wq3, "With Mo = 80 kN·m: reactions are zero, V = 0 everywhere and M = 80 kN·m between the couples.")


def F_p1(k):
    b, Ra, Rb = p1[k]
    sup = {"a": [(0, "pin"), (10, "roller")], "b": [(0, "pin"), (10, "roller")]}.get(k, [(0, "pin"), (5, "roller")])
    u = {"a": (0, 10), "b": (0, 5), "c": (0, 5), "d": (5, 10), "e": (0, 10)}[k]
    f = beam_fig(10, "", sup=sup, udl=[(u[0], u[1], "10 kN/m")], dims=[0, 5, 10])
    return diagrams(f, b, f"({k}) Reactions {n(Ra,1)} kN and {n(Rb,1)} kN (up positive).")


def F_p2(k):
    beam, R, M0 = p2[k]
    L = beam.L
    u = {"a": (0, 5), "b": (0, 5), "c": (5, 10), "d": (0, 5), "e": (0, 5)}[k]
    loads = [(10, "down", "10 kN")] if k in "de" else []
    cp = [(10, False, "20 kN·m")] if k == "e" else []
    f = beam_fig(L, "", fixed=True, loads=loads, udl=[(u[0], u[1], "10 kN/m")], cpl=cp, dims=[0, 5] if L == 5 else [0, 5, 10])
    return diagrams(f, beam, f"({k}) Wall: {n(R,0)} kN up, M = {n(M0,0)} kN·m.", nd=0)


def F_p3():
    L = p3_x[4]
    f = Fig(0, L, -0.8, 4.9, W=WD, pad=PAD, maxH=250)
    P = [(0, 0), (p3_x[1], 2), (p3_x[2], 2), (p3_x[3], 4), (p3_x[4], 4)]
    f.poly(P)
    f.pin(P[0]).roller(P[3])
    for p, l, dx, dy in zip(P, "ABCDE", (-12, -6, 6, -6, 8), (-12, -14, -14, -16, -14)):
        f.text(p, l, dx=dx, dy=dy)
    f.angle(P[0], 0, 30, r=34, label="30°", lr=50)
    f.dim((p3_x[1], 1.2), (p3_x[2], 1.2), "1.5", off=0).dim((p3_x[3], 4.55), (p3_x[4], 4.55), "1.5", off=0)
    f.dim((L, 0), (L, 2), "2 m", off=-12).dim((L, 2), (L, 4), "2 m", off=-12)
    f.text((0.2, 3.4), "6 kN per m of stair", anchor="start")
    return diagrams(f, p3, f"Horizontal axis = horizontal distance from A. A_y = {n(p3_Ay,2)} kN, D_y = {n(p3_Dy,2)} kN. Vertical shear is plotted.", nd=1)


def F_p4a():
    f = beam_fig(20, "", sup=[(0, "pin"), (10, "roller")], loads=[(15, "down", "20 kN")], udl=[(0, 10, "6 kN/m")],
                 names=[(0, "A"), (10, "B")], dims=[0, 10, 15, 20])
    return diagrams(f, p4a, f"A_y = {n(p4a_Ay,0)} kN, B_y = {n(p4a_By,0)} kN.", label_x=[2, 4, 8], nd=0)  # x = 6 (12 kN·m) is too close to the zero crossing to label cleanly; it is in the Values step


def F_p4b():
    f = beam_fig(16, "", sup=[(0, "pin"), (8, "roller"), (16, "roller")], loads=[(11, "down", "160 kN")], udl=[(0, 8, "20 kN/m")],
                 cpl=[(16, True, "204 kN·m")], names=[(0, "A"), (8, "B"), (16, "C")], dims=[0, 8, 11, 16])
    return diagrams(f, p4b, f"A_y = {n(p4b_Ay,2)} kN, B_y = 180 kN (given), C_y = {n(p4b_Cy,2)} kN.")


def F_p5():
    f = beam_fig(9, "", sup=[(1, "pin"), (6, "roller")], loads=[(0, "down", "10 kN"), (9, "up", "25 kN")], udl=[(1, 5, "40 kN/m")],
                 names=[(1, "B"), (6, "C"), (9, "D")], dims=[0, 1, 5, 6, 9])
    return diagrams(f, p5, f"B_y = {n(p5_By,2)} kN, C_y = {n(p5_Cy,2)} kN.", nd=1)


def F_p6():
    f = beam_fig(9, "", sup=[(1, "pin"), (6, "roller")], loads=[(0, "up", "10 kN")], udl=[(1, 5, "40 kN/m"), (6, 9, "20 kN/m")],
                 names=[(1, "B"), (6, "C"), (9, "D")], dims=[0, 1, 5, 6, 9])
    return diagrams(f, p6, "B_y = 66 kN, C_y = 144 kN (given).", nd=1)


def F_p7():
    f = beam_fig(10, "", sup=[(0, "pin"), (6, "roller")], loads=[(3, "down", "120 kN")], udl=[(6, 10, "10 kN/m")],
                 cpl=[(0, True, "90 kN·m")], names=[(0, "A"), (3, "D"), (6, "B"), (10, "C")], dims=[0, 3, 6, 10])
    return diagrams(f, p7, f"A_y = {n(p7_Ay,2)} kN, B_y = {n(p7_By,2)} kN.", nd=1)


def F_p8():
    f = Fig(0, 2, -0.5, 0.6, W=WD, pad=PAD, maxH=170)
    a = 0.4
    f.line((0, 0), (2, 0)).pin((a, 0)).roller((2 - a, 0)).udl((0, 0.02), (2, 0.02), 0.14, "w per unit length")
    f.dim((0, -0.3), (a, -0.3), "a", off=0).dim((2 - a, -0.3), (2, -0.3), "a", off=0).dim((0, -0.42), (2, -0.42), "2L", off=0)
    return f.svg("Full-length UDL w on a beam of length 2L with symmetric supports a from each end.")


def F_p9(ab, cd, RB, x):
    s_ = 10 - x
    f1 = beam_fig(10, "", sup=[(0, "pin"), (s_, "roller")], udl=[(0, 10, "150 N/m")], names=[(0, "A"), (s_, "B")], dims=[0, s_, 10])
    f2 = beam_fig(8, "", sup=[(0, "roller"), (8, "pin")], loads=[(4, "down", f"{n(RB,0)} N")], names=[(0, "C"), (8, "D")], dims=[0, 4, 8])
    return (diagrams(f1, ab, f"Beam AB with x = {n(x,3)} m: A_y = {n(ab.pts[0][1],1)} N, B = {n(RB,1)} N.", "N", "N·m", 0)
            + diagrams(f2, cd, f"Beam CD carries B's reaction {n(RB,1)} N at mid-span.", "N", "N·m", 0))


# ======================================================================= questions
def tbl(b, nd=1):
    return ", ".join(f"{n(k,2)} m: {n(v,nd)}" for k, v in b)

Q = [
    {"src": "Workshop Q1", "title": "SFD, BMD and internal forces of a loaded beam",
     "text": "Beam ABCD is pinned at A and on a roller at D. AB = 3 m, BC = 4 m, CD = 2 m. Loads: 40 kN down at B, 10 kN down at C, 15 kN/m UDL from B to D, and 25 kN pulling horizontally to the right at D. The sheet gives A_y = 530/9 kN and D_y = 730/9 kN.\n(a) Draw the SFD and BMD to scale with all local maxima and minima, and sketch the deflected shape.\n(b) Find the shear, axial force and bending moment 6 m right of A.\n(c) Write V(x) and M(x) for region BC (3 < x < 7 m) and use them to check (a) and (b).",
     "fig": F_wq1(),
     "steps": [
        ["Reactions (check the given values)", f"ΣM_D = 0: 9A_y − 40 × 6 − 10 × 2 − 15 × 6 × 3 = 0   →   A_y = {n(wq1_Ay,2)} kN\nΣFy: D_y = 40 + 10 + 90 − {n(wq1_Ay,2)} = {n(wq1_Dy,2)} kN\nΣFx: A_x = 25 kN to the left", ["E1", "E2"]],
        ["(a) Shear values", f"0–3 m: V = {n(wq1_Ay,2)}\nAt B: jumps down 40 → {n(wq1.V(3),2)}\nSlope −15 to C: V(7⁻) = {n(wq1.V(7,False),2)}; jumps down 10 → {n(wq1.V(7),2)}\nAt D: {n(wq1.V(9,False),2)} + {n(wq1_Dy,2)} = 0 ✓", ["BM1", "BM2", "V1"]],
        ["(a) Moment values", f"M_B = {n(wq1_Ay,2)} × 3 = {n(wq1.M(3),2)} kN·m\nV = 0 at x = 3 + {n(wq1.V(3),2)}/15 = {n(wq1_x0,3)} m:  M_max = {n(wq1_Mmax,2)} kN·m\nM_C = {n(wq1.M(7),2)} kN·m,  M_D = 0", ["BM1", "V1"]],
        ["(a) Deflected shape", "M ≥ 0 everywhere, so the whole beam sags; no points of inflexion. Largest sag near the peak moment.", []],
        ["(b) Cut at x = 6 m (left part)", f"ΣFx: N − 25 = 0   →   N = {n(wq1_N,0)} kN (tension)\nΣFy: {n(wq1_Ay,2)} − 40 − 15 × 3 − V = 0   →   V = {n(wq1_V6,2)} kN\nΣM_cut: M − {n(wq1_Ay,2)} × 6 + 40 × 3 + 45 × 1.5 = 0   →   M = {n(wq1_M6,2)} kN·m", ["E1", "E2"]],
        ["(c) General expressions in BC", f"V(x) = {n(wq1_Ay,2)} − 40 − 15(x − 3) = {n(wq1_Ay-40,2)} − 15(x − 3)\nM(x) = {n(wq1_Ay,2)}x − 40(x − 3) − 7.5(x − 3)²", ["V1", "E2"]],
        ["(c) Verify", f"V = 0 → x = {n(wq1_x0,3)} m, M = {n(wq1_Mmax,2)} kN·m ✓\nx = 6: V = {n(wq1_V6,2)} kN, M = {n(wq1_M6,2)} kN·m ✓ (same as part b)", ["V1"]],
     ],
     "ans": f"V: {n(wq1_Ay,2)} | {n(wq1.V(3),2)} → {n(wq1.V(7,False),2)} | {n(wq1.V(7),2)} → {n(wq1.V(9,False),2)} kN. M_B = {n(wq1.M(3),1)}, M_max = {n(wq1_Mmax,1)} kN·m at x = {n(wq1_x0,2)} m, M_C = {n(wq1.M(7),1)} kN·m. At x = 6 m: V = {n(wq1_V6,2)} kN, N = 25 kN (tension), M = {n(wq1_M6,2)} kN·m",
     "check": "Reactions match the sheet's given values. The unit files hold no worked solution for this workshop question; the other values are computed here and cross-checked by the part (c) equations."},

    {"src": "Workshop Q2", "title": "Cantilever with a UDL and an upward end load",
     "text": "A 3 m cantilever AB is fixed at A and carries a 5 kN/m UDL along its whole length and a 4 kN upward force at the free end B. Draw the SFD and BMD with all local maxima and minima, sketch the deflected shape and mark any points of inflexion.",
     "fig": F_wq2(),
     "steps": [
        ["Wall reactions", f"ΣFy: R_A + 4 − 15 = 0   →   R_A = {n(wq2_R,0)} kN up\nΣM_A: M_A − 15 × 1.5 + 4 × 3 = 0 → wall moment {n(-wq2_M0,1)} kN·m, so M(0) = {n(wq2_M0,1)} kN·m (hogging)", ["E1", "E2"]],
        ["Shear", f"V(x) = 11 − 5x: {n(wq2.V(0),0)} kN at A, −4 kN at B; zero at x = {n(wq2_x0,1)} m", ["V1"]],
        ["Moment", f"M(x) = −10.5 + 11x − 2.5x²\nM(0) = −10.5;  M({n(wq2_x0,1)}) = {n(wq2_Mpos,2)} kN·m (local max);  M(3) = 0", ["V1", "BM1"]],
        ["Point of inflexion", f"M = 0:  2.5x² − 11x + 10.5 = 0   →   x = {n(wq2_infl[0],2)} m (the other root is the free end)", []],
        ["Deflected shape", "Hogging (curving down from the wall) for 0 < x < 1.4 m, then a gentle sag to the tip; inflexion at 1.4 m.", []],
     ],
     "ans": f"V: 11 kN at A to −4 kN at B (zero at 2.2 m). M: −10.5 kN·m at A, +{n(wq2_Mpos,1)} kN·m at 2.2 m, 0 at B; inflexion at 1.4 m",
     "check": "No worked solution in the unit files; computed here, and the moment diagram closes to zero at the free end."},

    {"src": "Workshop Q3", "title": "Largest pair of couples on a simple beam",
     "text": "A simply supported beam, L = 6 m, carries two couples of size Mo at L/3 and 2L/3: clockwise at L/3 and anticlockwise at 2L/3. It fails when the shear reaches 50 kN or the moment magnitude reaches 80 kN·m. Find the largest Mo and sketch the deflected shape.",
     "fig": F_wq3(),
     "steps": [
        ["Reactions", "The two couples are equal and opposite, so they cancel: ΣM_A = 0 gives B_y = 0, then A_y = 0.", ["E2", "E1"]],
        ["Shear", "No vertical forces at all: V = 0 everywhere, so the 50 kN limit never governs.", ["V1"]],
        ["Moment", "0 for x < 2 m; the clockwise couple makes M jump up by Mo; the anticlockwise couple brings it back down at 4 m.\nSo M = Mo between the couples.", ["BM2"]],
        ["Limit", "Mo = 80 kN·m", []],
        ["Deflected shape", "Outer thirds straight (M = 0); the middle third sags in a circular arc.", []],
     ],
     "ans": "Mo = 80 kN·m (moment governs; shear is zero)",
     "check": "No worked solution in the unit files; computed here only. The couple directions are read from the figure (clockwise at L/3, anticlockwise at 2L/3)."},

    {"src": "Practice Q1", "title": "Five simply supported beams with 10 kN/m",
     "text": "Draw the SFD and BMD and sketch the deflected shape for five 10 m beams carrying 10 kN/m (pin at the left end, roller as stated):\n(a) roller at 10 m, UDL over the whole span; (b) roller at 10 m, UDL on the left 5 m; (c) roller at 5 m, UDL on 0–5 m, unloaded overhang; (d) roller at 5 m, UDL on the 5 m overhang only; (e) roller at 5 m, UDL over all 10 m.",
     "fig": "".join(F_p1(k) for k in "abcde"),
     "steps": [
        ["(a)", f"R = 50 kN each end. M_max = wL²/8 = 10 × 10²/8 = {n(p1_M['a'][0],0)} kN·m at mid-span. Sags throughout.", ["E1", "E2", "BM1"]],
        ["(b)", f"ΣM about right end: R_A = 50 × 7.5/10 = {n(p1['b'][1],1)} kN, R_B = {n(p1['b'][2],1)} kN.\nV = 0 at x = 37.5/10 = 3.75 m: M_max = 37.5 × 3.75 − 5 × 3.75² = {n(p1_M['b'][0],1)} kN·m. Sags throughout.", ["E2", "BM1"]],
        ["(c)", f"Overhang unloaded, so it carries nothing: R = 25 kN each. M_max = 10 × 5²/8 = {n(p1_M['c'][0],2)} kN·m. Span sags, overhang stays straight.", ["E2", "BM1"]],
        ["(d)", f"ΣM_B: 5R_A = −50 × 2.5   →   R_A = {n(p1['d'][1],0)} kN (down), R_B = {n(p1['d'][2],0)} kN.\nM_B = −10 × 5²/2 = {n(p1_M['d'][1],0)} kN·m. M rises linearly from 0 at A; whole beam hogs.", ["E2", "BM1"]],
        ["(e)", f"ΣM_B: 5R_A + 50 × 2.5 − 50 × 2.5 = 0 → R_A = {n(p1['e'][1],0)}, R_B = {n(p1['e'][2],0)} kN.\nIn the span M = −5x² (no sag); M_B = {n(p1_M['e'][1],0)} kN·m. Whole beam hogs.", ["E2", "BM1"]],
     ],
     "ans": f"M_max: (a) {n(p1_M['a'][0],0)}; (b) {n(p1_M['b'][0],1)}; (c) {n(p1_M['c'][0],2)}; (d) {n(p1_M['d'][1],0)}; (e) {n(p1_M['e'][1],0)} kN·m",
     "check": "Matches the sheet (125, 70.3, 31.25, −125, −125 kN·m)."},

    {"src": "Practice Q2", "title": "Five cantilevers",
     "text": "Draw the SFD and BMD and sketch the deflected shape for cantilevers fixed at the left: (a) 5 m with 10 kN/m throughout; (b) 10 m with 10 kN/m on the first 5 m; (c) 10 m with 10 kN/m on the last 5 m; (d) as (b) plus 10 kN down at the tip; (e) as (d) plus a 20 kN·m anticlockwise couple at the tip.",
     "fig": "".join(F_p2(k) for k in "abcde"),
     "steps": [
        ["(a)", f"V = 10(5 − x); M_A = −10 × 5 × 2.5 = {n(p2['a'][2],0)} kN·m", ["E2", "BM1"]],
        ["(b)", f"Same load, same moment at the wall: {n(p2['b'][2],0)} kN·m; the last 5 m carries no V or M (stays straight).", ["E2", "BM1"]],
        ["(c)", f"M_A = −50 × 7.5 = {n(p2['c'][2],0)} kN·m; M is linear from the wall to x = 5 m (−125), then parabolic to 0.", ["E2", "BM1"]],
        ["(d)", f"M_A = −125 − 10 × 10 = {n(p2['d'][2],0)} kN·m; V = 10 kN over the unloaded half.", ["E2", "BM1"]],
        ["(e)", f"The anticlockwise tip couple gives M = +20 kN·m at the tip, so M_A = −225 + 20 = {n(p2['e'][2],0)} kN·m. M crosses zero at x = {n(p2['e'][0].zeros_M()[0],0)} m: hogging near the wall, a short sagging length at the tip.", ["E2", "BM1"]],
        ["Deflected shapes", "(a)–(d) hog over their whole length (curving down from the wall). (e) has an inflexion at 8 m.", []],
     ],
     "ans": f"M at the wall: (a) {n(p2['a'][2],0)}; (b) {n(p2['b'][2],0)}; (c) {n(p2['c'][2],0)}; (d) {n(p2['d'][2],0)}; (e) {n(p2['e'][2],0)} kN·m",
     "check": "Matches the sheet (−125, −125, −375, −225, −205 kN·m). The couple direction in (e) is read from the figure; it is the direction that gives the sheet's −205."},

    {"src": "Practice Q3", "title": "Bending moments in a flight of stairs",
     "text": "A concrete stair ABCDE: AB rises 2 m at 30°, BC is a 1.5 m flat, CD rises 2 m at 30°, DE is a 1.5 m landing cantilevered past the roller at D. A is a pin. The dead load is 6 kN per metre of stair length. Find the bending moments at A, B, C, D and E and the shear force diagram for ABC.",
     "fig": F_p3(),
     "steps": [
        ["Loads per segment", "Sloping lengths 2/sin 30° = 4 m → 24 kN each; flats 1.5 m → 9 kN each. Horizontal runs: 2√3, 1.5, 2√3, 1.5 m.", ["W1"]],
        ["Reactions", f"ΣM_A: (4√3 + 1.5) D_y = 24√3 + 9(2√3 + 0.75) + 24(3√3 + 1.5) + 9(4√3 + 2.25)   →   D_y = {n(p3_Dy,2)} kN\nΣFy: A_y = 66 − {n(p3_Dy,2)} = {n(p3_Ay,2)} kN (A_x = 0)", ["E1", "E2"]],
        ["Moments", f"M_A = 0\nM_B = {n(p3_Ay,2)} × 2√3 − 24√3 = {n(p3_M[1],1)} kN·m\nM_C = {n(p3_Ay,2)} × (2√3 + 1.5) − 24(√3 + 1.5) − 9 × 0.75 = {n(p3_M[2],1)} kN·m\nM_D = −9 × 0.75 = {n(p3_M[3],2)} kN·m;  M_E = 0", ["E2"]],
        ["Shear along ABC (vertical, against horizontal distance)", f"A: {n(p3_Ay,1)};  B: {n(p3.V(p3_x[1]),1)};  C: {n(p3.V(p3_x[2]),1)} kN\nZero shear at x = {n(p3.zeros_V()[0],2)} m on BC (peak moment {n(p3.M(p3.zeros_V()[0]),1)} kN·m)", ["V1", "BM1"]],
        ["Check with E (not used)", f"Moment at E from the left side = {n(p3_M[4],6)} ✓", ["E2"]],
     ],
     "ans": f"D_y = {n(p3_Dy,1)} kN, A_y = {n(p3_Ay,1)} kN; M_A = 0, M_B = {n(p3_M[1],1)}, M_C = {n(p3_M[2],1)}, M_D = {n(p3_M[3],2)}, M_E = 0 kN·m; V on ABC from {n(p3_Ay,1)} to {n(p3.V(p3_x[2]),1)} kN",
     "check": "Matches the sheet (D_y = 38.3 kN, M_D = −6.7 kN·m) and the unit solution (M_B = 54.4, M_C = 53.2 kN·m). The solution also plots vertical shear against horizontal distance."},

    {"src": "Practice Q4a", "title": "Bending moments at 2 m intervals",
     "text": "(The sheet has two questions numbered 4; this is the first.) A 20 m beam is pinned at A (x = 0) and on a roller at B (x = 10 m). It carries 6 kN/m over AB and 20 kN down at x = 15 m; the right 5 m is unloaded. Find M at 2 m intervals and plot the BMD.",
     "fig": F_p4a(),
     "steps": [
        ["Reactions", f"ΣM_A: 10B_y − 60 × 5 − 20 × 15 = 0   →   B_y = {n(p4a_By,0)} kN;   A_y = {n(p4a_Ay,0)} kN", ["E1", "E2"]],
        ["0 ≤ x ≤ 10", "M = 20x − 3x²", ["E2"]],
        ["10 ≤ x ≤ 15 (from the right)", "M = −20(15 − x);  beyond 15 m, M = 0", ["E2"]],
        ["Values", "  ".join(f"M({x}) = {n(v,0)}" for x, v in p4a_M.items()) + " kN·m", []],
     ],
     "ans": "M = 0, 28, 32, 12, −32, −100, −60, −20, 0, 0, 0 kN·m at x = 0, 2 … 20 m",
     "check": "Matches the sheet (B_y = 60 kN, M(6) = 12, M(8) = −32 kN·m)."},

    {"src": "Practice Q4b", "title": "Two-span beam with a measured middle reaction",
     "text": "(The sheet's second question numbered 4.) A 16 m beam is pinned at A, with rollers at B (x = 8 m) and C (x = 16 m). It carries 20 kN/m over AB, 160 kN down at x = 11 m and a 204 kN·m clockwise couple at C. It is statically indeterminate, but scales show B_y = 180 kN. (a) Draw the SFD and BMD. Find M(x) for (b) 0 < x < 8, (c) 8 < x < 11, (d) 11 < x < 16.",
     "fig": F_p4b(),
     "steps": [
        ["Reactions", f"ΣM_C (B_y = 180 known): −16A_y + 160 × 12 − 180 × 8 + 160 × 5 − 204 = 0   →   A_y = {n(p4b_Ay,2)} kN\nΣFy: C_y = 160 + 160 − 180 − {n(p4b_Ay,2)} = {n(p4b_Cy,2)} kN", ["E1", "E2"]],
        ["(b) 0 < x < 8", f"M = {n(p4b_Ay,2)}x − 10x²", ["E2"]],
        ["(c) 8 < x < 11", f"M = {n(p4b_Ay,2)}x − 160(x − 4) + 180(x − 8) = {n(p4b_Ay+20,2)}x − 800", ["E2"]],
        ["(d) 11 < x < 16", f"M = {n(p4b_Ay+20,2)}x − 800 − 160(x − 11) = {n(p4b_Ay-140,2)}x + 960", ["E2"]],
        ["Key values", f"V = 0 at x = {n(p4b.zeros_V()[0],2)} m: M = {n(p4b.M(p4b.zeros_V()[0]),1)} kN·m\nM_B = {n(p4b.M(8),1)},  M(11) = {n(p4b.M(11),1)},  M(16⁻) = {n(p4b.M(16,False),1)} kN·m (the couple closes it to 0)", ["BM1"]],
     ],
     "ans": f"(b) M = {n(p4b_Ay,2)}x − 10x²; (c) M = {n(p4b_Ay+20,2)}x − 800; (d) M = {n(p4b_Ay-140,2)}x + 960 (kN·m, x in m)",
     "check": f"(b) and (d) match the sheet to rounding (A_y = 67.25 kN, which the sheet rounds to 67). The sheet prints (c) as M = 87x − 80; it should be 87x − 800 (at x = 8 m, 87.25 × 8 − 800 = {n(p4b.M(8),0)} kN·m, the same as (b))."},

    {"src": "Practice Q5", "title": "Overhanging beam with a UDL and end loads",
     "text": "Beam ABCD: pin at B, roller at C. A is 1 m left of B and carries 10 kN down. A 40 kN/m UDL runs for 4 m from B; C is 1 m beyond the UDL's end; D is 3 m beyond C and carries 25 kN up. Draw the SFD and BMD, sketch the deflected shape and mark points of inflexion.",
     "fig": F_p5(),
     "steps": [
        ["Reactions", f"ΣM_B: 10 × 1 − 160 × 2 + 5C_y + 25 × 8 = 0   →   C_y = {n(p5_Cy,2)} kN\nΣFy: B_y = 10 + 160 − 25 − {n(p5_Cy,2)} = {n(p5_By,2)} kN", ["E1", "E2"]],
        ["Shear", f"A–B: −10;  B: +{n(p5_By,2)} → {n(p5.V(1),2)};  falls by 40/m to {n(p5.V(5),2)} at 5 m;  C: +{n(p5_Cy,2)} → {n(p5.V(6),2)};  D: −25 + 25 = 0 ✓", ["BM1", "V1"]],
        ["Moment", f"M_B = −10 kN·m;  V = 0 at x = {n(p5_x0,3)} m: M_max = {n(p5_Mmax,2)} kN·m\nM(5) = {n(p5.M(5),1)}, M_C = {n(p5.M(6),1)} kN·m;  M_D = 0", ["BM1", "V1"]],
        ["Inflexion and shape", f"M = 0 at x = {', '.join(n(z,3) for z in p5.zeros_M())} m (on the UDL, just right of B). The beam hogs over AB and the first {n(p5.zeros_M()[0]-1,2)} m past B, then sags all the way to D: M_C = {n(p5.M(6),0)} kN·m is positive because the 25 kN at D pushes the overhang up.", ["BM1"]],
     ],
     "ans": f"M_B = −10 kN·m (max negative), M_max = {n(p5_Mmax,2)} kN·m at x = {n(p5_x0,2)} m; B_y = {n(p5_By,2)} kN, C_y = {n(p5_Cy,2)} kN",
     "check": "Matches the sheet (−10 and 149.61 kN·m)."},

    {"src": "Practice Q6", "title": "Beam with given reactions and two UDLs",
     "text": "Beam ABCD, 9 m long: A (x = 0) has 10 kN acting up; pin B at 1 m (B_y = 66 kN); 40 kN/m from B to x = 5 m; roller C at 6 m (C_y = 144 kN); 20 kN/m from C to D (x = 9 m). (a) Draw the SFD and BMD to scale with all local maxima and minima. (b) Sketch the deflected shape, saying where it sags and hogs, and find the points of inflexion.",
     "fig": F_p6(),
     "steps": [
        ["Check the given reactions", "ΣFy: 10 + 66 + 144 − 160 − 60 = 0 ✓", ["E1"]],
        ["Shear", f"A–B: +10;  B: → {n(p6.V(1),0)};  to 5 m: {n(p6.V(5),0)};  C: {n(p6.V(6,False),0)} → {n(p6.V(6),0)};  D: 0", ["BM1", "V1"]],
        ["Moment", f"M_B = 10 kN·m;  V = 0 at x = {n(p6_x0,2)} m: M_max = {n(p6_Mmax,2)} kN·m\nM(5) = {n(p6.M(5),0)},  M_C = −20 × 3 × 1.5 = {n(p6_MC,0)} kN·m", ["BM1", "V1"]],
        ["Points of inflexion", f"M = 0 at x = {', '.join(n(z,3) for z in p6_infl)} m", ["E2"]],
        ["Deflected shape", f"Sagging from A to x = {n(p6_infl[0],2)} m, hogging from there over C to D (the cantilever droops).", []],
     ],
     "ans": f"M_max = {n(p6_Mmax,1)} kN·m at x = {n(p6_x0,2)} m; M_C = {n(p6_MC,0)} kN·m; inflexion at x = {n(p6_infl[0],2)} m",
     "check": f"Matches the sheet's values (82.2 and −90 kN·m). The sheet labels −90 kN·m as the moment 'at A', but A is a free end (M_A = 0); −90 kN·m occurs at support C."},

    {"src": "Practice Q7", "title": "Beam with an end couple and an overhang",
     "text": "Beam ABC: pin A, roller B 6 m right of A, overhang BC = 4 m. A 90 kN·m clockwise couple acts at A, 120 kN down at D (3 m from A), and 10 kN/m along BC. Draw the SFD and BMD to scale with all local maxima and minima, and sketch the deflected shape with any points of inflexion.",
     "fig": F_p7(),
     "steps": [
        ["Reactions", f"ΣM_A: −90 − 120 × 3 + 6B_y − 40 × 8 = 0   →   B_y = {n(p7_By,2)} kN\nΣFy: A_y = 160 − {n(p7_By,2)} = {n(p7_Ay,2)} kN", ["E1", "E2"]],
        ["Shear", f"A–D: {n(p7_Ay,2)};  D–B: {n(p7.V(3),2)};  B: → {n(p7.V(6),2)};  falls to 0 at C", ["BM1"]],
        ["Moment", f"M(0⁺) = +90 (clockwise couple)\nM_D = 90 + {n(p7_Ay,2)} × 3 = {n(p7_MD,2)} kN·m\nM_B = −10 × 4 × 2 = {n(p7.M(6),0)} kN·m;  M_C = 0", ["BM1", "E2"]],
        ["Inflexion", f"M = 0 between D and B at x = {n(p7_infl[0],3)} m", []],
        ["Deflected shape", f"Sags from A to {n(p7_infl[0],2)} m, then hogs over B; the overhang droops.", []],
     ],
     "ans": f"B_y = {n(p7_By,2)} kN; M_D = {n(p7_MD,2)} kN·m, M_B = {n(p7.M(6),0)} kN·m; inflexion at x = {n(p7_infl[0],2)} m",
     "check": "Matches the sheet (B_y = 128.33 kN, M_D = 184.98 kN·m)."},

    {"src": "Practice Q8", "title": "Best support positions for a UDL",
     "text": "A beam of length 2L carries a UDL w over its whole length on two supports placed symmetrically, each a from an end. Show that the largest bending moment is as small as possible when a = (√2 − 1)L.",
     "fig": F_p8(),
     "steps": [
        ["Reactions", "Symmetry: each support carries half the load, wL.", ["E1"]],
        ["Moment at a support", "Overhang of length a: M_s = −wa²/2 (hogging)", ["E2"]],
        ["Moment at mid-span", "Left half, cut at the centre: M_m = wL(L − a) − wL × L/2 = wL²/2 − wLa", ["E2"]],
        ["Minimise the larger one", "Moving the supports inward raises |M_s| and lowers M_m, so the optimum is |M_s| = M_m:\nwa²/2 = wL²/2 − wLa   →   a² + 2La − L² = 0", []],
        ["Solve", f"a = −L + √(2L²) = (√2 − 1)L ≈ 0.414L  (numeric check: {n(p8_a,4)}L)", []],
        ["Result", f"M_max = w a²/2 = (3 − 2√2)wL²/2 ≈ {n((3-2*sqrt(2))/2,4)} wL²", []],
     ],
     "ans": "a = (√2 − 1)L ≈ 0.414L, giving M_max ≈ 0.0858 wL² at the supports and at mid-span",
     "check": "Matches the sheet's stated result."},

    {"src": "Practice Q9", "title": "Compound beam: choosing the overhang",
     "text": "Beam AB (10 m, 150 N/m over its full length) is pinned at A and rests on beam CD at point B, which is x from AB's right end. Beam CD is 8 m long, supported at C and D, with B at its mid-point. (a) Draw the SFD and BMD for both beams when x = 1.5 m. (b) Find x so that the maximum moments in both beams are equal.",
     "fig": F_p9(p9_ab, p9_cd, p9_RB, 1.5),
     "steps": [
        ["(a) Beam AB, x = 1.5 m", f"Span 8.5 m. ΣM_A: 8.5R_B = 1500 × 5   →   R_B = {n(p9_RB,1)} N;  R_A = {n(p9_RA,1)} N", ["E1", "E2"]],
        ["(a) AB moments", f"V = 0 at x = {n(p9_RA/150,3)} m: M_max = {n(max(p9_ab.extreme_M()),0)} N·m\nAt B: M = −150 × 1.5²/2 = {n(p9_ab.M(8.5),1)} N·m", ["BM1"]],
        ["(a) Beam CD", f"Point load {n(p9_RB,1)} N at mid-span: reactions {n(p9_RB/2,1)} N, M_max = PL/4 = {n(p9_RB*2,0)} N·m", ["E2"]],
        ["(b) Set up", "For overhang x: span s = 10 − x, R_B = 7500/s, R_A = 1500 − R_B.\nAB: M_max = R_A²/300 (sag) — larger than the overhang moment 75x² here.\nCD: M_max = 2R_B", ["E2"]],
        ["(b) Solve", f"(1500 − 7500/s)²/300 = 15 000/s, solved numerically: x = {n(p9_x,3)} m (both ≈ {n(max(p9b_cd.extreme_M()),0)} N·m)", []],
     ],
     "ans": f"(a) AB: M_max = {n(max(p9_ab.extreme_M()),0)} N·m; CD: {n(p9_RB*2,0)} N·m. (b) x = {n(p9_x,3)} m",
     "check": f"Part (a) matches the sheet (1272 N·m). Part (b): the unit solution reaches x² − 8x + 5 = 0, whose root is x = 4 − √11 = {n(4-sqrt(11),4)} m; the sheet prints 0.682 m, a small rounding slip (0.683 m)."},
]
