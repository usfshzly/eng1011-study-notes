"""Week 7: Axial member design."""
from common import *
from svg import Fig

KP = "W7 Workshop Questions sheet, Key points"
F = [
    ["AX1", "Axial strength check", "σ = P / A ≤ σ_y   (tension: use the net area at holes; compression: also P ≤ π²EI/Le²)",
     f"{KP} 5 (design criteria for axially loaded members); slides 7.2 and 7.5", 7],
    ["AX2", "Axial deformation", "ΔL = PL / (AE)", f"{KP} 1", 7],
    ["AX3", "Factor of safety", "FOS = capacity / applied load   (FOS ≥ 1 safe; design load = FOS × applied load)",
     f"{KP} 4", 7],
]

LEAD = ("Axial members: check yield on the (net) area and Euler buckling about the weaker axis with the right effective length. "
        "Units N, mm, MPa throughout unless stated.")

euler = lambda E, I, Le: pi ** 2 * E * I / Le ** 2
Irect = lambda b, d: b * d ** 3 / 12
Icirc = lambda r: pi * r ** 4 / 4

# ---------------------------------------------------------------- workshop
# WQ1: 20 × 35 aluminium bar, 10 mm holes, L = 1000 mm, FOS 2.2
w1_An = (35 - 10) * 20
w1_Py = 220 * w1_An
w1_Iweak = Irect(20, 35)            # pinned plane: bar bends about the pin axis, 35 mm is the bending depth, Le = 1.0 L
w1_Istrong = Irect(35, 20)          # fixed plane: brackets stop rotation, 20 mm is the bending depth, Le = 0.5 L
w1_alt = euler(70000, Irect(35, 20), 1000) / 2.2   # other reading of the figure (20 mm as the pinned-plane depth)
w1_Pv = euler(70000, w1_Iweak, 1000)
w1_Ph = euler(70000, w1_Istrong, 500)
w1_P = min(w1_Py, w1_Pv, w1_Ph) / 2.2

# WQ2: 200 × 400 × 10 RHS with two 200 × 8 plates
w2_Ix = (200 * 400 ** 3 - 180 * 380 ** 3) / 12
w2_Iy = (400 * 200 ** 3 - 380 * 180 ** 3) / 12
w2_dIy = 2 * (Irect(200, 8) + 200 * 8 * 104 ** 2)       # plates flat on the 400 mm faces, centroid 104 mm from y-axis
w2_dIx = 2 * Irect(8, 200)
w2_Iy2, w2_Ix2 = w2_Iy + w2_dIy, w2_Ix + w2_dIx
w2_inc = (min(w2_Iy2, w2_Ix2) / w2_Iy - 1) * 100
w2_alt_Iy = w2_Iy + 2 * Irect(8, 200)                   # plates on the 200 mm faces instead
w2_alt_inc = (w2_alt_Iy / w2_Iy - 1) * 100

# WQ3: spreader beam, CHS table
w3_W = 32000 * g
w3_P = (w3_W / 2) / tan(45)
w3_Pd = 2 * w3_P
w3_Areq = w3_Pd / 350
w3_Ireq = w3_Pd * 2500 ** 2 / (pi ** 2 * 200000)
CHS = [  # designation, mass kg/m, A mm², I 10⁶ mm⁴  (lightest first that matter)
    ("88.9 × 3.2", 6.76, 862, 0.792), ("101.6 × 2.6", 6.35, 809, 0.991), ("101.6 × 3.2", 7.77, 989, 1.20),
    ("114.3 × 3.2", 8.77, 1120, 1.72), ("114.3 × 3.6", 9.83, 1250, 1.92),
]
w3_ok = [c for c in CHS if c[2] >= w3_Areq and c[3] * 1e6 >= w3_Ireq]
w3_pick = min(w3_ok, key=lambda c: c[1])

# ---------------------------------------------------------------- practice
# PQ2: 100 kN, 4 m, pin-pin, E = 200 GPa
p2_I = 100e3 * 4000 ** 2 / (pi ** 2 * 200000)
p2_r = (4 * p2_I / pi) ** 0.25
p2_A1 = pi * 32 ** 2
p2_b = (12 * p2_I) ** 0.25
p2_A2 = 56 ** 2
p2_bi = (100 ** 4 - 12 * p2_I) ** 0.25
p2_A3 = 100 ** 2 - 97.5 ** 2
p2_ri = (50 ** 4 - 4 * p2_I / pi) ** 0.25
p2_A4 = pi * (50 ** 2 - 47.8 ** 2)
p2_dmax = 100e3 * 4000 / (p2_A3 * 200000)
p2_dmin = 100e3 * 4000 / (3217 * 200000)

# PQ3: aluminium rod, d = 70 mm
p3_I = Icirc(35)
p3 = {k: euler(70000, p3_I, Le) / 1000 for k, Le in (("a", 6000), ("b", 6000), ("c", 2 * 6000), ("d", 0.5 * 6000))}

# PQ4: plastic truss 40 × 40 × 1 SHS
p4_A = 40 ** 2 - 38 ** 2
p4_I = (40 ** 4 - 38 ** 4) / 12
p4_AD = -700 / cos(45)                       # joint A, x
p4_AB = -p4_AD * sin(45)                     # joint A, y
p4_CD = p4_AD - 700 * cos(45)                # joint D along CA
p4_BD = -700 * sin(45)                       # joint D across
p4_Cy = -p4_CD * sin(45)
p4_BC = -p4_CD * cos(45)
p4_Lcd = sqrt(2)
p4_Pcr = euler(8000, p4_I, p4_Lcd * 1000)
p4_Py = 8 * p4_A
p4_FOSb = p4_Pcr / -p4_CD
p4_FOSy = p4_Py / -p4_CD

# PQ5: solid 40 mm → CHS with 25 % less area
p5_X = 2 * sqrt(20 ** 2 - 0.75 * 20 ** 2)
p5_I0, p5_I1 = Icirc(20), pi * (20 ** 4 - 10 ** 4) / 4
p5_P0, p5_P1 = euler(200000, p5_I0, 2000), euler(200000, p5_I1, 2000)
p5_red = (1 - p5_P1 / p5_P0) * 100
p5_Py1 = 250 * pi * (20 ** 2 - 10 ** 2)

# PQ6: extruded section, A = 15 mm, t = 5 mm
p6_Ixx = Irect(70, 50) - 2 * Irect(32.5, 40) + 2 * (Irect(5, 75) - Irect(5, 15))
p6_Iyy = 2 * (Irect(60, 5) + 60 * 5 * 37.5 ** 2) + 2 * Irect(5, 70) + Irect(40, 5)
p6_ratio = p6_Iyy / p6_Ixx

# PQ7: two-rod truss, P = 6 kN at 75°
p7_BC = -6 * cos(75) / cos(45)
p7_AB = -6 * sin(75) - p7_BC * sin(45)
p7_AC = -p7_BC * cos(45)
p7_PAB = euler(200000, Icirc(13), 2000) / 1000
p7_PBC = euler(200000, Icirc(12), 2000 * sqrt(2)) / 1000
p7_FAB, p7_FBC = p7_PAB / -p7_AB, p7_PBC / -p7_BC
p7_yAB, p7_yBC = 300 * pi * 13 ** 2 / 1000, 300 * pi * 12 ** 2 / 1000

# PQ8: UB column, P = 70 kN, FOS 2
p8_Lxz = sqrt(pi ** 2 * 200000 * 3.05e6 / 140e3) / 0.7
p8_Lyz = sqrt(pi ** 2 * 200000 * 35.9e6 / 140e3) / 2
p8_L = min(p8_Lxz, p8_Lyz)


def check():
    same(w1_Pv / 1000, 49.37, rel=1e-3, what="W7 WQ1 pinned-plane buckling")
    same(w1_Ph / 1000, 64.47, rel=1e-3, what="W7 WQ1 fixed-plane buckling")
    same(w1_P / 1000, 22.44, rel=1e-3, what="W7 WQ1 P_allow")
    same(w1_alt / 1000, 7.33, rel=1e-3, what="W7 WQ1 alternative reading")
    same(w2_Iy, 81.9867e6, rel=1e-5, what="W7 WQ2 Iy")
    assert w3_pick[0] == "101.6 × 3.2"
    same(p2_r, 32, rel=0.01, what="PQ2 r")
    same(p2_b, 56, rel=0.01, what="PQ2 b")
    same(p2_bi, 97.5, rel=0.002, what="PQ2 bi")
    same(p2_ri, 47.8, rel=0.002, what="PQ2 ri")
    same(p2_dmax, 4.04, rel=0.003, what="PQ2 dmax")
    same(p2_dmin, 0.62, rel=0.01, what="PQ2 dmin")
    for k, v in (("a", 22.6), ("b", 22.6), ("c", 5.6), ("d", 90.4)):
        same(p3[k], v, rel=0.01, what=f"PQ3 {k}")
    same(p4_AD, -990, rel=0.001, what="PQ4 AD")
    same(p4_CD, -1485, rel=0.001, what="PQ4 CD")
    same(p4_BD, -495, rel=0.001, what="PQ4 BD")
    same(p4_BC, 1050, rel=0.001, what="PQ4 BC")
    same(p4_FOSy, 0.84, rel=0.002, what="PQ4 FOS")
    same(p5_X, 20, what="PQ5 X")
    same(p5_red, 6.25, what="PQ5 b (solution page)")
    same(p5_P1 / 1000, 58.1, rel=0.001, what="PQ5 c")
    same(p6_Ixx, 731250, what="PQ6 Ixx")
    same(p6_Iyy, 1131250, what="PQ6 Iyy")
    same(p7_BC, -2.196, rel=0.001, what="PQ7 BC")
    same(p7_AB, -4.24, rel=0.001, what="PQ7 AB")
    same(p7_FBC, 1.835, rel=0.003, what="PQ7 FOS")
    same(p8_L / 1000, 9.37, rel=0.001, what="PQ8")
    # substitute into unused equilibrium equations
    assert abs((p4_Cy - 350) - 700) < 1e-6 and abs(p4_Cy - 1050) < 1e-6   # By = −350, ΣFy = 0 overall
    assert abs(-700 + p4_BC + p4_BD * cos(45)) < 1e-6                     # joint B, x (Bx = −700)
    assert abs(p7_AC + p7_BC * cos(45)) < 1e-9


# ---------------------------------------------------------------- figures
def fig_w1():
    f = Fig(-2.6, 3.6, -0.5, 4.0, maxH=230)
    f.rect((0, 0), (2.0, 3.5), "blk")
    f.rect((0, 1.25), (2.0, 2.25), "pul")
    f.dash((-0.6, 1.75), (2.4, 1.75))
    f.dim((0, 3.5), (2.0, 3.5), "20 mm", off=12).dim((2.7, 0), (2.7, 3.5), "", off=0)
    f.text((2.7, 2.6), "35 mm", dx=8, anchor="start")
    f.text((-0.7, 1.75), "pin axis", anchor="end", dy=4)
    f.text((1.0, 0), "white band: Ø10 hole", dy=18)
    return f.svg("Cross-section at a pin hole, as read from the sheet's figure: 20 mm thick, 35 mm tall, with the horizontal pin (dashed axis) through the 20 mm thickness. Bar length 1000 mm, load P along the bar.")


def fig_rhs():
    f = Fig(-2.4, 3.6, -2.9, 2.6, maxH=260)
    f.rect((-1.0, -2.0), (1.0, 2.0), "blk").rect((-0.9, -1.9), (0.9, 1.9), "pul")
    f.rect((-1.08, -1.0), (-1.0, 1.0), "mem").rect((1.0, -1.0), (1.08, 1.0), "mem")
    f.dash((0, -2.2), (0, 2.4)).dash((-1.4, 0), (1.4, 0))
    f.text((0, 2.4), "y", dx=8, dy=4).text((1.4, 0), "x", dx=6, dy=4, anchor="start")
    f.dim((-1.0, -2.4), (1.0, -2.4), "", off=0).text((0, -2.4), "200", dy=16)
    f.dim((-1.6, -2.0), (-1.6, 2.0), "", off=0).text((-1.6, 0), "400", dx=-6, dy=4, anchor="end")
    f.line((1.08, 0.8), (1.6, 1.4), "dimc").text((1.6, 1.4), "plate 200 × 8", dx=4, dy=-2, anchor="start")
    return f.svg("200 × 400 × 10 RHS. Weak axis y–y is vertical. The two 200 × 8 plates (accent) are welded flat on the 400 mm faces, centred on x–x.")


def fig_spreader():
    f = Fig(-1.8, 1.8, -1.2, 1.6, maxH=220)
    H = (0, 1.25)
    A, B = (-1.25, 0), (1.25, 0)
    f.line(A, B)
    f.line(H, A, "sup").line(H, B, "sup")
    f.line(A, (-1.25, -1.0), "sup").line(B, (1.25, -1.0), "sup")
    f.node(H, label="hook", dx=0, dy=-12).node(A).node(B)
    f.angle(B, 135, 180, r=26, label="45°", lr=42, dy=-4)
    f.dim(A, B, "2.5 m", off=-18)
    f.text((0, -1.0), "container 32 t", dy=4)
    return f.svg("Spreader beam (accent) 2.5 m long. Top chains run at 45° from each end to the crane hook; vertical chains drop to the container.")


def fig_column():
    f = Fig(-1.0, 1.4, -0.6, 4.6, maxH=240)
    f.line((0, 0), (0, 4))
    f.pin((0, 0)).node((0, 4)).arrow((0, 4.6), (0, 4.0), "100 kN", dx=34)
    f.text((0, 4), "pin", dx=10, dy=12, anchor="start")
    f.dim((-0.4, 0), (-0.4, 4), "4 m", off=0, dx=-14)
    return f.svg("Column pinned at both ends, 4 m long, 100 kN axial load.")


def fig_struts():
    f = Fig(-0.8, 13.4, -8.8, 0.9, maxH=320)
    f.line((0, 0), (6, 0)); f.pin((0, 0)); f.roller((6, 0)); f.text((0.6, 0), "a) 6 m, pin–roller", dy=-14, anchor="start")
    y = -2.6
    f.line((0, y), (12, y)); f.pin((0, y)); f.roller((6, y)); f.roller((12, y))
    f.text((0.6, y), "b) 12 m, braced at mid-length", dy=-14, anchor="start")
    y = -5.2
    f.wall((0, y), "left"); f.line((0, y), (6, y)); f.arrow((7.2, y), (6.1, y)); f.text((7.6, y), "c) 6 m, fixed–free", dy=4, anchor="start")
    y = -7.8
    f.wall((0, y), "left"); f.wall((6, y), "right"); f.line((0, y), (6, y)); f.text((7.0, y), "d) 6 m, fixed–fixed", dy=4, anchor="start")
    return f.svg("The four struts of Practice Q3 (70 mm solid aluminium rod). In (d) one fixed end can slide along the member axis.")


def fig_truss4():
    f = Fig(-1.2, 2.8, -0.6, 2.6, maxH=240)
    A, B, C, D = (0, 2), (0, 0), (2, 0), (1, 1)
    for a, b in ((A, B), (A, D), (D, C), (B, D), (B, C)):
        f.line(a, b)
    f.pin(B).roller(C)
    f.arrow((-1.0, 2), A, "700 N", dx=-10, dy=-10)
    f.arrow((1, 1.9), D, "700 N", dx=30, dy=-8)
    for p, l, dx, dy in ((A, "A", 12, -12), (B, "B", -14, -4), (C, "C", 14, -4), (D, "D", 14, 0)):
        f.node(p, label=l, dx=dx, dy=dy)
    f.dim(B, C, "2 m", off=-30).dim((-0.5, 0), (-0.5, 2), "2 m", off=0, dx=-16)
    return f.svg("Pin-jointed plastic truss: 700 N horizontal at A, 700 N down at D (mid-point of AC). Pin at B, roller at C.")


def fig_hsec():
    f = Fig(-95, 55, -55, 45, maxH=260)
    for sx in (-1, 1):
        f.rect((sx * 40, 7.5), (sx * 35, 37.5), "blk").rect((sx * 40, -37.5), (sx * 35, -7.5), "blk")
    f.rect((-35, 20), (35, 25), "blk").rect((-35, -25), (35, -20), "blk").rect((-2.5, -20), (2.5, 20), "blk")
    f.dash((-50, 0), (50, 0)).dash((0, -42), (0, 42))
    f.text((50, 0), "X", dx=6, dy=-8).text((0, 42), "Y", dx=10)
    f.dim((-40, -43), (40, -43), "", off=0).text((25, -43), "80 mm", dy=16)
    f.dim((-46, -37.5), (-46, 37.5), "", off=0).text((-46, 20), "5A = 75 mm", dx=-6, anchor="end")
    return f.svg("Extruded section with A = 15 mm and 5 mm walls: four 30 mm flange pieces at x = ±37.5 mm with a 15 mm gap at mid-height, two 70 mm cross-bars with outer faces 25 mm from X–X, and a 40 mm central web.")


def fig_truss7():
    f = Fig(-1.4, 2.8, -0.6, 3.3, maxH=240)
    A, B, C = (0, 0), (0, 2), (2, 0)
    f.line(A, B).line(B, C).line(A, C)
    f.pin(A).roller(C)
    T = (B[0] - 1.1 * cos(75), B[1] + 1.1 * sin(75))
    f.arrow(T, B, None)
    f.text(T, "P = 6 kN", dx=-6, dy=-2, anchor="end")
    f.dash((B[0] - 0.9, B[1]), (B[0], B[1]))
    f.angle(B, 180, 105, r=30, label="75°", lr=46, dx=-4, dy=-2)
    f.node(A, label="A", dx=-14, dy=0).node(B, label="B", dx=14, dy=-4).node(C, label="C", dx=14, dy=-6)
    f.text((0, 1), "Ø26", dx=-20).text((1, 1), "Ø24", dx=20, dy=-4)
    f.dim(A, C, "2 m", off=-30)
    return f.svg("Truss ABC: AB vertical (26 mm rod, 2 m), BC at 45° (24 mm rod), AC horizontal. P = 6 kN at B, 75° below the horizontal (measured from the dashed line), pointing down-right.")


# ---------------------------------------------------------------- questions
Q = [
    {"src": "Workshop Q1", "title": "Allowable load on a perforated aluminium bar",
     "text": "Aluminium bar AB is 1000 mm long with a 20 mm × 35 mm rectangular section and 10 mm diameter holes at 25 mm centres. Each end pin lets the bar rotate freely about the horizontal axis, but brackets stop rotation about the vertical axis (fixed). E = 70 000 MPa, σ_y = 220 MPa. Find the allowable concentric compressive load P for a factor of safety of 2.2 on strength.",
     "fig": fig_w1(),
     "steps": [
        ["Constraints and objectives", "Largest P with FOS 2.2 against yield (at the net section) and against buckling in either plane.", ["AX3"]],
        ["Assumptions", "Concentric load; holes reduce the area for yield but are ignored for buckling (gross I). Read from the figure: the bar stands with its 35 mm side vertical and the horizontal pins pass through the 20 mm thickness. Free rotation about the horizontal pin axis means the bar bends in the vertical plane, where 35 mm is the bending depth; the brackets fix it in the horizontal plane, where 20 mm is the depth.", []],
        ["Yield at the holes", f"A_net = (35 − 10) × 20 = {n(w1_An,0)} mm²\nP_y = 220 × {n(w1_An,0)} = {n(w1_Py/1000,1)} kN", ["AX1", "M1"]],
        ["Buckling, pinned plane", f"Le = 1.0 × 1000 mm;  I = 20 × 35³/12 = {n(w1_Iweak,0)} mm⁴\nP = π² × 70 000 × {n(w1_Iweak,0)} / 1000² = {n(w1_Pv/1000,2)} kN", ["B1", "I2"]],
        ["Buckling, fixed plane", f"Le = 0.5 × 1000 mm;  I = 35 × 20³/12 = {n(w1_Istrong,0)} mm⁴\nP = π² × 70 000 × {n(w1_Istrong,0)} / 500² = {n(w1_Ph/1000,1)} kN", ["B1", "I2"]],
        ["Governing case and FOS", f"Smallest capacity: {n(w1_Pv/1000,2)} kN (buckling, pinned plane)\nP_allow = {n(w1_Pv/1000,2)} / 2.2 = {n(w1_P/1000,2)} kN", ["AX3"]],
        ["Sanity check", f"The fixed ends halve Le, which quadruples the capacity, so the thin 20 mm direction ({n(w1_Ph/1000,1)} kN) still beats the pinned plane ({n(w1_Pv/1000,1)} kN). Yield ({n(w1_Py/1000,0)} kN) is far away.", []],
     ],
     "ans": f"P_allow ≈ {n(w1_P/1000,2)} kN (buckling in the pinned plane governs)",
     "check": f"No worked solution for the workshop questions is in the unit files; computed here only. The answer depends on the orientation read from the 3D figure: if 20 mm were instead the bending depth in the pinned plane (I = 35 × 20³/12, Le = 1000 mm), that plane would give {n(w1_alt*2.2/1000,1)} kN and P_allow ≈ {n(w1_alt/1000,2)} kN."},

    {"src": "Workshop Q2", "title": "Stiffening an RHS column with two plates",
     "text": "A 200 × 400 × 10 RHS column (b = 200 mm wide, 2b = 400 mm deep, t = 10 mm) is to be stiffened against buckling by welding two 200 mm × 8 mm steel plates along its full length, keeping the section symmetric. (a) Where should the plates go for the greatest increase in buckling strength? (c) Find the percentage increase.",
     "fig": fig_rhs(),
     "steps": [
        ["Objective", "Buckling load ∝ I about the weaker axis, so raise the smaller I as much as possible.", ["B1"]],
        ["I of the bare RHS", f"I_x = (200 × 400³ − 180 × 380³)/12 = {n(w2_Ix/1e6,2)} × 10⁶ mm⁴\nI_y = (400 × 200³ − 380 × 180³)/12 = {n(w2_Iy/1e6,2)} × 10⁶ mm⁴  (weak axis)", ["I2"]],
        ["Best location", "Put the plates as far from the y–y axis as possible: flat on the two 400 mm faces, each 8 mm plate centred 100 + 4 = 104 mm from y–y.", []],
        ["Added I_y", f"2 × (200 × 8³/12 + 200 × 8 × 104²) = {n(w2_dIy/1e6,2)} × 10⁶ mm⁴\nI_y,new = {n(w2_Iy2/1e6,2)} × 10⁶ mm⁴", ["I2", "I3"]],
        ["Check the other axis", f"I_x,new = {n(w2_Ix/1e6,2)} + 2 × 8 × 200³/12 / 10⁶ = {n(w2_Ix2/1e6,2)} × 10⁶ mm⁴, still larger, so y–y still governs.", ["I2"]],
        ["Percentage increase", f"({n(w2_Iy2/1e6,2)} / {n(w2_Iy/1e6,2)} − 1) × 100 = {n(w2_inc,1)} %", []],
        ["Compare", f"Plates on the 200 mm faces would add only 2 × 8 × 200³/12 to I_y: {n(w2_alt_inc,1)} %.", ["I2"]],
     ],
     "ans": f"(a) Flat on the two 400 mm faces (farthest from the weak y–y axis); (c) about {n(w2_inc,0)} % increase in buckling strength",
     "check": "No worked solution in the unit files; computed here only. Plates welded edge-on as fins sticking out from the 400 mm faces would raise I_y further (about 169 %), but are not the flat retrofit shown in the sheet's sketches."},

    {"src": "Workshop Q3", "title": "Choosing a CHS for a spreader beam",
     "text": "A 2.5 m spreader beam lifts shipping containers up to 32 t. The top chains run from each end of the beam to the crane hook at 45° to the beam. E = 200 GPa. Do a strength limit-state design with a factor of safety of 2 and choose the lightest circular hollow section from the C350L0 CHS table.",
     "fig": fig_spreader(),
     "steps": [
        ["Constraints and objectives", "Lightest CHS that neither yields nor buckles under 2 × the working compression.", ["AX3"]],
        ["Assumptions and model", "Beam is a two-force member, pinned at both ends (Le = 2.5 m); weight shared equally by the two ends; self-weight ignored; σ_y = 350 MPa (Grade C350).", []],
        ["Force in the beam", f"W = 32 000 × 9.8 = {n(w3_W/1000,1)} kN\nEach end: vertical chain pull W/2 = {n(w3_W/2000,1)} kN\nTop chain at 45°: horizontal = vertical, so beam compression P = {n(w3_P/1000,1)} kN", ["W1", "E1"]],
        ["Design load", f"P* = 2 × {n(w3_P/1000,1)} = {n(w3_Pd/1000,1)} kN", ["AX3"]],
        ["Yield requirement", f"A ≥ {n(w3_Pd,0)} / 350 = {n(w3_Areq,0)} mm²", ["AX1"]],
        ["Buckling requirement", f"I ≥ P* Le² / (π²E) = {n(w3_Pd,0)} × 2500² / (π² × 200 000) = {n(w3_Ireq/1e6,3)} × 10⁶ mm⁴", ["B1"]],
        ["Search the table (lightest first)", "88.9 × 3.2 (6.76 kg/m): I = 0.792 too small\n101.6 × 2.6 (6.35 kg/m): A = 809 < 896, I = 0.991 just too small\n101.6 × 3.2 (7.77 kg/m): A = 989, I = 1.20 × 10⁶ ✓", [], "Section properties from the CHS table printed on the W7 Workshop Questions sheet (C350L0)"],
        ["Sanity check", f"Capacity of 101.6 × 3.2: buckling {n(euler(200000,1.20e6,2500)/1000,0)} kN, yield {n(350*989/1000,0)} kN, both above {n(w3_Pd/1000,0)} kN.", ["B1", "AX1"]],
     ],
     "ans": f"101.6 × 3.2 CHS (7.77 kg/m); design compression {n(w3_Pd/1000,0)} kN, needs A ≥ {n(w3_Areq,0)} mm² and I ≥ {n(w3_Ireq/1e6,2)} × 10⁶ mm⁴",
     "check": f"No worked solution in the unit files; computed here only. σ_y = 350 MPa is taken from the table's grade (C350), since the question does not state it. If you use the CHS table in the W7 pre-workshop slides 7.6 (σ_y = 250 MPa) instead, A ≥ {n(w3_Pd/250,0)} mm² and the lightest section that passes is 88.9 × 5.0 (10.3 kg/m)."},

    {"src": "Practice Q1", "title": "Units of the Euler buckling load",
     "text": "Show that the Euler buckling formula gives units of force.",
     "steps": [
        ["Write the formula", "P = π²EI / Le²", ["B1"]],
        ["Units of each term", "E: N/m²   I: m⁴   Le²: m²   π²: none", ["D1"]],
        ["Combine", "(N/m²)(m⁴) / m² = N", ["D1"]],
     ],
     "ans": "[N m⁻²][m⁴] / [m²] = N, a force",
     "check": "The solution page for this question is blank in the unit files; the dimensional working is standard."},

    {"src": "Practice Q2", "title": "Sizing four column sections for 100 kN",
     "text": "A 4 m steel column, pinned at both ends, carries 100 kN. E = 200 000 MPa, FOS = 1. Find the minimum size and the area for: (1) a solid circular rod; (2) a solid square rod; (3) a square tube 100 × 100 mm outside; (4) a circular tube of 50 mm outside radius. (5) Which shape is most efficient by weight? (6) Which section shortens most and least, and by how much?",
     "fig": fig_column(),
     "steps": [
        ["Required I", f"I ≥ P Le² / (π²E) = 100 000 × 4000² / (π² × 200 000) = {n(p2_I,0)} mm⁴", ["B1"]],
        ["(1) Solid circle", f"πr⁴/4 = {n(p2_I,0)}   →   r = {n(p2_r,1)} → 32 mm;   A = π × 32² = {n(p2_A1,0)} mm²", ["I2"]],
        ["(2) Solid square", f"b⁴/12 = {n(p2_I,0)}   →   b = {n(p2_b,1)} → 56 mm;   A = {n(p2_A2,0)} mm²", ["I2"]],
        ["(3) Square tube", f"(100⁴ − b_i⁴)/12 = {n(p2_I,0)}   →   b_i = {n(p2_bi,2)} → 97.5 mm (1.25 mm wall);   A = {n(p2_A3,0)} mm²", ["I2"]],
        ["(4) Circular tube", f"π(50⁴ − r_i⁴)/4 = {n(p2_I,0)}   →   r_i = {n(p2_ri,2)} → 47.8 mm;   A = {n(p2_A4,0)} mm²", ["I2"]],
        ["(5) Efficiency", "Weight ∝ area. The square tube (≈ 494 mm²) is lightest: material far from the axis gives most I per mm².", []],
        ["(6) Shortening", f"ΔL = PL/(AE). Most: square tube, 100 000 × 4000 / ({n(p2_A3,0)} × 200 000) = {n(p2_dmax,2)} mm\nLeast: solid circle, 100 000 × 4000 / (3217 × 200 000) = {n(p2_dmin,2)} mm", ["AX2"]],
        ["Sanity check", f"The thin tube stresses: 100 000 / 494 = {n(100000/494,0)} MPa, so a real design would also need yield checking; this question asks only about buckling.", ["M1"]],
     ],
     "ans": f"(1) r = 32 mm, A ≈ 3217 mm²; (2) b = 56 mm, A = 3136 mm²; (3) b_i = 97.5 mm, A ≈ 494 mm²; (4) r_i = 47.8 mm, A ≈ {n(p2_A4,0)} mm²; (5) square tube; (6) square tube {n(p2_dmax,2)} mm, solid circle {n(p2_dmin,2)} mm",
     "check": f"Matches the sheet to rounding. (6): the sheet gives 4.04 mm; 100 000 × 4000 / (494 × 200 000) = 4.049, and with the unrounded area 493.75 mm² it is {n(p2_dmax,2)} mm, so 4.04 is truncated. The sheet writes (4) as r_i = 47.8 mm²; the unit should be mm."},

    {"src": "Practice Q3", "title": "Effective length of four aluminium struts",
     "text": "A solid aluminium rod is 70 mm in diameter, E = 70 000 MPa. Find the buckling load and sketch the buckled shape for: (a) 6 m, pinned at both ends; (b) 12 m, with an extra lateral support at mid-length; (c) 6 m, fixed at one end and free at the other; (d) 6 m, fixed at both ends (one end may slide axially).",
     "fig": fig_struts(),
     "steps": [
        ["Section property", f"I = π × 35⁴ / 4 = {n(p3_I/1e6,4)} × 10⁶ mm⁴", ["I2"]],
        ["(a) Pin–pin, Le = 6 m", f"P = π² × 70 000 × {n(p3_I,0)} / 6000² = {n(p3['a'],1)} kN\nShape: one half sine wave.", ["B1"]],
        ["(b) Braced at mid-length, Le = 6 m", f"The brace forces a node at mid-length, so each 6 m half buckles like (a): P = {n(p3['b'],1)} kN\nShape: two half waves in opposite directions.", ["B1"]],
        ["(c) Fixed–free, Le = 2 × 6 = 12 m", f"P = π² × 70 000 × {n(p3_I,0)} / 12 000² = {n(p3['c'],2)} kN\nShape: quarter wave, free end swings sideways.", ["B1"]],
        ["(d) Fixed–fixed, Le = 0.5 × 6 = 3 m", f"P = π² × 70 000 × {n(p3_I,0)} / 3000² = {n(p3['d'],1)} kN\nShape: bulge in the middle, both ends stay straight (inflexion points at L/4 and 3L/4).", ["B1"]],
        ["Sanity check", "P ∝ 1/Le²: (c) is a quarter of (a) and (d) four times (a), as the numbers show.", []],
     ],
     "ans": f"(a) {n(p3['a'],1)} kN; (b) {n(p3['b'],1)} kN; (c) {n(p3['c'],2)} kN; (d) {n(p3['d'],1)} kN",
     "check": "Matches the sheet (22.6, 22.6, 5.6, 90.4 kN)."},

    {"src": "Practice Q4", "title": "Factor of safety of a plastic truss",
     "text": "A pin-jointed truss is made of 40 × 40 × 1 SHS extruded plastic (E = 8000 MPa, σ_y = 8 MPa). A is 2 m above pin B, C is a roller 2 m right of B, D is the mid-point of AC. Members: AB, AD, DC, BD, BC. Loads: 700 N to the right at A, 700 N down at D. Find the structure's factor of safety, checking buckling (in-plane only) and yield.",
     "fig": fig_truss4(),
     "steps": [
        ["Section", f"A = 40² − 38² = {n(p4_A,0)} mm²\nI = (40⁴ − 38⁴)/12 = {n(p4_I,0)} mm⁴", ["I2"]],
        ["Joint A (tension positive)", f"ΣFx: 700 + F_AD cos 45° = 0   →   F_AD = {n(p4_AD,0)} N (C)\nΣFy: −F_AB − F_AD sin 45° = 0   →   F_AB = {n(p4_AB,0)} N (T)", ["E1"]],
        ["Joint D (axes along and across AC)", f"Along DC: F_CD − F_AD + 700 cos 45° = 0   →   F_CD = {n(p4_CD,0)} N (C)\nAcross: −F_BD − 700 sin 45° = 0   →   F_BD = {n(p4_BD,0)} N (C)", ["E1"]],
        ["Joint C", f"ΣFy: C_y + F_CD sin 45° = 0   →   C_y = {n(p4_Cy,0)} N\nΣFx: −F_BC − F_CD cos 45° = 0   →   F_BC = {n(p4_BC,0)} N (T)", ["E1"]],
        ["Critical member", f"Largest compression: CD = {n(-p4_CD,0)} N, length √2 m = {n(p4_Lcd*1000,0)} mm", []],
        ["Buckling of CD", f"P_cr = π² × 8000 × {n(p4_I,0)} / {n(p4_Lcd*1000,0)}² = {n(p4_Pcr,0)} N\nFOS = {n(p4_Pcr,0)} / 1485 = {n(p4_FOSb,3)}", ["B1", "AX3"]],
        ["Yield of CD", f"P_y = 8 × {n(p4_A,0)} = {n(p4_Py,0)} N\nFOS = {n(p4_Py,0)} / 1485 = {n(p4_FOSy,2)}", ["AX1", "AX3"]],
        ["Check with joint B (not used)", f"B_x = −700 N, B_y = 700 − 1050 = −350 N.\nΣFx at B: −700 + F_BC + F_BD cos 45° = −700 + 1050 − 350 = 0 ✓", ["E1"]],
     ],
     "ans": f"FOS = {n(p4_FOSy,2)} (member CD yields first) — the structure is unsafe",
     "check": "Matches the sheet (0.84). The solution's buckling FOS is 1.058 using Le = 1410 mm; with √2 m exactly it is " + n(p4_FOSb, 3) + "."},

    {"src": "Practice Q5", "title": "Hollowing out a solid column",
     "text": "A solid circular column, 40 mm diameter, has an effective length of 2 m. Its weight is to be cut by 25 % using a CHS with the same 40 mm outside diameter. E = 200 000 MPa, σ_y = 250 MPa, FOS 1. Find (a) the inner diameter X to the nearest mm, (b) the percentage drop in compression capacity, (c) the capacity of the hollow column and its failure mode.",
     "steps": [
        ["(a) Area", f"A₀ = π × 20² = {n(pi*400,1)} mm²;  new area 0.75 A₀ = {n(0.75*pi*400,1)} mm²\nπ(20² − (X/2)²) = 0.75 π 20²   →   X = {n(p5_X,0)} mm", []],
        ["(b) Second moments", f"I_solid = π × 20⁴/4 = {n(p5_I0,0)} mm⁴\nI_hollow = π(20⁴ − 10⁴)/4 = {n(p5_I1,0)} mm⁴", ["I2"]],
        ["(b) Buckling loads", f"P_solid = π² × 200 000 × {n(p5_I0,0)} / 2000² = {n(p5_P0/1000,2)} kN\nP_hollow = {n(p5_P1/1000,2)} kN", ["B1"]],
        ["(b) Drop", f"(1 − {n(p5_P1/1000,2)}/{n(p5_P0/1000,2)}) × 100 = {n(p5_red,2)} %", []],
        ["(c) Yield check", f"P_y = 250 × π(20² − 10²) = {n(p5_Py1/1000,1)} kN > {n(p5_P1/1000,1)} kN, so buckling governs.", ["AX1"]],
     ],
     "ans": f"(a) X = 20 mm; (b) {n(p5_red,2)} % drop; (c) {n(p5_P1/1000,1)} kN, fails by buckling",
     "check": f"(a) and (c) match the sheet. The question sheet prints (b) as 6.35 %, but the unit's solution page and this working give {n(p5_red,2)} %: 6.35 is a typo."},

    {"src": "Practice Q6", "title": "Second moments of an extruded section",
     "text": "An extruded aluminium section (A = 15 mm, all walls 5 mm) is 5A = 75 mm tall and 80 mm wide. Each side has two 30 mm flange pieces with a 15 mm gap at mid-height; two horizontal bars join the sides 20–25 mm above and below X–X; a central web joins the bars. (a) Find I about X–X and Y–Y. (b) About which axis is it stiffer, and by how much?",
     "fig": fig_hsec(),
     "steps": [
        ["I_xx by subtraction", "Take the 70 × 50 block between the flanges, remove the two 32.5 × 40 holes beside the web, then add the four flange pieces (two 75 mm strips minus the 15 mm gaps).", ["I2"]],
        ["I_xx", f"70 × 50³/12 − 2 × 32.5 × 40³/12 + 2 × (5 × 75³/12 − 5 × 15³/12)\n= {n(Irect(70,50),0)} − {n(2*Irect(32.5,40),0)} + {n(2*(Irect(5,75)-Irect(5,15)),0)} = {n(p6_Ixx,0)} mm⁴", ["I2"]],
        ["I_yy pieces", "Flanges: total 60 × 5 each side, centroid 37.5 mm from Y–Y. Bars: 5 × 70 on the axis. Web: 40 × 5 on the axis.", []],
        ["I_yy", f"2 × (60 × 5³/12 + 300 × 37.5²) + 2 × 5 × 70³/12 + 40 × 5³/12\n= {n(2*(Irect(60,5)+300*37.5**2),0)} + {n(2*Irect(5,70),0)} + {n(Irect(40,5),0)} = {n(p6_Iyy,0)} mm⁴", ["I2", "I3"]],
        ["(b) Compare", f"I_yy / I_xx = {n(p6_ratio,3)}: stiffer about Y–Y by about {n((p6_ratio-1)*100,0)} %", []],
     ],
     "ans": f"I_xx = {n(p6_Ixx,0)} mm⁴, I_yy = {n(p6_Iyy,0)} mm⁴; stiffer about the vertical Y–Y axis by about 55 %",
     "check": "Matches the sheet. I_yy here uses the parallel axis theorem (I3) instead of the solution's rectangle subtraction; same result."},

    {"src": "Practice Q7", "title": "Factor of safety of a two-rod truss",
     "text": "Truss ABC: A is a pin, C a roller 2 m to the right, B 2 m above A. AB is a 26 mm diameter rod, BC a 24 mm rod at 45°, AC horizontal. P = 6 kN acts at B, pointing down-right at 75° below the horizontal. E = 200 000 MPa, σ_y = 300 MPa. Find the factor of safety (in-plane buckling only).",
     "fig": fig_truss7(),
     "steps": [
        ["Joint B, x", f"P cos 75° + F_BC cos 45° = 0   →   F_BC = {n(p7_BC,3)} kN (C)", ["E1"]],
        ["Joint B, y", f"−P sin 75° − F_AB − F_BC sin 45° = 0   →   F_AB = {n(p7_AB,2)} kN (C)", ["E1"]],
        ["Joint C, x", f"−F_BC cos 45° − F_AC = 0   →   F_AC = {n(p7_AC,2)} kN (T)", ["E1"]],
        ["AB (Le = 2 m, d = 26 mm)", f"P_cr = π² × 200 000 × (π × 13⁴/4) / 2000² = {n(p7_PAB,2)} kN;  P_y = {n(p7_yAB,1)} kN\nFOS = {n(p7_PAB,2)} / {n(-p7_AB,2)} = {n(p7_FAB,2)}", ["B1", "AX3"]],
        ["BC (Le = 2√2 m, d = 24 mm)", f"P_cr = π² × 200 000 × (π × 12⁴/4) / (2000√2)² = {n(p7_PBC,2)} kN;  P_y = {n(p7_yBC,1)} kN\nFOS = {n(p7_PBC,2)} / {n(-p7_BC,3)} = {n(p7_FBC,2)}", ["B1", "AX3"]],
        ["Governing", "The smallest FOS governs: BC buckles first. AC is in tension and is far from yield.", []],
     ],
     "ans": f"FOS ≈ {n(p7_FBC,2)} (member BC buckles first)",
     "check": f"Agrees with the sheet to rounding. The sheet gives 1.84 and its solution 1.835, from dividing by 2.19 kN; with F_BC = 2.196 kN the ratio is {n(p7_FBC,3)}."},

    {"src": "Practice Q8", "title": "Longest UB column braced in one plane",
     "text": "Steel UB column AB, fixed at its base A, carries P = 70 kN at the top. I_xx = 35.9 × 10⁶ mm⁴, I_yy = 3.05 × 10⁶ mm⁴, E = 200 000 MPa. Taut cables BC and BD stop the top moving in the x–z plane but not in the y–z plane. Find the maximum length for a factor of safety of 2 (cable tension negligible).",
     "steps": [
        ["Design load", "P* = 2 × 70 = 140 kN", ["AX3"]],
        ["x–z plane (bending about y–y)", "Base fixed, top held sideways by the cables: fixed–pinned, Le = 0.7L, I = I_yy", ["B1"]],
        ["Length limit, x–z", f"0.7L ≤ √(π² × 200 000 × 3.05 × 10⁶ / 140 000)\nL ≤ {n(p8_Lxz,0)} mm", ["B1"]],
        ["y–z plane (bending about x–x)", "Top free to sway: fixed–free, Le = 2L, I = I_xx", ["B1"]],
        ["Length limit, y–z", f"2L ≤ √(π² × 200 000 × 35.9 × 10⁶ / 140 000)\nL ≤ {n(p8_Lyz,0)} mm", ["B1"]],
        ["Governing", f"Smaller value: L_max = {n(p8_L/1000,2)} m", []],
     ],
     "ans": f"L_max ≈ {n(p8_L/1000,2)} m (buckling about the weak axis, braced plane)",
     "check": "Matches the sheet (9.37 m). The solution's x–z equation is labelled I_xx but substitutes I_yy = 3.05 × 10⁶, which is correct."},
]
