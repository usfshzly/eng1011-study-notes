"""Week 3: Rigid bodies."""
from common import *
from svg import Fig

F = []  # RB1–RB3 live in formulas_extra.py (shared from Week 3 on)

CCW = "Sign convention: counter-clockwise moments positive, x right, y up."

# ---------------------------------------------------------------- numbers
# Workshop Q1: A pin x=0, B roller x=3, end x=6
q1_P = (50 * 4 / 5, -50 * 3 / 5)          # (40, −30) N at the end
q1_Ax = -q1_P[0]
q1_By = (90 + 200 + 6 * 30) / 3
q1_Ay = 40 + 30 + 30 - q1_By

# Workshop Q2: A pin x=0, B roller x=6, beam ends x=9, 300 N at x
def q2_reac(x):
    By = 300 * x / 6
    return 300 - By, By
q2_xa = 3.0

# Workshop Q3: kink at origin, A up-left along 30° arm of 3 m, B at x=4, UDL w on 0..4
A3 = (-3 * cos(30), 3 * sin(30))
nA = (sin(30), cos(30))                    # perpendicular to the arm, pushing up-right
mom_NA = (A3[0] - 4) * nA[1] - (A3[1]) * nA[0]   # moment of unit N_A about B
q3_NA = 8 / -mom_NA                        # ΣM_B: N_A·mom + 4w·2 = 0, per unit w
q3_Bx = -q3_NA * nA[0]
q3_By = 4 - q3_NA * nA[1]
q3_B = sqrt(q3_Bx ** 2 + q3_By ** 2)
q3_wA = 4 / q3_NA
q3_wB = 8 / q3_B
q3_w = min(q3_wA, q3_wB)

# Practice Q1: column 3 m at 60°, beam 3 m, three 200 N, 400 N at 30° below horizontal at the end
top = (3 * cos(60), 3 * sin(60))
p1_M200 = -200 * (top[0] + 1) - 200 * (top[0] + 2) - 200 * (top[0] + 3)
P400 = (400 * cos(30), -400 * sin(30))
end1 = (top[0] + 3, top[1])
p1_M400 = end1[0] * P400[1] - end1[1] * P400[0]
p1_M = p1_M200 + p1_M400

# Practice Q2: A roller x=0, B pin x=4, 500 @1, 250 @2, 500 @3
p2_By = (500 * 1 + 250 * 2 + 500 * 3) / 4
p2_Ay = 1250 - p2_By

# Practice Q3: cantilever, 1200 N at 2 m
p3_Ay, p3_MA = 1200.0, 1200 * 2.0

# Practice Q4: foot lever
p4_Fs = 3000 * 0.05
p4_F = (p4_Fs * 0.030 + 100 * 0.075) / 0.150
p4_Ax = -(p4_Fs + 100)
p4_Ay = p4_F

# Practice Q5: A roller x=0, B pin x=7; 600 N at (2, 0.2) 45° down-right; 100 N at x=5; 200 N at B
P5 = (600 * cos(45), -600 * sin(45))
p5_By = (-(2 * P5[1] - 0.2 * P5[0]) + 100 * 5 + 200 * 7) / 7
p5_Bx = -P5[0]
p5_Ay = -P5[1] + 100 + 200 - p5_By

# Practice Q6: A pin, B roller 8 m, 75 N/m, 800 N·m clockwise at B
p6_W = 75 * 8
p6_By = (p6_W * 4 + 800) / 8
p6_Ay = p6_W - p6_By

# Practice Q7: pin A at origin, B on 0.75 m arm up-left at 30°, triangular 0→80 N/m over 1.5 m, 90 N·m clockwise
B7 = (-0.75 * cos(30), 0.75 * sin(30))
d7 = (-sin(30), -cos(30))               # F_B perpendicular to the arm, down-left
p7_W, p7_xw = 0.5 * 80 * 1.5, 2 / 3 * 1.5
m7 = B7[0] * d7[1] - B7[1] * d7[0]      # moment of a unit F_B about A
p7_FB = (p7_W * p7_xw + 90) / m7
p7_Ax = -p7_FB * d7[0]
p7_Ay = p7_W - p7_FB * d7[1]

# Practice Q8 (kN): A pin, 26 kN at x=2 (5 left, 12 down), F=40 at x=6, cable BC at B (4 right, 3 up)
P8 = (-26 * 5 / 13, -26 * 12 / 13)
p8_T = (-2 * P8[1] + 40 * 6) / (6 * 0.6)
p8_Ax = -(P8[0] + 0.8 * p8_T)
p8_Ay = -(P8[1] - 40 + 0.6 * p8_T)

# Practice Q9: fixed A, bar 3 m, 100 kg; 200 N up at 1 m; 100 N at 2 m (3 right, 4 down); 50 N at 3 m, 30° right of vertical
W9 = 100 * g
P9b = (100 * 3 / 5, -100 * 4 / 5)
P9c = (50 * sin(30), 50 * cos(30))
p9_Ax = -(P9b[0] + P9c[0])
p9_Ay = -(200 + P9b[1] + P9c[1] - W9)
p9_MA = -(200 * 1 + 2 * P9b[1] + 3 * P9c[1] - W9 * 1.5)


def check():
    w3x.check()
    # Workshop Q1 (no workshop solution slides; checked by substitution)
    same(q1_Ax, -40, what="W3 WQ1 Ax"); same(q1_By, 156.6667, rel=1e-6, what="By"); same(q1_Ay, -56.6667, rel=1e-6, what="Ay")
    assert abs(q1_Ay * (-6) + 40 * 6 + 30 * 3 - 200 + q1_By * (-3)) < 1e-9          # ΣM about the free end
    # Workshop Q2
    Ay, By = q2_reac(q2_xa); same(Ay, By, what="WQ2a")
    assert q2_reac(7)[0] < 0 and q2_reac(5)[0] > 0 and min(q2_reac(x)[1] for x in (0, 3, 6, 9)) >= 0
    # Workshop Q3
    same(q3_NA, 1.2376, rel=1e-4, what="WQ3 NA"); same(q3_B, 2.993, rel=2e-4, what="WQ3 B")
    same(q3_w, 2.673, rel=2e-4, what="WQ3 w"); assert q3_wB < q3_wA
    assert abs(A3[0] * q3_NA * nA[1] - A3[1] * q3_NA * nA[0] + 4 * q3_By - 2 * 4) < 1e-9  # ΣM about the kink
    # Practice (sheet answers)
    same(abs(p1_M), 3900, rel=1e-9, what="PQ1")
    same(p2_Ay, 625, what="PQ2"); same(p2_By, 625, what="PQ2")
    same(p3_MA, 2400, what="PQ3")
    same(p4_F, 80, what="PQ4 F"); same(abs(p4_Ax), 250, what="PQ4 Ax"); same(p4_Ay, 80, what="PQ4 Ay")
    same(abs(p5_Bx), 424.2641, rel=2e-6, what="PQ5 Bx"); assert abs(abs(p5_Bx) - 424.2460) > 0.01  # sheet prints 424.2460; same(p5_By, 404.7690, rel=2e-6, what="PQ5 By"); same(p5_Ay, 319.4954, rel=2e-6, what="PQ5 Ay")
    same(p6_Ay, 200, what="PQ6"); same(p6_By, 400, what="PQ6")
    same(p7_FB, 200, what="PQ7 FB"); same(p7_Ax, 100, what="PQ7 Ax"); same(p7_Ay, 233.2051, rel=2e-6, what="PQ7 Ay")
    same(p8_T, 80, what="PQ8 T"); same(abs(p8_Ax), 54, what="PQ8 Ax"); same(p8_Ay, 16, what="PQ8 Ay")
    same(abs(p9_Ax), 85, what="PQ9 Ax"); same(p9_Ay, 816.6987, rel=2e-6, what="PQ9 Ay"); same(p9_MA, 1300.1, rel=1e-4, what="PQ9 MA")
    # substitute back into an unused equation
    assert abs(p5_Ay * 7 - (P5[1] * 0) - (-P5[1]) * 5 + 0.2 * P5[0] - 100 * 2) < 1e-6      # ΣM about B
    assert abs(-p6_Ay * 8 + p6_W * 4 - 800) < 1e-9                                           # ΣM about B
    assert abs(-p8_Ay * 6 + (-P8[1]) * 4) < 1e-9                                             # ΣM about B


# ---------------------------------------------------------------- figures
def fig_wq1():
    f = Fig(-0.8, 7.8, -2.0, 2.0, maxH=220)
    f.line((0, 0), (6, 0)).pin((0, 0)).roller((3, 0))
    f.arrow((0, 1.4), (0, 0.08), "40 N", dx=24, dy=-12)
    f.arrow((3, 1.4), (3, 0.08), "30 N", dx=24, dy=-12)
    f.moment((6, 0), "200 N·m", ccw=False, dx=-6, dy=-26)
    f.arrow((6, 0), (7.2, -0.9), "50 N", dx=34, dy=-8)
    f.slope((6.35, -0.25), 4, -3, "4", "3", dx=2, dy=28)
    f.text((0, 0), "A", dx=-14, dy=-10).text((3, 0), "B", dx=14, dy=-12)
    f.dim((0, -1.0), (3, -1.0), "3 m", off=0).dim((3, -1.0), (6, -1.0), "3 m", off=0)
    return f.svg("Beam with a pin at A, roller at B, a 200 N·m clockwise couple and a 50 N pull (4 across, 3 down) at the free end.")


def fig_wq2():
    f = Fig(-0.6, 9.6, -1.6, 1.8, maxH=200)
    f.line((0, 0), (9, 0)).pin((0, 0)).roller((6, 0))
    f.arrow((4, 1.4), (4, 0.08), "300 N (at x)", dx=50, dy=-10)
    f.text((0, 0), "A", dx=-14, dy=-10).text((6, 0), "B", dx=14, dy=-12)
    f.dim((0, -1.0), (6, -1.0), "6 m", off=0).dim((6, -1.0), (9, -1.0), "3 m", off=0)
    return f.svg("The 300 N load can sit anywhere on the 9 m beam; A is a pin, B a roller 6 m from A.")


def fig_wq3():
    f = Fig(-3.3, 5.0, -1.4, 2.6, maxH=230)
    K, B = (0, 0), (4, 0)
    f.line(A3, K).line(K, B).pin(B)
    x, y = f.P(A3)
    f.raw(f'<circle class="sup" cx="{x+5:.1f}" cy="{y+8:.1f}" r="4"/>')
    f.dash((A3[0] + 0.25, A3[1] - 0.45), (A3[0] - 0.55, A3[1] + 0.0))
    f.udl(K, B, 0.8, "w", n=8)
    f.text(A3, "A", dx=-12, dy=-10).text(B, "B", dx=14, dy=-10)
    f.dash(K, (-1.4, 0)).angle(K, 150, 180, r=40, label="30°", lr=56)
    f.dim(K, B, "4 m", off=-30).dim(A3, K, "3 m", off=26)
    return f.svg("Bent beam: a 3 m arm at 30° up to roller A (rolling surface parallel to the arm) and a 4 m horizontal span with UDL w to pin B.")


def fig_p1():
    f = Fig(-0.6, 6.4, -0.6, 4.4, maxH=260)
    A, T = (0, 0), top
    f.line(A, T).line(T, end1).wall((0, 0), "bottom", h=40)
    for i in (1, 2, 3):
        f.arrow((T[0] + i, T[1] + 1.1), (T[0] + i, T[1] + 0.06), None)
    f.text((T[0] + 2, T[1] + 1.1), "200 N each", dy=-12)   # one label: three side by side would run together
    f.arrow(end1, (end1[0] + 1.2 * cos(30), end1[1] - 1.2 * sin(30)), "400 N", dx=0, dy=26)
    f.dash(end1, (end1[0] + 1.3, end1[1])).angle(end1, -30, 0, r=34, label="30°", lr=50, dx=6)
    f.dash(A, (1.3, 0)).angle(A, 0, 60, r=26, label="60°", lr=42)
    f.text(A, "A", dx=-12, dy=8)
    f.dim(A, T, "3 m", off=20)
    f.dim((T[0], T[1] - 0.5), (T[0] + 1, T[1] - 0.5), "1 m", off=0).dim((T[0] + 1, T[1] - 0.5), (T[0] + 2, T[1] - 0.5), "1 m", off=0).dim((T[0] + 2, T[1] - 0.5), (T[0] + 3, T[1] - 0.5), "1 m", off=0)
    return f.svg("Frame: a 3 m leg at 60° from A, then a 3 m horizontal beam with three 200 N loads and a 400 N pull at 30° below horizontal at the end.")


def fig_p2():
    f = Fig(-0.6, 4.6, -1.5, 1.8, maxH=200)
    f.line((0, 0), (4, 0)).roller((0, 0)).pin((4, 0))
    for x, lab in ((1, "500 N"), (2, "250 N"), (3, "500 N")):
        f.arrow((x, 1.3), (x, 0.08)).text((x, 1.3), lab, dy=-10)
    f.text((0, 0), "A", dx=-14, dy=-10).text((4, 0), "B", dx=14, dy=-10)
    for i in range(4):
        f.dim((i, -1.0), (i + 1, -1.0), "1 m", off=0)
    return f.svg("Beam on a roller at A and a pin at B, loads 500 N, 250 N, 500 N at 1 m spacing.")


def fig_p3():
    f = Fig(-0.6, 6.4, -1.4, 1.8, maxH=190)
    f.wall((0, 0), "left", h=60).line((0, 0), (6, 0))
    f.arrow((2, 1.3), (2, 0.08)).text((2, 1.3), "1200 N", dy=-10)
    f.text((0, 0), "A", dx=12, dy=14)
    f.dim((0, -0.9), (2, -0.9), "2 m", off=0).dim((2, -0.9), (6, -0.9), "4 m", off=0)
    return f.svg("Cantilever fixed at A, 6 m long, with 1200 N at 2 m from the wall.")


def fig_p4():
    f = Fig(-0.17, 0.135, -0.05, 0.12, maxH=230)
    A = (0, 0)
    f.poly([(-0.15, -0.015), (-0.15, 0.0), (0, 0.0), (0.03, 0.075), (0.01, 0.08), (-0.02, 0.0)], "mem")
    f.pin(A)
    f.line((0.02, 0.075), (0.10, 0.075), "sup")
    f.spring((0.012, 0.03), (0.10, 0.03), coils=6)
    f.arrow((0.10, 0.075), (0.115, 0.075)).arrow((0.10, 0.03), (0.115, 0.03))
    f.text((0.10, 0.075), "100 N", dx=10, dy=-14).text((0.056, 0.03), "150 N", dy=-14)
    f.arrow((-0.15, 0.06), (-0.15, 0.004), "F", dx=-12)
    f.text(A, "A", dx=18, dy=4).text((0.02, 0.075), "B", dx=-12, dy=-10)
    f.dim((-0.15, -0.035), (0, -0.035), "150 mm", off=0)
    f.dim((0.12, 0.0), (0.12, 0.03), "30 mm", off=0, dx=22).dim((0.12, 0.03), (0.12, 0.075), "45 mm", off=0, dx=22)
    return f.svg("Foot lever pinned at A: pedal force F 150 mm left of A; spring (30 mm above A) and link B (75 mm above A) both pull to the right.")


def fig_p5():
    f = Fig(-0.6, 7.6, -1.8, 1.9, maxH=210)
    f.line((0, 0), (7, 0)).roller((0, 0)).pin((7, 0))
    f.line((1.5, 0.2), (2.6, 0.2), "aux")
    f.arrow((2 - 0.9, 0.2 + 0.9), (2, 0.2), "600 N", dx=-40, dy=0)
    f.angle((2, 0.2), 90, 135, r=26, label="45°", lr=40, dy=-4)
    f.arrow((5, -0.05), (5, -1.3), "100 N", dx=-26, dy=-8)
    f.arrow((7, 1.3), (7, 0.08)).text((7, 1.3), "200 N", dy=-10)
    f.text((0, 0), "A", dx=-14, dy=-10).text((7, 0), "B", dx=14, dy=-12).text((5, 0), "D", dx=-10, dy=-12)
    f.dim((0, -1.5), (2, -1.5), "2 m", off=0).dim((2, -1.5), (5, -1.5), "3 m", off=0).dim((5, -1.5), (7, -1.5), "2 m", off=0)
    return f.svg("Roller at A, pin at B. The 600 N force acts at 45° down-right at a point 2 m from A and 0.2 m above the supports' line.")


def fig_p6():
    f = Fig(-0.6, 9.8, -1.5, 2.0, maxH=200)
    f.line((0, 0), (8, 0)).pin((0, 0)).roller((8, 0))
    f.udl((0, 0), (8, 0), 0.9, "75 N/m", n=10)
    f.moment((8, 0), "800 N·m", ccw=False, dx=30, dy=-26)
    f.text((0, 0), "A", dx=-14, dy=-10).text((8, 0), "B", dx=28, dy=14)
    f.dim((0, -1.0), (8, -1.0), "8 m", off=0)
    return f.svg("Pin A, roller B, 75 N/m over the full 8 m and an 800 N·m clockwise couple at B.")


def fig_p7():
    f = Fig(-1.0, 2.0, -0.7, 1.0, maxH=220)
    A = (0, 0)
    f.line(B7, A).line(A, (1.5, 0)).pin(A)
    f.udl(A, (1.5, 0), 0.0, None, n=6, h2=0.5)
    f.text((1.5, 0.5), "80 N/m", dy=-12)
    f.moment((1.5, 0), "90 N·m", ccw=False, dx=34, dy=20)
    f.arrow((B7[0] - 0.35 * d7[0], B7[1] - 0.35 * d7[1]), B7, "F_B", dx=-20, dy=-4)
    f.text(A, "A", dx=-12, dy=-12).text(B7, "B", dx=-14, dy=6)
    f.dash(A, (-0.6, 0)).angle(A, 150, 180, r=36, label="30°", lr=52)
    f.dim(B7, A, "0.75 m", off=22).dim(A, (1.5, 0), "1.5 m", off=-34)
    return f.svg("Lever pinned at A. The 0.75 m arm to B is 30° above horizontal; B is pushed perpendicular to the arm. A triangular load rises to 80 N/m over 1.5 m, with a 90 N·m clockwise couple at the end.")


def fig_p8():
    f = Fig(-0.6, 8.4, -1.4, 3.0, maxH=230)
    f.line((0, 0), (6, 0)).pin((0, 0))
    f.arrow((2 + 5 / 13 * 2.2, 12 / 13 * 2.2), (2, 0.06), "26 kN", dx=-32, dy=-4)
    f.slope((2.9, 1.6), -5, 12, "5", "12", dx=46, dy=6)
    f.arrow((6, 2.2), (6, 0.06), "F", dx=-12)
    f.line((6, 0), (7.6, 1.2), "sup").text((7.6, 1.2), "C", dx=12, dy=-4)
    f.slope((6.5, 0.1), 4, 3, "4", "3", dx=6, dy=28)
    f.text((0, 0), "A", dx=-14, dy=-10).text((6, 0), "B", dx=10, dy=14)
    f.dim((0, -1.0), (2, -1.0), "2 m", off=0).dim((2, -1.0), (6, -1.0), "4 m", off=0)
    return f.svg("Beam pinned at A; 26 kN pushes down-left (5 across, 12 down) at 2 m, F acts down at B, and cable BC rises 3 for 4 across.")


def fig_p9():
    f = Fig(-0.4, 3.8, -1.4, 1.6, maxH=220)
    f.wall((0, 0), "left", h=60).line((0, 0), (3, 0))
    f.arrow((1, 0), (1, 1.2), "200 N", dx=28, dy=-10)
    f.arrow((2, 0), (2 + 0.6, -0.8), "100 N", dx=36, dy=10)
    f.slope((2.05, -0.15), 3, -4, "3", "4", dx=-30, dy=6)
    f.arrow((3, 0), (3 + 1.1 * sin(30), 1.1 * cos(30)), "50 N", dx=30, dy=-6)
    f.dash((3, 0), (3, 1.0)).angle((3, 0), 60, 90, r=34, label="30°", lr=50, dx=-6)
    f.text((0, 0), "A", dx=12, dy=14)
    f.dim((0, -1.1), (1, -1.1), "1 m", off=0).dim((1, -1.1), (2, -1.1), "1 m", off=0).dim((2, -1.1), (3, -1.1), "1 m", off=0)
    return f.svg("Bar fixed at A (100 kg, 3 m): 200 N up at 1 m, 100 N down-right (3 across, 4 down) at 2 m, 50 N at 30° right of vertical at 3 m.")


# ---------------------------------------------------------------- questions
Q = [
    {"src": "Workshop Q1", "title": "Reactions with different assumed directions",
     "text": "A beam has a pin at A (x = 0) and a roller at B (x = 3 m); it ends at x = 6 m. Loads: 40 N down at A, 30 N down at B, a 200 N·m clockwise couple at the free end and a 50 N force at the free end pointing down-right (4 across, 3 down). Use x to the right, y up and counter-clockwise moments positive.\n"
             "(a) Find the reactions assuming Aₓ to the right, A_y up and B_y up.\n(b) Repeat assuming Aₓ to the left, A_y up and B_y down.\nComment on the signs of Aₓ, A_y and B_y relative to the assumed directions.",
     "fig": fig_wq1(),
     "steps": [
        ["Free-body diagram and supports", "Pin A gives Aₓ and A_y; roller B gives B_y only. The 40 N at A passes through A, so it has no moment about A.\n" + CCW, ["RB3"]],
        ["Components of the 50 N", f"x: 50 × 4/5 = {n(q1_P[0],0)} N (right)\ny: 50 × 3/5 = {n(-q1_P[1],0)} N (down)", ["R1"]],
        ["(a) ΣFx", f"Aₓ + 40 = 0   →   Aₓ = {n(q1_Ax,0)} N", ["E1"]],
        ["(a) ΣM about A", f"3B_y − 30(3) − 200 − 30(6) = 0\n3B_y = 470   →   B_y = {n(q1_By,2)} N", ["E2", "RB1"]],
        ["(a) ΣFy", f"A_y + B_y − 40 − 30 − 30 = 0   →   A_y = {n(q1_Ay,2)} N", ["E1"]],
        ["(b) Same equations, flipped symbols", f"With Aₓ assumed left and B_y assumed down, each of those terms changes sign in the equations:\n−Aₓ + 40 = 0 → Aₓ = +40 N\n−3B_y − 470 = 0 → B_y = −{n(q1_By,2)} N\nA_y − B_y − 100 = 0 → A_y = {n(q1_Ay,2)} N", ["E1", "E2"]],
        ["Comment on signs", "A negative answer means the force acts opposite to the direction assumed on the FBD; the magnitude does not change. In both cases the real forces are: Aₓ = 40 N to the left, A_y = 170/3 N downward, B_y = 156.67 N upward. In (b) Aₓ comes out positive because it was assumed in its true direction, and B_y comes out negative because it was assumed down.", []],
        ["Check with an unused equation", f"ΣM about the free end (x = 6): −A_y(6) + 40(6) + 30(3) − 200 − B_y(3)\n= {n(-q1_Ay*6,2)} + 240 + 90 − 200 − {n(3*q1_By,2)} = 0 ✓", ["E2", "RB1"]],
     ],
     "ans": f"(a) Aₓ = {n(q1_Ax,0)} N, A_y = {n(q1_Ay,2)} N, B_y = {n(q1_By,2)} N.  (b) Aₓ = +40 N, A_y = {n(q1_Ay,2)} N, B_y = −{n(q1_By,2)} N. Real directions in both: 40 N left, 170/3 N down at A; 470/3 N up at B.",
     "check": "There are no workshop solution slides for Week 3, so this is checked by substitution only (moment about the free end balances)."},

    {"src": "Workshop Q2", "title": "Where to put a movable load",
     "text": "A 9 m beam has a pin at A (x = 0) and a roller at B (x = 6 m), leaving a 3 m overhang. A 300 N downward force can be placed anywhere on the beam. Measuring x from A, find where to put it to:\n(a) make the reactions at A and B equal;\n(b) make the pin at A pull down on the beam;\n(c) make the roller at B pull down on the beam.",
     "fig": fig_wq2(),
     "steps": [
        ["Free-body diagram", "Pin A: Aₓ, A_y. Roller B: B_y. The 300 N acts down at distance x from A. No horizontal loads, so Aₓ = 0.", ["RB3", "E1"]],
        ["ΣM about A", "6B_y − 300x = 0   →   B_y = 50x  (N, x in m)", ["E2", "RB1"]],
        ["ΣFy", "A_y = 300 − 50x", ["E1"]],
        ["(a) Equal reactions", f"300 − 50x = 50x   →   x = {n(q2_xa,0)} m  (A_y = B_y = 150 N)", []],
        ["(b) A pulls down", "A_y < 0   →   300 − 50x < 0   →   x > 6 m\nSo anywhere on the overhang, 6 m < x ≤ 9 m. The beam tips about B and the pin must hold A down.", []],
        ["(c) B pulls down", "B_y < 0   →   50x < 0   →   x < 0\nThe beam starts at A (x = 0), so no position on the beam does this. A load left of A would be needed, and that would be off the beam. (A real roller also cannot pull; it would lift off.)", []],
     ],
     "ans": "(a) x = 3 m. (b) Any x beyond B: 6 m < x ≤ 9 m. (c) Not possible on this beam (it would need x < 0).",
     "check": "No workshop solution slides for Week 3; checked by substitution (B_y ≥ 0 for every x on the beam, A_y < 0 only for x > 6)."},

    {"src": "Workshop Q3", "title": "Largest UDL on a bent beam",
     "text": "A bent beam has a 3 m arm sloping up-left at 30° to a roller at A, whose rolling surface is parallel to the arm, and a 4 m horizontal span carrying a uniform load w (N/m) to a pin at B. The roller can take at most 4 kN and the pin at most 8 kN (magnitude). Find the largest w, working through each stage of the problem-solving procedure.",
     "fig": fig_wq3(),
     "steps": [
        ["Objective and constraints", "Find w_max such that |N_A| ≤ 4 kN and |B| ≤ 8 kN.", []],
        ["Model and assumptions", "Rigid, weightless beam; frictionless roller, so N_A is perpendicular to the arm (30° from vertical, pushing up-right); pin B gives Bₓ and B_y. Replace the UDL by its resultant 4w at 2 m from the bend.", ["RB3", "RB2"]],
        ["Coordinates (bend at the origin)", f"A = (−3 cos 30°, 3 sin 30°) = ({n(A3[0],3)}, {n(A3[1],2)}) m;  B = (4, 0)\nN_A direction (sin 30°, cos 30°) = (1/2, √3/2)", ["R1"]],
        ["ΣM about B", f"Moment of N_A: ({n(A3[0]-4,3)})(0.866N_A) − (1.5)(0.5N_A) = {n(mom_NA,3)} N_A\nMoment of 4w at x = 2: (2 − 4)(−4w) = 8w\n{n(mom_NA,3)} N_A + 8w = 0   →   N_A = {n(q3_NA,4)} w", ["E2", "RB1"]],
        ["Pin forces", f"ΣFx: Bₓ + 0.5N_A = 0   →   Bₓ = {n(q3_Bx,4)} w\nΣFy: B_y + 0.866N_A − 4w = 0   →   B_y = {n(q3_By,4)} w\n|B| = √(Bₓ² + B_y²) = {n(q3_B,4)} w", ["E1", "R2"]],
        ["Apply the limits", f"Roller: {n(q3_NA,4)} w ≤ 4000   →   w ≤ {n(q3_wA*1000,0)} N/m\nPin: {n(q3_B,4)} w ≤ 8000   →   w ≤ {n(q3_wB*1000,0)} N/m\nThe smaller one governs.", []],
        ["Behaviour and values", f"w_max = {n(q3_w*1000,0)} N/m ≈ {n(q3_w,2)} kN/m, set by the pin. N_A is positive, so the roller pushes as assumed. Check ΣM about the bend: moments of N_A, Bₓ and B_y about the origin balance the 4w load ✓", ["E2"]],
     ],
     "ans": f"w_max ≈ {n(q3_w,2)} kN/m (pin B governs; N_A = {n(q3_NA,4)}w, |B| = {n(q3_B,3)}w)",
     "check": "No workshop solution slides for Week 3; checked by substitution (moment about the bend balances)."},

    {"src": "Practice Q1", "title": "Resultant moment on a bent frame",
     "text": "A frame is fixed at A. A 3 m leg rises from A at 60° to the horizontal, then a 3 m horizontal beam runs to the right. Three 200 N loads act down at 1 m, 2 m and 3 m along the beam, and a 400 N force at the end of the beam points down-right at 30° below the horizontal. Neglecting beam thickness, find the resultant moment about A.",
     "fig": fig_p1(),
     "steps": [
        ["Geometry", f"Top of leg: (3 cos 60°, 3 sin 60°) = ({n(top[0],2)}, {n(top[1],3)}) m\nLoads at x = {n(top[0]+1,1)}, {n(top[0]+2,1)}, {n(top[0]+3,1)} m; end of beam ({n(end1[0],1)}, {n(end1[1],3)}) m.\n" + CCW, []],
        ["The 200 N loads", f"M = −200({n(top[0]+1,1)} + {n(top[0]+2,1)} + {n(top[0]+3,1)}) = {n(p1_M200,0)} N·m", ["RB1"]],
        ["The 400 N force", f"Components: ({n(P400[0],2)}, {n(P400[1],0)}) N\nM = x F_y − y F_x = {n(end1[0],1)}({n(P400[1],0)}) − {n(end1[1],3)}({n(P400[0],2)}) = {n(p1_M400,0)} N·m", ["R1", "RB1"]],
        ["Resultant", f"ΣM_A = {n(p1_M200,0)} + ({n(p1_M400,0)}) = {n(p1_M,0)} N·m (clockwise)", ["RB1"]],
     ],
     "ans": f"M_A = {n(abs(p1_M),0)} N·m clockwise",
     "check": "Matches the sheet (|ΣM_A| = 3900 N·m), with the 400 N taken 30° below the horizontal as drawn."},

    {"src": "Practice Q2", "title": "Same beam, three assumed reaction directions",
     "text": "A 4 m beam has a roller at A and a pin at B. Loads of 500 N, 250 N and 500 N act down at 1, 2 and 3 m from A. Find the reactions using three FBDs: (1) A_y up, B_y up, Bₓ right; (2) A_y down, B_y up, Bₓ left; (3) A_y down, B_y down, Bₓ left. Comment on the results.",
     "fig": fig_p2(),
     "steps": [
        ["Supports", "Roller A: A_y only. Pin B: Bₓ, B_y. No horizontal loads, so Bₓ = 0 in every FBD.", ["RB3", "E1"]],
        ["FBD 1: ΣM about A", f"4B_y − 500(1) − 250(2) − 500(3) = 0   →   B_y = {n(p2_By,0)} N", ["E2", "RB1"]],
        ["FBD 1: ΣFy", f"A_y + B_y − 1250 = 0   →   A_y = {n(p2_Ay,0)} N", ["E1"]],
        ["FBD 2 (A_y assumed down)", f"ΣM_A unchanged → B_y = {n(p2_By,0)} N\nΣFy: −A_y + B_y − 1250 = 0 → A_y = −{n(p2_Ay,0)} N", ["E1", "E2"]],
        ["FBD 3 (both assumed down)", f"ΣM_A: −4B_y − 2500 = 0 → B_y = −{n(p2_By,0)} N\nΣFy: −A_y − B_y − 1250 = 0 → A_y = −{n(p2_Ay,0)} N", ["E1", "E2"]],
        ["Comment", "Magnitudes are always 625 N. A minus sign only says the reaction acts opposite to the arrow drawn; both supports really push up with 625 N, as symmetry suggests.", []],
     ],
     "ans": f"|A_y| = |B_y| = {n(p2_Ay,0)} N (both upward), Bₓ = 0",
     "check": "Matches the sheet."},

    {"src": "Practice Q3", "title": "Cantilever reactions",
     "text": "A 6 m cantilever is fixed to a wall at A. A 1200 N load acts down 2 m from the wall. Find the reactions at A.",
     "fig": fig_p3(),
     "steps": [
        ["Supports", "A fixed support gives Aₓ, A_y and a moment M_A.", ["RB3"]],
        ["Forces", f"ΣFx: Aₓ = 0\nΣFy: A_y − 1200 = 0 → A_y = {n(p3_Ay,0)} N", ["E1"]],
        ["Moment", f"ΣM_A: M_A − 1200(2) = 0 → M_A = {n(p3_MA,0)} N·m (counter-clockwise on the beam)", ["E2", "RB1"]],
     ],
     "ans": f"Aₓ = 0, A_y = {n(p3_Ay,0)} N up, M_A = {n(p3_MA,0)} N·m counter-clockwise",
     "check": "Matches the sheet."},

    {"src": "Practice Q4", "title": "Foot lever with a spring and a link",
     "text": "A foot lever is pinned at A. A vertical pedal force F acts 150 mm to the left of A. A spring (k = 3 kN/m, stretched 50 mm) is attached 30 mm above A and pulls to the right; link B, 75 mm above A, also pulls to the right with 100 N. Find F for equilibrium and the reactions at A.",
     "fig": fig_p4(),
     "steps": [
        ["Spring force", f"F_s = kx = 3000 × 0.05 = {n(p4_Fs,0)} N (pulls right)", ["S1"]],
        ["ΣM about A", f"F(0.150) − {n(p4_Fs,0)}(0.030) − 100(0.075) = 0\n0.150F = 4.5 + 7.5   →   F = {n(p4_F,0)} N", ["E2", "RB1"]],
        ["ΣFx", f"Aₓ + {n(p4_Fs,0)} + 100 = 0   →   Aₓ = {n(p4_Ax,0)} N (acts left)", ["E1"]],
        ["ΣFy", f"A_y − F = 0   →   A_y = {n(p4_Ay,0)} N (up)", ["E1"]],
     ],
     "ans": f"F = {n(p4_F,0)} N, Aₓ = {n(abs(p4_Ax),0)} N (left), A_y = {n(p4_Ay,0)} N (up)",
     "check": "Matches the sheet."},

    {"src": "Practice Q5", "title": "Beam with an offset inclined load",
     "text": "A 7 m beam has a roller at A and a pin at B. A 600 N force points down-right at 45°, applied 2 m from A at a point 0.2 m above the line of the supports. A 100 N load hangs down at D, 5 m from A, and 200 N acts down at B. Find the reactions.",
     "fig": fig_p5(),
     "steps": [
        ["Supports and components", f"Roller A: A_y. Pin B: Bₓ, B_y.\n600 N: ({n(P5[0],2)}, {n(P5[1],2)}) N acting at (2, 0.2) m.\n" + CCW, ["RB3", "R1"]],
        ["ΣFx", f"Bₓ + {n(P5[0],2)} = 0   →   Bₓ = {n(p5_Bx,3)} N", ["E1"]],
        ["ΣM about A", f"600 N: x F_y − y F_x = 2({n(P5[1],2)}) − 0.2({n(P5[0],2)}) = {n(2*P5[1]-0.2*P5[0],2)} N·m\n7B_y {n(2*P5[1]-0.2*P5[0],2)} − 100(5) − 200(7) = 0\nB_y = {n(p5_By,4)} N", ["E2", "RB1"]],
        ["ΣFy", f"A_y + B_y − {n(-P5[1],2)} − 100 − 200 = 0   →   A_y = {n(p5_Ay,4)} N", ["E1"]],
        ["Check with ΣM about B", "Using the found A_y gives zero moment about B ✓", ["E2"]],
     ],
     "ans": f"Bₓ = {n(abs(p5_Bx),3)} N (left), B_y = {n(p5_By,3)} N (up), A_y = {n(p5_Ay,3)} N (up)",
     "check": "B_y and A_y match the sheet. The sheet prints |Bₓ| = 424.2460 N, but 600 cos 45° = 424.2641 N; the sheet's digits look transposed."},

    {"src": "Practice Q6", "title": "UDL plus a couple",
     "text": "An 8 m beam has a pin at A and a roller at B. It carries 75 N/m over its full length and an 800 N·m clockwise couple at B. Find the reactions.",
     "fig": fig_p6(),
     "steps": [
        ["Resultant of the UDL", f"75 × 8 = {n(p6_W,0)} N at 4 m from A", ["RB2"]],
        ["ΣM about A", f"8B_y − {n(p6_W,0)}(4) − 800 = 0   →   B_y = {n(p6_By,0)} N", ["E2", "RB1"]],
        ["Forces", f"ΣFx: Aₓ = 0\nΣFy: A_y = {n(p6_W,0)} − {n(p6_By,0)} = {n(p6_Ay,0)} N", ["E1"]],
        ["Check with ΣM about B", f"−{n(p6_Ay,0)}(8) + {n(p6_W,0)}(4) − 800 = 0 ✓", ["E2"]],
     ],
     "ans": f"Aₓ = 0, A_y = {n(p6_Ay,0)} N, B_y = {n(p6_By,0)} N",
     "check": "Matches the sheet."},

    {"src": "Practice Q7", "title": "Lever with a triangular load",
     "text": "A lever is pinned at A. Arm AB is 0.75 m long and rises up-left at 30° above the horizontal; B is pushed by a force perpendicular to the arm (down-left). The other arm is horizontal, 1.5 m long, with a load rising linearly from 0 at A to 80 N/m at the end, where a 90 N·m clockwise couple also acts. Find F_B and the reactions at A.",
     "fig": fig_p7(),
     "steps": [
        ["Resultant of the triangular load", f"½ × 80 × 1.5 = {n(p7_W,0)} N at ⅔ × 1.5 = {n(p7_xw,1)} m from A", ["RB2"]],
        ["Direction and lever arm of F_B", f"F_B is perpendicular to AB, so its moment arm about A is the full 0.75 m.\nDirection (−sin 30°, −cos 30°); its moment about A is +0.75F_B (counter-clockwise).", ["RB1"]],
        ["ΣM about A", f"0.75F_B − {n(p7_W,0)}(1.0) − 90 = 0   →   F_B = {n(p7_FB,0)} N", ["E2"]],
        ["ΣFx", f"Aₓ − F_B sin 30° = 0   →   Aₓ = {n(p7_Ax,0)} N (right)", ["E1", "R1"]],
        ["ΣFy", f"A_y − F_B cos 30° − {n(p7_W,0)} = 0   →   A_y = {n(p7_Ay,4)} N (up)", ["E1", "R1"]],
     ],
     "ans": f"F_B = {n(p7_FB,0)} N, Aₓ = {n(p7_Ax,0)} N, A_y = {n(p7_Ay,4)} N",
     "check": "Matches the sheet."},

    {"src": "Practice Q8", "title": "Beam held by a cable",
     "text": "A 6 m beam is pinned at A. A 26 kN force pushes down-left (5 across, 12 down) at 2 m from A; F = 40 kN acts down at the end B; cable BC runs from B up-right with a slope of 3 up for 4 across. Neglecting the beam's thickness, find the cable tension and the reactions at A.",
     "fig": fig_p8(),
     "steps": [
        ["Components", f"26 kN: ({n(P8[0],0)}, {n(P8[1],0)}) kN\nCable: T(0.8, 0.6)", ["R1"]],
        ["ΣM about A", f"−24(2) − 40(6) + 0.6T(6) = 0   →   T = {n(p8_T,0)} kN", ["E2", "RB1"]],
        ["ΣFx", f"Aₓ − 10 + 0.8({n(p8_T,0)}) = 0   →   Aₓ = {n(p8_Ax,0)} kN (left)", ["E1"]],
        ["ΣFy", f"A_y − 24 − 40 + 0.6({n(p8_T,0)}) = 0   →   A_y = {n(p8_Ay,0)} kN (up)", ["E1"]],
        ["Check with ΣM about B", f"−A_y(6) + 24(4) = −96 + 96 = 0 ✓", ["E2"]],
     ],
     "ans": f"T_BC = {n(p8_T,0)} kN, Aₓ = {n(abs(p8_Ax),0)} kN (left), A_y = {n(p8_Ay,0)} kN (up)",
     "check": "Matches the sheet."},

    {"src": "Practice Q9", "title": "Fixed bar with three cables",
     "text": "A 3 m, 100 kg bar is fixed to a wall at A. Cables pull on it: 200 N straight up at 1 m; 100 N down-right (3 across, 4 down) at 2 m; 50 N up-right at 30° from the vertical at 3 m. With g = 9.8 m/s², find the reactions at A.",
     "fig": fig_p9(),
     "steps": [
        ["Loads", f"Weight W = 100 × 9.8 = {n(W9,0)} N at 1.5 m\n100 N: ({n(P9b[0],0)}, {n(P9b[1],0)}) N;  50 N: ({n(P9c[0],0)}, {n(P9c[1],2)}) N", ["W1", "R1"]],
        ["ΣFx", f"Aₓ + 60 + 25 = 0   →   Aₓ = {n(p9_Ax,0)} N (left)", ["E1"]],
        ["ΣFy", f"A_y + 200 − 80 + {n(P9c[1],2)} − {n(W9,0)} = 0   →   A_y = {n(p9_Ay,4)} N", ["E1"]],
        ["ΣM about A", f"M_A + 200(1) − 80(2) + {n(P9c[1],2)}(3) − {n(W9,0)}(1.5) = 0\nM_A = {n(p9_MA,1)} N·m (counter-clockwise)", ["E2", "RB1"]],
     ],
     "ans": f"Aₓ = {n(abs(p9_Ax),0)} N (left), A_y = {n(p9_Ay,4)} N (up), M_A = {n(p9_MA,1)} N·m counter-clockwise",
     "check": "Matches the sheet."},
]

import w3x  # extra practice sheet
Q += w3x.Q
