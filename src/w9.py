"""Week 9: Beam design (bending stress, second moment of area, deflection)."""
from common import *
from svg import Fig, _f
from B_helpers import Beam, beam_fig, diagrams, verify

F = [
    ["BD1", "Beam design, strength (ULS)", "σ_max = M y_max / I ≤ σ_y / FoS   (equivalently Z_req = M·FoS / σ_y)",
     "W9 Workshop Questions sheet: Design criteria for beams (ULS design)", 9],
    ["BD2", "Beam design, deflection (SLS)", "δ_max ≤ span / 250   (FoS_SLS = allowable / actual)",
     "W9 Workshop Questions sheet: Design criteria for beams (SLS design)", 9],
    ["BD3", "Maximum moments to memorise", "Simply supported: full UDL M_max = wL²/8;  central point load M_max = PL/4",
     "W9 Workshop Questions sheet: Two useful loading and maximum moment conditions", 9],
    ["BD4", "Cantilever, UDL on the half next to the support", "y_tip = −7wL⁴ / (384EI)",
     "W9 Workshop Questions sheet: Common Beam Deflection Formulae (last diagram); used in W9 Practice Q7 solution", 9],
    ["BD5", "Superposition", "Deflections (and moments) from separate loads add: δ = δ₁ + δ₂ + …",
     "Used in W9 Practice Q6 and Q7 solutions (standard result, not on the formula sheet)", 9],
]


def secI(parts):
    """parts: list of (b, d, xc, yc, sign) rectangles; returns A, xbar, ybar, Ixx, Iyy about the centroid."""
    A = sum(s * b * d for b, d, x, y, s in parts)
    yb = sum(s * b * d * y for b, d, x, y, s in parts) / A
    xb = sum(s * b * d * x for b, d, x, y, s in parts) / A
    Ix = sum(s * (b * d ** 3 / 12 + b * d * (y - yb) ** 2) for b, d, x, y, s in parts)
    Iy = sum(s * (d * b ** 3 / 12 + b * d * (x - xb) ** 2) for b, d, x, y, s in parts)
    return A, xb, yb, Ix, Iy


# ---------------------------------------------------------------- numbers
# Workshop Q1: timber beam 220 x 700, L = 7 m, P = 40 kN at 4 m, w = 8.33 kN/m
w1_L, w1_P, w1_a, w1_w = 7.0, 40.0, 4.0, 8.33
w1_RB = (w1_P * w1_a + w1_w * w1_L * w1_L / 2) / w1_L
w1_RA = w1_P + w1_w * w1_L - w1_RB
w1_V4m = w1_RA - w1_w * w1_a
w1_V4p = w1_V4m - w1_P
w1_VB = w1_V4p - w1_w * (w1_L - w1_a)
w1_M = w1_RA * w1_a - w1_w * w1_a ** 2 / 2          # kN·m
w1_I = 220 * 700 ** 3 / 12                            # mm⁴
w1_s = w1_M * 1e6 * 350 / w1_I                        # MPa
w1_allow = 15 / 2
w1_FoS = 15 / w1_s
w1_sC = w1_M * 1e6 * 150 / w1_I
EI1 = 16000 * w1_I                                    # N mm²
w1_dw = 5 * w1_w * 7000 ** 4 / (384 * EI1)
_b, _x = 3000.0, 3500.0                               # Y8: b from the right support, x ≤ a from the left
w1_dP = w1_P * 1e3 * _b * _x * (7000 ** 2 - _b ** 2 - _x ** 2) / (6 * EI1 * 7000)
w1_d = w1_dw + w1_dP
w1_lim = 7000 / 250
w1_beam = Beam(7, [(0, w1_RA), (4, -w1_P), (7, w1_RB)], [(0, 7, w1_w)])

# Workshop Q2: I-section
w2 = secI([(200, 30, 0, 15, 1), (20, 600, 0, 330, 1), (300, 30, 0, 645, 1)])
w2_ratio = w2[3] / w2[4]

# Workshop Q3: 9 m span, 20 kN at centre, SHS table
SHS = [  # designation, kg/m, Ix (1e6 mm4), Zx (1e3 mm3)
    ("250×250×9.0", 65.9, 79.8, 639), ("250×250×6.0", 45.0, 56.2, 450),
    ("200×200×9.0", 51.8, 39.2, 392), ("200×200×6.0", 35.6, 28.0, 280), ("200×200×5.0", 29.9, 23.9, 239),
    ("150×150×9.0", 37.7, 15.4, 205), ("150×150×6.0", 26.2, 11.3, 150), ("150×150×5.0", 22.1, 9.70, 129),
    ("125×125×9.0", 30.6, 8.38, 134), ("125×125×6.0", 21.4, 6.29, 101), ("125×125×5.0", 18.2, 5.44, 87.1),
    ("125×125×4.0", 14.8, 4.52, 72.3), ("100×100×9.0", 23.5, 3.91, 78.1), ("100×100×6.0", 16.7, 3.04, 60.7),
    ("100×100×5.0", 14.2, 2.66, 53.1), ("100×100×4.0", 11.6, 2.23, 44.6), ("100×100×3.0", 8.96, 1.77, 35.4),
    ("100×100×2.5", 7.53, 1.51, 30.1), ("100×100×2.0", 6.07, 1.23, 24.6),
]
w3_M = 20 * 9 / 4                                     # kN·m
w3_Zreq = w3_M * 1e6 * 1.5 / 350 / 1e3                # 1e3 mm³
w3_uls = min((r for r in SHS if r[3] >= w3_Zreq), key=lambda r: r[1])
w3_Ireq = 20e3 * 9000 ** 3 / (48 * 200000 * 36) / 1e6  # 1e6 mm⁴
w3_sls = min((r for r in SHS if r[2] >= w3_Ireq), key=lambda r: r[1])
w3_wsw = w3_sls[1] * g / 1000                         # N/mm (= kN/m)
w3_Lmax = (384 * 200000 * w3_sls[2] * 1e6 / (5 * 250 * w3_wsw)) ** (1 / 3) / 1000  # m

# Practice Q1: 80 x 80 square with a 50 mm radius circle on top
p1_As, p1_Ac = 6400.0, pi * 50 ** 2
p1_yc = (p1_As * 40 + p1_Ac * 130) / (p1_As + p1_Ac)
p1_Ix = 80 * 80 ** 3 / 12 + p1_As * (p1_yc - 40) ** 2 + pi * 50 ** 4 / 4 + p1_Ac * (130 - p1_yc) ** 2
p1_Iy = 80 * 80 ** 3 / 12 + pi * 50 ** 4 / 4

# Practice Q2: 200 mm circle with 75 x 75 void, void bottom at the circle centre
p2_Ac, p2_Av = pi * 100 ** 2, 75.0 ** 2
p2_yc = (p2_Ac * 100 - p2_Av * 137.5) / (p2_Ac - p2_Av)
p2_Ix = pi * 100 ** 4 / 4 + p2_Ac * (100 - p2_yc) ** 2 - (75 ** 4 / 12 + p2_Av * (137.5 - p2_yc) ** 2)
p2_Iy = pi * 100 ** 4 / 4 - 75 ** 4 / 12

# Practice Q3: U-section, legs 50 x 200, base 200 x 40 between them
p3 = secI([(50, 200, 25, 100, 1), (50, 200, 275, 100, 1), (200, 40, 150, 20, 1)])
p3_ytop = 200 - p3[2]
p3_s = 20e6 * p3_ytop / p3[3]

# Practice Q4: T-beam, A pin at 0, 60 kN at 3, UDL 15 on 3–11, B at 11, 40 kN at 14
p4_By = (60 * 3 + 120 * 7 + 40 * 14) / 11
p4_Ay = 220 - p4_By
p4_x0 = 3 + (p4_Ay - 60) / 15
p4_M3 = p4_Ay * 3
p4_Mmax = p4_M3 + (p4_Ay - 60) ** 2 / 30
p4_MB = -40 * 3
p4_beam = Beam(14, [(0, p4_Ay), (3, -60), (11, p4_By), (14, -40)], [(3, 11, 15)])
p4 = secI([(50, 300, 0, 150, 1), (300, 50, 0, 325, 1)])
p4_sbot = p4_Mmax * 1e6 * p4[2] / p4[3]
p4_FoS = 150 / p4_sbot
p4_stopB = -p4_MB * 1e6 * (350 - p4[2]) / p4[3]

# Practice Q5: cast-iron T, overhang 0.5 m, span 1.0 m
p5 = secI([(200, 50, 0, 25, 1), (50, 200, 0, 150, 1)])        # y measured DOWN from the top
p5_P_t = 30 * p5[3] / (500 * p5[2]) / 1e3                      # kN (M = 500P N·mm with P in N)
p5_P_c = 100 * p5[3] / (500 * (250 - p5[2])) / 1e3
p5_P = min(p5_P_t, p5_P_c)

# Practice Q6: two-part UDL on 8 m span
EI6 = 200000 * 37.5e6
p6_w1, p6_w2, L6 = 0.455, 15.255, 8000.0
p6_d1 = 5 * p6_w1 * L6 ** 4 / (384 * EI6)
p6_d2 = 5 * (p6_w2 - p6_w1) * L6 ** 4 / (768 * EI6)
p6_d = p6_d1 + p6_d2
p6_FoS = (L6 / 250) / p6_d

# Practice Q7: cantilever 6 m, 30 kN/m on the first 3 m, end moment MD
p7_MD = 2 * 7 * 30 * 6 ** 2 / 384

# Practice Q8: extruded section, A = 15 mm, t = 5 mm
p8_Ix = 4 * (5 * 30 ** 3 / 12 + 150 * 22.5 ** 2) + 2 * (70 * 5 ** 3 / 12 + 350 * 22.5 ** 2) + 5 * 40 ** 3 / 12
p8_Iy = 4 * (30 * 5 ** 3 / 12 + 150 * 37.5 ** 2) + 2 * (5 * 70 ** 3 / 12) + 40 * 5 ** 3 / 12


def check():
    same(w1_RA, 46.3, rel=2e-4, what="W9 WQ1 RA (sheet SFD 46.3)")
    same(w1_V4m, 12.98, rel=1e-3, what="WQ1 12.98")
    same(w1_V4p, -27.02, rel=1e-3, what="WQ1 -27.02")
    same(w1_VB, -52.01, rel=1e-3, what="WQ1 -52.01")
    same(w1_M, (w1_RA + w1_V4m) / 2 * 4, what="WQ1 Mmax = area A1")
    assert w1_s < w1_allow and w1_d < w1_lim
    same(w2[2], 365.0, what="WQ2 yc")
    assert w3_uls[0] == "200×200×5.0" and w3_sls[0] == "250×250×6.0"
    same(p1_yc, 89.59, rel=1e-4, what="PQ1 yc")
    same(p1_Ix, 36.886e6, rel=1e-4, what="PQ1 Ixx")
    same(p1_Iy, 8.3222e6, rel=1e-4, what="PQ1 Iyy")
    same(p2_yc, 91.821, rel=1e-4, what="PQ2 yc")
    same(p2_Ix, 66.27e6, rel=1e-3, what="PQ2 Ixx")
    same(p2_Iy, 75.903e6, rel=1e-4, what="PQ2 Iyy")
    same(p3[2], 77.1, rel=1e-3, what="PQ3 yc")
    same(p3[3], 104.3e6, rel=2e-3, what="PQ3 I")
    same(p3_s, 23.6, rel=2e-3, what="PQ3 stress")
    same(p4_By, 143.64, rel=1e-4, what="PQ4 By")
    same(p4_Mmax, 238.0, rel=1e-3, what="PQ4 Mmax")
    same(p4[3], 345.31e6, rel=1e-4, what="PQ4 I")
    same(p4_sbot, 163.7, rel=1e-3, what="PQ4 sigma")
    same(p4_stopB, 39.1, rel=1e-3, what="PQ4 top B")
    same(p5[3], 113.54e6, rel=1e-4, what="PQ5 I")
    same(p5_P, 77.8, rel=1e-3, what="PQ5 P")
    same(p6_d, 55.9, rel=1e-3, what="PQ6 deflection")
    same(p6_FoS, 0.572, rel=2e-3, what="PQ6 FoS")
    same(p7_MD, 39.4, rel=1e-3, what="PQ7 MD (solution file)")
    same(p8_Ix, 731250, rel=1e-6, what="PQ8 Ixx")
    same(p8_Iy, 1131250, rel=1e-6, what="PQ8 Iyy")
    # SFD/BMD engine: diagrams close, M = 0 at pinned and free ends, dM/dx = V
    verify(w1_beam, ends=(0, 7)); verify(p4_beam, ends=(0, 14))
    same(w1_beam.M(4), w1_M, what="WQ1 M_max from the beam engine")
    same(max(p4_beam.extreme_M()), p4_Mmax, what="PQ4 M_max from the beam engine")
    same(p4_beam.M(11), p4_MB, what="PQ4 M_B from the beam engine")
    assert abs(p4_beam.zeros_V()[0] - p4_x0) < 1e-6
    # equilibrium not used: moments about A for WQ1 and PQ4
    assert abs(w1_RB * 7 - 40 * 4 - w1_w * 49 / 2) < 1e-9
    assert abs(p4_Ay * 11 - 60 * 8 - 120 * 4 + 40 * 3) < 1e-9


# ---------------------------------------------------------------- figures
def fig_wq1():
    f = beam_fig(7, "", sup=[(0, "pin"), (7, "pin")], loads=[(4, "down", "P = 40 kN")], udl=[(0, 7, "w = 8.33 kN/m")],
                 names=[(0, "A"), (7, "B")], dims=[0, 4, 7])
    return diagrams(f, w1_beam, f"Simply supported 7 m timber beam (220 mm × 700 mm). A_y = {n(w1_RA,2)} kN, B_y = {n(w1_RB,2)} kN. V changes sign under the 40 kN load, so M_max = {n(w1_M,2)} kN·m at x = 4 m.", nd=2)


def fig_xsec_wq1():
    f = Fig(-260, 420, -40, 780, maxH=230)
    f.rect((0, 0), (220, 700))
    f.dash((-40, 500), (240, 500))
    f.node((0, 500), label="C", dx=10, dy=16)
    f.dim((0, 740), (220, 740), "", off=0).text((110, 740), "220", dy=-6)
    f.dim((280, 0), (280, 700), "", off=0).text((280, 520), "700", dx=6, anchor="start")
    f.dim((-60, 500), (-60, 700), "", off=0).text((-60, 600), "200", dx=-6, dy=4, anchor="end")
    f.dash((-100, 350), (240, 350)).text((-100, 350), "N.A.", dx=-4, dy=4, anchor="end")
    return f.svg("Timber section 220 mm wide × 700 mm deep. The knots at C are 200 mm below the top (150 mm above the neutral axis).")


def fig_I(parts, w_lab, caption, yline=None, ylab=None, H=260, xr=(-260, 260)):
    ys = [y for b, d, x, yc, s in parts for y in (yc - d / 2, yc + d / 2)]
    f = Fig(xr[0], xr[1], min(ys) - 40, max(ys) + 40, maxH=H)
    for b, d, x, yc, s in parts:
        f.rect((x - b / 2, yc - d / 2), (x + b / 2, yc + d / 2), "blk" if s > 0 else "pul")
    for a, b_, lab, off, dx, dy in w_lab:
        f.dim(a, b_, lab, off=off, dx=dx, dy=dy)
    if yline is not None:
        f.dash((xr[0] + 30, yline), (xr[1] - 30, yline)).text((xr[1] - 30, yline), ylab or "N.A.", dx=-4, dy=-12, anchor="end")
    return f.svg(caption)


def fig_wq2():
    f = Fig(-430, 320, -90, 730, maxH=270)
    for b_, d, x, yc in ((200, 30, 0, 15), (20, 600, 0, 330), (300, 30, 0, 645)):
        f.rect((x - b_ / 2, yc - d / 2), (x + b_ / 2, yc + d / 2), "blk")
    f.dim((-150, 690), (150, 690), "", off=0).text((0, 690), "300", dy=-6)
    f.dim((-100, -40), (100, -40), "", off=0).text((0, -40), "200", dy=16)
    f.dim((185, 630), (185, 660), "", off=0).text((185, 645), "30", dx=6, dy=4, anchor="start")
    f.dim((130, 0), (130, 30), "", off=0).text((130, 15), "30", dx=6, dy=4, anchor="start")
    f.dim((60, 30), (60, 630), "", off=0).text((60, 500), "600", dx=6, anchor="start")
    f.text((-10, 150), "web t = 20", dx=-4, anchor="end")
    f.dash((-170, w2[2]), (170, w2[2])).text((170, w2[2]), "N.A.", dx=4, dy=4, anchor="start")
    f.text((-170, w2[2]), f"y_c = {n(w2[2],0)}", dx=-4, dy=4, anchor="end")
    return f.svg("I-section: top flange 300 × 30, web 20 × 600, bottom flange 200 × 30 (mm). Dashed: neutral axis, y_c measured up from the base.")


def beam_wq3():
    return beam_fig(9, "", sup=[(0, "pin"), (9, "roller")], loads=[(4.5, "down", "20 kN")], names=[(0, "A"), (9, "B")],
                    dims=[0, 4.5, 9]).svg("Simply supported 9 m SHS beam with 20 kN at mid-span.")


def fig_p1():
    f = Fig(-140, 140, -20, 200, maxH=260)
    f.rect((-40, 0), (40, 80)).circle((0, 130), 50)
    f.dash((-120, p1_yc), (120, p1_yc)).text((120, p1_yc), "X", dx=8, dy=-12)
    f.dim((-40, 0), (40, 0), "80", off=-14, dy=18)
    f.dim((40, 0), (40, 80), "80", off=-12, dx=12)
    f.line((0, 130), (35.4, 165.4), "dimc").text((50, 165), "r = 50", dx=6, anchor="start")
    f.dim((-90, 0), (-90, p1_yc), "y_c", off=0, dx=-14)
    return f.svg("80 mm square with a 50 mm radius solid circle sitting centrally on top. X–X is the horizontal neutral axis.")


def fig_p2():
    f = Fig(-140, 140, -10, 210, maxH=260)
    f.circle((0, 100), 100).rect((-37.5, 100), (37.5, 175), "pul")
    f.dash((-130, p2_yc), (130, p2_yc)).text((130, p2_yc), "x", dx=-6, dy=-12)
    f.dim((37.5, 100), (37.5, 175), "75", off=-12, dx=12)
    f.dim((-37.5, 175), (37.5, 175), "75", off=12)
    f.dim((70, 0), (70, 100), "100", off=-10, dx=14)
    return f.svg("Solid 200 mm diameter circle with a 75 × 75 mm square void; the void's bottom edge is at the circle's centre, 100 mm above the base.")


def fig_p3():
    parts = [(50, 200, -125, 100, 1), (50, 200, 125, 100, 1), (200, 40, 0, 20, 1)]
    return fig_I(parts, [((-100, 200), (100, 200), "200", 12, 0, 0), ((-150, 200), (-100, 200), "50", 12, -4, 0),
                         ((-150, 0), (-150, 200), "200", 12, -14, 0), ((150, 0), (150, 40), "40", -10, 14, 0)],
                 "U-section: two 50 × 200 legs with a 200 × 40 base between them (mm).",
                 yline=p3[2], ylab=f"y_c = {n(p3[2],1)}", xr=(-230, 330))  # room right of the flange for the label


def fig_p4():
    f = beam_fig(14, "", sup=[(0, "pin"), (11, "roller")], loads=[(3, "down", "60 kN"), (14, "down", "40 kN")], udl=[(3, 11, "15 kN/m")],
                 names=[(0, "A"), (11, "B")], dims=[0, 3, 11, 14])
    return diagrams(f, p4_beam, f"T-beam: A_y = {n(p4_Ay,2)} kN, B_y = {n(p4_By,2)} kN. Zero shear at x = {n(p4_x0,2)} m gives the sagging peak {n(p4_Mmax,1)} kN·m; the overhang gives hogging {n(p4_MB,0)} kN·m at B.")


def fig_p4x():
    parts = [(50, 300, 0, 150, 1), (300, 50, 0, 325, 1)]
    return fig_I(parts, [((-150, 350), (150, 350), "300", 12, 0, 0), ((150, 300), (150, 350), "50", -10, 14, 0),
                         ((-25, 0), (25, 0), "50", -14, 0, 18), ((60, 0), (60, 300), "300", -10, 16, 0)],
                 "T-section: flange 300 × 50 on a 50 × 300 web (mm).", yline=p4[2], ylab=f"ȳ = {n(p4[2],1)}")


def fig_p5():
    f = Fig(-0.7, 1.15, -0.6, 0.6, maxH=170)
    f.line((-0.5, 0), (1.0, 0)).pin((0, 0)).roller((1.0, 0))
    f.arrow((-0.5, 0.45), (-0.5, 0.06), "P", dx=-12)
    f.dim((-0.5, -0.4), (0, -0.4), "0.5 m", off=0, dy=10).dim((0, -0.4), (1.0, -0.4), "1.0 m", off=0, dy=10)
    return f.svg("Overhung beam: P at the free end, 0.5 m from the left support; supports 1.0 m apart. The section is a T (200 × 50 flange on top of a 50 × 200 web).")


def beam_p6():
    f = Fig(0, 8, -1.0, 1.6, maxH=150)
    f.line((0, 0), (8, 0)).pin((0, 0)).roller((8, 0))
    f.udl((0, 0), (4, 0), 0.15, None, n=5).udl((4, 0), (8, 0), 1.0, None)
    f.text((2, 0.15), "0.455 kN/m", dy=-14).text((6, 1.0), "15.255 kN/m", dy=-14)
    f.dim((0, -0.6), (4, -0.6), "4 m", off=0, dy=10).dim((4, -0.6), (8, -0.6), "4 m", off=0, dy=10)
    return f.svg("Each RHS beam: 0.455 kN/m over one half (self-weight) and 15.255 kN/m over the slab half.")


def fig_p7():
    f = Fig(0, 7.9, -0.9, 1.4, maxH=150)
    f.wall((0, 0), "left", h=40).line((0, 0), (6, 0))
    f.udl((0, 0), (3, 0), 0.6, None)
    f.text((1.5, 0.6), "30 kN/m", dy=-14)
    f.moment((6, 0), "M_D", ccw=True, dx=22, dy=-24)
    f.arrow((6, 0), (7.0, 0), None).text((7.0, 0), "15 kN", dx=4, dy=4, anchor="start")  # long enough to show past the couple
    f.text((0, 0), "A", dx=10, dy=-24).text((3, 0), "C", dx=8, dy=-12).text((6, 0), "D", dx=-6, dy=16)
    f.dim((0, -0.6), (3, -0.6), "3 m", off=0, dy=10).dim((3, -0.6), (6, -0.6), "3 m", off=0, dy=10)
    return f.svg("Cantilever fixed at A, 6 m long: 30 kN/m over the 3 m next to the wall, axial 15 kN and couple M_D at the tip D.")


def fig_p8():
    t = 5
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append((5, 30, sx * 37.5, sy * 22.5, 1))
    parts += [(70, 5, 0, 22.5, 1), (70, 5, 0, -22.5, 1), (5, 40, 0, 0, 1)]
    f = Fig(-70, 70, -50, 50, maxH=240)
    for b, d, x, y, s in parts:
        f.rect((x - b / 2, y - d / 2), (x + b / 2, y + d / 2))
    f.dash((-62, 0), (62, 0)).text((62, 0), "X", dx=6, dy=-12)
    f.dash((0, -46), (0, 46)).text((0, 46), "Y", dx=10, dy=-4)
    f.dim((-40, -37.5), (40, -37.5), "80", off=-14, dy=6)
    f.dim((40, 7.5), (40, 37.5), "30", off=-10, dx=12)
    f.dim((40, -7.5), (40, 7.5), "15", off=-10, dx=12)
    return f.svg("Idealised section (all walls 5 mm): four 5 × 30 outer legs, two 70 × 5 cross bars at ±22.5 mm and a 5 × 40 central web. Overall 80 mm wide, 75 mm (5A) tall.")


# ---------------------------------------------------------------- questions
uls_rows = ", ".join(f"{r[0]} ({r[1]} kg/m, Z = {r[3]})" for r in SHS if r[3] >= w3_Zreq)
sls_rows = ", ".join(f"{r[0]} ({r[1]} kg/m, I = {r[2]})" for r in SHS if r[2] >= w3_Ireq)

Q = [
    {"src": "Workshop Q1", "title": "Timber beam: ULS, stress at a knot, SLS",
     "text": "A simply supported timber beam, 220 mm wide × 700 mm deep, spans 7 m. Its self-weight is a UDL of 8.33 kN/m and a 40 kN point load acts 4 m from A. Yield strength 15 MPa, E = 16 000 MPa. "
             "(a) ULS check with a factor of safety of 2 against collapse. (b) Knots sit 200 mm below the top of the section (point C): find the bending stress there. "
             "(c) SLS check with FoS 1 and the limit span/250, taking the mid-span deflection as the maximum. The sheet gives the SFD shape; you still compute M_max.",
     "fig": fig_wq1() + fig_xsec_wq1(),
     "steps": [
        ["Objective and assumptions", "Find M_max, then σ_max, σ at C and the mid-span deflection. Linear elastic, simple beam theory; the UDL is the self-weight.", []],
        ["Reactions", f"ΣM_A = 0: 7R_B − 40(4) − 8.33(7)(3.5) = 0   →   R_B = {n(w1_RB,2)} kN\nΣFy = 0: R_A = 40 + 58.31 − {n(w1_RB,2)} = {n(w1_RA,2)} kN", ["E2", "E1"]],
        ["Shear values", f"V(4⁻) = {n(w1_RA,2)} − 8.33(4) = {n(w1_V4m,2)} kN\nV(4⁺) = {n(w1_V4m,2)} − 40 = {n(w1_V4p,2)} kN;   V(B) = {n(w1_VB,2)} kN\nV changes sign at the point load, so M is largest there.", ["V1"]],
        ["Maximum moment", f"M_max = area A₁ = ½({n(w1_RA,2)} + {n(w1_V4m,2)})(4) = {n(w1_M,2)} kN·m", ["V1"]],
        ["Section properties", f"I = bd³/12 = 220 × 700³ / 12 = {n(w1_I/1e9,4)} × 10⁹ mm⁴;  y_max = 350 mm", ["I2"]],
        ["(a) ULS", f"σ_max = M y / I = {n(w1_M,2)}×10⁶ × 350 / {n(w1_I/1e9,4)}×10⁹ = {n(w1_s,2)} MPa\nAllowable = 15 / 2 = {n(w1_allow,1)} MPa > {n(w1_s,2)} MPa  →  passes (actual FoS = {n(w1_FoS,2)})", ["V2", "BD1"]],
        ["(b) Stress at the knots", f"C is 350 − 200 = 150 mm above the neutral axis, in the compression (sagging) zone.\nσ_C = {n(w1_M,2)}×10⁶ × 150 / {n(w1_I/1e9,4)}×10⁹ = {n(w1_sC,2)} MPa (compression)", ["V2"]],
        ["(c) Deflection from the UDL", f"EI = 16 000 × {n(w1_I/1e9,4)}×10⁹ = {n(EI1/1e12,1)} × 10¹² N·mm²\nδ_w = 5wL⁴/(384EI) = 5(8.33)(7000⁴)/(384 EI) = {n(w1_dw,2)} mm", ["Y1"]],
        ["(c) Deflection from the 40 kN load", f"Load is 4 m from A, so b = 3000 mm from B; evaluate at x = 3500 mm (≤ a).\nδ_P = Pbx(L² − b² − x²)/(6EIL) = {n(w1_dP,2)} mm", ["Y8", "BD5"]],
        ["(c) SLS check", f"δ = {n(w1_dw,2)} + {n(w1_dP,2)} = {n(w1_d,2)} mm;  limit = 7000/250 = {n(w1_lim,0)} mm  →  passes (FoS = {n(w1_lim/w1_d,2)})", ["BD2"]],
        ["Sanity check", f"M_max is close to wL²/8 + Pab/L = 51.0 + 68.6 = 119.6 kN·m, as expected for loads near mid-span.", ["BD3"]],
     ],
     "ans": f"(a) M_max = {n(w1_M,2)} kN·m, σ_max = {n(w1_s,2)} MPa ≤ 7.5 MPa: OK.  (b) σ_C = {n(w1_sC,2)} MPa (compression).  (c) δ_mid = {n(w1_d,1)} mm ≤ 28 mm: OK",
     "check": "No printed answers for the workshop questions in the unit files. The computed shear values (46.30, 12.98, −27.02, −52.01 kN) match the sheet's SFD exactly."},

    {"src": "Workshop Q2", "title": "Neutral axis and I of an unequal I-section",
     "text": "An I-section has a 300 × 30 mm top flange, a 20 mm × 600 mm web and a 200 × 30 mm bottom flange. Find (a) the height y_c of the horizontal neutral axis above the base, (b) I_xx about it, and (c) how much stiffer the section is about x–x than about y–y.",
     "fig": fig_wq2(),
     "steps": [
        ["Split into rectangles (datum at the base)", "Bottom flange 200×30: A = 6000 mm², y = 15\nWeb 20×600: A = 12 000 mm², y = 330\nTop flange 300×30: A = 9000 mm², y = 645", []],
        ["(a) Neutral axis", f"y_c = ΣAy / ΣA = (6000·15 + 12 000·330 + 9000·645) / 27 000 = {n(w2[2],1)} mm", ["I1"]],
        ["(b) I about x–x", f"Bottom: 200·30³/12 + 6000(365 − 15)² = {n((200*27000/12+6000*350**2)/1e6,2)}×10⁶\nWeb: 20·600³/12 + 12 000(365 − 330)² = {n((20*600**3/12+12000*35**2)/1e6,2)}×10⁶\nTop: 300·30³/12 + 9000(645 − 365)² = {n((300*27000/12+9000*280**2)/1e6,2)}×10⁶\nI_xx = {n(w2[3]/1e6,1)} × 10⁶ mm⁴", ["I2", "I3"]],
        ["(c) I about y–y", f"All centroids lie on the y–y axis, so no shift terms.\nI_yy = 30·300³/12 + 600·20³/12 + 30·200³/12 = {n(w2[4]/1e6,2)} × 10⁶ mm⁴", ["I2"]],
        ["Stiffness ratio", f"Bending stiffness is proportional to I (same E):  I_xx / I_yy = {n(w2_ratio,1)}", []],
        ["Sanity check", "The neutral axis is above mid-depth (330 mm) because the top flange is the larger one.", []],
     ],
     "ans": f"y_c = {n(w2[2],0)} mm; I_xx = {n(w2[3]/1e6,1)}×10⁶ mm⁴; I_yy = {n(w2[4]/1e6,2)}×10⁶ mm⁴, so about {n(w2_ratio,1)} times stiffer about x–x",
     "check": "No printed answer in the unit files; centroid checked by taking moments about the top instead (gives 660 − 365 = 295 mm from the top)."},

    {"src": "Workshop Q3", "title": "Choosing an SHS by strength and by deflection",
     "text": "A simply supported beam spans 9 m with a single 20 kN load at mid-span (ignore self-weight in (a)–(c)). Using the sheet's cold-formed SHS table and E = 200 000 MPa: (a) ULS design: lightest Grade C350 SHS with FoS 1.5. (b) SLS design: lightest SHS with FoS 1.0 and limit span/250. "
             "(c) Which governs, and which section do you choose? (d) For that section, what is the longest span it can have under its own weight alone before failing span/250?",
     "fig": beam_wq3(),
     "steps": [
        ["Maximum moment", f"M_max = PL/4 = 20 × 9 / 4 = {n(w3_M,0)} kN·m", ["BD3"]],
        ["(a) Required section modulus", f"σ = M/Z ≤ f_y / FoS  →  Z_req = M·FoS / f_y = 45×10⁶ × 1.5 / 350 = {n(w3_Zreq,1)} × 10³ mm³\n(Grade C350: f_y = 350 MPa.)", ["V2", "BD1"]],
        ["(a) Pick from the table", f"Sections with Z_x ≥ {n(w3_Zreq,1)}: {uls_rows}.\nLightest: {w3_uls[0]} SHS at {w3_uls[1]} kg/m.", []],
        ["(b) Required I", f"δ = PL³/(48EI) ≤ 9000/250 = 36 mm\nI_req = 20 000 × 9000³ / (48 × 200 000 × 36) = {n(w3_Ireq,2)} × 10⁶ mm⁴", ["Y2", "BD2"]],
        ["(b) Pick from the table", f"Sections with I_x ≥ {n(w3_Ireq,2)}: {sls_rows}.\nLightest: {w3_sls[0]} SHS at {w3_sls[1]} kg/m.", []],
        ["(c) Governing case", f"SLS needs the heavier section, so deflection governs. Choose {w3_sls[0]} SHS (it also passes ULS: Z = {w3_sls[3]} > {n(w3_Zreq,1)})." , []],
        ["(d) Self-weight span", f"w = 45.0 kg/m × 9.8 = {n(w3_wsw*1000,0)} N/m = {n(w3_wsw,3)} N/mm\n5wL⁴/(384EI) = L/250  →  L³ = 384EI / (5 × 250 × w)\nL = (384 × 200 000 × 56.2×10⁶ / (1250 × {n(w3_wsw,3)}))^(1/3) = {n(w3_Lmax*1000,0)} mm", ["Y1", "BD2", "W1"]],
        ["Sanity check", f"A 250 mm deep section spanning about {round(w3_Lmax)} m under self-weight is a span/depth ratio near {round(w3_Lmax * 1000 / 250, -1):.0f}, long but plausible for a light hollow section with no imposed load.", []],
     ],
     "ans": f"(a) {w3_uls[0]} SHS; (b) {w3_sls[0]} SHS; (c) SLS governs, use {w3_sls[0]} SHS; (d) L_max ≈ {n(w3_Lmax,1)} m",
     "check": "No printed answer in the unit files. Grade C350 is taken as f_y = 350 MPa and g = 9.8 m/s² for the self-weight in (d)."},

    {"src": "Practice Q1", "title": "Square with a circle on top: y_c, I_xx, I_yy",
     "text": "An 80 × 80 mm square has a solid circle of radius 50 mm sitting centrally on top of it. Find the height y_c of the horizontal neutral axis above the base, I_xx about it, and I_yy.",
     "fig": fig_p1(),
     "steps": [
        ["Areas and centroids", f"Square: A = 6400 mm², y = 40 mm\nCircle: A = π(50²) = {n(p1_Ac,2)} mm², y = 80 + 50 = 130 mm", []],
        ["Neutral axis", f"y_c = (6400·40 + {n(p1_Ac,2)}·130) / ({n(6400+p1_Ac,2)}) = {n(p1_yc,2)} mm", ["I1"]],
        ["I_xx", f"Square: 80·80³/12 + 6400({n(p1_yc,2)} − 40)²\nCircle: π50⁴/4 + {n(p1_Ac,2)}(130 − {n(p1_yc,2)})²\nI_xx = {n(p1_Ix/1e6,3)} × 10⁶ mm⁴", ["I2", "I3"]],
        ["I_yy", f"Both centroids are on Y–Y, so no shift terms.\nI_yy = 80⁴/12 + π50⁴/4 = {n(p1_Iy/1e6,4)} × 10⁶ mm⁴", ["I2"]],
     ],
     "ans": f"y_c = {n(p1_yc,2)} mm; I_xx = {n(p1_Ix/1e6,3)}×10⁶ mm⁴; I_yy = {n(p1_Iy/1e6,4)}×10⁶ mm⁴",
     "check": "Matches the sheet."},

    {"src": "Practice Q2", "title": "Circle with a square service void",
     "text": "A solid circle of diameter 200 mm has a 75 × 75 mm square void whose bottom edge lies on the circle's horizontal centreline and which is centred left–right. Find the second moment of area about the horizontal and vertical centroidal axes.",
     "fig": fig_p2(),
     "steps": [
        ["Areas (datum at the base)", f"Circle: π(100²) = {n(p2_Ac,1)} mm² at y = 100\nVoid: −75² = −5625 mm² at y = 100 + 37.5 = 137.5", []],
        ["Neutral axis", f"y_c = ({n(p2_Ac,1)}·100 − 5625·137.5) / ({n(p2_Ac-p2_Av,1)}) = {n(p2_yc,3)} mm", ["I1"]],
        ["I_xx (subtract the void)", f"π100⁴/4 + {n(p2_Ac,1)}(100 − {n(p2_yc,3)})² − [75⁴/12 + 5625(137.5 − {n(p2_yc,3)})²]\n= {n(p2_Ix/1e6,2)} × 10⁶ mm⁴", ["I2", "I3"]],
        ["I_yy", f"The section is symmetric about the vertical axis, so no shift.\nI_yy = π100⁴/4 − 75⁴/12 = {n(p2_Iy/1e6,3)} × 10⁶ mm⁴", ["I2"]],
     ],
     "ans": f"I_xx = {n(p2_Ix/1e6,2)}×10⁶ mm⁴; I_yy = {n(p2_Iy/1e6,3)}×10⁶ mm⁴ (y_c = {n(p2_yc,2)} mm)",
     "check": "Matches the sheet. The solution file writes the circle's area as \"100²\" but its numbers use π·100²."},

    {"src": "Practice Q3", "title": "Maximum bending stress in a U-section",
     "text": "A U-section has two 50 mm wide × 200 mm tall legs joined by a 200 mm wide × 40 mm deep base between them. It carries a 20 kN·m moment about X–X with the top in compression. Find the maximum bending stress and whether it is tensile or compressive.",
     "fig": fig_p3(),
     "steps": [
        ["Areas", "Legs: 2 × 10 000 mm² at y = 100\nBase: 8000 mm² at y = 20", []],
        ["Neutral axis", f"y_c = (2·10 000·100 + 8000·20) / 28 000 = {n(p3[2],1)} mm", ["I1"]],
        ["I", f"I = 2[50·200³/12 + 10 000(100 − {n(p3[2],1)})²] + [200·40³/12 + 8000({n(p3[2],1)} − 20)²]\n= {n(p3[3]/1e6,1)} × 10⁶ mm⁴", ["I2", "I3"]],
        ["Furthest fibre", f"Top: 200 − {n(p3[2],1)} = {n(p3_ytop,1)} mm; bottom: {n(p3[2],1)} mm. The top is further, and it is in compression.", []],
        ["Stress", f"σ_max = My/I = 20×10⁶ × {n(p3_ytop,1)} / {n(p3[3]/1e6,1)}×10⁶ = {n(p3_s,1)} MPa (compression)", ["V2"]],
     ],
     "ans": f"σ_max = {n(p3_s,1)} MPa, compressive (top fibres)",
     "check": "Matches the sheet (−23.6 MPa, C). The solution scan labels I as \"I_yy\" and A₂ as 18 000 mm²; both are slips, its working uses I_xx and 8000 mm²."},

    {"src": "Practice Q4", "title": "T-beam with an overhang: BMD, stress, ULS",
     "text": "A T-beam (flange 300 × 50 mm on top of a 50 × 300 mm web) is pinned at A and on a roller at B, 11 m apart, with a 3 m overhang past B. Loads: 60 kN at 3 m from A, 15 kN/m from 3 m to B, 40 kN at the overhang tip. "
             "Draw the BMD, find I, then (a) the maximum bending stress, (b) whether it meets ULS with a 150 MPa yield stress, and (c) the maximum tension bending stress at B.",
     "fig": fig_p4() + fig_p4x(),
     "steps": [
        ["Reactions", f"ΣM_A = 0: 11B_y − 60(3) − 120(7) − 40(14) = 0   →   B_y = {n(p4_By,2)} kN\nΣFy: A_y = 220 − {n(p4_By,2)} = {n(p4_Ay,2)} kN", ["E2", "E1"]],
        ["Shear and zero crossing", f"V = {n(p4_Ay,2)} to x = 3, then {n(p4_Ay-60,2)} after the 60 kN load, falling 15 kN/m.\nV = 0 at x = 3 + {n(p4_Ay-60,2)}/15 = {n(p4_x0,2)} m; V(B⁻) = {n(p4_Ay-180,2)}, V(B⁺) = 40 kN", ["V1"]],
        ["Moments", f"M(3) = {n(p4_Ay,2)} × 3 = {n(p4_M3,1)} kN·m\nM_max = {n(p4_M3,1)} + ½({n(p4_Ay-60,2)})({n(p4_x0-3,3)}) = {n(p4_Mmax,1)} kN·m (sagging)\nM_B = −40 × 3 = −120 kN·m (hogging)", ["V1"]],
        ["Section", f"ȳ (from the bottom) = (15 000·150 + 15 000·325) / 30 000 = {n(p4[2],1)} mm\nI = 300·50³/12 + 50·300³/12 + 15 000(87.5)² + 15 000(87.5)² = {n(p4[3]/1e6,2)} × 10⁶ mm⁴", ["I1", "I2", "I3"]],
        ["(a) Maximum stress", f"Largest |M|·y: sagging at the bottom fibre, y = {n(p4[2],1)} mm (tension)\nσ = 238.0×10⁶ × 237.5 / {n(p4[3]/1e6,2)}×10⁶ = {n(p4_sbot,1)} MPa\n(The hogging moment gives at most 120×10⁶ × 237.5 / I = 82.5 MPa.)", ["V2"]],
        ["(b) ULS", f"{n(p4_sbot,1)} MPa > 150 MPa, so the beam fails ULS: FoS = 150 / {n(p4_sbot,1)} = {n(p4_FoS,2)}", ["BD1"]],
        ["(c) Tension at B", f"Hogging puts the top in tension; y_top = 350 − {n(p4[2],1)} = {n(350-p4[2],1)} mm\nσ = 120×10⁶ × 112.5 / {n(p4[3]/1e6,2)}×10⁶ = {n(p4_stopB,1)} MPa", ["V2"]],
     ],
     "ans": f"I = {n(p4[3]/1e6,2)}×10⁶ mm⁴; (a) σ_max = {n(p4_sbot,1)} MPa (tension, bottom, x = {n(p4_x0,2)} m); (b) fails, FoS = {n(p4_FoS,2)}; (c) {n(p4_stopB,1)} MPa at the top over B",
     "check": "Matches the sheet (M_max 238 kN·m, 163.7 MPa, 39.1 MPa). The sheet labels part (c) as a second \"b)\"."},

    {"src": "Practice Q5", "title": "Cast-iron overhung beam: limiting load",
     "text": "A cast-iron machine part acts as a simply supported beam with an overhang: supports 1.0 m apart and a load P at the free end, 0.5 m beyond the left support. The section is a T: a 200 × 50 mm flange on top of a 50 × 200 mm web. "
             "(a) Find I. (b) If bending stress is limited to 30 MPa in tension and 100 MPa in compression (FoS 1), find the largest P.",
     "fig": fig_p5(),
     "steps": [
        ["Maximum moment", "Taking moments about the far support, the near support carries 1.5P and the far one 0.5P (down). The peak moment is at the near support: M = 0.5P (N·m) = 500P N·mm, hogging, so the top is in tension.", ["E2", "V1"]],
        ["Centroid (from the top)", f"Flange 10 000 mm² at 25 mm; web 10 000 mm² at 150 mm\nȳ = (10 000·25 + 10 000·150) / 20 000 = {n(p5[2],1)} mm", ["I1"]],
        ["(a) I", f"I = 200·50³/12 + 10 000(87.5 − 25)² + 50·200³/12 + 10 000(150 − 87.5)² = {n(p5[3]/1e6,2)} × 10⁶ mm⁴", ["I2", "I3"]],
        ["Tension limit (top, y = 87.5 mm)", f"500P × 87.5 / I = 30   →   P = {n(p5_P_t,1)} kN", ["V2"]],
        ["Compression limit (bottom, y = 162.5 mm)", f"500P × 162.5 / I = 100   →   P = {n(p5_P_c,1)} kN", ["V2"]],
        ["Governing value", f"The smaller one governs: P = {n(p5_P,1)} kN (tension at the top controls, as expected for cast iron).", []],
     ],
     "ans": f"(a) I = {n(p5[3]/1e6,2)}×10⁶ mm⁴; (b) P_max = {n(p5_P,1)} kN",
     "check": "Matches the sheet."},

    {"src": "Practice Q6", "title": "Mid-span deflection under a half-span slab",
     "text": "Two simply supported RHS beams span 8 m and share a concrete slab over half the span. Each beam carries 15.255 kN/m over one 4 m half (slab plus self-weight) and 0.455 kN/m over the other half (self-weight). E = 200 000 MPa, I = 37.5 × 10⁶ mm⁴. "
             "(a) Find the mid-span deflection (taken as the maximum). (b) With an allowable deflection of span/250, find the SLS factor of safety. Does the beam pass?",
     "fig": beam_p6(),
     "steps": [
        ["Split the load", "Superpose: 0.455 kN/m over the full 8 m, plus (15.255 − 0.455) = 14.8 kN/m over one half.", ["BD5"]],
        ["Full-span part", f"EI = 200 000 × 37.5×10⁶ = 7.5 × 10¹² N·mm²  (kN/m = N/mm)\nδ₁ = 5(0.455)(8000⁴)/(384 EI) = {n(p6_d1,3)} mm", ["Y1"]],
        ["Half-span part", f"δ₂ = 5(14.8)(8000⁴)/(768 EI) = {n(p6_d2,3)} mm\n(The half-UDL formula gives mid-span deflection, so it does not matter which half is loaded.)", ["Y3"]],
        ["(a) Total", f"δ = {n(p6_d1,3)} + {n(p6_d2,3)} = {n(p6_d,1)} mm", ["BD5"]],
        ["(b) SLS", f"Allowable = 8000/250 = 32 mm;  FoS = 32 / {n(p6_d,2)} = {n(p6_FoS,3)} < 1  →  fails SLS", ["BD2"]],
     ],
     "ans": f"(a) δ_mid = {n(p6_d,1)} mm; (b) FoS = {n(p6_FoS,3)} < 1, the beam does not meet SLS",
     "check": f"Matches the sheet (55.9 mm; FoS 0.572 from rounding 32/55.9; unrounded {n(p6_FoS,4)})."},

    {"src": "Practice Q7", "title": "Tip moment for zero cantilever deflection",
     "text": "A 6 m cantilever ABCD is fixed at A. A 30 kN/m UDL acts over the first 3 m (A to C) and the tip D carries an axial 15 kN force and a couple M_D. Using the sheet's deflection formulae, find M_D so the vertical deflection at D is zero.",
     "fig": fig_p7(),
     "steps": [
        ["Assumptions", "Small deflections, so the axial 15 kN does not bend the beam. Superpose the UDL case and the end-moment case; EI is constant and cancels.", ["BD5"]],
        ["UDL on the half next to the wall", "y₁ = −7wL⁴/(384EI) with w = 30 kN/m, L = 6 m", ["BD4"]],
        ["End moment (sense that lifts the tip)", "y₂ = +M_D L²/(2EI)", ["Y6"]],
        ["Set the sum to zero", f"7(30)(6⁴)/384 = M_D (6²)/2\nM_D = 2 × 7 × 30 × 6² / 384 = {n(p7_MD,2)} kN·m", []],
     ],
     "ans": f"M_D = {n(p7_MD,1)} kN·m, in the sense that bends the tip upward",
     "check": "Matches the solution file (39.4 kN·m). The question sheet's printed answer for Q7 reads \"deflec = 55.9 mm\", which is copied from Q6 by mistake."},

    {"src": "Practice Q8", "title": "Extruded aluminium section with shift terms",
     "text": "An extruded aluminium section (the Workshop 6 Q6 shape) is 5A = 75 mm tall and 80 mm wide, with A = 15 mm and every wall 5 mm thick. Idealise it as four 5 × 30 mm outer legs, two 70 × 5 mm cross bars at ±22.5 mm and a 5 × 40 mm central web. Find I about X–X and Y–Y using the full parallel axis theorem.",
     "fig": fig_p8(),
     "steps": [
        ["I_xx: outer legs", f"4[5·30³/12 + 150(22.5)²] = {n(4*(5*30**3/12+150*22.5**2),0)} mm⁴", ["I2", "I3"]],
        ["I_xx: cross bars and web", f"2[70·5³/12 + 350(22.5)²] = {n(2*(70*125/12+350*22.5**2),1)} mm⁴\nWeb: 5·40³/12 = {n(5*40**3/12,1)} mm⁴ (on the axis, no shift)", ["I2", "I3"]],
        ["I_xx total", f"I_xx = {n(p8_Ix,0)} mm⁴", []],
        ["I_yy", f"Legs: 4[30·5³/12 + 150(37.5)²] = {n(4*(30*125/12+150*37.5**2),0)}\nBars: 2(5·70³/12) = {n(2*5*70**3/12,1)};  web: 40·5³/12 = {n(40*125/12,1)}\nI_yy = {n(p8_Iy,0)} mm⁴", ["I2", "I3"]],
     ],
     "ans": f"I_xx = {n(p8_Ix,0)} mm⁴; I_yy = {n(p8_Iy,0)} mm⁴",
     "check": "Matches the sheet (the scan's 731 249.3 is a rounding of 731 250)."},
]
