"""Week 10: Frames and machines I. Agent C."""
from common import *
from svg import Fig, diagram_pair
from c_helpers import mom, rel, unit, bars, pins

F = [
    ["FM1", "Two-force member", "A member loaded only by pins at its two ends carries equal and opposite forces along the line joining the pins (straight: pure axial tension or compression)",
     "10.1 Introduction to Frame & Machines.pdf: Two-force Members (slides 5–6); W10 sheet Key point 6a(i)", 10],
    ["FM2", "Action and reaction at a pin", "The force a pin applies to one member is equal and opposite to the force it applies to the other. Draw one FBD per member plus the whole frame (N members: N + 1 FBDs, 3 equations each)",
     "10.1 Introduction to Frame & Machines.pdf: Analysing Frames (slide 9); W10 sheet Key point 6a(ii)", 10],
    ["FM3", "Lever mechanical advantage", "MA = F_out / F_in = L_input arm / L_output arm   (from ΣM = 0 about the fulcrum: F_in L_in = F_out L_out)",
     "10.5 Levers.pdf: Mechanical advantage (slide 7); W10 sheet Key point 4", 10],
    ["FM4", "Force from a pressure", "F = p A   (1 MPa × 1 mm² = 1 N)",
     "Standard result, not on the formula sheet (needed for W10 Workshop Q2)", 10],
]

# ======================================================================= numbers
# ---- Workshop Q1: two-member A-frame
w1A, w1C, w1B = (0, 0), (5, 6), (8, 2)
w1P1, w1F1 = (2.5, 3), (50, 0)     # 50 kN to the right at mid-height of AC
w1P2, w1F2 = (6.5, 4), (-40, 0)    # 40 kN to the left at mid-height of CB
# unknowns Bx, By.  Whole frame ΣM_A = 0 ; member CB ΣM_C = 0
w1Bx, w1By = solve(
    [[-2, 8], [-rel(w1B, w1C)[1], rel(w1B, w1C)[0]]],
    [-(mom(w1P1, w1F1) + mom(w1P2, w1F2)), -mom(rel(w1P2, w1C), w1F2)])
w1Ax = -(w1Bx + w1F1[0] + w1F2[0])
w1Ay = -w1By
w1Cx, w1Cy = -(w1Bx + w1F2[0]), -w1By          # force of AC on CB at C
w1Mmid = mom(rel(w1A, w1P1), (w1Ax, w1Ay))     # moment at the load point of AC from the A side
w1LAC = sqrt(61)
w1ang = atan(6 / 5)

# ---- Workshop Q2: jaws of life
w2p, w2Ar = 3.5, 13e3                  # MPa, mm²
w2P = w2p * w2Ar                       # N
w2FL = w2P / 2                         # each link (horizontal, compression)
w2R = w2FL * 100 / 450
w2MA = w2R / w2P
w2ratio = 100 / 450

# ---- Workshop Q3: cantilever + link + overhanging beam
w3w1, w3w2 = 5.0, 4.0
w3Ay, w3MA = w3w1 * 3, w3w1 * 3 * 1.5
w3D = w3w2 * 3 * 1.5 / 1.5             # ΣM_E on CDE (C force is zero)
w3E = w3w2 * 3 - w3D
w3MD = -w3w2 * 1.5 ** 2 / 2


def w3_VM():
    xs, V, M = [], [], []
    for i in range(13):
        x = 3 * i / 12
        xs.append(x); V.append(w3Ay - w3w1 * x); M.append(-w3w1 * (3 - x) ** 2 / 2)
    for x in (5.0,):
        xs.append(x); V.append(0); M.append(0)
    for i in range(1, 7):
        x = 5 + 1.5 * i / 6
        xs.append(x); V.append(-w3w2 * (x - 5)); M.append(-w3w2 * (x - 5) ** 2 / 2)
    for i in range(0, 7):
        x = 6.5 + 1.5 * i / 6
        xs.append(x); V.append(w3w2 * (8 - x)); M.append(-w3w2 * (8 - x) ** 2 / 2)
    return xs, V, M

# ---- Practice Q1: beam with internal pin D
q1_E = 25 * 1.0 / 0.5                  # DEF: ΣM_D
q1_Dup = q1_E - 25                     # force of DEF on ABCD at D (up +)  (= 25)
q1_W = 10 * 2.5                        # UDL resultant at 1.25 m from A
q1_C = (q1_W * (1.25 - 0.5) - q1_Dup * (3.9 - 0.5)) / 2.0   # ΣM_B on ABCD
q1_B = q1_W - q1_Dup - q1_C

# ---- Practice Q2: four supports, pins at C and E
q2_CE_C = 30 * 1.5 / 2.8               # drop-in span CE: upward reaction at C
q2_CE_E = 30 * 1.3 / 2.8
q2_W = 5 * 3.5
q2_F = (q2_CE_E * 4.3 + q2_W * 1.75) / 3.5     # E-F-G: ΣM_G
q2_G = q2_CE_E + q2_W - q2_F
q2_A = (20 * 2 - q2_CE_C * 1.3) / 4            # A-B-C: ΣM_B
q2_B = 20 + q2_CE_C - q2_A

# ---- Practice Q3: frame with roller E
q3_A, q3_B, q3_C, q3_D, q3_E, q3_F = (0, 0), (0, 0.3), (0, 0.6), (1.2, 0.9), (1.2, 0.6), (1.2, 0)
q3_u = unit(q3_C, q3_D)                # C→D
q3_LCD = sqrt(1.2 ** 2 + 0.3 ** 2)
# ABC: ΣM_A = 0 with the CD force T·u (tension +) at C and 200 N at B
q3_T = -mom(q3_B, (200, 0)) / mom(q3_C, q3_u)
q3_FD = (-q3_T * q3_u[0], -q3_T * q3_u[1])       # force of CD on DEF at D
q3_Ex = -mom(rel(q3_D, q3_F), q3_FD) / mom(rel(q3_E, q3_F), (1, 0))
q3_Fx, q3_Fy = -(q3_FD[0] + q3_Ex), -q3_FD[1]
q3_Ax, q3_Ay = -(200 + q3_T * q3_u[0]), -q3_T * q3_u[1]

# ---- Practice Q4 (= W11 Practice Q1): wall bracket with strut BD
q4_W = 500 * g
q4_By = q4_W * 10 / 4                  # member CBA, ΣM_A
q4_Bx = -4 * q4_By / 3                 # member BD, ΣM_D  (force on CBA at B)
q4_FBD = sqrt(q4_Bx ** 2 + q4_By ** 2)
q4_Ax, q4_Ay = -q4_Bx, q4_W - q4_By

# ---- Practice Q5: two-member semicircular arch
q5_r = 1.5
q5_P1, q5_F1 = (-1.0, sqrt(1.5 ** 2 - 1.0)), (0, -2)
q5_P2, q5_F2 = (sqrt(1.5 ** 2 - 1.0), 1.0), (1.5, 0)
q5_A, q5_B, q5_C = (-1.5, 0), (0, 1.5), (1.5, 0)
q5_Cy = -(mom(rel(q5_P1, q5_A), q5_F1) + mom(rel(q5_P2, q5_A), q5_F2)) / 3.0
q5_Ay = 2 - q5_Cy
q5_Cx = -(mom(rel(q5_C, q5_B), (0, q5_Cy)) + mom(rel(q5_P2, q5_B), q5_F2)) / mom(rel(q5_C, q5_B), (1, 0))
q5_Ax = -(q5_Cx + 1.5)
q5_Bx, q5_By = -(q5_Cx + 1.5), -q5_Cy      # force of AB on BC at B

# ---- Practice Q6: three-pin arch under self-weight
q6_W = 100 * 25 * g / 1000             # kN
q6_h = q6_W / 2
# AB: 10By - 8Bx - 5h = 0 ; BC: 10By + 8Bx + 5h = 0  (B force on AB)
q6_Bx, q6_By = solve([[-8, 10], [8, 10]], [5 * q6_h, -5 * q6_h])
q6_Ax, q6_Ay = -q6_Bx, q6_h - q6_By
q6_Cx, q6_Cy = q6_Bx, q6_h + q6_By
q6_sheet_W = 25.0                      # solution's 2500 kg = 25 kN

# ---- Practice Q7: slip-joint pliers
q7_F = 100 * 270 / 60
q7_Ax = -q7_F * sin(45)
q7_Ay = 100 + q7_F * cos(45)
q7_A = sqrt(q7_Ax ** 2 + q7_Ay ** 2)

# ---- Practice Q8: pliers in symbols (checked with sample numbers)
def q8(P, a, b):
    Q = P * a / b
    return Q, 0.0, P + Q, a / b

# ---- Practice Q9: pliers on a pipe
q9_D = 25 * 9 / 1.25
q9_Ax = -q9_D * sin(38)
q9_Ay = 25 + q9_D * cos(38)
q9_A = sqrt(q9_Ax ** 2 + q9_Ay ** 2)
q9_alpha = atan(q9_Ay / -q9_Ax)
q9_MA = q9_D / 25

# ---- Practice Q10: pipe cutter
q10_th = math.degrees(math.asin(10 / 17))
q10_N = 80 / (2 * cos(q10_th))

# ---- Practice Q11: three-member frame A-B-C-D
q11_u = (0.6, 0.8)                     # AB direction (3, 4)/5
q11_F = (8 * 6 + 20 * 3) / (9 * 0.8)   # BC: ΣM_C, AB force (compression)
q11_Bx, q11_By = q11_F * 0.6, q11_F * 0.8
q11_Cy = 28 - q11_By                   # on BC
q11_Cx = -q11_Bx
q11_Dx, q11_Dy = q11_Cx, q11_Cy        # CD receives (−Cx, −Cy) at C → D = (Cx, Cy)
q11_MD = -mom((0, 4), (-q11_Cx, -q11_Cy))
q11_M8 = q11_By * 3
q11_M20 = q11_By * 6 - 8 * 3

# ---- Practice Q12: hauler
q12_Wc, q12_Wt = 4000 * g / 1000, 6000 * g / 1000
q12_A = q12_Wc * 3.4 / 2.4
q12_Fy = q12_Wc - q12_A                # force of trailer on cab at F (up +)
q12_Ft = -q12_Fy                       # force of cab on trailer (up +)
q12_B = (q12_Wt * 1.5 - q12_Ft * 4.1) / 2.1    # trailer ΣM_C
q12_C = q12_Wt - q12_Ft - q12_B


def check():
    # WQ1
    assert abs(mom(rel(w1C, w1A), (-w1Cx, -w1Cy)) + mom(w1P1, w1F1)) < 1e-9   # AC: ΣM_A (not used)
    same(abs(w1Mmid), 75.0, what="W10 WQ1 Mmax")
    same(abs(w1Mmid), w1F1[0] * sin(w1ang) * w1LAC / 4, what="WQ1 PL/4 check")
    same(w1Bx, 83.75 / 4.75, what="Bx")
    # WQ2
    same(w2P, 45500, what="piston force")
    same(w2R, 5055.556, rel=1e-6, what="R")
    assert abs(mom((25, -100), (-w2FL, -w2R)) + mom((475, -6.25), (0, w2R))) < 1e-6   # ΣM_B on jaw
    # WQ3
    same(w3D, 12, what="D"); assert abs(w3E) < 1e-12
    xs, V, M = w3_VM()
    same(min(M), -22.5, what="M_A")
    # PQ1
    same(q1_E, 50, what="PQ1 E"); same(q1_C, -33.125, what="PQ1 C"); same(q1_B, 33.125, what="PQ1 B")
    assert abs(q1_B * 0.5 + q1_C * 2.5 + q1_Dup * 3.9 - q1_W * 1.25) < 1e-9          # ABCD ΣM_A (not used)
    # PQ2
    same(q2_A, 4.78, rel=1e-3, what="PQ2 A"); same(q2_F, 25.86, rel=1e-3, what="PQ2 F")
    assert abs(q2_A + q2_B + q2_F + q2_G - (20 + 30 + q2_W)) < 1e-9                   # whole frame ΣFy
    assert abs(q2_B * 4 + q2_F * 8.9 + q2_G * 12.4 - 20 * 2 - 30 * 6.6 - q2_W * 10.65) < 1e-9  # whole ΣM_A
    # PQ3
    same(abs(q3_Ex), 150, what="PQ3 E")
    assert q3_T < 0
    assert abs(q3_Ax + q3_Fx + 200 + q3_Ex) < 1e-9                                     # whole ΣFx
    assert abs(mom(q3_B, (200, 0)) + mom(q3_E, (q3_Ex, 0)) + mom(q3_F, (q3_Fx, q3_Fy))) < 1e-9  # whole ΣM_A
    # PQ4
    same(abs(q4_Bx), 16333.3, rel=1e-5, what="PQ4 Bx"); same(q4_By, 12250, what="PQ4 By")
    assert abs(mom((-10, 3), (0, -q4_W)) + mom((0, 3), (q4_Ax, q4_Ay))) < 1e-6  # whole ΣM_D
    # PQ5
    same(q5_Ax, -0.1667, rel=1e-3, what="Ax"); same(q5_Ay, 1.1667, rel=1e-4, what="Ay")
    same(q5_Cx, -1.3333, rel=1e-4, what="Cx"); same(q5_Cy, 0.8333, rel=1e-4, what="Cy")
    assert abs(mom(rel(q5_A, q5_B), (q5_Ax, q5_Ay)) + mom(rel(q5_P1, q5_B), q5_F1)
               + mom((0, 0), (-q5_Bx, -q5_By))) < 1e-9                               # AB ΣM_B (not used)
    # PQ6
    same(q6_Bx, -q6_h * 5 / 8, what="Bx"); assert abs(q6_By) < 1e-12
    same(q6_sheet_W / 2 * 5 / 8, 7.8125, what="sheet Bx (g≈10)")
    assert not close(abs(q6_Bx), 7.81, rel=1e-2)
    # PQ7
    same(abs(q7_Ax), 318.198, rel=1e-6); same(q7_Ay, 418.1981, rel=1e-6); same(q7_A, 525.49, rel=1e-5)
    # PQ8
    Q, Ax, Ay, MA = q8(10, 5, 2)
    assert abs(10 * 5 - Q * 2) < 1e-12 and abs(Ay - 10 * (1 + 5 / 2)) < 1e-12 and MA == 2.5
    # PQ9 (solution scan: D = 180 N, A = 200 N, alpha 56.4°, MA 7.2; sheet line prints W11 PQ9's 562.5 N, 11.25)
    same(q9_D, 180); same(q9_MA, 7.2); same(abs(q9_Ax), 110.8, rel=1e-3); same(q9_Ay, 166.8, rel=1e-3)
    same(q9_A, 200.3, rel=1e-3); same(q9_alpha, 56.4, rel=1e-3)
    # PQ10
    same(q10_N, 49.4627, rel=1e-6)
    assert abs(80 - 2 * q10_N * cos(q10_th)) < 1e-9
    # PQ11
    same(q11_Bx, 9); same(q11_By, 12); same(q11_Dy, 16); same(q11_Dx, -9); same(q11_MD, 36)
    same(q11_M8, 36); same(q11_M20, 48)
    assert abs(q11_Bx + q11_Dx) < 1e-9 and abs(q11_By + q11_Dy - 28) < 1e-9          # whole frame ΣF
    assert abs(mom((12, 0), (q11_Dx, q11_Dy)) + q11_MD - 8 * 6 - 20 * 9) < 1e-9        # whole ΣM_A
    # PQ12
    same(q12_A, 55.5333, rel=1e-5); same(q12_B, 10.1111, rel=1e-5)
    same(q12_C, 32.3556, rel=1e-5)
    assert not close(q12_C, 23.3556, rel=1e-2)                                         # sheet typo
    assert abs(q12_A + q12_B + q12_C - q12_Wc - q12_Wt) < 1e-9                          # whole ΣFy (not used)


# ======================================================================= figures
def fig_wq1():
    f = Fig(-1.6, 10.2, -1.4, 6.9, maxH=310)
    A, C, B = w1A, w1C, w1B
    f.dash((5, 6), (5, -0.9))
    bars(f, [A, C, B])
    f.pin(A).pin(B).hinge(C)
    f.arrow((0.5, 3), w1P1, "50 kN", dy=-10)
    f.arrow((8.6, 4), w1P2, "40 kN", dy=-10)
    f.text(A, "A", dx=-14, dy=-6).text(B, "B", dx=14, dy=-6).text(C, "C", dx=12, dy=-10)
    f.dim((0, -1.0), (5, -1.0), "5 m", off=0, dy=18).dim((5, -1.0), (8, -1.0), "3 m", off=0, dy=18)
    f.dim((-1.0, 0), (-1.0, 3), "3 m", off=0).dim((-1.0, 3), (-1.0, 6), "3 m", off=0)
    f.dim((9.4, 6), (9.4, 4), "2 m", off=0).dim((9.4, 4), (9.4, 2), "2 m", off=0)
    return f.svg("A-frame: pins at A and B, hinge C at the apex. 50 kN acts right at mid-height of AC, 40 kN acts left at mid-height of CB.")


def fig_wq2():
    f = Fig(-150, 620, -195, 175, W=420, maxH=330)
    f.rect((-120, -55), (-20, 55)).text((-70, 0), "P")
    f.line((-20, 0), (0, 0), "sup").line((0, -25), (0, 25), "sup")
    for s in (1, -1):
        Bp, Cp, T = (50, 25 * s), (75, 125 * s), (525, 31.25 * s)
        bars(f, [(0, 25 * s), Bp], [Bp, Cp, T])
        pins(f, (0, 25 * s), Bp)
        f.pin(Cp, down=(s < 0))
        f.arrow(T, (525, T[1] + 75 * s), "R", dx=14)
    f.text((0, -25), "A", dx=-10, dy=14).text((50, -25), "B", dx=10, dy=14).text((75, -125), "C", dx=-16, dy=-4)
    f.dim((0, -160), (50, -160), "50", off=0, dy=18).dim((50, -185), (75, -185), "25", off=0, dy=18)
    f.dim((75, -160), (525, -160), "450", off=0, dy=18)
    f.dim((-140, -125), (-140, -25), "100", off=0).dim((-140, -25), (-140, 25), "50", off=0)
    f.dim((545, 0), (545, -31.25), "31.25", off=0, dx=6)
    return f.svg("Jaws-of-life schematic (mm). Piston P drives pins A; horizontal links AB push the jaws at B; each jaw pivots on the housing at C; the tips exert R on the wreckage.")


def beam_fig_w3():
    f = Fig(0, 8, -1.3, 1.5, W=340, pad=34, maxH=200)
    f.line((0, 0), (8, 0))
    f.wall((0, 0), "left")
    f.hinge((3, 0)).hinge((5, 0)).roller((6.5, 0)).roller((8, 0))
    f.udl((0, 0), (3, 0), 0.6, "5 kN/m").udl((5, 0), (8, 0), 0.6, "4 kN/m")
    for x, l in ((0, "A"), (3, "B"), (5, "C")):
        f.text((x, 0), l, dx=(8 if x == 0 else -9), dy=12)
    f.text((6.5, 0), "D", dx=-14, dy=10).text((8, 0), "E", dx=14, dy=10)
    for a, b, l in ((0, 3, "3.0"), (3, 5, "2.0"), (5, 6.5, "1.5"), (6.5, 8, "1.5")):
        f.dim((a, -1.05), (b, -1.05), l, off=0, dy=18)
    return f.svg("Cantilever AB fixed at A, link BC between hinges, beam CDE on rollers D and E (dimensions in m).")


def fig_wq3():
    xs, V, M = w3_VM()
    return diagram_pair(
        beam_fig_w3(), xs, V, M, 8,
        "Shear (up on the left face +) and bending moment (sagging +, drawn above the axis). The whole moment diagram is hogging: −22.5 kN·m at A, zero along BC, −4.5 kN·m over D.",
        vlabels=[(0, 15, "15", 14, 30), (6.5, -6, "−6", -14, 12), (6.5, 6, "6", 12, -2)],
        mlabels=[(0, -22.5, "−22.5", 24, 4), (6.5, -4.5, "−4.5", 0, 14)])


def fig_p1():
    f = Fig(-0.3, 5.2, -1.2, 1.7, W=480, maxH=260)
    f.line((0, 0), (4.9, 0))
    f.pin((0.5, 0)).roller((2.5, 0)).hinge((3.9, 0)).roller((4.4, 0))
    f.udl((0, 0), (2.5, 0), 0.5, "10 kN/m")
    f.arrow((4.9, 1.1), (4.9, 0), "25 kN", dx=-26, dy=-12)
    for x, l, dx, dy in ((0, "A", -12, 0), (0.5, "B", 0, 32), (2.5, "C", 0, 32), (3.9, "D", 0, -14), (4.4, "E", 0, 32), (4.9, "F", 12, -10)):
        f.text((x, 0), l, dx=dx, dy=dy)
    xs = [0, 0.5, 2.5, 3.9, 4.4, 4.9]
    labs = ["0.5", "2", "1.4", "0.5", "0.5"]
    for i in range(5):
        f.dim((xs[i], -1.0), (xs[i + 1], -1.0), labs[i], off=0, dy=18)
    return f.svg("Beam with internal pin D: pin B, rollers C and E, UDL from A to C, 25 kN at the free end F (dimensions in m).")


def fig_p2():
    f = Fig(-0.4, 12.8, -1.4, 1.9, W=560, maxH=260)
    f.line((0, 0), (12.4, 0))
    f.pin((0, 0)).roller((4, 0)).hinge((5.3, 0)).hinge((8.1, 0)).roller((8.9, 0)).roller((12.4, 0))
    f.arrow((2, 1.2), (2, 0), "20 kN", dx=-26, dy=-10).arrow((6.6, 1.2), (6.6, 0), "30 kN", dx=-26, dy=-10)
    f.udl((8.9, 0), (12.4, 0), 0.6, "5 kN/m")
    for x, l in ((0, "A"), (4, "B"), (8.9, "F"), (12.4, "G")):
        f.text((x, 0), l, dy=32)
    f.text((5.3, 0), "C", dy=-14).text((8.1, 0), "E", dy=-14)
    f.text((6.6, 0), "D", dx=10, dy=-10)
    xs = [0, 2, 4, 5.3, 6.6, 8.1, 8.9, 12.4]
    labs = ["2", "2", "1.3", "1.3", "1.5", "0.8", "3.5"]
    for i in range(7):
        f.dim((xs[i], -1.1), (xs[i + 1], -1.1), labs[i], off=0, dy=18)
    return f.svg("Beam on four supports (pin A, rollers B, F and G) with internal pins C and E. The end roller is unlabelled on the sheet and is called G here. Dimensions in m.")


def fig_p3():
    f = Fig(-0.75, 1.7, -0.25, 1.05, maxH=270)
    A, B, C, D, E, Fp = q3_A, q3_B, q3_C, q3_D, q3_E, q3_F
    bars(f, [A, C, D, Fp])
    f.pin(A).pin(Fp).hinge(C).hinge(D)
    f.circle((1.235, 0.6), 0.035).wall((1.27, 0.6), "right", h=40)
    f.node(B).arrow((-0.33, 0.3), B, "200 N", dx=-14, dy=-10)
    f.text(A, "A", dx=12, dy=-6).text(B, "B", dx=10).text(C, "C", dx=-10, dy=-8).text(D, "D", dy=-14)
    f.text(E, "E", dx=-12, dy=-8).text(Fp, "F", dx=-12, dy=-6)
    f.dim((0, -0.18), (1.2, -0.18), "1.2 m", off=0, dy=18)
    f.dim((-0.6, 0), (-0.6, 0.3), "0.3 m", off=0, dx=-12).dim((-0.6, 0.3), (-0.6, 0.6), "0.3 m", off=0, dx=-12)
    f.dim((1.5, 0.9), (1.5, 0.6), "0.3 m", off=0, dx=16).dim((1.5, 0.6), (1.5, 0), "0.6 m", off=0, dx=16)
    return f.svg("Frame: column ABC pinned at A, two-force link CD, column DEF pinned at F and bearing on a smooth wall at roller E. 200 N acts right at B.")


def fig_p4(caption=None):
    f = Fig(-10.8, 1.6, -4.4, 1.3, maxH=230)
    C, B, A, D = (-10, 0), (-4, 0), (0, 0), (0, -3)
    bars(f, [C, A], [B, D])
    f.hinge(C).hinge(B).hinge(A).hinge(D)
    f.wall((0.3, -1.5), "right", h=140)
    f.line(A, (0.3, 0), "sup").line(D, (0.3, -3), "sup")
    f.line(C, (-10, -1.0), "sup").block((-10, -1.6), 2.1, 1.1, "500 kg")  # wide enough for its label
    f.text(C, "C", dx=-4, dy=-14).text(B, "B", dy=-14).text(A, "A", dx=-4, dy=-14).text(D, "D", dx=-12, dy=8)
    f.dim((-10, 0.9), (-4, 0.9), "6 m", off=0).dim((-4, 0.9), (0, 0.9), "4 m", off=0)
    f.dim((1.2, 0), (1.2, -3), "3 m", off=0, dx=6)
    return f.svg(caption or "Beam CBA pinned to the wall at A; strut BD pinned to the wall at D; 500 kg hangs from C.")


def arc_pts(cx, cy, a, b, t0, t1, n=24):
    return [(cx + a * cos(t0 + (t1 - t0) * i / n), cy + b * sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]


def fig_p5():
    f = Fig(-2.1, 2.6, -0.7, 2.0, maxH=250)
    f.poly(arc_pts(0, 0, 1.5, 1.5, 180, 90), "mem").poly(arc_pts(0, 0, 1.5, 1.5, 90, 0), "mem")
    f.pin(q5_A).pin(q5_C).hinge(q5_B)
    f.dash((0, 0), (0, 1.5)).dash((0, 0), q5_P1).dash((-1.5, 0), (1.5, 0))
    f.arrow((q5_P1[0], q5_P1[1] + 0.75), q5_P1, "2 kN", dx=-22, dy=-8)
    f.arrow((q5_P2[0] - 0.0, q5_P2[1]), (q5_P2[0] + 0.75, q5_P2[1]), None)
    f.text((q5_P2[0] + 0.75, q5_P2[1]), "1.5 kN", dx=4, dy=-12, anchor="start")
    f.text(q5_A, "A", dx=-14, dy=-8).text(q5_C, "C", dx=14, dy=-8).text(q5_B, "B", dy=-14)
    f.text((-0.5, 0.56), "1.5 m", dx=18)
    f.dim((-1.5, -0.45), (-1.0, -0.45), "0.5 m", off=0, dy=18)
    f.dim((2.2, 0), (2.2, 1.0), "1 m", off=0, dx=30)
    return f.svg("Semicircular two-member arch, radius 1.5 m, pins at A and C and hinge B at the crown. 2 kN acts down 0.5 m in from A; 1.5 kN acts right on BC, 1 m above the supports.")


def fig_p6():
    f = Fig(-12.5, 14.5, -2.8, 11.2, maxH=260)
    f.poly(arc_pts(0, 0, 10, 8, 180, 90), "mem").poly(arc_pts(0, 0, 10, 8, 90, 0), "mem")
    f.pin((-10, 0)).pin((10, 0)).hinge((0, 8))
    for x in (-5, 5):
        y = 8 * sqrt(1 - (x / 10) ** 2)
        f.arrow((x, y + 2.4), (x, y)).text((x, y + 2.4), "W/2", dy=-10)
    f.text((-10, 0), "A", dx=-14, dy=-8).text((10, 0), "C", dx=14, dy=-8).text((0, 8), "B", dy=-14)
    f.dim((-10, -2.2), (10, -2.2), "20 m", off=0, dy=18)
    f.dim((12.6, 0), (12.6, 8), "8 m", off=0, dx=28)
    f.dim((-10, 2.0), (-5, 2.0), "5 m", off=0)
    return f.svg("Three-pin arch, 20 m span and 8 m rise. Each half weighs W/2, acting 5 m in from its support.")


def fig_p7():
    f = Fig(-80, 330, -105, 62, W=520, maxH=300)
    A = (0, 0)
    O = (-60 * cos(45), -60 * sin(45))
    bars(f, [O, A, (290, 18)], [(-50, -20), A, (290, -55)])
    f.circle(O, 8, "blk").hinge(A)
    f.arrow((270, 58), (270, 16), "100 N", dx=34)
    f.arrow((270, -95), (270, -52), "100 N", dx=34)
    f.dash(A, (0, 45)).dash((270, 16), (270, 45))
    f.dim((0, 45), (270, 45), "270 mm", off=0)
    f.dim(A, O, "60 mm", off=-16, dx=36, dy=14)
    f.arrow((O[0] - 28 * cos(45), O[1] + 28 * sin(45)), O, "F", dx=-12, dy=14)
    f.text(A, "A", dx=14, dy=-14)
    return f.svg("Slip-joint pliers (schematic). The grip of 100 N acts 270 mm from pin A; the jaw meets the nut 60 mm from A along a line at 45°, and the jaw force F is at right angles to that line.")


def fig_p8():
    f = Fig(-6.2, 3.4, -2.2, 2.0, maxH=200)
    A = (0, 0)
    bars(f, [(-5.5, 0.9), A, (2.2, -0.15)], [(-5.5, -0.9), A, (2.2, 0.15)])
    f.hinge(A).text(A, "A", dy=-14)
    f.arrow((-5.5, 1.9), (-5.5, 0.9), "P", dx=-12).arrow((-5.5, -1.9), (-5.5, -0.9), "P", dx=-12)
    f.arrow((2, 1.2), (2, 0.15), "Q", dx=12).arrow((2, -1.2), (2, -0.15), "Q", dx=12)
    f.dim((-5.5, -1.7), (0, -1.7), "a", off=0, dy=18).dim((0, -1.7), (2, -1.7), "b", off=0, dy=18)
    return f.svg("Pliers: grip forces P act at distance a from pin A; the jaws squeeze the object with forces Q at distance b on the other side of A.")


def fig_p9():
    f = Fig(-2.6, 10.6, -2.7, 2.0, W=520, maxH=290)
    A = (0, 0)
    D = (-1.25 * cos(38), -1.25 * sin(38))
    bars(f, [D, A, (9.6, 0.6)], [(-1.2, 0.2), A, (9.6, -1.2)])
    f.circle((D[0] - 0.4, D[1] + 0.25), 0.45).hinge(A)
    f.arrow((9, 1.8), (9, 0.55), "25 N", dx=26).arrow((9, -2.6), (9, -1.15), "25 N", dx=-28)
    f.dash(A, (0, 1.3)).dash((9, 0.6), (9, 1.3))
    f.dim((0, 1.3), (9, 1.3), "9 cm", off=0)
    f.dim(D, A, "1.25 cm", off=-16, dx=26, dy=6)
    f.dash(A, (-1.6, 0)).angle(A, 180, 218, r=34, label="38°", lr=48, dx=-8)
    f.text(A, "A", dx=6, dy=-12).text(D, "D", dx=-6, dy=14)
    f.text((9.6, 0.6), "B", dx=10).text((9.6, -1.2), "C", dx=10)
    return f.svg("Pliers on a pipe (schematic): 25 N grip forces at B and C, 9 cm from pin A; jaw contact D is 1.25 cm from A on a line 38° below the horizontal, so the jaw force is 38° from the vertical.")


def fig_p10():
    f = Fig(-30, 34, -22, 22, maxH=230)
    f.circle((0, 0), 10, "pul").circle((0, 0), 8.5, "pul")
    Bc, Cc, Ac = (sqrt(17 ** 2 - 100), -10), (sqrt(17 ** 2 - 100), 10), (-17, 0)
    for c in (Ac, Bc, Cc):
        f.circle(c, 7, "blk").node(c, r=2)
    f.dash((0, 0), Bc).dash((0, 0), Cc).dash((-26, 0), (30, 0))
    f.arrow((-30, 0), (-24.5, 0)).text((-30, 0), "80 N", dy=-12)
    f.text(Ac, "A", dy=16).text(Bc, "B", dx=12, dy=8).text(Cc, "C", dx=12, dy=-8).text((0, 0), "P", dx=10, dy=-4)
    f.dim((31, 10), (31, 0), "10 mm", off=0, dx=10).dim((31, 0), (31, -10), "10 mm", off=0, dx=10)
    f.angle((0, 0), -30.5, 0, r=40, label="θ", lr=50)
    return f.svg("Pipe P (radius 10 mm) clamped by three 7 mm wheels: A on the left pushes with 80 N; B and C are 10 mm below and above the centre line. Centre-to-centre distance 17 mm.")


def fig_p11():
    f = Fig(-1.2, 13.2, -1.4, 5.6, maxH=230)
    A, B, C, D = (0, 0), (3, 4), (12, 4), (12, 0)
    bars(f, [A, B, C, D])
    f.pin(A).hinge(B).hinge(C)
    f.ground((11.3, 0), (12.7, 0))
    f.arrow((6, 5.4), (6, 4.05), "8 kN", dx=-20).arrow((9, 5.4), (9, 4.05), "20 kN", dx=-24)
    f.text(A, "A", dx=16, dy=-2).text(B, "B", dx=-10, dy=-10).text(C, "C", dx=12, dy=-10).text(D, "D", dx=12, dy=-10)
    for i in range(4):
        f.dim((3 * i, -1.0), (3 * i + 3, -1.0), "3 m", off=0, dy=18)
    f.dim((-1.0, 0), (-1.0, 4), "4 m", off=0, dx=-8)
    return f.svg("Three-member frame: link AB pinned at A, beam BC, column CD fixed at D. 8 kN and 20 kN act 3 m and 6 m from B.")


def fig_p12():
    f = Fig(-1.0, 8.6, -1.2, 4.4, maxH=240)
    f.ground((-1.0, 0), (8.6, 0))
    f.rect((-0.8, 0.9), (3.1, 2.4)).rect((3.6, 1.1), (8.4, 3.0))
    f.line((3.1, 1.0), (3.6, 1.0), "mem")
    for x in (1, 5.4, 7.5):
        f.circle((x, 0.55), 0.55, "pul")
    f.hinge((3.4, 1.0))
    f.arrow((0, 3.7), (0, 1.5)).arrow((6.0, 4.0), (6.0, 1.9))
    f.text((0, 3.7), "W_cab", dy=-10).text((6.0, 4.0), "W_trailer", dy=-10)
    f.text((3.4, 1.0), "F", dy=-14).text((0, 1.5), "D", dx=10, dy=6).text((6.0, 1.9), "E", dx=10, dy=6)
    for x, l in ((1, "A"), (5.4, "B"), (7.5, "C")):
        f.text((x, 0), l, dy=16)
    xs, labs = [0, 1, 3.4, 5.4, 6.0, 7.5], ["1", "2.4", "2", "0.6", "1.5"]
    for i in range(5):
        f.dim((xs[i], -0.8), (xs[i + 1], -0.8), labs[i], off=0, dy=(18 if i != 3 else 31))
    return f.svg("Hauler: cab (weight at D) on wheel A, pinned at F to the trailer (weight at E) on wheels B and C. Dimensions in m.")


# ======================================================================= questions
Q = [
    {"src": "Workshop Q1", "title": "A-frame: reactions, pin C and the largest moment in AC",
     "text": "Member AC runs from pin support A up to hinge C, 5 m right and 6 m up. Member CB runs from C down to pin support B, 3 m further right and 4 m below C (B is 2 m above A). A 50 kN horizontal force pushes right on AC at mid-height (3 m above A); a 40 kN horizontal force pushes left on CB at its mid-height (2 m above B). (a) Find the reactions at A and B and the pin force at C. (b) Find the magnitude of the largest bending moment in AC.",
     "fig": fig_wq1(),
     "steps": [
        ["Objective and free-body diagrams", "Neither member is a two-force member (each carries a load between its pins), so each pin has two unknown components: Ax, Ay, Bx, By, Cx, Cy.\nFBDs: whole frame (A, B, both loads); member CB (C, B, 40 kN); member AC (A, C, 50 kN). On AC the pin force at C is equal and opposite to the one on CB.", ["FM2", "RB3"]],
        ["Assumptions", "Weightless members, frictionless pins, static equilibrium. Coordinates in m with A at the origin; counter-clockwise moments positive.", ["E1", "E2"]],
        ["Whole frame, ΣM_A = 0", f"B is at (8, 2): 8By − 2Bx\n50 kN at height 3: −3 × 50 = −150\n40 kN (to the left) at height 4: +4 × 40 = +160\n8By − 2Bx + 10 = 0", ["E2", "RB1"]],
        ["Member CB, ΣM_C = 0", f"B relative to C is (3, −4): 3By + 4Bx\n40 kN at (1.5, −2) relative to C: −(−2)(−40) = −80\n3By + 4Bx − 80 = 0", ["E2", "RB1"]],
        ["Solve the pair", f"From the first: By = (2Bx − 10)/8. Substitute:\n4.75 Bx = 83.75   →   Bx = {n(w1Bx,3)} kN,   By = {n(w1By,3)} kN", []],
        ["Whole frame, forces", f"ΣFx: Ax + {n(w1Bx,3)} + 50 − 40 = 0   →   Ax = {n(w1Ax,3)} kN (acts to the left)\nΣFy: Ay + {n(w1By,3)} = 0   →   Ay = {n(w1Ay,3)} kN (acts down)", ["E1"]],
        ["Pin C (on member CB)", f"ΣFx: Cx + {n(w1Bx,3)} − 40 = 0   →   Cx = {n(w1Cx,3)} kN\nΣFy: Cy + {n(w1By,3)} = 0   →   Cy = {n(w1Cy,3)} kN\nOn AC the same pin pushes with ({n(-w1Cx,3)}, {n(-w1Cy,3)}) kN.", ["E1", "FM2"]],
        ["Back-substitute into AC (equation not used)", f"ΣM_A on AC: C force at (5, 6): 5 × {n(-w1Cy,3)} − 6 × ({n(-w1Cx,3)}) = {n(mom(w1C,(-w1Cx,-w1Cy)),2)}\n50 kN: −3 × 50 = −150\nSum = {n(mom(w1C,(-w1Cx,-w1Cy)) - 150,6)} ✓", ["E2"]],
        ["(b) Moment along AC", f"Bending moment is zero at the pins A and C and changes only where the 50 kN acts, so the peak is at the load point (2.5, 3).\nTake the A-side: M = (−2.5)(Ay) − (−3)(Ax) = (−2.5)({n(w1Ay,3)}) + 3({n(w1Ax,3)}) = {n(w1Mmid,2)} kN·m", ["RB1"]],
        ["Sanity check", f"Only the part of the 50 kN at right angles to AC bends it: 50 sin {n(w1ang,2)}° = {n(50*sin(w1ang),2)} kN at mid-length of a {n(w1LAC,3)} m member, so M = PL/4 = {n(50*sin(w1ang)*w1LAC/4,2)} kN·m ✓", []],
     ],
     "ans": f"Ax = {n(w1Ax,2)} kN, Ay = {n(w1Ay,2)} kN; Bx = {n(w1Bx,2)} kN, By = {n(w1By,2)} kN; pin C on CB: Cx = {n(w1Cx,2)} kN, Cy = {n(w1Cy,2)} kN; |M|max in AC = {n(abs(w1Mmid),1)} kN·m",
     "check": "The workshop sheet prints no answers and there is no W10 workshop deck in the unit files, so this is checked by back-substitution into member AC's moment equation and the PL/4 cross-check."},

    {"src": "Workshop Q2", "title": "Jaws-of-life: tip force and mechanical advantage",
     "text": "A hydraulic pressure of 3.5 MPa acts on piston P (area 13 × 10³ mm²). The piston force is shared equally by link AB and its mirror-image link; both links are horizontal in this position. Each link pushes its jaw at B, 25 mm from the centre line. Each jaw pivots on the housing at C, 100 mm further from the centre line than B and 25 mm to the right of B. The jaw tips are 450 mm to the right of C. (a) Find the vertical force R that each jaw tip exerts on the wreckage. (b) Find the mechanical advantage. Use the problem-solving procedure.",
     "fig": fig_wq2(),
     "steps": [
        ["Establish objectives and constraints", "Find R at the tips for the given pressure, then MA = output force / input force.", ["P1"]],
        ["Boundaries and assumptions", "Static equilibrium (slow motion), weightless frictionless parts, links AB horizontal so they are two-force members carrying purely horizontal forces. The device is symmetric, so study the lower jaw.", ["FM1", "E1"]],
        ["Model: piston force", f"P = pA = 3.5 N/mm² × 13 000 mm² = {n(w2P,0)} N\nEach link carries P/2 = {n(w2FL,0)} N (compression, pushing B to the right)", ["FM4"]],
        ["Free-body diagram of the lower jaw", "Forces: link force at B, 22 750 N to the right; pivot reaction (Cx, Cy) at C; tip reaction R from the wreckage, vertical, 450 mm right of C.\nB is 100 mm above C (25 mm from the centre line versus 125 mm).", ["FM2"]],
        ["Analysis: ΣM_C = 0", f"Link force: arm 100 mm, clockwise: −{n(w2FL,0)} × 100\nTip force R: arm 450 mm, counter-clockwise: +450 R\nR = {n(w2FL,0)} × 100 / 450 = {n(w2R,1)} N", ["E2", "RB1"]],
        ["Pivot reaction", f"ΣFx: {n(w2FL,0)} + Cx = 0 → Cx = {n(-w2FL,0)} N;   ΣFy: R + Cy = 0 → Cy = {n(-w2R,1)} N", ["E1"]],
        ["Back-substitute (ΣM_B = 0, not used)", f"C relative to B is (25, −100) mm, tip is (475, −6.25) mm:\n25(−{n(w2R,1)}) − (−100)(−{n(w2FL,0)}) + 475({n(w2R,1)}) = {n(mom((25,-100),(-w2FL,-w2R)) + mom((475,-6.25),(0,w2R)),6)} ✓", ["E2"]],
        ["(b) Mechanical advantage", f"Input: piston force P = {n(w2P,0)} N. Output: the jaw force pair R = {n(w2R,1)} N.\nMA = R / P = {n(w2MA,3)}\n(Per jaw the lever ratio is 100/450 = {n(w2ratio,3)} with input P/2.)", ["P1", "FM3"]],
        ["Is the behaviour and value satisfactory?", "MA < 1: the device trades force for movement. The tips travel 4.5 times further than pin B, which is what a spreader needs to open wreckage wide; R of about 5 kN per tip is a sensible prying force.", []],
     ],
     "ans": f"(a) R = {n(w2R,0)} N ≈ {n(w2R/1000,2)} kN at each tip;  (b) MA = R/P = {n(w2MA,3)} (lever ratio per jaw 100/450 = {n(w2ratio,3)})",
     "check": "The sheet prints no answer and no workshop working is in the unit files; checked by back-substitution. MA depends on what you call the input: R/P with the whole piston force (as here) or R/(P/2) = 0.222 per jaw."},

    {"src": "Workshop Q3", "title": "Cantilever, link and overhanging beam: reactions and BMD",
     "text": "AB is a 3 m cantilever fixed at A carrying 5 kN/m. A 2 m member BC joins hinges B and C. CDE is a 3 m beam with a roller at D (1.5 m from C) and a roller at the end E, carrying 4 kN/m over its full length. (a) Find the reactions and the internal pin forces. (b) Draw the bending moment diagram. (c) Sketch the deflected shape. (The sheet asks for supports A, D and F; the figure labels the end support E.)",
     "fig": fig_wq3(),
     "steps": [
        ["Free-body diagrams", "Three members: AB (fixed end A: Ax, Ay, M_A; pin B), BC (pins B and C, no load), CDE (pin C, rollers D and E).", ["RB3", "FM2"]],
        ["Member BC first", "BC is pinned at both ends and carries no load: a two-force member, so its force acts along BC (horizontal).\nCDE sits on rollers, which give no horizontal force, so ΣFx on CDE makes that force zero. BC carries nothing: B = C = 0.", ["FM1", "E1"]],
        ["Member CDE", f"Load 4 × 3 = {n(w3w2*3,0)} kN at the mid-point, which is exactly over D.\nΣM_E: −D × 1.5 + 12 × 1.5 = 0 → D = {n(w3D,0)} kN\nΣFy: D + E − 12 = 0 → E = {n(w3E,0)} kN", ["E2", "RB2", "E1"]],
        ["Member AB", f"Load 5 × 3 = 15 kN at 1.5 m.\nAy = {n(w3Ay,0)} kN, Ax = 0, M_A = 15 × 1.5 = {n(w3MA,1)} kN·m (counter-clockwise on the beam)", ["E1", "E2", "RB2"]],
        ["Back-substitute (whole system ΣM_A)", f"−15 × 1.5 − 12 × 6.5 + D × 6.5 + E × 8 + M_A = −22.5 − 78 + 78 + 0 + 22.5 = 0 ✓", ["E2"]],
        ["(b) Bending moments", f"AB: M = −2.5(3 − x)², −22.5 kN·m at A, 0 at B.\nBC: zero (no force).\nCD: M = −2(x − 5)², {n(w3MD,1)} kN·m at D. DE: mirror image, back to 0 at E.\nEverything is hogging (tension on top).", ["V1"]],
        ["(c) Deflected shape", "AB curves down to a drooping tip at B. BC is a rigid unloaded link and simply tilts between B and C. CDE is hogged throughout: the overhang C droops below D, and between the two rollers the beam bows upward slightly (zero deflection at D and E with hogging curvature between them).", []],
     ],
     "ans": f"A: Ax = 0, Ay = {n(w3Ay,0)} kN, M_A = {n(w3MA,1)} kN·m; pins B and C carry 0; D = {n(w3D,0)} kN, E = {n(w3E,0)} kN. BMD all hogging: −22.5 at A, 0 on BC, −4.5 kN·m at D.",
     "check": "No answers printed on the sheet. The sheet text names supports A, D and F but the figure's end support is E; E is used here. Checked by whole-system moment back-substitution."},

    {"src": "Practice Q1", "title": "Beam with an internal pin",
     "text": "A beam runs A–B–C–D–E–F with B 0.5 m from the free end A, C 2 m further, internal pin D 1.4 m beyond C, E 0.5 m beyond D and the free end F 0.5 m beyond E. B is a pin support, C and E are rollers. A 10 kN/m load covers A to C and 25 kN acts down at F. Find all support reactions.",
     "fig": fig_p1(),
     "steps": [
        ["Split at the pin", "Pin D transmits force but no moment. FBD 1: DEF (pin D, roller E, 25 kN). FBD 2: ABCD (pin B, roller C, UDL, pin force at D equal and opposite to FBD 1's).", ["FM2"]],
        ["DEF, ΣM_D = 0", f"E × 0.5 − 25 × 1.0 = 0   →   E = {n(q1_E,0)} kN", ["E2"]],
        ["DEF, ΣFy = 0", f"D + 50 − 25 = 0 → D = −25 kN on DEF (down), so on ABCD the pin pushes up with {n(q1_Dup,0)} kN.", ["E1", "FM2"]],
        ["ABCD, ΣM_B = 0", f"UDL 10 × 2.5 = {n(q1_W,0)} kN at 0.75 m right of B; pin force 25 kN up at 3.4 m right of B.\n2C + 25 × 3.4 − 25 × 0.75 = 0   →   C = {n(q1_C,3)} kN", ["E2", "RB2"]],
        ["ABCD, ΣFy = 0", f"B + C + 25 − 25 = 0   →   B = {n(q1_B,3)} kN", ["E1"]],
        ["Back-substitute (ABCD ΣM_A, not used)", f"0.5B + 2.5C + 3.9 × 25 − 1.25 × 25 = {n(q1_B*0.5 + q1_C*2.5 + q1_Dup*3.9 - q1_W*1.25,6)} ✓", ["E2"]],
     ],
     "ans": f"By = {n(q1_B,3)} kN, Cy = {n(q1_C,3)} kN (acts down), Ey = {n(q1_E,0)} kN",
     "check": "Matches the sheet (Ey = 50 kN, Cy = −33.125 kN, By = 33.125 kN)."},

    {"src": "Practice Q2", "title": "Beam on four supports with two internal pins",
     "text": "A beam rests on a pin at A and rollers at B, F and the far end (called G here). From A: 20 kN at 2 m, B at 4 m, internal pin C at 5.3 m, 30 kN at 6.6 m (point D), internal pin E at 8.1 m, F at 8.9 m and G at 12.4 m. A 5 kN/m load covers F to G. Find all reactions.",
     "fig": fig_p2(),
     "steps": [
        ["Split into three FBDs", "ABC (pin A, roller B, pin C), CDE (pins C and E only: a drop-in span), EFG (pin E, rollers F and G). Each pin force is equal and opposite on the two parts it joins.", ["FM2"]],
        ["Drop-in span CDE", f"30 kN is 1.3 m from C and 1.5 m from E (span 2.8 m).\nΣM_E: C = 30 × 1.5 / 2.8 = {n(q2_CE_C,3)} kN up;   ΣM_C: E = 30 × 1.3 / 2.8 = {n(q2_CE_E,3)} kN up", ["E2"]],
        ["EFG, ΣM_G = 0", f"Pin E pushes down {n(q2_CE_E,3)} kN at 4.3 m from G; UDL {n(q2_W,1)} kN at 1.75 m from G.\n3.5 F = {n(q2_CE_E,3)} × 4.3 + {n(q2_W,1)} × 1.75   →   F = {n(q2_F,2)} kN", ["E2", "RB2"]],
        ["EFG, ΣFy = 0", f"G = {n(q2_CE_E,3)} + {n(q2_W,1)} − {n(q2_F,3)} = {n(q2_G,2)} kN", ["E1"]],
        ["ABC, ΣM_B = 0", f"Pin C pushes down {n(q2_CE_C,3)} kN, 1.3 m right of B.\n−4A + 20 × 2 − {n(q2_CE_C,3)} × 1.3 = 0   →   A = {n(q2_A,2)} kN", ["E2"]],
        ["ABC, ΣFy = 0", f"B = 20 + {n(q2_CE_C,3)} − {n(q2_A,3)} = {n(q2_B,2)} kN", ["E1"]],
        ["Back-substitute (whole beam)", f"ΣFy: {n(q2_A,3)} + {n(q2_B,3)} + {n(q2_F,3)} + {n(q2_G,3)} = {n(q2_A+q2_B+q2_F+q2_G,3)} = 20 + 30 + 17.5 ✓\nΣM_A: also zero (checked in code).", ["E1", "E2"]],
     ],
     "ans": f"Ay = {n(q2_A,2)} kN, By = {n(q2_B,2)} kN, Fy = {n(q2_F,2)} kN, Gy = {n(q2_G,2)} kN (pin forces: C = {n(q2_CE_C,2)} kN, E = {n(q2_CE_E,2)} kN)",
     "check": "Matches the sheet (Ay = 4.78 kN, Fy = 25.86 kN). The sheet does not label the end roller; it is called G here."},

    {"src": "Practice Q3", "title": "Force on roller E",
     "text": "Column ABC is pinned to the ground at A and is 0.6 m tall; a 200 N force pushes right at B, 0.3 m above A. Link CD runs from C to D, which is 1.2 m to the right and 0.9 m above the ground. Column DEF is pinned at F (directly below D) and bears against a smooth vertical wall through roller E, 0.3 m below D. Find the magnitude of the force on roller E.",
     "fig": fig_p3(),
     "steps": [
        ["Two-force member first", f"CD has pins at both ends and no load, so its force acts along CD: direction (1.2, 0.3)/{n(q3_LCD,4)}. Call it T (tension +).", ["FM1"]],
        ["Column ABC, ΣM_A = 0", f"200 N at height 0.3: −0.3 × 200 = −60 N·m\nT at C (height 0.6): −0.6 × T × 1.2/{n(q3_LCD,4)}\nT = {n(q3_T,2)} N (compression)", ["E2", "RB1"]],
        ["Force of CD on column DEF", f"Compression pushes D away from C: ({n(q3_FD[0],1)}, {n(q3_FD[1],1)}) N", ["FM2"]],
        ["Column DEF, ΣM_F = 0", f"D is 0.9 m above F: −0.9 × {n(q3_FD[0],1)} = {n(-0.9*q3_FD[0],1)} N·m\nRoller E (horizontal force Ex) 0.6 m above F: −0.6 Ex\nEx = {n(q3_Ex,1)} N (the wall pushes left)", ["E2", "RB3"]],
        ["Back-substitute (whole frame ΣM_A)", f"Reactions: F = ({n(q3_Fx,1)}, {n(q3_Fy,1)}) N. 200 N, E and F about A sum to {n(mom(q3_B,(200,0)) + mom(q3_E,(q3_Ex,0)) + mom(q3_F,(q3_Fx,q3_Fy)),6)} ✓", ["E2"]],
     ],
     "ans": f"|E| = {n(abs(q3_Ex),0)} N (horizontal, wall pushing left); CD is in compression, {n(-q3_T,1)} N",
     "check": "Matches the sheet (|Ex| = 150 N)."},

    {"src": "Practice Q4", "title": "Pin force at B two ways",
     "text": "Beam CBA is horizontal, pinned to a wall at A. B is 4 m from A and C is 6 m beyond B; a 500 kg mass hangs from C. Strut BD is pinned to the wall at D, 3 m below A. Find the pin force at B (a) by finding its components directly, without using the fact that BD is a two-force member, and (b) by using that fact. Use g = 9.8 m/s².",
     "fig": fig_p4(),
     "steps": [
        ["Load", f"W = 500 × 9.8 = {n(q4_W,0)} N", ["W1"]],
        ["(a) Beam CBA, ΣM_A = 0", f"Pin force on the beam at B: (Bx, By). Bx passes through A's line so it has no moment.\n10 × {n(q4_W,0)} − 4 By = 0   →   By = {n(q4_By,1)} N", ["E2"]],
        ["(a) Strut BD, ΣM_D = 0", f"BD receives (−Bx, −By) at B, which is 4 m left and 3 m above D:\n(−4)(−By) − 3(−Bx) = 0   →   Bx = −4By/3 = {n(q4_Bx,1)} N", ["E2", "FM2"]],
        ["(b) Using the two-force member", f"BD's force lies along DB: direction (−4, 3)/5. ΣM_A on CBA: 4 × F × 3/5 = 10 × {n(q4_W,0)}\nF = {n(q4_FBD,1)} N (compression); components 0.8F = {n(0.8*q4_FBD,1)} N, 0.6F = {n(0.6*q4_FBD,1)} N", ["FM1", "E2"]],
        ["Back-substitute", f"A: Ax = {n(q4_Ax,1)} N, Ay = {n(q4_Ay,1)} N. Whole frame ΣM_D: W and the A reaction give zero (checked in code) ✓", ["E1", "E2"]],
     ],
     "ans": f"|Bx| = {n(abs(q4_Bx),1)} N, |By| = {n(q4_By,0)} N, |F_B| = {n(q4_FBD,1)} N along DB (BD in compression)",
     "check": "Matches the sheet (|Bx| = 16 333.3 N, |By| = 12 250 N). Week 11 Practice Q1 is the same question."},

    {"src": "Practice Q5", "title": "Two-member semicircular arch",
     "text": "A semicircular arch of radius 1.5 m is made of two quarter-circle members pinned together at the crown B and pinned to supports at A and C. A 2 kN downward load acts on AB at a point 0.5 m horizontally from A. A 1.5 kN horizontal force acts to the right on BC at a point 1 m above the supports. Find the horizontal and vertical pin force components at A and C.",
     "fig": fig_p5(),
     "steps": [
        ["FBDs", "Both members are loaded between their pins, so neither is a two-force member. Unknowns Ax, Ay, Cx, Cy and the pin force at B. Coordinates from the arch centre; CCW positive.", ["FM2"]],
        ["Whole arch, ΣM_A = 0", f"3 Cy − 2 × 0.5 − 1.5 × 1 = 0   →   Cy = {n(q5_Cy,4)} kN", ["E2"]],
        ["Whole arch, ΣFy = 0", f"Ay = 2 − {n(q5_Cy,4)} = {n(q5_Ay,4)} kN", ["E1"]],
        ["Member BC, ΣM_B = 0", f"C is (1.5, −1.5) from B: 1.5 Cy + 1.5 Cx\n1.5 kN acts at (√5/2, −0.5) from B: −(−0.5)(1.5) = +0.75\n1.5 × {n(q5_Cy,4)} + 1.5 Cx + 0.75 = 0   →   Cx = {n(q5_Cx,4)} kN", ["E2", "RB1"]],
        ["Whole arch, ΣFx = 0", f"Ax + Cx + 1.5 = 0   →   Ax = {n(q5_Ax,4)} kN", ["E1"]],
        ["Back-substitute (member AB, ΣM_B)", f"Pin B on AB = ({n(-q5_Bx,4)}, {n(-q5_By,4)}) kN acts at B itself. A and the 2 kN load about B: {n(mom(rel(q5_A,q5_B),(q5_Ax,q5_Ay)) + mom(rel(q5_P1,q5_B),q5_F1),6)} ✓", ["E2"]],
     ],
     "ans": f"Ax = {n(q5_Ax,4)} kN, Ay = {n(q5_Ay,4)} kN, Cx = {n(q5_Cx,4)} kN, Cy = {n(q5_Cy,4)} kN (negative x = to the left)",
     "check": "Matches the sheet (Ax = −0.1667, Ay = 1.1667, Cx = −1.3333, Cy = 0.8333 kN)."},

    {"src": "Practice Q6", "title": "Three-pin arch under its own weight",
     "text": "A three-pin arch (pins A and C at the supports, B at the crown) spans 20 m with an 8 m rise. It is a rolled steel beam of 100 kg/m, 25 m long measured along the arch. Each half's centroid is 5 m horizontally from its support. Find the reactions at A and C and the pin force at B due to self-weight. Use g = 9.8 m/s².",
     "fig": fig_p6(),
     "steps": [
        ["Weight", f"W = 100 × 25 × 9.8 = {n(q6_W*1000,0)} N = {n(q6_W,2)} kN; each half {n(q6_h,3)} kN, 5 m in from its support.", ["W1"]],
        ["Whole arch", f"Symmetric: Ay = Cy = {n(q6_h,3)} kN. ΣFx gives Ax = −Cx but not their size (4 unknowns, 3 equations), so use pin B.", ["E1", "E2"]],
        ["Half AB, ΣM_A = 0", "B force on AB (Bx, By) at (10, 8): 10By − 8Bx; weight: −5 × W/2\n10By − 8Bx − 5(W/2) = 0", ["E2", "FM2"]],
        ["Half BC, ΣM_C = 0", "BC receives (−Bx, −By) at (−10, 8) from C; weight at −5: +5(W/2)\n10By + 8Bx + 5(W/2) = 0", ["E2"]],
        ["Solve", f"Adding: By = {n(q6_By+0,3)} kN. Then Bx = −5(W/2)/8 = {n(q6_Bx,3)} kN (on AB, to the left: the halves push on each other).", []],
        ["Supports", f"AB: Ax = {n(q6_Ax,3)} kN (inward), Ay = {n(q6_Ay,3)} kN;   C: Cx = {n(q6_Cx,3)} kN, Cy = {n(q6_Cy,3)} kN", ["E1"]],
        ["Back-substitute (whole arch ΣM_A)", f"20 Cy − {n(q6_h,3)} × 5 − {n(q6_h,3)} × 15 = {n(20*q6_Cy - q6_h*20,6)} ✓", ["E2"]],
     ],
     "ans": f"Ay = Cy = {n(q6_h,2)} kN; Ax = {n(q6_Ax,2)} kN (right), Cx = {n(q6_Cx,2)} kN (left); at B: |Bx| = {n(abs(q6_Bx),2)} kN, By = 0",
     "check": f"Differs from the sheet: the sheet gives Cy = 12.5 kN and |Bx| = 7.81 kN because the solution takes 2500 kg as 25 kN (g ≈ 10). With g = 9.8 the values are {n(q6_h,2)} kN and {n(abs(q6_Bx),2)} kN. The method is identical."},

    {"src": "Practice Q7", "title": "Pin force in slip-joint pliers",
     "text": "Slip-joint pliers are squeezed with 100 N on each handle, 270 mm horizontally from pin A. The jaw grips the nut 60 mm from A along a line at 45° to the horizontal, and the jaw force is at right angles to that line. Find the magnitude of the force on pin A.",
     "fig": fig_p7(),
     "steps": [
        ["FBD of the upper handle", "Forces: 100 N down at the grip; jaw force F at right angles to the 60 mm line (so its arm about A is 60 mm), acting down-right at 45°; pin force (Ax, Ay).", ["FM2"]],
        ["ΣM_A = 0", f"F × 60 − 100 × 270 = 0   →   F = {n(q7_F,0)} N", ["E2", "FM3"]],
        ["ΣFx = 0", f"F sin 45° + Ax = 0   →   Ax = {n(q7_Ax,3)} N", ["E1", "R1"]],
        ["ΣFy = 0", f"−F cos 45° + Ay − 100 = 0   →   Ay = {n(q7_Ay,4)} N", ["E1", "R1"]],
        ["Magnitude", f"|A| = √({n(q7_Ax,3)}² + {n(q7_Ay,3)}²) = {n(q7_A,2)} N", ["R2"]],
     ],
     "ans": f"|A| = {n(q7_A,2)} N (|Ax| = {n(abs(q7_Ax),3)} N, Ay = {n(q7_Ay,4)} N)",
     "check": "Matches the sheet."},

    {"src": "Practice Q8", "title": "Pliers in symbols",
     "text": "Pliers grip an object with forces Q when the handles are squeezed with forces P. P acts a from pin A and Q acts b from A on the other side. In terms of P, a and b find (a) Q, (b) the force at pin A and (c) the mechanical advantage.",
     "fig": fig_p8(),
     "steps": [
        ["FBD of one piece", "Handle force P (down) at distance a on one side of A, object reaction Q (down on this piece) at distance b on the other side, pin force (Ax, Ay). No horizontal loads.", ["FM2"]],
        ["(a) ΣM_A = 0", "P a − Q b = 0   →   Q = P a / b", ["E2", "FM3"]],
        ["(b) Pin A", "ΣFx: Ax = 0\nΣFy: Ay − P − Q = 0   →   Ay = P + Q = P(1 + a/b)", ["E1"]],
        ["(c) Mechanical advantage", "MA = Q / P = a / b (input arm over output arm: a first-class lever).", ["FM3"]],
        ["Example numbers", f"P = 10 N, a = 5 cm, b = 2 cm: Q = {n(q8(10,5,2)[0],0)} N, Ay = {n(q8(10,5,2)[2],0)} N, MA = {n(q8(10,5,2)[3],1)}", []],
     ],
     "ans": "Q = P a/b;  Ax = 0, Ay = P(1 + a/b);  MA = a/b",
     "check": "Matches the sheet. The solution scan adds examples a = 5, b = 2 cm (MA 2.5) and a = 10, b = 2 cm (MA 5)."},

    {"src": "Practice Q9", "title": "Pliers on a pipe: jaw force and pin reaction",
     "text": "Forces of 25 N squeeze the handles of pliers, 9 cm horizontally from pin A. One jaw touches the pipe at D, 1.25 cm from A, and the jaw force there acts at 38° from the vertical, at right angles to AD. Find the force on the pipe at D, the mechanical advantage, and the magnitude and direction of the pin reaction at A.",
     "fig": fig_p9(),
     "steps": [
        ["FBD of member DAB", "25 N down at the handle end B (9 cm from A); jaw force D at right angles to AD (arm 1.25 cm), acting down-right at 38° from the vertical; pin force (Ax, Ay).", ["FM2"]],
        ["ΣM_A = 0", f"−25 × 9 + D × 1.25 = 0   →   D = {n(q9_D,0)} N on the member, so {n(q9_D,0)} N on the pipe (opposite direction)", ["E2", "FM3"]],
        ["Mechanical advantage", f"MA = D / 25 = {n(q9_MA,1)}  (= 9 / 1.25)", ["FM3", "P1"]],
        ["ΣFx = 0", f"Ax + D sin 38° = 0   →   Ax = {n(q9_Ax,1)} N", ["E1", "R1"]],
        ["ΣFy = 0", f"Ay − D cos 38° − 25 = 0   →   Ay = {n(q9_Ay,1)} N", ["E1", "R1"]],
        ["Resultant", f"|A| = √({n(q9_Ax,1)}² + {n(q9_Ay,1)}²) = {n(q9_A,1)} N\nα = tan⁻¹({n(q9_Ay,1)}/{n(-q9_Ax,1)}) = {n(q9_alpha,1)}°, so A points up-left at {n(180-q9_alpha,1)}° from +x", ["R2", "R3"]],
     ],
     "ans": f"D = {n(q9_D,0)} N, MA = {n(q9_MA,1)}, |A| = {n(q9_A,1)} N at {n(180-q9_alpha,1)}° from +x (up and to the left)",
     "check": f"Matches the solution scan (D = 180 N, MA = 7.2, A = 200 N at 123.6°). The question sheet's printed answer (|F| = 562.5 N, MA = 11.25) is the answer to Week 11 Practice Q9 (the clamp), not this question."},

    {"src": "Practice Q10", "title": "Pipe cutter wheel forces",
     "text": "A pipe cutter holds pipe P (outer radius 10 mm) between three wheels of radius 7 mm. Wheel A presses on the pipe with 80 N along the horizontal centre line. Wheels B and C are on the other side, with their centres 10 mm below and 10 mm above the centre line. Find the normal forces from B and C.",
     "fig": fig_p10(),
     "steps": [
        ["FBD of the pipe", "Three normal forces, each along the line from a wheel centre to the pipe centre (smooth contacts between circles). A: 80 N to the right. B and C point toward the centre from the right.", []],
        ["Geometry", f"Wheel centre to pipe centre = 10 + 7 = 17 mm. Offset 10 mm, so sin θ = 10/17 → θ = {n(q10_th,4)}° from the horizontal.", []],
        ["ΣFy = 0", "N_B sin θ − N_C sin θ = 0   →   N_B = N_C", ["E1", "R1"]],
        ["ΣFx = 0", f"80 − 2N cos θ = 0   →   N = 80 / (2 cos {n(q10_th,3)}°) = {n(q10_N,4)} N", ["E1", "R1"]],
     ],
     "ans": f"N_B = N_C = {n(q10_N,4)} N",
     "check": "Matches the sheet."},

    {"src": "Practice Q11", "title": "Three-member frame: reactions and BMD",
     "text": "Link AB runs from pin A on the ground to B, 3 m right and 4 m up. Beam BC is horizontal, 9 m long, with 8 kN at 3 m and 20 kN at 6 m from B. Column CD is 4 m tall, fixed at D. (a) Find the reactions at A and D. (b) Draw the BMD of every member.",
     "fig": fig_p11(),
     "steps": [
        ["Two-force member", "AB has pins at both ends and no load: its force acts along AB, direction (3, 4)/5.", ["FM1"]],
        ["Beam BC, ΣM_C = 0", f"AB pushes B up-right with F(0.6, 0.8), 9 m left of C: −9 × 0.8F\n8 kN at 6 m and 20 kN at 3 m left of C: +48 + 60\nF = 108 / 7.2 = {n(q11_F,0)} kN (compression)", ["E2"]],
        ["Pin B and support A", f"Bx = 0.6F = {n(q11_Bx,0)} kN, By = 0.8F = {n(q11_By,0)} kN on BC.\nSupport A: Ax = {n(q11_Bx,0)} kN, Ay = {n(q11_By,0)} kN (into the link)", ["FM2"]],
        ["Beam BC, forces", f"Cy = 28 − {n(q11_By,0)} = {n(q11_Cy,0)} kN up, Cx = {n(q11_Cx,0)} kN on BC", ["E1"]],
        ["Column CD", f"At C it receives ({n(-q11_Cx,0)}, {n(-q11_Cy,0)}) kN.\nΣFx: Dx = {n(q11_Dx,0)} kN; ΣFy: Dy = {n(q11_Dy,0)} kN\nΣM_D: M_D − 4 × {n(-q11_Cx,0)} = 0 → M_D = {n(q11_MD,0)} kN·m", ["E1", "E2", "RB3"]],
        ["Back-substitute (whole frame ΣM_A)", f"D reaction and M_D about A: 12 × {n(q11_Dy,0)} + {n(q11_MD,0)} = 228 = 8 × 6 + 20 × 9 ✓  (A's force passes through A)", ["E2"]],
        ["(b) BMD", f"AB: zero (two-force member).\nBC: simply supported by the pins: {n(q11_M8,0)} kN·m under the 8 kN, {n(q11_M20,0)} kN·m under the 20 kN, zero at B and C (sagging).\nCD: horizontal 9 kN at the top: moment grows linearly from 0 at C to {n(q11_MD,0)} kN·m at D.", ["V1"]],
     ],
     "ans": f"Ax = {n(q11_Bx,0)} kN, Ay = {n(q11_By,0)} kN; Dx = {n(q11_Dx,0)} kN, Dy = {n(q11_Dy,0)} kN, M_D = {n(q11_MD,0)} kN·m. BMD peaks: BC 36 and 48 kN·m, CD 36 kN·m at D, AB 0.",
     "check": "Matches the sheet and the solution scan (including the BMD values 36, 48 and 36 kN·m)."},

    {"src": "Practice Q12", "title": "Parked hauler: wheel forces",
     "text": "A hauler's cab (4000 kg, centre of gravity D) and trailer (6000 kg, centre of gravity E) are joined by a pin at F. Horizontally: D is 1 m ahead of front wheel A, F is 2.4 m behind A, wheel B is 2 m behind F, E is 0.6 m behind B and wheel C is 1.5 m behind E. With g = 9.8 m/s², find the normal forces on wheels A, B and C.",
     "fig": fig_p12(),
     "steps": [
        ["Weights", f"W_cab = {n(q12_Wc,1)} kN, W_trailer = {n(q12_Wt,1)} kN", ["W1"]],
        ["Cab, ΣM_F = 0", f"{n(q12_Wc,1)} × 3.4 − A × 2.4 = 0   →   A = {n(q12_A,4)} kN", ["E2"]],
        ["Cab, ΣFy = 0", f"Fy = {n(q12_Wc,1)} − {n(q12_A,4)} = {n(q12_Fy,4)} kN on the cab (down), so the cab lifts the trailer at F with {n(q12_Ft,4)} kN.", ["E1", "FM2"]],
        ["Trailer, ΣM_C = 0", f"F force up 4.1 m ahead of C, B 2.1 m ahead, weight 1.5 m ahead:\n−4.1 × {n(q12_Ft,4)} − 2.1 B + 1.5 × {n(q12_Wt,1)} = 0   →   B = {n(q12_B,4)} kN", ["E2"]],
        ["Trailer, ΣFy = 0", f"C = {n(q12_Wt,1)} − {n(q12_Ft,4)} − {n(q12_B,4)} = {n(q12_C,4)} kN", ["E1"]],
        ["Back-substitute (whole vehicle)", f"A + B + C = {n(q12_A+q12_B+q12_C,3)} kN = {n(q12_Wc+q12_Wt,1)} kN ✓", ["E1"]],
     ],
     "ans": f"A = {n(q12_A,4)} kN, B = {n(q12_B,4)} kN, C = {n(q12_C,4)} kN",
     "check": "A and B match the sheet. The sheet prints |Cy| = 23.3556 kN, but the solution scan gives 32.3556 kN and A + B + C must equal 98 kN, so the sheet's C has transposed digits."},
]
