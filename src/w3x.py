"""Week 3: extra practice questions (moments, idealised loads, supports, rigid-body equilibrium).

Each step here is [heading, working, formula ids, plain-English reason]; the reasons go to explain.py's table.
"""
from common import *
from svg import Fig
import explain

CCW = "Sign convention: counter-clockwise moments positive, x right, y up."


def cross(p, F):
    return p[0] * F[1] - p[1] * F[0]


# ---------------------------------------------------------------- numbers
# 1: bracket fixed at O, post 1.5 m, arm 2 m
a1 = cross((0, 1.5), (-250, 0))
b1 = cross((2, 1.5), (0, -300))
P1 = (400 * cos(60), 400 * sin(60))
c1 = cross((2, 1.5), P1)
m1 = a1 + b1 + c1
# 2: 2 kN/m over 0..3, triangle 0 -> 6 kN/m over 3..6
u2, t2 = 2 * 3, 0.5 * 6 * 3
R2, x2 = u2 + t2, (u2 * 1.5 + t2 * 5) / (u2 + t2)
B2 = R2 * x2 / 6
A2 = R2 - B2
# 3: roller B on a 30 degree plane rising to the right, so N pushes up-left
N3 = 10 * 2 / (5 * cos(30))
Ax3, Ay3 = N3 * sin(30), 10 - N3 * cos(30)
# 4: cantilever
w4 = 0.5 * 3 * 4
P4 = (5 * cos(30), -5 * sin(30))
Ax4, Ay4 = -P4[0], w4 - P4[1]
M4 = w4 * 8 / 3 - 4 * P4[1] - 4
# 5: offset force
P5 = (800 * cos(30), -800 * sin(30))
m5 = cross((2, 0.15), P5)
B5 = (-m5 + 1200 + 400 * 5) / 6
Ax5, Ay5 = -P5[0], 400 + 400 - B5
# 6: lever
s6 = 4000 * 0.030
F6 = (s6 * 0.12 - 50 * 0.06) / 0.2
Ax6, Ay6 = 50 - s6, F6
# 7: cable B(5, 0) -> C(0, 3.75)
T7 = (10 * 2.5 + 6 * 4) / (0.6 * 5)
Ax7, Ay7 = 0.8 * T7, 16 - 0.6 * T7
# 8: arm AB 0.8 m at 50 degrees, triangle 0 -> 120 N/m over 2 m, 50 N·m clockwise
h8 = 0.8 * sin(50)
w8 = 0.5 * 120 * 2
F8 = (w8 * 4 / 3 + 50) / h8
Ax8, Ay8 = F8, w8


def check():
    # sheet answers
    for got, want, what in (
            (m1, 167.8205, "X1"), (R2, 15, "X2 R"), (x2, 3.6, "X2 x"), (A2, 6, "X2 A"), (B2, 9, "X2 B"),
            (N3, 4.6188, "X3 N"), (Ax3, 2.3094, "X3 Ax"), (Ay3, 6, "X3 Ay"),
            (-Ax4, 4.3301, "X4 Ax"), (Ay4, 8.5, "X4 Ay"), (M4, 22, "X4 M"),
            (-Ax5, 692.8203, "X5 Ax"), (Ay5, 116.0128, "X5 Ay"), (B5, 683.9872, "X5 By"),
            (F6, 57, "X6 P"), (-Ax6, 70, "X6 Ax"), (Ay6, 57, "X6 Ay"),
            (T7, 16.3333, "X7 T"), (Ax7, 13.0667, "X7 Ax"), (Ay7, 6.2, "X7 Ay"),
            (F8, 342.6694, "X8 F"), (Ax8, 342.6694, "X8 Ax"), (Ay8, 120, "X8 Ay")):
        same(got, want, rel=1e-5, what="W3 " + what)
    # equations not used in the worked steps
    assert abs(-A2 * 6 + u2 * 4.5 + t2 * 1) < 1e-9                       # X2 ΣM about B
    assert abs(-Ay3 * 5 + 10 * 3) < 1e-9                                  # X3 ΣM about B
    assert abs(M4 - Ay4 * 4 + w4 * (4 / 3) + 4) < 1e-9                    # X4 ΣM about B
    assert abs(-Ay5 * 6 + cross((-4, 0.15), P5) - 1200 + 400 * 1) < 1e-9  # X5 ΣM about B
    assert abs(Ay6 * 0.2 - s6 * 0.12 + 50 * 0.06) < 1e-9                  # X6 ΣM about the point below P, level with A
    assert abs(-Ay7 * 5 + 10 * 2.5 + 6 * 1) < 1e-9                        # X7 ΣM about B
    assert abs(Ax8 * h8 + Ay8 * 0.8 * cos(50) - w8 * (0.8 * cos(50) + 4 / 3) - 50) < 1e-9  # X8 ΣM about B


# ---------------------------------------------------------------- figures
def fig1():
    f = Fig(-1.0, 3.0, -0.2, 2.9, maxH=290)
    f.line((0, 0), (0, 1.5)).line((0, 1.5), (2, 1.5)).wall((0, 0), "bottom", h=40)
    f.arrow((0.95, 1.5), (0.05, 1.5), "250 N", dx=0, dy=-12)
    f.arrow((2, 2.5), (2, 1.55)).text((2, 2.5), "300 N", dx=-12, dy=-12)
    e = (2 + 0.95 * cos(60), 1.5 + 0.95 * sin(60))
    f.arrow((2, 1.5), e).text(e, "400 N", dx=14, dy=-12)
    f.dash((2, 1.5), (2.9, 1.5)).angle((2, 1.5), 0, 60, r=26, label="60°", lr=46)
    f.text((0, 0), "O", dx=-30, dy=-8)
    f.dim((-0.75, 0), (-0.75, 1.5), "1.5 m", off=0).dim((0, 1.0), (2, 1.0), "2 m", off=0)
    return f.svg("Bracket fixed at O: a 1.5 m post with a 2 m arm. 250 N pulls left along the arm; 300 N (down) and 400 N (60° above horizontal) act at the end.")


def fig2():
    f = Fig(-0.6, 6.6, -1.5, 2.6, maxH=230)
    f.line((0, 0), (6, 0)).pin((0, 0)).roller((6, 0))
    f.udl((0, 0), (3, 0), 0.65, "2 kN/m", n=6).udl((3, 0), (6, 0), 0.0, None, n=6, h2=1.95)
    f.text((6, 1.95), "6 kN/m", dx=-8, dy=-12)
    f.text((0, 0), "A", dx=-16, dy=-8).text((6, 0), "B", dx=16, dy=-8)
    f.dim((0, -1.1), (3, -1.1), "3 m", off=0).dim((3, -1.1), (6, -1.1), "3 m", off=0)
    return f.svg("Pin at A, roller at B. A uniform 2 kN/m covers the first 3 m; a triangular load rises from 0 to 6 kN/m over the last 3 m.")


def fig3():
    f = Fig(-0.6, 6.5, -1.9, 1.9, maxH=230)
    f.line((0, 0), (5, 0)).pin((0, 0))
    f.arrow((2, 1.4), (2, 0.08)).text((2, 1.4), "10 kN", dy=-12)
    x, y = f.P((5, 0))
    ux, uy, nx, ny = cos(30), -sin(30), sin(30), cos(30)    # px: along the plane (up-right), and away from the beam
    at = lambda d, t: (x + nx * d + ux * t, y + ny * d + uy * t)
    pt = lambda p: f"{p[0]:.1f},{p[1]:.1f}"
    f.raw(f'<polygon class="sup" points="{x:.1f},{y:.1f} {pt(at(11, -9))} {pt(at(11, 9))}"/>')
    for t in (-5, 5):
        c = at(14, t)
        f.raw(f'<circle class="sup" cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3"/>')
    p, q = at(17, -24), at(17, 24)
    f.raw(f._hatch(*p, *q, 1))
    f.raw(f'<line class="aux" x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{p[0]+84:.1f}" y2="{p[1]:.1f}"/>')
    f.raw(f._t(p[0] + 70, p[1] - 6, "30°"))
    f.hinge((5, 0))
    f.text((0, 0), "A", dx=-16, dy=-8).text((5, 0), "B", dx=0, dy=-16)
    f.dim((0, -1.4), (2, -1.4), "2 m", off=0).dim((2, -1.4), (5, -1.4), "3 m", off=0)
    return f.svg("Beam with a pin at A and a roller at B on a plane that rises to the right at 30°. 10 kN acts down 2 m from A.")


def fig4():
    f = Fig(-0.4, 5.6, -1.6, 2.2, maxH=230)
    f.wall((0, 0), "left", h=64).line((0, 0), (4, 0))
    f.udl((0, 0), (4, 0), 0.0, None, n=8, h2=1.2)
    f.text((3.4, 1.2), "3 kN/m", dx=-6, dy=-12)
    f.moment((4, 0), None, ccw=True, r=20)
    f.text((4, 0), "4 kN·m", dx=56, dy=-30)
    e = (4 + 1.2 * cos(30), -1.2 * sin(30))
    f.arrow((4, 0), e).text(e, "5 kN", dx=8, dy=16)
    f.dash((4, 0), (5.4, 0)).text((5.4, 0), "30°", dx=-4, dy=12)
    f.text((0, 0), "A", dx=14, dy=14).text((4, 0), "B", dx=-20, dy=22)
    f.dim((0, -1.1), (4, -1.1), "4 m", off=0)
    return f.svg("Cantilever fixed at A. Triangular load from 0 to 3 kN/m, a 5 kN pull 30° below horizontal at B, and a 4 kN·m counter-clockwise couple at B.")


def fig5():
    f = Fig(-0.6, 6.6, -1.9, 2.0, maxH=230)
    f.line((0, 0), (6, 0)).pin((0, 0)).roller((6, 0))
    f.line((2, 0), (2, 0.25))
    s = (2 - 1.4 * cos(30), 0.25 + 1.4 * sin(30))
    f.arrow(s, (2, 0.25)).text(s, "800 N", dx=0, dy=-12)
    f.dash((0.9, 0.25), (2, 0.25)).angle((2, 0.25), 150, 180, r=34, label="30°", lr=52, dy=3)
    f.line((2.08, 0.15), (2.45, 1.0), "aux").text((2.45, 1.0), "0.15 m", dx=10, dy=-10)
    f.moment((3.2, 0), "1.2 kN·m", ccw=False, dx=0, dy=34)
    f.udl((4, 0), (6, 0), 0.8, "200 N/m", n=5)
    f.text((0, 0), "A", dx=-16, dy=-8).text((6, 0), "B", dx=18, dy=-8)
    for i in range(3):
        f.dim((2 * i, -1.5), (2 * i + 2, -1.5), "2 m", off=0)
    return f.svg("Pin at A, roller at B. 800 N acts 0.15 m above the beam line at 2 m, then a 1.2 kN·m clockwise couple, then 200 N/m over the last 2 m. (The bracket height is not to scale.)")


def fig6():
    f = Fig(-0.22, 0.28, -0.08, 0.16, maxH=260)
    f.line((-0.2, 0), (0, 0)).line((0, 0), (0, 0.135)).pin((0, 0))
    f.line((-0.1, 0.06), (0, 0.06), "sup").wall((-0.1, 0.06), "left", h=26).text((-0.05, 0.06), "link", dy=-10)
    f.spring((0, 0.12), (0.18, 0.12), coils=7).wall((0.18, 0.12), "right", h=30).text((0.1, 0.12), "k = 4 kN/m", dy=-18)
    f.arrow((-0.2, 0.09), (-0.2, 0.004)).text((-0.2, 0.09), "P", dy=-12)
    f.text((0, 0), "A", dx=18, dy=4)
    f.dim((0.23, 0.0), (0.23, 0.06), "60 mm", off=0, dx=14).dim((0.23, 0.06), (0.23, 0.12), "60 mm", off=0, dx=14)
    f.dim((-0.2, -0.06), (0, -0.06), "200 mm", off=0)
    return f.svg("Lever pinned at A. P acts down 200 mm left of A; a horizontal link pulls left 60 mm above A; a stretched spring pulls right 120 mm above A.")


def fig7():
    f = Fig(-0.6, 6.2, -1.3, 4.1, maxH=310)
    f.wall((0, 1.9), "left", h=230).line((0, 0), (5, 0)).hinge((0, 0))
    f.line((5, 0), (0, 3.75), "sup")
    f.udl((0, 0), (5, 0), 0.55, None, n=10).text((1.2, 0.55), "2 kN/m", dy=-12)
    f.arrow((4, 1.9), (4, 0.6)).text((4, 1.9), "6 kN", dx=4, dy=-12)
    f.text((0, 0), "A", dx=12, dy=16).text((5, 0), "B", dx=12, dy=14).text((0, 3.75), "C", dx=16, dy=-2)
    f.dim((5.5, 0), (5.5, 3.75), "3.75 m", off=0, dx=12)
    f.dim((0, -0.95), (4, -0.95), "4 m", off=0).dim((4, -0.95), (5, -0.95), "1 m", off=0)
    return f.svg("Beam pinned to the wall at A and held by cable BC, with 2 kN/m over its 5 m length and 6 kN down 4 m from A.")


def fig8():
    f = Fig(-1.2, 2.9, -0.8, 1.3, maxH=230)
    B = (-0.8 * cos(50), 0.8 * sin(50))
    f.line(B, (0, 0)).line((0, 0), (2, 0)).pin((0, 0))
    f.line((-1.1, B[1]), B, "sup").wall((-1.1, B[1]), "left", h=30).hinge(B)
    f.udl((0, 0), (2, 0), 0.0, None, n=8, h2=0.6).text((2, 0.6), "120 N/m", dx=-10, dy=-12)
    f.moment((2, 0), None, ccw=False, r=18).text((2, 0), "50 N·m", dx=48, dy=0)
    f.text((0, 0), "A", dx=22, dy=12).text(B, "B", dx=8, dy=-14).text((-1.1, B[1]), "C", dx=4, dy=-24).text((2, 0), "D", dx=-2, dy=16)
    f.text((B[0] / 2, B[1] / 2), "0.8 m", dx=32, dy=-10)
    f.dash((0, 0), (-0.8, 0)).angle((0, 0), 130, 180, r=28, label="50°", lr=46)
    f.dim((0, -0.6), (2, -0.6), "2 m", off=0)
    return f.svg("Mechanism pinned at A. Arm AB (0.8 m, 50° above horizontal) is held by the horizontal link BC; arm AD carries a triangular load up to 120 N/m and a 50 N·m clockwise couple at D.")


# ---------------------------------------------------------------- questions
OK = "Matches the sheet."
Q = [
    {"src": "Practice Extra Q1", "title": "Resultant moment on an L-shaped bracket",
     "text": "An L-shaped bracket is fixed to the ground at O. It has a 1.5 m vertical post and a 2 m horizontal arm to the right at the top. A 250 N force acts to the left along the arm. At the free end, 300 N acts straight down and 400 N pulls up-right at 60° above the horizontal. Neglecting thickness, find the resultant moment about O.",
     "fig": fig1(),
     "steps": [
        ["Coordinates and convention", "Put the origin at O. The arm is at y = 1.5 m and its free end is at (2, 1.5) m.\n" + CCW, [], "Measuring every position from O means M = x·Fy − y·Fx gives each moment directly, sign included."],
        ["The 250 N force", f"It is horizontal, so only its height matters: M = −y·Fx = −1.5(−250) = {n(a1,0)} N·m", ["RB1"], "It can slide along its own line without changing its moment, so it doesn't matter where on the arm it acts."],
        ["The 300 N force", f"It is vertical, so only its horizontal distance matters: M = 2(−300) = {n(b1,0)} N·m", ["RB1"], "It pushes down to the right of O, which turns the bracket clockwise, so the moment is negative."],
        ["The 400 N force", f"Components: ({n(P1[0],0)}, {n(P1[1],3)}) N\nM = 2(200√3) − 1.5(200) = 400√3 − 300 = {n(c1,4)} N·m", ["R1", "RB1"], "Split it first. Its vertical part turns the bracket counter-clockwise and its horizontal part clockwise."],
        ["Resultant", f"ΣM_O = 375 − 600 + 400√3 − 300 = 400√3 − 525 = {n(m1,4)} N·m", ["RB1"], "Add the three with their signs. The total is positive, so the resultant is counter-clockwise."],
     ],
     "ans": f"M_O = {n(m1,4)} N·m counter-clockwise", "check": "The sheet prints 167.8205 N·m; the exact value 400√3 − 525 is 167.8203 N·m (a rounding difference in the last digit)."},

    {"src": "Practice Extra Q2", "title": "Uniform plus triangular load",
     "text": "A 6 m beam has a pin at A and a roller at B. It carries 2 kN/m over the first 3 m, then a triangular load rising from 0 to 6 kN/m over the last 3 m.\n(a) Replace the loading with one equivalent point force and give its distance from A.\n(b) Use it to find the reactions at A and B.",
     "fig": fig2(),
     "steps": [
        ["Resultant of each part", f"Uniform: 2 × 3 = {n(u2,0)} kN at 1.5 m from A\nTriangle: ½ × 6 × 3 = {n(t2,0)} kN at 3 + ⅔ × 3 = 5 m from A", ["RB2"], "Each resultant is the area under its load, acting at that area's centroid. The triangle's is ⅔ of the way from its zero end."],
        ["(a) Size of the single force", f"F_R = {n(u2,0)} + {n(t2,0)} = {n(R2,0)} kN down", ["E1"], "The single force must push down as hard as the two parts together."],
        ["(a) Where it acts", f"x̄ = (6 × 1.5 + 9 × 5)/15 = 54/15 = {n(x2,1)} m from A", ["RB1"], "It must also have the same moment about A as the two parts, and that fixes its position."],
        ["(b) ΣM about A", f"6B_y − 15(3.6) = 0   →   B_y = {n(B2,0)} kN", ["E2", "RB1"], "Taking moments about A removes both pin reactions, leaving only B_y."],
        ["(b) Force balance", f"ΣFx: Aₓ = 0\nΣFy: A_y = 15 − 9 = {n(A2,0)} kN", ["E1"], "No load is horizontal, so Aₓ is zero. A_y carries the rest of the vertical load."],
        ["Check with ΣM about B", "−6(6) + 6(4.5) + 9(1) = 0 ✓", ["E2"], "This uses the original two parts instead of the single force, so it tests part (a) as well."],
     ],
     "ans": f"(a) F_R = {n(R2,0)} kN, x̄ = {n(x2,1)} m. (b) Aₓ = 0 kN, A_y = {n(A2,0)} kN, B_y = {n(B2,0)} kN", "check": OK},

    {"src": "Practice Extra Q3", "title": "Roller on an inclined surface",
     "text": "A 5 m beam has a pin at A and, at B, a roller on a surface that rises to the right at 30° to the horizontal. 10 kN acts down 2 m from A.\n(a) How many unknown reactions does each support give? Sketch the free-body diagram.\n(b) Find the reactions. The force at B is perpendicular to the inclined surface.",
     "fig": fig3(),
     "steps": [
        ["(a) Unknowns", "Pin A: two (Aₓ and A_y). Roller B: one (N_B). Three unknowns and three equations, so it is determinate.", ["RB3"], "A pin stops movement in two directions. A roller only pushes square to its surface."],
        ["(a) Direction of N_B", "The surface rises to the right at 30°, so its normal leans left, 30° from the vertical.\nForce on the beam at B: N_B(−sin 30°, cos 30°)\nFBD: Aₓ right and A_y up at A, 10 kN down at 2 m, N_B up-left at B.", ["R1", "RB3"], "Tilting a surface by 30° tilts its normal by 30°. The roller pushes the beam away from the surface, so up and to the left."],
        ["(b) ΣM about A", f"5(N_B cos 30°) − 10(2) = 0   →   N_B = {n(N3,4)} kN", ["E2", "RB1"], "B is level with A, so the horizontal part of N_B passes through A and has no moment."],
        ["(b) ΣFx", f"Aₓ − N_B sin 30° = 0   →   Aₓ = {n(Ax3,4)} kN (right)", ["E1"], "The sloped roller pushes the beam left, so the pin must push back to the right."],
        ["(b) ΣFy", f"A_y + N_B cos 30° − 10 = 0   →   A_y = {n(Ay3,0)} kN (up)", ["E1"], "The vertical part of N_B is 4 kN, so A carries the other 6 kN."],
        ["Check with ΣM about B", "−6(5) + 10(3) = 0 ✓", ["E2"], "This equation wasn't used above, so it is an independent check."],
     ],
     "ans": f"(a) Pin A gives two unknowns and roller B gives one. (b) N_B = {n(N3,4)} kN, Aₓ = {n(Ax3,4)} kN (right), A_y = {n(Ay3,0)} kN (up)", "check": OK},

    {"src": "Practice Extra Q4", "title": "Cantilever with a triangular load, a force and a couple",
     "text": "A 4 m cantilever is fixed to a wall at A. It carries a load rising from 0 at A to 3 kN/m at the free end B, a 5 kN force at B pointing down-right at 30° below the horizontal, and a 4 kN·m counter-clockwise couple at B. Find the reactions at A.",
     "fig": fig4(),
     "steps": [
        ["Supports and resultant", f"Fixed support: Aₓ, A_y and M_A.\nTriangle: ½ × 3 × 4 = {n(w4,0)} kN at ⅔ × 4 = 8/3 m from A", ["RB2", "RB3"], "A fixed end also stops rotation, so it supplies a moment as well as two forces."],
        ["Components of the 5 kN", f"({n(P4[0],4)}, {n(P4[1],1)}) kN", ["R1"], "The force is 30° from the horizontal, so cos 30° goes with x and sin 30° with y."],
        ["ΣFx", f"Aₓ + {n(P4[0],4)} = 0   →   Aₓ = {n(Ax4,4)} kN (acts left)", ["E1"], "The pull at B is to the right, so the wall holds the beam back to the left."],
        ["ΣFy", f"A_y − 6 − 2.5 = 0   →   A_y = {n(Ay4,1)} kN (up)", ["E1"], "The wall carries all the downward load: the triangle plus the vertical part of the 5 kN."],
        ["ΣM about A", f"M_A − 6(8/3) − 2.5(4) + 4 = 0\nM_A = 16 + 10 − 4 = {n(M4,0)} kN·m", ["E2", "RB1"], "The couple adds +4 wherever it is applied. The horizontal part of the 5 kN passes through A, so it has no moment."],
     ],
     "ans": f"Aₓ = {n(-Ax4,4)} kN (left), A_y = {n(Ay4,1)} kN (up), M_A = {n(M4,0)} kN·m counter-clockwise", "check": OK},

    {"src": "Practice Extra Q5", "title": "Offset force, couple and uniform load",
     "text": "A 6 m beam has a pin at A and a roller at B. An 800 N force points down-right at 30° below the horizontal; it acts through a bracket 2 m from A, at a point 0.15 m above the line AB. The beam also carries a 1.2 kN·m clockwise couple and 200 N/m over its last 2 m. Find the reactions.",
     "fig": fig5(),
     "steps": [
        ["Components and resultant", f"800 N: ({n(P5[0],3)}, {n(P5[1],0)}) N at (2, 0.15) m\nUniform load: 200 × 2 = 400 N at 5 m from A. Couple: 1200 N·m clockwise.\n" + CCW, ["R1", "RB2"], "Change everything to newtons and metres first: 1.2 kN·m is 1200 N·m."],
        ["ΣFx", f"Aₓ + {n(P5[0],3)} = 0   →   Aₓ = {n(Ax5,3)} N (acts left)", ["E1"], "Only the pin can resist the horizontal push, because the roller at B is free to roll."],
        ["Moment of the 800 N about A", f"x·Fy − y·Fx = 2(−400) − 0.15({n(P5[0],3)}) = −800 − 60√3 = {n(m5,4)} N·m", ["RB1"], "Because the force acts above AB, its horizontal part also turns the beam. The small offset adds 60√3 N·m."],
        ["ΣM about A", f"6B_y − 800 − 60√3 − 1200 − 400(5) = 0\nB_y = (4000 + 60√3)/6 = {n(B5,4)} N", ["E2"], "All the loads turn the beam clockwise about A, so B_y must balance them all."],
        ["ΣFy", f"A_y + B_y − 400 − 400 = 0   →   A_y = {n(Ay5,4)} N (up)", ["E1"], "Downward load is 400 N from the angled force and 400 N from the uniform load. B has already taken most of it."],
        ["Check with ΣM about B", "The moments of A_y, the 800 N force, the couple and the uniform load about B add to zero ✓", ["E2"], "B wasn't used as a moment centre, so this tests A_y on its own."],
     ],
     "ans": f"Aₓ = {n(-Ax5,3)} N (left), A_y = {n(Ay5,4)} N (up), B_y = {n(B5,4)} N (up)", "check": OK},

    {"src": "Practice Extra Q6", "title": "Lever with a spring and a link",
     "text": "An L-shaped lever is pinned at A. A vertical force P acts down 200 mm to the left of A. On the upright arm, a horizontal link 60 mm above A pulls left with 50 N, and a spring 120 mm above A (k = 4 kN/m, stretched 30 mm) pulls right. Find P and the reactions at A.",
     "fig": fig6(),
     "steps": [
        ["Spring force", f"F_s = kx = 4000 × 0.030 = {n(s6,0)} N (right)", ["S1"], "Use N/m and metres. A stretched spring pulls the lever towards its wall, to the right."],
        ["ΣM about A", f"P(0.2) + 50(0.06) − 120(0.12) = 0\n0.2P = 14.4 − 3   →   P = {n(F6,0)} N", ["E2", "RB1"], "The spring turns the lever clockwise. P and the link both turn it counter-clockwise, so they share the job."],
        ["ΣFx", f"Aₓ + 120 − 50 = 0   →   Aₓ = {n(Ax6,0)} N (acts left)", ["E1"], "The spring pulls right harder than the link pulls left, so the pin makes up the difference."],
        ["ΣFy", f"A_y − P = 0   →   A_y = {n(Ay6,0)} N (up)", ["E1"], "P is the only vertical load, so the pin alone holds it up."],
     ],
     "ans": f"P = {n(F6,0)} N, Aₓ = {n(-Ax6,0)} N (left), A_y = {n(Ay6,0)} N (up)", "check": OK},

    {"src": "Practice Extra Q7", "title": "Beam held by a cable to the wall",
     "text": "A 5 m horizontal beam is pinned to a wall at A and held at its end B by cable BC, where C is on the wall 3.75 m above A. It carries 2 kN/m over its full length and 6 kN down at 4 m from A. Neglecting thickness, find the cable tension and the reactions at A.",
     "fig": fig7(),
     "steps": [
        ["Direction of the cable", "BC = √(5² + 3.75²) = 6.25 m, so the cable pulls B along (−5, 3.75)/6.25 = (−0.8, 0.6)", ["R1"], "A cable only pulls along its own line. It is a 3-4-5 triangle scaled by 1.25, so the parts are 0.8 and 0.6."],
        ["Resultant of the uniform load", "2 × 5 = 10 kN at 2.5 m from A", ["RB2"], "A uniform load acts as one force at the middle of its length."],
        ["ΣM about A", f"0.6T(5) − 10(2.5) − 6(4) = 0   →   T = {n(T7,4)} kN", ["E2", "RB1"], "At B, the horizontal part of the tension points straight at A, so only the vertical part has a moment."],
        ["ΣFx", f"Aₓ − 0.8T = 0   →   Aₓ = {n(Ax7,4)} kN (right)", ["E1"], "The cable pulls the beam into the wall, so the pin pushes back to the right."],
        ["ΣFy", f"A_y + 0.6T − 16 = 0   →   A_y = {n(Ay7,1)} kN (up)", ["E1"], "The cable lifts 9.8 kN of the 16 kN and the pin takes the rest."],
        ["Check with ΣM about B", "−6.2(5) + 10(2.5) + 6(1) = 0 ✓", ["E2"], "The cable passes through B, so this tests A_y without using T."],
     ],
     "ans": f"T_BC = {n(T7,4)} kN, Aₓ = {n(Ax7,4)} kN (right), A_y = {n(Ay7,1)} kN (up)", "check": OK},

    {"src": "Practice Extra Q8", "title": "Two-arm mechanism held by a link",
     "text": "A rigid two-arm mechanism is pinned at A. Arm AB is 0.8 m long and rises up-left at 50° above the horizontal; B is held by a horizontal link BC to a wall on the left. Arm AD is horizontal, 2 m long to the right, with a load rising from 0 at A to 120 N/m at D and a 50 N·m clockwise couple at D. Find the force in BC and the reactions at A.",
     "fig": fig8(),
     "steps": [
        ["Resultant of the triangular load", f"½ × 120 × 2 = {n(w8,0)} N at ⅔ × 2 = 4/3 m from A", ["RB2"], "The load is zero at A, so its resultant is two thirds of the way along towards D."],
        ["Lever arm of the link force", f"F_BC is horizontal, so its arm is the height of B: 0.8 sin 50° = {n(h8,4)} m", ["RB1"], "The moment arm is the perpendicular distance from A to the line of the force, not the 0.8 m length."],
        ["ΣM about A", f"F_BC(0.8 sin 50°) − 120(4/3) − 50 = 0\nF_BC = 210/(0.8 sin 50°) = {n(F8,4)} N, pulling B left (the link is in tension)", ["E2"], "Load and couple both turn it clockwise, so the link has to pull B left to turn it back."],
        ["ΣFx", f"Aₓ − F_BC = 0   →   Aₓ = {n(Ax8,4)} N (right)", ["E1"], "The link is the only other horizontal force, so the pin balances it exactly."],
        ["ΣFy", f"A_y − 120 = 0   →   A_y = {n(Ay8,0)} N (up)", ["E1"], "A couple has no net force, so the pin only carries the 120 N."],
     ],
     "ans": f"F_BC = {n(F8,4)} N (tension), Aₓ = {n(Ax8,4)} N (right), A_y = {n(Ay8,0)} N (up)", "check": OK},
]

for _q in Q:
    explain.EXPLAIN[3][_q["src"]] = [s.pop() for s in _q["steps"]]
