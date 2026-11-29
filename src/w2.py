"""Week 2: Spring and pulley systems."""
from common import *
from svg import Fig

F = [
    ["S4", "Spring length", "L = L₀ + x   (stretched length = unstretched length + deformation)",
     "ENG1011 2026 Oct Sem Week 2 Workshop 2 slides, Q2 working (L_f = L_i + x)", 2],
    ["P2", "Ideal pulley and cable", "One continuous cable over weightless, frictionless pulleys has the same tension T everywhere",
     "W2 Workshop questions sheet: Key points 2", 2],
    ["FR1", "Kinetic friction", "F_f = μk N",
     "Given in W2 Practice Q7 (standard result, not on the formula sheet)", 2],
]

# ---------------------------------------------------------------- numbers
# Workshop Q1: hoist
W1_W = 3000.0
w1_T1 = W1_W / 3
w1_T2 = 2 * w1_T1
w1_T3 = 2 * w1_T1
w1_rise = 3 / 3

# Workshop Q2 / Practice Q4 geometry: C is 2 m left and 2 m up of D, B is 3 m right and 2 m up.
def crate_spring(m, k):
    W = m * g
    LB = sqrt(13)
    # x: -T_C/√2 + F·3/√13 = 0 ; y: T_C/√2 + F·2/√13 = W  → F·5/√13 = W
    Fs = W * LB / 5
    TC = Fs * (3 / LB) * sqrt(2)
    x = Fs / k
    return W, Fs, TC, x, LB - x

w2 = crate_spring(50, 600)
p4 = crate_spring(40, 180)

# Workshop Q3: lamp, every tension as a multiple of the lamp weight W
r_DF, r_DE = 1.0, 1 / sin(30)
r_CD = r_DE * cos(30)
# knot C: x: -0.6 T_AC - cos45 T_BC + T_CD = 0 ; y: 0.8 T_AC - sin45 T_BC = 0
r_AC, r_BC = solve([[-0.6, -cos(45)], [0.8, -sin(45)]], [-r_CD, 0])
ratios = {"DF": r_DF, "DE": r_DE, "CD": r_CD, "AC": r_AC, "BC": r_BC}
w3_W = 900 / max(ratios.values())
w3_m = w3_W / g

# Practice Q1
p1_TAB = 600 * 0.6 / cos(30)        # vertical: T_AB cos30 = 600·(3/5)
p1_F = p1_TAB * sin(30) + 600 * 0.8  # horizontal
p1_k = p1_F / 0.2

# Practice Q2
p2_W = 1 * g
p2_F = p2_W / 0.8
p2_x = p2_F / 10
p2_N = p2_F * 0.6

# Practice Q3
Dx, Dy = 0.3 * cos(15), -0.3 * sin(15)
p3_L = sqrt(Dx ** 2 + (0.4 - Dy) ** 2)
p3_x = p3_L - 0.5
p3_F = 500 * p3_x

# Practice Q5
p5_T = 40 * g
p5_mA = p5_T * sin(30) / g
p5_TD = p5_T * cos(30)

# Practice Q6
p6_W = 50 * g
p6_P = p6_W / 3

# Practice Q7
p7_N = 500 * g
p7_Ff = 0.25 * p7_N
p7_T = p7_Ff / 3

# Practice Q8
p8_W = 150 * g
p8_MA = 4
p8_F = p8_W / p8_MA
p8_d = 2.5 * p8_MA

# Practice Q9
p9_W = 5 * g
p9_L = sqrt(0.2 ** 2 + 0.15 ** 2)
p9_sin = 0.15 / p9_L
p9_T = p9_W / (2 * p9_sin)


def check():
    same(w1_T1, 1000, what="W2 WQ1 T1")
    same(w1_rise, 1, what="W2 WQ1 rise")
    same(w2[1], 353.344, rel=2e-5, what="W2 WQ2 F_DB slide")
    same(w2[3], 0.5889, rel=1e-4, what="W2 WQ2 x slide")
    assert abs(w2[4] - 3.0166) < 5e-5 and abs(w2[4] - 3.0160) > 5e-4  # slide prints 3.0160
    same(r_AC, 1.2372, rel=1e-4, what="AC ratio slide")
    same(r_BC, 1.4, rel=1e-3, what="BC ratio slide")
    same(w3_m, 45.918, rel=1e-5, what="WQ3 mass slide")
    same(p1_k, 3439.23, rel=1e-6, what="PQ1")
    same(p2_x, 1.225, what="PQ2")
    same(p3_F, 29.3370, rel=2e-5, what="PQ3")
    same(p4[4], 2.0351, rel=3e-5, what="PQ4")
    same(p5_mA, 20, what="PQ5")
    same(p6_P, 163.3333, rel=1e-6, what="PQ6")
    same(p7_T, 408.333, rel=1e-6, what="PQ7")
    same(p8_d, 10, what="PQ8")
    same(p9_T, 40.8333, rel=1e-6, what="PQ9")
    # substitute back into the equation not used
    assert abs(-p4[2] / sqrt(2) + p4[1] * 3 / sqrt(13)) < 1e-9
    assert abs(0.8 * r_AC - sin(45) * r_BC) < 1e-12
    assert abs(p1_TAB * cos(30) - 360) < 1e-9


# ---------------------------------------------------------------- figures
def fig_hoist():
    f = Fig(-0.2, 6.2, -0.3, 12.8, W=340, maxH=330)
    f.wall((2.3, 11.6), "left", h=40)
    f.line((1.4, 10.0), (2.3, 10.0), "sup").line((2.3, 10.0), (2.3, 12.6), "sup")
    f.line((2.0, 10.0), (2.0, 7.0), "mem")            # T2 hanger
    f.line((1.4, 7.0), (1.4, 2.6), "mem")             # P1 left to crate
    f.line((2.6, 7.0), (2.6, 4.5), "mem")             # P1 right to P2 left
    f.line((3.8, 4.5), (3.8, 11.4), "mem")            # P2 right to motor
    f.line((3.2, 4.5), (3.2, 2.6), "mem")             # P2 axle to crate (T3)
    f.pulley((2.0, 7.0), 0.6).pulley((3.2, 4.5), 0.6)
    f.circle((3.1, 11.4), 0.7, "pul").text((3.1, 11.4), "M", dx=0, dy=-1)
    f.rect((0.9, 0.4), (3.7, 2.6))
    f.line((0.7, 0.0), (0.7, 3.2), "sup").line((3.9, 0.0), (3.9, 3.2), "sup")
    f.text((2.3, 1.5), "3000 N")
    f.text((2.0, 8.6), "T₂", dx=-14).text((3.8, 8.0), "T₁", dx=14).text((3.2, 3.5), "T₃", dx=14)
    f.text((1.4, 4.6), "T₁", dx=-14).text((2.6, 5.8), "T₁", dx=13)
    f.text((2.0, 7.0), "P1", dx=-24, dy=-10).text((3.2, 4.5), "P2", dx=-24, dy=8)
    return f.svg("Motor hoist redrawn. One rope runs from the motor M under P2, over P1 and down to the crate; P1 hangs on T₂ and P2 holds the crate on T₃.")


def fig_boxes():
    """Seven mini hoists with the cut boundary for systems A–G."""
    W = 560
    out = []
    boxes = {  # (x0, y0, x1, y1) in panel units
        "A": (1.3, 6.2, 2.7, 7.8), "B": (1.2, 6.2, 4.1, 8.0), "C": (2.5, 3.8, 3.9, 5.2),
        "D": (1.1, 3.7, 4.1, 8.0), "E": (0.6, 0.2, 4.1, 5.6), "F": (0.6, 0.2, 4.1, 3.1), "G": (0.6, 0.2, 4.1, 8.4),
    }
    pw, ph, s = 78, 150, 11
    parts = []
    for i, (lab, (x0, y0, x1, y1)) in enumerate(boxes.items()):
        ox, oy = 4 + i * 79, 22
        P = lambda x, y: (ox + x * s * 1.45, oy + (12.5 - y) * s)
        def L(a, b, c="mem"):
            (x1_, y1_), (x2_, y2_) = P(*a), P(*b)
            parts.append(f'<line class="{c}" x1="{x1_:.1f}" y1="{y1_:.1f}" x2="{x2_:.1f}" y2="{y2_:.1f}"/>')
        L((2.0, 10), (2.0, 7)); L((1.4, 7), (1.4, 2.6)); L((2.6, 7), (2.6, 4.5)); L((3.8, 4.5), (3.8, 11.4)); L((3.2, 4.5), (3.2, 2.6))
        L((1.4, 10), (2.3, 10), "sup"); L((2.3, 10), (2.3, 12.2), "sup")
        for (cx, cy) in ((2.0, 7.0), (3.2, 4.5)):
            x, y = P(cx, cy)
            parts.append(f'<circle class="pul" cx="{x:.1f}" cy="{y:.1f}" r="{0.6*s*1.2:.1f}"/>')
        x, y = P(3.1, 11.4)
        parts.append(f'<circle class="pul" cx="{x:.1f}" cy="{y:.1f}" r="{0.7*s:.1f}"/>')
        a, b = P(0.9, 2.6); c, d = P(3.7, 0.4)
        parts.append(f'<rect class="blk" x="{a:.1f}" y="{b:.1f}" width="{c-a:.1f}" height="{d-b:.1f}"/>')
        a, b = P(x0, y1); c, d = P(x1, y0)
        parts.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{c-a:.1f}" height="{d-b:.1f}" fill="none" class="load" stroke-dasharray="5 3"/>')
        parts.append(f'<text x="{ox+36:.1f}" y="14" text-anchor="middle">{lab}</text>')
    return (f'<figure class="wide"><svg viewBox="0 0 {W} 175" role="img" aria-label="Systems A to G">' + "".join(parts) +
            "</svg><figcaption>The seven cut boundaries (dashed): A pulley P1; B P1 with the motor rope passing through; C pulley P2; "
            "D both pulleys; E P2 with the crate; F the crate alone; G everything below the bracket.</figcaption></figure>")


def fig_crate(k_label, W_label):
    f = Fig(-2.6, 3.6, -1.5, 2.6, maxH=250)
    f.ceiling((-2.4, 2.0), (-1.6, 2.0)).ceiling((2.6, 2.0), (3.4, 2.0))
    f.dash((-2, 2), (3, 2))
    f.line((0, 0), (-2, 2))
    f.spring((0, 0), (3, 2), coils=7)
    f.line((0, 0), (0, -0.7))
    f.block((0, -1.05), 0.9, 0.7, W_label)
    f.node((0, 0), label="D", dx=-12, dy=8)
    f.node((-2, 2), label="C", dx=-10, dy=10).node((3, 2), label="B", dx=10, dy=10)
    f.dim((-2, 2), (0, 2), "2 m", off=22).dim((0, 2), (3, 2), "3 m", off=22)
    f.dim((-2, 0), (-2, 2), "2 m", off=16, dx=-6)
    f.text((1.5, 1.0), k_label, dx=40, dy=26)
    return f.svg(f"Cable DC and spring DB hold the crate at D ({k_label}).")


def fig_lamp(load):
    f = Fig(-0.2, 7.6, -2.6, 3.2, maxH=250)
    C, D = (1.5, 0.0), (4.0, 0.0)
    A = (C[0] - 1.5, C[1] + 2.0)
    B = (C[0] - 1.5, C[1] - 1.5)
    E = (D[0] + 3.0, D[1] + 3.0 * tan(30))
    f.wall((0, 0.25), "left", h=170)
    f.line(C, A).line(C, B).line(C, D).line(D, E)
    f.arrow(D, (4.0, -2.0), load, dx=34)
    f.node(C, label="C", dx=0, dy=-12).node(D, label="D", dx=0, dy=-12)
    f.text(A, "A", dx=12).text(B, "B", dx=12, dy=6).text(E, "E", dx=10, dy=-6)
    f.angle(B, 0, 45, r=24, label="45°", lr=40)
    f.angle(D, 0, 30, r=30, label="30°", lr=46)
    f.slope((0.4, 1.0), 3, 4, "3", "4", dx=28, dy=0)
    f.dash((B[0], B[1]), (B[0] + 1.0, B[1])).dash(D, (D[0] + 1.3, D[1]))
    return f.svg("Knots C and D. AC rises 4 up for 3 across, BC is at 45°, CD is horizontal and DE is at 30°.")


def fig_p1():
    f = Fig(-2.8, 2.2, -1.6, 2.2, maxH=240)
    A = (0, 0)
    f.wall((-2.6, 0), "left").spring((-2.6, 0), (-0.15, 0), coils=6)
    f.line(A, (1.0, 1.0 / tan(30) * 1.0))
    f.ceiling((0.8, 1.73), (1.3, 1.73))
    f.arrow(A, (1.2, -0.9), "600 N", dx=36, dy=-4)
    f.node(A, label="A", dx=-10, dy=12).text((1.0, 1.73), "B", dx=-12, dy=-8).text((-2.6, 0), "C", dx=12, dy=14)
    f.dash(A, (0, 1.3)).angle(A, 60, 90, r=34, label="30°", lr=50)
    f.slope((0.25, -0.45), 4, -3, "4", "3", dx=-40, dy=8)
    return f.svg("Ring A. Spring AC is horizontal, cable AB is 30° from the vertical and the 600 N load slopes 3 down for 4 across.")


def fig_p2():
    f = Fig(-1.2, 7.2, -1.0, 9.6, maxH=280)
    f.wall((-0.3, 3.5), "left", h=200)
    f.block((0.2, 0.0), 0.9, 0.9)
    f.spring((0.6, 0.2), (6.0, 8.0), coils=9)
    f.ceiling((5.4, 8.0), (6.6, 8.0))
    f.dim((0.2, 8.6), (6.0, 8.6), "6 m", off=0)
    f.dim((-0.9, 0.0), (-0.9, 8.0), "8 m", off=0, dx=-6)
    f.text((3.3, 4.1), "k = 10 N/m", dx=58, dy=8)
    f.text((0.2, 0.0), "1 kg", dy=26)
    return f.svg("Block against a smooth wall, held by a spring to a support 6 m across and 8 m up.")


def fig_p3():
    f = Fig(-0.22, 0.56, -0.2, 0.46, maxH=260)
    A, E = (0, 0), (0, 0.4)
    D = (Dx, Dy)
    Bp = (0.45 * cos(15), -0.45 * sin(15))
    f.wall((-0.02, 0.0), "left", h=30).wall((0.0, 0.42), "top", h=30)
    f.line(A, Bp)
    f.spring(E, D, coils=7)
    f.circle((Bp[0] + 0.03, Bp[1] - 0.008), 0.025)
    f.node(A, label="A", dx=-4, dy=-14).node(D, label="D", dx=4, dy=-14)
    f.text(E, "E", dx=12, dy=4).text(Bp, "B", dx=-2, dy=-14)
    f.dash(A, (0.2, 0)).angle(A, -15, 0, r=46, label="θ", lr=56, dy=-2)
    f.dim(A, D, "0.3 m", off=-24).dim(D, Bp, "0.15 m", off=-24, dy=20)
    f.dim((-0.12, 0.0), (-0.12, 0.4), "0.4 m", off=0, dx=-10)
    f.text((0.1, 0.25), "k = 500 N/m", dx=48)
    return f.svg("Bar AB pinned at A at 15° below horizontal; spring ED from E (0.4 m above A) to D, 0.3 m along the bar.")


def fig_p5():
    f = Fig(-2.2, 3.2, -2.6, 1.8, maxH=230)
    E, Bc = (0, 0), (2.4, 2.4 * tan(30))
    f.wall((-2.0, 0), "left").line((-2.0, 0), E)
    f.line(E, Bc).pulley(Bc, 0.22)
    f.ceiling((2.1, Bc[1] + 0.35), (2.8, Bc[1] + 0.35))
    f.line((Bc[0] + 0.22, Bc[1]), (Bc[0] + 0.22, -0.6))
    f.block((Bc[0] + 0.22, -1.0), 0.6, 0.8, "40 kg")
    f.line(E, (0, -1.3)).block((0, -1.75), 0.6, 0.9, "A")
    f.node(E, label="E", dx=-12, dy=-10)
    f.text((-2.0, 0), "D", dx=10, dy=14).text(Bc, "B", dx=-14, dy=-12).text((Bc[0] + 0.22, -1.0), "C", dx=-34, dy=-18)
    f.dash(E, (1.2, 0)).angle(E, 0, 30, r=40, label="30°", lr=56)
    return f.svg("Knot E: cable ED horizontal, cable EB at 30° over pulley B to cylinder C, cylinder A hanging below.")


def fig_p6c():
    f = Fig(-0.6, 4.6, -4.6, 0.7, maxH=260)
    f.ceiling((-0.3, 0.45), (4.3, 0.45))
    for x in (1.0, 3.0):
        f.line((x, 0.45), (x, 0.0), "sup").pulley((x, 0), 0.45)
    f.line((0.55, 0), (0.55, -1.9))
    f.arrow((0.55, -1.9), (0.55, -2.7), "P", dx=-14)
    f.line((1.45, 0), (1.45, -2.1))          # left fixed → moving pulley left side
    f.line((2.55, 0), (2.55, -1.6))          # right fixed left side → moving block yoke (passes the moving pulley)
    f.line((3.45, 0), (3.45, -2.1))          # right fixed right side → moving pulley right side? drawn to its rim
    f.pulley((2.45, -2.1), 1.0)
    f.line((2.45, -2.1), (2.45, -3.1))
    f.block((2.45, -3.55), 0.9, 0.9, "50 kg")
    f.text((1.45, -1.0), "T", dx=-10).text((2.55, -0.9), "T", dx=-10).text((3.45, -1.0), "T", dx=12).text((0.55, -1.0), "T", dx=-12)
    return f.svg("Two fixed pulleys and one moving pulley. Three rope segments of tension T hold the moving pulley and the 50 kg block.")


def fig_p7():
    f = Fig(-0.4, 9.4, -0.6, 2.6, maxH=220)
    f.ground((-0.3, 0), (9.3, 0))
    f.rect((0.0, 0.0), (1.8, 1.2))
    f.text((0.9, 0.6), "log")
    f.line((1.8, 1.0), (2.4, 1.0)).pulley((2.6, 1.0), 0.3, "B", dy=-22)
    f.line((2.6, 1.3), (8.2, 1.3))          # top: to truck C
    f.line((2.6, 0.7), (4.4, 0.7))          # bottom → small pulley
    f.line((2.9, 1.0), (4.4, 1.0))          # axle of B → small pulley top
    f.pulley((4.4, 0.85), 0.15)
    f.line((4.55, 0.85), (5.6, 0.85))       # small pulley tied to tree
    f.rect((5.6, 0.0), (6.2, 2.0), "blk")
    f.block((8.7, 1.1), 1.0, 1.6, "truck")  # block() widens to fit the word
    f.text((5.9, 2.0), "tree", dy=-10).text((7.2, 1.3), "C", dy=-12)
    f.arrow((1.0, 0.0), (0.0, 0.0), None)
    f.text((0.0, 0.0), "F_f", dx=-6, dy=-12, anchor="end")
    return f.svg("Pulley B is tied to the log. The truck's cable runs from C round B, round the small pulley tied to the tree, and back to B: three rope segments pull the log.")


def fig_p8():
    f = Fig(-1.2, 3.6, -7.4, 0.8, maxH=300)
    f.ceiling((-0.6, 0.5), (3.4, 0.5))
    f.line((0, 0.5), (0, 0), "sup").pulley((0, 0), 0.4, "D", dx=-30, dy=-8)
    f.line((-0.4, 0), (-0.4, -1.6)).arrow((-0.4, -1.6), (-0.4, -2.4), "A", dx=-12)
    f.line((0.4, 0), (0.4, -1.6))                     # D → C left
    f.pulley((0.8, -1.6), 0.4, "C", dx=-18, dy=26)
    f.line((1.2, -1.6), (1.2, 0.5))                   # C right → ceiling
    f.line((0.8, -1.6), (0.8, -3.0), "sup")           # C hook
    f.line((0.8, -3.0), (0.8, -4.2))                  # second rope → lower pulley left
    f.pulley((1.3, -4.2), 0.5)
    f.line((1.8, -4.2), (1.8, 0.5))                   # lower pulley right → ceiling
    f.line((1.3, -4.2), (1.3, -5.6), "sup")
    f.block((1.3, -6.1), 1.2, 0.9, "B")
    f.text((-0.4, -1.0), "T", dx=-12).text((0.4, -0.8), "T", dx=10).text((1.2, -0.8), "T", dx=10)
    f.text((0.8, -3.6), "2T", dx=-14).text((1.8, -2.0), "2T", dx=14)
    return f.svg("Chain hoist: rope 1 (tension T) runs over fixed pulley D and under C; C's hook carries rope 2 (tension 2T) under the lower pulley that lifts B.")


def fig_p9():
    f = Fig(-0.05, 0.56, -0.3, 0.08, maxH=220)
    A, C, Bp = (0, 0), (0.4, 0), (0.2, -0.15)
    f.ceiling((-0.04, 0.03), (0.04, 0.03)).ceiling((0.36, 0.03), (0.44, 0.03))
    f.dash(A, C)
    f.line(A, Bp).line(Bp, C)
    f.pulley(Bp, 0.012)
    f.line(Bp, (0.2, -0.2)).block((0.2, -0.235), 0.07, 0.05, "5 kg")
    f.text(A, "A", dx=-12, dy=6).text(C, "C", dx=12, dy=6).text(Bp, "B", dx=-14)
    f.dim((0.4, 0), (0.4, -0.15), "d = 0.15 m", off=-14, dx=36, dy=12)
    f.dim(A, C, "0.4 m", off=-24)
    return f.svg("Pulley B rides on cable ABC with sag d = 0.15 m over a 0.4 m span.")


# ---------------------------------------------------------------- questions
Q = [
    {"src": "Workshop Q1", "title": "Motor hoist: seven free-body diagrams",
     "text": "A motor M winds in a rope to hoist a crate between guide rails. One rope runs from M down under pulley P2, up over pulley P1 and down to the crate. P1 hangs from the bracket on cable T₂; P2 holds the crate on cable T₃. "
             "For each boundary A–G (see the second figure), draw the free-body diagram and write T₁ = … where possible. Then find T₁ for a 3000 N crate, and how far the crate rises when the motor winds in 3 m of the T₁ rope.",
     "fig": fig_hoist() + fig_boxes(),
     "steps": [
        ["Objective and assumptions", "Find T₁ and the crate's rise.\nAssume weightless, frictionless pulleys, a weightless rope with one tension T₁ along its whole length, a frictionless guide, and lifting at constant speed (equilibrium).", ["P2", "E1"]],
        ["A: pulley P1 alone", "Cut forces: T₂ up; two rope segments down, each T₁.\nΣFy: T₂ − 2T₁ = 0   →   T₁ = T₂ / 2", ["E1", "P2"]],
        ["B: P1 with the motor rope passing through", "The motor rope is cut twice (T₁ up at the top, T₁ down at the bottom), so it cancels.\nΣFy: T₂ + T₁ − T₁ − 2T₁ = 0   →   T₁ = T₂ / 2", ["E1"]],
        ["C: pulley P2 alone", "Cut forces: T₃ down; two rope segments up, each T₁.\nΣFy: 2T₁ − T₃ = 0   →   T₁ = T₃ / 2", ["E1", "P2"]],
        ["D: both pulleys", "Cut forces: T₂ up and T₁ (motor side) up; T₁ (to the crate) down and T₃ down.\nΣFy: T₂ + T₁ − T₁ − T₃ = 0   →   T₂ = T₃\nT₁ cancels, so this system cannot give T₁.", ["E1"]],
        ["E: P2 with the crate", "Three rope segments are cut, each T₁ upward; the weight W acts down. The guide rail forces are horizontal and cancel.\nΣFy: 3T₁ − W = 0   →   T₁ = W / 3", ["E1", "P2"]],
        ["F: crate alone", "Cut forces: T₁ (left hook) up and T₃ (right hook) up; W down.\nΣFy: T₁ + T₃ − W = 0   →   T₁ = W − T₃", ["E1"]],
        ["G: everything below the bracket", "Cut forces: T₂ up and the motor rope T₁ up; W down.\nΣFy: T₂ + T₁ − W = 0   →   T₁ = W − T₂", ["E1"]],
        ["Substitute W = 3000 N", f"From E:  T₁ = 3000 / 3 = {n(w1_T1,0)} N\nThen T₂ = T₃ = 2T₁ = {n(w1_T2,0)} N\nCheck with G: T₂ + T₁ = {n(w1_T2+w1_T1,0)} N = W ✓", ["E1"]],
        ["How far the crate rises", f"Ideal mechanical advantage MA = W / T₁ = 3, and MA = d_in / d_out.\nd_out = 3 m / 3 = {n(w1_rise,0)} m", ["P1"]],
        ["Sanity check", "Three rope segments share the load, so the motor pulls one third of the weight but must wind in three times the distance. Work in = work out: 1000 N × 3 m = 3000 N × 1 m.", []],
     ],
     "ans": f"T₁ = {n(w1_T1,0)} N (T₂ = T₃ = {n(w1_T2,0)} N); the crate rises {n(w1_rise,0)} m",
     "check": "Matches the workshop working (T₁ = 1000 N, rise 1 m). The workshop slides give the free-body diagram for G (T₁ = mg − T₂); the other boundaries are worked here."},

    {"src": "Workshop Q2", "title": "Unstretched length of a spring holding a crate",
     "text": "A 50 kg crate hangs from knot D. Cable DC goes to a support 2 m left and 2 m up; spring DB (k = 600 N/m) goes to a support 3 m right and 2 m up, so it makes 56.31° with the vertical. In this position the spring is √13 m long. Find its unstretched length. (The sheet writes the load as W = 50 kg; it is treated here as a mass, with g = 9.8 m/s².)",
     "fig": fig_crate("k = 600 N/m", "50 kg"),
     "steps": [
        ["Free-body diagram of D", "Three forces: T_DC up-left along DC, F_DB up-right along DB, weight W down.\nAssume weightless cable and spring, and equilibrium.", []],
        ["Weight", f"W = 50 × 9.8 = {n(w2[0],0)} N", ["W1"]],
        ["Directions", "DC: (−2, 2)/√8 = (−√2/2, √2/2)\nDB: (3, 2)/√13 = (3/√13, 2/√13)", ["R1"]],
        ["Horizontal equilibrium", f"−(√2/2) T_DC + (3/√13) F_DB = 0   →   (√2/2) T_DC = (3/√13) F_DB", ["E1"]],
        ["Vertical equilibrium", f"(√2/2) T_DC + (2/√13) F_DB − {n(w2[0],0)} = 0\n(3/√13 + 2/√13) F_DB = (5/√13) F_DB = {n(w2[0],0)}   →   F_DB = {n(w2[1],3)} N", ["E1"]],
        ["Spring stretch", f"x = F / k = {n(w2[1],3)} / 600 = {n(w2[3],4)} m", ["S1"]],
        ["Unstretched length", f"L₀ = L − x = √13 − {n(w2[3],4)} = {n(sqrt(13),4)} − {n(w2[3],4)} = {n(w2[4],4)} m", ["S4"]],
        ["Sanity check", f"The spring is stretched (x > 0) and L₀ is a little shorter than the √13 m it is now. T_DC = {n(w2[2],1)} N is the same order as W.", []],
     ],
     "ans": f"L₀ = {n(w2[4],4)} m  (F_DB = {n(w2[1],2)} N, x = {n(w2[3],4)} m)",
     "check": f"Force and stretch match the workshop working (F_DB = 353.344 N, x = 0.5889 m). The slide's final line gives 3.0160 m, but √13 − 0.5889 = 3.6056 − 0.5889 = {n(w2[4],4)} m, so the slide's last subtraction is off by about 0.0006 m."},

    {"src": "Workshop Q3", "title": "Heaviest lamp on five cables",
     "text": "A lamp hangs from knot D on cable DF. Cable DE rises at 30° to the right; cable CD is horizontal. At knot C, cable CA goes up-left with a slope of 4 up for 3 across, and cable CB goes down-left at 45°. Each cable can carry at most 900 N. Find the heaviest lamp mass. Work through each stage of the problem-solving procedure.",
     "fig": fig_lamp("W"),
     "steps": [
        ["Objective and constraints", "Largest mass m such that no cable tension exceeds 900 N.", []],
        ["Assumptions and model", "Knots are particles in equilibrium; cables are weightless and carry tension only. Write every tension as a multiple of the lamp weight W, then let the largest one equal 900 N.", ["E1"]],
        ["Knot D", f"T_DF = W\nVertical: T_DE sin 30° = W   →   T_DE = {n(r_DE,3)} W\nHorizontal: T_CD = T_DE cos 30° = {n(r_CD,4)} W", ["E1", "R1"]],
        ["Knot C, vertical", "0.8 T_CA − sin 45° T_CB = 0   →   T_CA = (5√2/8) T_CB", ["E1", "R1"]],
        ["Knot C, horizontal", f"−0.6 T_CA − cos 45° T_CB + {n(r_CD,3)} W = 0\nSubstitute: (0.6 × 5√2/8 + √2/2) T_CB = (7√2/8) T_CB = {n(r_CD,3)} W", ["E1", "R1"]],
        ["Solve", f"T_CB = {n(r_BC,4)} W      T_CA = {n(r_AC,4)} W", []],
        ["Which cable governs", f"Tensions: DE {n(r_DE,3)}W, CD {n(r_CD,3)}W, CB {n(r_BC,3)}W, CA {n(r_AC,3)}W, DF 1W.\nThe largest is DE = 2W.", []],
        ["Limit", f"2W = 900   →   W = {n(w3_W,0)} N\nm = W / g = {n(w3_W,0)} / 9.8 = {n(w3_m,3)} kg", ["W1"]],
        ["Behaviour and values", "All tensions come out positive, so every cable is in tension as assumed. No cable carries more than about twice the lamp weight, which is reasonable.", []],
     ],
     "ans": f"m_max = {n(w3_m,2)} kg  (cable DE governs at 900 N)",
     "check": "Matches the workshop working (45.918 kg)."},

    {"src": "Practice Q1", "title": "Spring stiffness at a loaded ring",
     "text": "Ring A is held by a horizontal spring AC (to the left) and a cable AB that rises up-right at 30° from the vertical. A 600 N force pulls on A down-right with a slope of 3 down for 4 across. The spring is stretched 0.2 m. Find the spring stiffness.",
     "fig": fig_p1(),
     "steps": [
        ["Free-body diagram of A", "Spring force F_s to the left, cable tension T_AB up-right, 600 N down-right. Assume equilibrium and a weightless cable and ring.", []],
        ["Components of the 600 N load", "Horizontal: 600 × 4/5 = 480 N (right)\nVertical: 600 × 3/5 = 360 N (down)", ["R1"]],
        ["Vertical equilibrium", f"T_AB cos 30° − 360 = 0   →   T_AB = {n(p1_TAB,2)} N", ["E1", "R1"]],
        ["Horizontal equilibrium", f"T_AB sin 30° + 480 − F_s = 0   →   F_s = 120√3 + 480 N", ["E1", "R1"]],
        ["Stiffness", f"k = F_s / x = (480 + 120√3) / 0.2 = 2400 + 600√3 N/m", ["S1"]],
     ],
     "ans": "k = 2400 + 600√3 N/m",
     "check": "Matches the sheet's number. The sheet labels it x, but it is the stiffness k (units N/m)."},

    {"src": "Practice Q2", "title": "Spring holding a block against a wall",
     "text": "A 1 kg block rests against a smooth vertical wall. A spring (k = 10 N/m) runs from the block to a support 6 m across and 8 m up. With g = 9.8 m/s², find how much the spring must stretch to hold the block in equilibrium.",
     "fig": fig_p2(),
     "steps": [
        ["Free-body diagram and assumptions", "Weight mg down, spring force F along the spring (6 across, 8 up, length 10), wall normal force N horizontal. The wall is smooth, so it gives no vertical force.", []],
        ["Weight", f"W = 1 × 9.8 = {n(p2_W,1)} N", ["W1"]],
        ["Vertical equilibrium", f"F × 8/10 − 9.8 = 0   →   F = {n(p2_F,2)} N", ["E1", "R1"]],
        ["Stretch", f"x = F / k = {n(p2_F,2)} / 10 = {n(p2_x,3)} m", ["S1"]],
        ["Sanity check", f"Horizontal: N = F × 6/10 = {n(p2_N,2)} N, pushing the block away from the wall, so the wall can supply it.", ["E1"]],
     ],
     "ans": f"x = {n(p2_x,3)} m",
     "check": "Matches the sheet."},

    {"src": "Practice Q3", "title": "Force in a spring supporting a bar",
     "text": "Bar AB is pinned at A and slopes down at θ = 15° below the horizontal. A spring DE (k = 500 N/m, unstretched length 0.5 m) runs from point E, 0.4 m directly above A, to point D on the bar 0.3 m from A. D is 0.15 m from the end B, which carries a sphere. Find the force in the spring.",
     "fig": fig_p3(),
     "steps": [
        ["Objective", "The spring force depends only on its stretch, so find the length ED from the geometry. The sphere's mass is not needed.", []],
        ["Coordinates (A at the origin)", f"E = (0, 0.4)\nD = (0.3 cos 15°, −0.3 sin 15°) = ({n(Dx,4)}, {n(Dy,4)}) m", ["R1"]],
        ["Length ED", f"ED = √({n(Dx,4)}² + ({n(0.4,1)} + {n(-Dy,4)})²) = {n(p3_L,4)} m", []],
        ["Stretch", f"x = {n(p3_L,4)} − 0.5 = {n(p3_x,5)} m", ["S4"]],
        ["Spring force", f"F = kx = 500 × {n(p3_x,5)} = {n(p3_F,4)} N", ["S1"]],
     ],
     "ans": f"F_DE = {n(p3_F,4)} N (tension)",
     "check": "Matches the sheet."},

    {"src": "Practice Q4", "title": "Unstretched spring length for a 40 kg crate",
     "text": "Same layout as Workshop Q2: a crate hangs from knot D, cable DC goes to a support 2 m left and 2 m up, spring DB goes to a support 3 m right and 2 m up. Now k = 180 N/m and the crate is 40 kg. With g = 9.8 m/s², find the unstretched length of DB.",
     "fig": fig_crate("k = 180 N/m", "40 kg"),
     "steps": [
        ["Free-body diagram of D", "T_DC up-left at 45°, F_DB up-right along (3, 2), weight down.", []],
        ["Weight", f"W = 40 × 9.8 = {n(p4[0],0)} N", ["W1"]],
        ["Horizontal equilibrium", "−(√2/2) T_DC + (3/√13) F_DB = 0   →   (√2/2) T_DC = (3/√13) F_DB", ["E1", "R1"]],
        ["Vertical equilibrium", f"(√2/2) T_DC + (2/√13) F_DB = {n(p4[0],0)}\n(5/√13) F_DB = {n(p4[0],0)}   →   F_DB = {n(p4[1],3)} N", ["E1", "R1"]],
        ["Stretch", f"x = {n(p4[1],3)} / 180 = {n(p4[3],4)} m", ["S1"]],
        ["Unstretched length", f"L = √(3² + 2²) = √13 = {n(sqrt(13),4)} m\nL₀ = {n(sqrt(13),4)} − {n(p4[3],4)} = {n(p4[4],4)} m", ["S4"]],
     ],
     "ans": f"L₀ = {n(p4[4],4)} m",
     "check": f"Matches the sheet (2.0351 m) to rounding; the unrounded value is {n(p4[4],5)} m."},

    {"src": "Practice Q5", "title": "Mass balanced over a pulley",
     "text": "Knot E is held by a horizontal cable ED (to the left) and a cable EB that rises at 30° above the horizontal, passes over a small pulley at B and carries cylinder C (40 kg). Cylinder A hangs from E. With g = 9.8 m/s², find the mass of A.",
     "fig": fig_p5(),
     "steps": [
        ["Tension in cable EB", f"Ideal pulley: the tension on both sides of B is the weight of C.\nT_EB = 40 × 9.8 = {n(p5_T,0)} N", ["P2", "W1"]],
        ["Vertical equilibrium at E", f"T_EB sin 30° − m_A g = 0\nm_A g = {n(p5_T,0)} × 0.5 = {n(p5_T*0.5,0)} N", ["E1", "R1"]],
        ["Mass of A", f"m_A = {n(p5_T*0.5,0)} / 9.8 = {n(p5_mA,0)} kg", ["W1"]],
        ["Sanity check", f"Horizontal: T_ED = {n(p5_T,0)} cos 30° = {n(p5_TD,1)} N, a positive tension, so cable ED is taut as drawn.", ["E1"]],
     ],
     "ans": f"m_A = {n(p5_mA,0)} kg",
     "check": "Matches the sheet."},

    {"src": "Practice Q6", "title": "Pull needed on a three-rope pulley block",
     "text": "Two pulleys are fixed to the ceiling and a third pulley hangs below with a 50 kg block. One rope, pulled down with force P, runs so that three rope segments support the moving pulley and block. With g = 9.8 m/s², find P for equilibrium.",
     "fig": fig_p6c(),
     "steps": [
        ["Assumptions", "Weightless, frictionless pulleys and one continuous rope, so every segment carries tension T = P.", ["P2"]],
        ["Free-body diagram of the moving pulley and block", f"Three rope segments up (3T), weight down.\nW = 50 × 9.8 = {n(p6_W,0)} N", ["W1"]],
        ["Vertical equilibrium", f"3T − {n(p6_W,0)} = 0   →   T = {n(p6_P,4)} N", ["E1"]],
        ["Pull", f"P = T = {n(p6_P,4)} N", ["P2"]],
     ],
     "ans": f"P = {n(p6_P,4)} N",
     "check": "Matches the sheet."},

    {"src": "Practice Q7", "title": "Dragging a log with a pulley rig",
     "text": "A truck drags a 500 kg log along the ground. The kinetic friction coefficient is μk = 0.25, with friction F_f = μk N. A pulley B is tied to the log; the truck's cable runs round B, round a small pulley tied to a tree, and back to B, so three cable segments pull on the log. With g = 9.8 m/s², find the cable tension at the truck.",
     "fig": fig_p7(),
     "steps": [
        ["Assumptions", "The log moves at constant speed (equilibrium), the ground is level, pulleys are ideal and the cable is weightless, so its tension T is the same everywhere.", ["P2", "E1"]],
        ["Normal force", f"Vertical: N = mg = 500 × 9.8 = {n(p7_N,0)} N", ["E1", "W1"]],
        ["Friction", f"F_f = 0.25 × {n(p7_N,0)} = {n(p7_Ff,0)} N", ["FR1"]],
        ["Horizontal equilibrium of the log and B", f"3T − {n(p7_Ff,0)} = 0   →   T = {n(p7_T,3)} N", ["E1"]],
     ],
     "ans": f"T = {n(p7_T,3)} N",
     "check": "Matches the sheet."},

    {"src": "Practice Q8", "title": "Rope pulled to lift a block 2.5 m",
     "text": "In the chain hoist shown, a person pulls down on the rope at A to lift block B (150 kg). Rope 1 runs over fixed pulley D and under pulley C, then up to the ceiling. Pulley C's hook carries rope 2, which runs under the pulley holding B and up to the ceiling. Find how far A must be pulled to raise B by 2.5 m.",
     "fig": fig_p8(),
     "steps": [
        ["Assumptions", "Ideal pulleys and ropes, lifting at constant speed.", ["P2"]],
        ["Rope 1", "Tension T everywhere. Pulley C hangs on two segments, so its hook carries 2T.", ["P2", "E1"]],
        ["Rope 2", "Tension 2T. The lower pulley hangs on two segments of rope 2, so it holds 4T.", ["P2", "E1"]],
        ["Force", f"4T = W = 150 × 9.8 = {n(p8_W,0)} N   →   T = {n(p8_F,1)} N\nMechanical advantage MA = W / T = {p8_MA}", ["W1", "P1"]],
        ["Distance", f"MA = d_in / d_out   →   d_in = {p8_MA} × 2.5 = {n(p8_d,0)} m", ["P1"]],
        ["Sanity check", f"Work in = work out: {n(p8_F,1)} N × 10 m = {n(p8_W,0)} N × 2.5 m.", []],
     ],
     "ans": f"Pull {n(p8_d,0)} m at A",
     "check": "Matches the sheet."},

    {"src": "Practice Q9", "title": "Tension in a sagging cable over a pulley",
     "text": "A 5 kg block hangs from pulley B, which rides on cable ABC. Supports A and C are 0.4 m apart at the same height, and the cable sags d = 0.15 m at B. With g = 9.8 m/s², find the cable tension.",
     "fig": fig_p9(),
     "steps": [
        ["Assumptions", "Frictionless pulley, so the cable tension T is the same on both sides and B sits at mid-span (equal angles).", ["P2"]],
        ["Geometry", f"Each half: 0.2 m across, 0.15 m down, length {n(p9_L,2)} m\nsin θ = 0.15 / 0.25 = {n(p9_sin,1)}", ["R1"]],
        ["Vertical equilibrium at B", f"2T sin θ − mg = 0\n2T (0.6) = 5 × 9.8 = {n(p9_W,0)} N", ["E1", "W1"]],
        ["Solve", f"T = {n(p9_W,0)} / 1.2 = {n(p9_T,4)} N", []],
     ],
     "ans": f"T = {n(p9_T,4)} N",
     "check": "Matches the sheet."},
]
