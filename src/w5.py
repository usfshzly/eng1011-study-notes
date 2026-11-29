"""Week 5: Mechanical properties of materials."""
from common import *

F = [
    ["MP1", "Elastic recovery on unloading", "ε_permanent = ε_total − σ/E   (unloading follows a line parallel to the elastic slope)",
     "W5 Pre-Workshop Slides, Video 5.2 Measuring mechanical properties of materials: Fracture point and Ductility (elastic strain is recovered)", 5],
    ["MP2", "0.2% proof stress", "Draw a line of slope E from ε = 0.002; σ₀.₂ is where it meets the curve",
     "W5 Pre-Workshop Slides, Video 5.2 Measuring mechanical properties of materials: Proof Stress", 5],
    ["MP3", "Toughness", "Toughness = area under the stress–strain curve (J/m³; 1 MPa = 10⁶ J/m³)",
     "W5 Pre-Workshop Slides, Video 5.2 Measuring mechanical properties of materials: Toughness", 5],
    ["MP4", "Specific strength", "σ_y / ρ",
     "Given in Week 5 Practice Q4(iv) (standard result, not on the formula sheet)", 5],
]

S52 = "W5 Pre-Workshop Slides, Video 5.2 Measuring mechanical properties of materials"
S51 = "W5 Pre-Workshop Slides, Video 5.1 Stress and Strain"
S54 = "W5 Pre-Workshop Slides, Video 5.4 Bonding in Materials"
SPW = "W5 Pre-Workshop Slides, Week 5 PreWorkshop Video Slides"


def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    raise ValueError(x)


def cross(pts, line):
    """First intersection of polyline pts with y = line(x) (line increasing faster than the curve)."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        f0, f1 = line(x0) - y0, line(x1) - y1
        if f0 <= 0 <= f1 or f0 >= 0 >= f1:
            t = f0 / (f0 - f1)
            x = x0 + t * (x1 - x0)
            return x, y0 + t * (y1 - y0)
    raise ValueError("no crossing")


# ---------------------------------------------------------------- numbers
# Workshop Q1
rods = [(10, 20), (5, 15), (15, 25)]                    # (N, diameter mm)
q1 = [Fn / (pi * d ** 2 / 4) * 1000 for Fn, d in rods]  # kPa

# Workshop Q2
q2_F = 4200 * g
q2_s = q2_F / (9.5 * 4.5)                               # MPa

# Workshop Q3
q3_A = pi * 1.9 ** 2
q3_s = 2000 / q3_A
q3_L = 0.42 * 107000 / q3_s                             # mm

# Workshop Q4
q4_s = 35500 / (10 * 12.7)
q4_e = q4_s / 69000

# Workshop Q5 (points printed on the graph)
q5 = [(0, 0), (0.0005, 75), (0.001, 150), (0.002, 155), (0.015, 190), (0.020, 200), (0.022, 205), (0.026, 180)]
q5_E = 150 / 0.001                                      # MPa
q5_frac = 0.026 - 180 / q5_E
q5_ps_chord = cross(q5[3:5], lambda x: q5_E * (x - 0.002))[1]

# Workshop Q6 (points read from the graph, 0.1 mm apart)
q6 = [(0, 0), (0.1, 240), (0.2, 480), (0.3, 720), (0.4, 940), (0.5, 1007), (0.6, 1064), (0.7, 1110), (0.8, 1122), (0.9, 1122), (1.0, 1055)]
q6_A, q6_L = 2 * 1.5, 60.0
q6_k = 480 / 0.2                                        # N/mm
q6_E = q6_k * q6_L / q6_A                               # MPa
q6_off = 0.002 * q6_L
q6_x, q6_F = cross(q6[4:], lambda x: q6_k * (x - q6_off))
q6_ps = q6_F / q6_A

# Workshop Q7 (points read from the graph)
q7 = [(0, 0), (0.0165, 288), (0.031, 332), (0.05, 359), (0.073, 378), (0.099, 388), (0.125, 391), (0.148, 388), (0.17, 375), (0.19, 358)]
q7_E = 288 / 0.0165
q7_s5 = interp(q7, 0.05)
q7_perm = 0.05 - q7_s5 / q7_E
q7_xb, q7_sb = cross(q7[2:], lambda x: q7_E * (x - 0.05))

# Workshop Q8
q8_s = 24500 / (pi * 25)
q8_e = 0.9 / 380
q8_Emin = q8_s / q8_e / 1000                            # GPa
mats8 = [("Aluminium alloy", 70, 255), ("Brass alloy", 100, 345), ("Copper", 135, 250), ("Steel alloy", 207, 450)]
ok8 = [m for m, E, sy in mats8 if E >= q8_Emin and sy > q8_s]

# Practice Q1
p1_E = 40 / 0.02
p1_e = 0.075 / 150
p1_F = p1_E * p1_e * 200

# Practice Q2
p2_s = 65250 / (pi * 4.25 ** 2)
p2_e = 0.0054                                           # read from the graph at 1150 MPa
p2_dl = p2_e * 80

# Practice Q3
p3_ey = 100 / 10000
p3_ef = 0.20 + 80 / 10000
p3_A = pi * 5 ** 2
p3_pts = [(0, 0, "yield"), (p3_ey, 100, "yield"), (0.10, 150, "UTS"), (p3_ef, 80, "fracture")]
p3_F = {k: s_ * p3_A / 1000 for _, s_, k in p3_pts[1:]}

# Practice Q4
mats4 = [("Low carbon steel", 7800, 200, 255, 2), ("Age-hardening wrought Al alloy", 2700, 70, 241, 5),
         ("Titanium alloy", 4600, 110, 701, 35), ("Silicon carbide", 3000, 390, 305, 25), ("Polypropylene", 900, 1, 24, 2)]
p4 = []
for name, rho, E, sy, price in mats4:
    A = 50000 / sy                       # mm²
    m = A * 1e-6 * 2 * rho
    p4.append((name, A, m, m * price, sy / rho))


def check():
    # Workshop (answers from the ENG1011 Week 5 Workshop slides)
    same(q1[0], 31.8, rel=2e-3, what="WQ1"); assert q1[0] == max(q1)
    same(q2_s, 962, rel=1e-3, what="WQ2")
    same(q3_L, 254.8, rel=2e-4, what="WQ3"); assert round(q3_L, -1) == 250
    same(q4_s, 279.53, rel=2e-5, what="WQ4 s"); same(q4_e, 4.05e-3, rel=2e-3, what="WQ4 e")
    same(q5_E / 1000, 150, what="WQ5 E"); same(q5_frac, 0.0248, rel=1e-9, what="WQ5 ductility")
    assert 150 < q5_ps_chord < 160                     # slide reads 160 MPa off the curve
    same(q6_E / 1000, 48, what="WQ6 E")                # slide: 45 GPa (see check text)
    assert abs(q6_E / 1000 - 45) > 2 and abs(q6_ps - 333) > 5
    assert 0.025 < q7_perm < 0.032 and 365 < q7_sb < 385  # slide: 2.5 %, 370 MPa
    same(q8_s, 311.94, rel=2e-5, what="WQ8 s"); same(q8_Emin, 131.7, rel=1e-3, what="WQ8 E")
    assert ok8 == ["Steel alloy"]                      # slide: steel alloy only
    # Practice (Week 5 Practice questions solutions)
    same(p1_F, 200, what="PQ1")
    same(p2_s, 1150, rel=2e-3, what="PQ2 s"); same(p2_dl, 0.43, rel=5e-3, what="PQ2 dl")
    same(p3_ey, 0.01, what="PQ3 ey"); same(p3_ef, 0.208, what="PQ3 ef"); same(p3_A, 78.5, rel=1e-3, what="A")
    same(p3_F["yield"], 7.85, rel=1e-3, what="Fy"); same(p3_F["UTS"], 11.78, rel=1e-3, what="Fu"); same(p3_F["fracture"], 6.28, rel=1e-3, what="Ff")
    sheet = [(196.1, 3.06, 6.12, 0.0327), (207.5, 1.12, 5.60, 0.0893), (71.3, 0.66, 23.10, 0.1524),
             (163.9, 0.98, 24.50, 0.1017), (2083.3, 3.75, 7.50, 0.0267)]
    for (name, A, m, c, ss), (sA, sm, sc, sss) in zip(p4, sheet):
        same(A, sA, rel=4e-4, what=name + " A"); same(m, sm, rel=7e-3, what=name + " m"); same(ss, sss, rel=2e-3, what=name + " ss")
        assert abs(c - sc) < 0.15, (name, c, sc)     # sheet costs use masses rounded to 2 dp


# ---------------------------------------------------------------- figures
def plot(curves, xmax, ymax, xt, yt, xl, yl, cap, marks=(), aux=(), labels=(), W=340, H=230, wide=False):
    # Leave room for the widest y tick (beside the rotated axis title) and half the last x tick.
    L = max(46, 7.2 * max(len(f"{v:g}") for v in yt) + 26)
    R = max(14, 3.6 * len(f"{xt[-1]:g}") + 4)
    T, B = 14, 40
    X = lambda x: L + x / xmax * (W - L - R)
    Y = lambda y: H - B - y / ymax * (H - T - B)
    o = [f'<line class="sup" x1="{L}" y1="{Y(0):.1f}" x2="{W-R}" y2="{Y(0):.1f}"/>',
         f'<line class="sup" x1="{L}" y1="{Y(0):.1f}" x2="{L}" y2="{T}"/>']
    for v in xt:
        o.append(f'<line class="dimc" x1="{X(v):.1f}" y1="{Y(0):.1f}" x2="{X(v):.1f}" y2="{Y(0)+4:.1f}"/>'
                 f'<text x="{X(v):.1f}" y="{Y(0)+16:.1f}" text-anchor="middle">{v:g}</text>')
    for v in yt:
        o.append(f'<line class="dimc" x1="{L-4}" y1="{Y(v):.1f}" x2="{L}" y2="{Y(v):.1f}"/>'
                 f'<text x="{L-7}" y="{Y(v)+4:.1f}" text-anchor="end">{v:g}</text>')
    o.append(f'<text x="{(L+W-R)/2:.1f}" y="{H-6}" text-anchor="middle">{xl}</text>')
    o.append(f'<text x="12" y="{(T+H-B)/2:.1f}" text-anchor="middle" transform="rotate(-90 12 {(T+H-B)/2:.1f})">{yl}</text>')
    for a, b in aux:
        o.append(f'<line class="aux" x1="{X(a[0]):.1f}" y1="{Y(a[1]):.1f}" x2="{X(b[0]):.1f}" y2="{Y(b[1]):.1f}"/>')
    for pts in curves:
        o.append('<polyline class="mem" fill="none" points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts) + '"/>')
    for x, y in marks:
        o.append(f'<circle class="node" cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3"/>')
    for x, y, t, dx, dy, *anc in labels:
        o.append(f'<text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" text-anchor="{anc[0] if anc else "middle"}">{t}</text>')
    cls = ' class="wide"' if wide else ""
    return (f'<figure{cls}><svg viewBox="0 0 {W} {H}" role="img" aria-label="{cap}">' + "".join(o) +
            f"</svg><figcaption>{cap}</figcaption></figure>")


def fig_rods():
    W, H = 340, 170
    o = []
    for i, (Fn, d) in enumerate(rods):
        y = 30 + i * 50
        h = d * 0.9
        o.append(f'<rect class="blk" x="110" y="{y-h/2:.1f}" width="120" height="{h:.1f}" rx="4"/>')
        o.append(f'<line class="load" x1="106" y1="{y}" x2="58" y2="{y}"/><polygon class="head" points="50,{y} 60,{y-4.3} 60,{y+4.3}"/>')
        o.append(f'<line class="load" x1="234" y1="{y}" x2="282" y2="{y}"/><polygon class="head" points="290,{y} 280,{y-4.3} 280,{y+4.3}"/>')
        o.append(f'<text x="30" y="{y+4}" text-anchor="middle">{Fn} N</text><text x="312" y="{y+4}" text-anchor="middle">{Fn} N</text>')
        o.append(f'<text x="170" y="{y+4}" text-anchor="middle">⌀ {d} mm</text>')
    return (f'<figure><svg viewBox="0 0 {W} {H}" role="img" aria-label="Three rods in tension">' + "".join(o) +
            "</svg><figcaption>Three round rods in tension: 10 N on 20 mm, 5 N on 15 mm, 15 N on 25 mm (taken as diameters).</figcaption></figure>")


def fig_q5():
    ps = (0.002 + q5_ps_chord / q5_E, q5_ps_chord)
    return plot([q5], 0.03, 250, [0, 0.005, 0.01, 0.015, 0.02, 0.025, 0.03], [0, 50, 100, 150, 200, 250], "Strain", "Stress (MPa)",
                "Stress–strain curve redrawn from the printed points; the dashed lines are the 0.2% offset and the elastic unloading line from fracture.",
                marks=q5[1:], aux=[((0.002, 0), (0.002 + 175 / q5_E, 175)), ((q5_frac, 0), (0.026, 180))],
                labels=[(0.0005, 75, "(0.0005, 75)", 8, 4, "start"), (0.001, 150, "(0.001, 150)", 8, 16, "start"),
                        (0.002, 155, "(0.002, 155)", 2, -22, "start"), (0.015, 190, "(0.015, 190)", -4, -8, "end"),
                        (0.020, 200, "(0.020, 200)", -6, 18), (0.022, 205, "(0.022, 205)", 0, -10), (0.026, 180, "(0.026, 180)", -4, 34, "end"),
                        (q5_frac, 0, "0.0248", -2, -6, "end")], W=520, H=280, wide=True)


def fig_q6():
    return plot([q6], 1.25, 1500, [0, 0.25, 0.5, 0.75, 1, 1.25], [0, 500, 1000, 1500], "Extension (mm)", "Load (N)",
                "Load–extension data (points read at 0.1 mm steps) with the 0.2% offset line, which starts at 0.12 mm.",
                marks=q6[1:], aux=[((q6_off, 0), (q6_off + 1150 / q6_k, 1150))],
                labels=[(q6_off, 0, "0.12", 0, -6), (q6_x, q6_F, f"≈{n(q6_F,0)} N", 8, -8, "end")])


def fig_q7():
    return plot([q7], 0.2, 450, [0, 0.05, 0.1, 0.15, 0.2], [0, 200, 400], "Strain", "Stress (MPa)",
                "Tin alloy curve (read from the sheet). Dashed: (a) unloading from 5% strain; (b) the unloading line that ends at 5% permanent strain.",
                marks=[(0.05, q7_s5), (q7_xb, q7_sb)],
                aux=[((q7_perm, 0), (0.05, q7_s5)), ((0.05, 0), (q7_xb, q7_sb)), ((0, q7_sb), (q7_xb, q7_sb))],
                labels=[(q7_perm, 0, "a", -6, -6), (0.05, 0, "b", 8, -6), (0, q7_sb, f"{n(q7_sb,0)}", 14, -6, "start")])


def fig_p1():
    pc = [(0, 0), (0.02, 40), (0.04, 44), (0.07, 46.5), (0.10, 46), (0.13, 43)]
    return plot([pc], 0.14, 50, [0, 0.04, 0.08, 0.12], [0, 10, 20, 30, 40, 50], "Strain", "σ (MPa)",
                "Polycarbonate (sketch): linear up to about 40 MPa at a strain of 0.02.",
                marks=[(0.02, 40)], aux=[((0, 40), (0.02, 40)), ((0.02, 0), (0.02, 40))], labels=[(0.02, 40, "(0.02, 40)", 6, 16, "start")])


def fig_p2():
    st = [(0, 0), (0.0065, 1400), (0.009, 1600), (0.012, 1700), (0.015, 1760)]
    return plot([st], 0.015, 2000, [0, 0.005, 0.01, 0.015], [0, 1000, 2000], "Strain", "Stress (MPa)",
                "Start of the steel curve (sketch after the sheet's inset). At 1150 MPa the steel is still elastic, at a strain of about 0.0054.",
                marks=[(p2_e, 1150)], aux=[((0, 1150), (p2_e, 1150)), ((p2_e, 0), (p2_e, 1150))], labels=[(p2_e, 1150, "(0.0054, 1150)", 8, 16, "start")])


def fig_p3():
    curve = [(0, 0), (p3_ey, 100), (0.03, 128), (0.06, 145), (0.10, 150), (0.14, 140), (0.18, 110), (0.20, 80)]
    return plot([curve], 0.24, 180, [0, 0.05, 0.1, 0.15, 0.2], [0, 50, 100, 150], "Strain", "Stress (MPa)",
                "Sketch for Practice Q3(a). Fracture at strain 0.20 with 80 MPa; unloading (dashed) recovers 0.008, leaving the 20% ductility.",
                marks=[(p3_ey, 100), (0.10, 150), (0.20, 80)], aux=[((0.20, 80), (0.20 - 80 / 10000, 0))],
                labels=[(p3_ey, 100, "(0.01, 100)", 12, 12, "start"), (0.10, 150, "(0.10, 150)", 0, -10), (0.20, 80, "(0.20, 80)", -14, 8, "end"),
                        (0.192, 0, "ductility 0.20", -2, -6, "end")])


# ---------------------------------------------------------------- questions
Q = [
    {"src": "Workshop Q1", "title": "Which rod has the highest stress",
     "text": "Three round rods are pulled in tension: 10 N on a 20 mm rod, 5 N on a 15 mm rod and 15 N on a 25 mm rod (sizes taken as diameters). Find each normal stress in kPa and say which is highest.",
     "fig": fig_rods(),
     "steps": [
        ["Method", "σ = F/A with A = πd²/4. N/mm² = MPa, so multiply by 1000 for kPa.", ["M1"]],
        ["Rod 1", f"A = π(20)²/4 = {n(pi*100,1)} mm²;  σ = 10/{n(pi*100,1)} = {n(q1[0],1)} kPa", ["M1"]],
        ["Rod 2", f"A = π(15)²/4 = {n(pi*56.25,1)} mm²;  σ = 5/{n(pi*56.25,1)} = {n(q1[1],1)} kPa", ["M1"]],
        ["Rod 3", f"A = π(25)²/4 = {n(pi*156.25,1)} mm²;  σ = 15/{n(pi*156.25,1)} = {n(q1[2],1)} kPa", ["M1"]],
        ["Compare", "Rod 1 is highest. A bigger force does not mean a bigger stress: area matters too.", []],
     ],
     "ans": f"Rod 1 (10 N, 20 mm): {n(q1[0],1)} kPa;  rod 2: {n(q1[1],1)} kPa;  rod 3: {n(q1[2],1)} kPa",
     "check": "Matches the workshop slides (rod 1, 31.8 kPa)."},

    {"src": "Workshop Q2", "title": "Engineering stress from a hanging mass",
     "text": "A bar 28 cm long with a 9.5 mm × 4.5 mm cross-section carries a 4200 kg load. Find the engineering stress (g = 9.8 m/s²).",
     "steps": [
        ["Force", f"F = mg = 4200 × 9.8 = {n(q2_F,0)} N", ["W1"]],
        ["Area", f"A₀ = 9.5 × 4.5 = {n(9.5*4.5,2)} mm²  (the 28 cm length is not needed)", []],
        ["Stress", f"σ = F/A₀ = {n(q2_F,0)} / {n(9.5*4.5,2)} = {n(q2_s,1)} MPa", ["M1"]],
     ],
     "ans": f"σ ≈ {n(q2_s,0)} MPa",
     "check": "Matches the workshop slides (962 MPa; unrounded 962.8 MPa)."},

    {"src": "Workshop Q3", "title": "Longest specimen for a given elongation",
     "text": "A titanium alloy rod (E = 107 GPa, diameter 3.8 mm) carries 2000 N elastically. The elongation must not exceed 0.42 mm. Find the largest original length, to two significant figures.",
     "steps": [
        ["Stress", f"A₀ = π(1.9)² = {n(q3_A,3)} mm²;  σ = 2000/{n(q3_A,3)} = {n(q3_s,2)} MPa", ["M1"]],
        ["Strain", f"ε = σ/E = {n(q3_s,2)} / 107 000 = {q3_s/107000:.4e}", ["M3"]],
        ["Length", f"ε = Δl/l₀  →  l₀ = Δl/ε = 0.42 / {q3_s/107000:.4e} = {n(q3_L,1)} mm", ["M2"]],
        ["Round", "To 2 s.f.: 250 mm. Any longer rod would stretch more than 0.42 mm.", []],
     ],
     "ans": "l₀ ≈ 250 mm (254.8 mm before rounding)",
     "check": "Matches the workshop slides (254.8 mm → 250 mm)."},

    {"src": "Workshop Q4", "title": "Strain in an aluminium bar",
     "text": "An aluminium bar (E = 69 GPa) of 10 mm × 12.7 mm cross-section is pulled with 35 500 N, elastically. Find the strain.",
     "steps": [
        ["Stress", f"σ = 35 500 / (10 × 12.7) = {n(q4_s,2)} MPa", ["M1"]],
        ["Strain", f"ε = σ/E = {n(q4_s,2)} / 69 000 = {q4_e:.3e}  ({n(q4_e*100,3)} %)", ["M3"]],
     ],
     "ans": f"ε ≈ {q4_e:.3e} ≈ {n(q4_e*100,3)} %",
     "check": "Matches the workshop slides (4.05 × 10⁻³)."},

    {"src": "Workshop Q5", "title": "Properties from a stress–strain curve",
     "text": "A stress–strain curve passes through (0.0005, 75), (0.001, 150), (0.002, 155), (0.015, 190), (0.020, 200), (0.022, 205) and ends at fracture at (0.026, 180) (stress in MPa). The area under the curve is 4.5 MPa. Find E, the yield stress, the UTS, the uniform strain, the 0.2% proof stress, the ductility and the toughness.",
     "fig": fig_q5(),
     "steps": [
        ["Elastic modulus", f"The first three points lie on a straight line: E = 150/0.001 = {n(q5_E,0)} MPa = {n(q5_E/1000,0)} GPa", ["M3"], S52 + ": Young's Modulus"],
        ["Yield stress", "The curve leaves the straight line at (0.001, 150): σ_y ≈ 150 MPa.", [], S52 + ": Yield Stress"],
        ["UTS and uniform strain", "Maximum stress is at (0.022, 205): σ_UTS = 205 MPa; strain is uniform up to there, so ε_uniform = 2.2 %.", [], S52 + ": Ultimate Tensile Strength & Uniform Elongation"],
        ["0.2% proof stress", f"Offset line σ = 150 000(ε − 0.002). Between (0.002, 155) and (0.015, 190) the straight chord gives {n(q5_ps_chord,0)} MPa; the real curve bulges above the chord, so reading the plot gives about 160 MPa.", ["MP2"], S52 + ": Proof Stress"],
        ["Ductility", f"Remove the elastic strain recovered at fracture: 0.026 − 180/150 000 = {n(q5_frac,4)} → {n(q5_frac*100,2)} %", ["MP1"], S52 + ": Fracture point and Ductility"],
        ["Toughness", "Area under the curve = 4.5 MPa = 4.5 × 10⁶ J/m³", ["MP3"], S52 + ": Toughness"],
     ],
     "ans": f"E = 150 GPa, σ_y ≈ 150 MPa, σ_UTS = 205 MPa, ε_uniform = 2.2 %, σ₀.₂ ≈ 160 MPa, ductility = {n(q5_frac*100,2)} %, toughness = 4.5 × 10⁶ J/m³",
     "check": "Matches the workshop slides (150 GPa, 150, 205 MPa, 2.2 %, 160 MPa, 2.48 %, 4.5 × 10⁶ J/m³). The slides find the toughness as 205 × 0.022, which only roughly equals the 4.5 MPa area printed on the graph; the printed area is used here."},

    {"src": "Workshop Q6", "title": "E and proof stress from load–extension data",
     "text": "A metal bar 6 cm long, 2 mm wide and 1.5 mm thick is tested in tension. The load–extension curve rises linearly through about 240, 480, 720 and 940 N at 0.1, 0.2, 0.3 and 0.4 mm, then bends over (about 1007 N at 0.5 mm, 1064 N at 0.6 mm), peaks near 1120 N and ends at 1.0 mm. Find the elastic modulus and the 0.2% proof stress.",
     "fig": fig_q6(),
     "steps": [
        ["Slope of the linear part", f"k = 480 N / 0.2 mm = {n(q6_k,0)} N/mm", []],
        ["Elastic modulus", f"σ = F/A₀ and ε = Δl/l₀, so E = k·l₀/A₀ = {n(q6_k,0)} × 60 / 3 = {n(q6_E,0)} MPa ≈ {n(q6_E/1000,0)} GPa", ["M1", "M2", "M3"]],
        ["Offset", f"0.2 % of 60 mm = {n(q6_off,2)} mm. Draw a line of slope {n(q6_k,0)} N/mm from 0.12 mm.", ["MP2"]],
        ["Intersection", f"Line: F = 2400(δ − 0.12). Curve between (0.5, 1007) and (0.6, 1064). They meet at δ ≈ {n(q6_x,3)} mm, F ≈ {n(q6_F,0)} N.", []],
        ["Proof stress", f"σ₀.₂ = {n(q6_F,0)} / 3 ≈ {n(q6_ps,0)} MPa", ["M1"]],
     ],
     "ans": f"E ≈ {n(q6_E/1000,0)} GPa, σ₀.₂ ≈ {n(q6_ps,0)} MPa",
     "check": f"Differs from the workshop slides (45 GPa and 333 MPa). The slides take 900 N at 0.4 mm, but the plotted point at 0.4 mm is about 940 N and the first points give a slope of 2400 N/mm, hence 48 GPa; the steeper offset line then meets the curve at about {n(q6_F,0)} N instead of 1000 N. Both are graph readings, so expect ±5 %."},

    {"src": "Workshop Q7", "title": "Permanent strain in a tin alloy",
     "text": "A tin alloy is linear up to about 288 MPa at a strain of 0.0165, then curves to a peak of about 390 MPa near 0.125 and ends near 0.19. (a) It is strained to 5 % under load. What permanent strain remains after unloading? (b) Estimate the stress needed to give a permanent extension of 5 %.",
     "fig": fig_q7(),
     "steps": [
        ["Elastic slope", f"E ≈ 288/0.0165 = {n(q7_E/1000,1)} GPa", ["M3"]],
        ["(a) Stress at 5 % strain", f"From the curve, σ ≈ {n(q7_s5,0)} MPa at ε = 0.05.", []],
        ["(a) Unload parallel to the elastic line", f"Recovered strain = {n(q7_s5,0)} / {n(q7_E,0)} = {n(q7_s5/q7_E,4)}\nPermanent strain = 0.05 − {n(q7_s5/q7_E,4)} = {n(q7_perm,4)} ≈ {n(q7_perm*100,1)} %", ["MP1"], S52 + ": Fracture point and Ductility (elastic strain is recovered)"],
        ["(b) Work backwards", f"Draw the elastic-slope line from ε = 0.05 on the strain axis; it meets the curve at ε ≈ {n(q7_xb,3)}, σ ≈ {n(q7_sb,0)} MPa. Unloading from there leaves 5 % permanent strain.", ["MP1"]],
     ],
     "ans": f"(a) ≈ {n(q7_perm*100,1)} % permanent strain;  (b) ≈ {n(q7_sb,0)} MPa",
     "check": f"Close to the workshop slides (2.5 % and 370 MPa). Both answers are read off a graph; my reading of the curve gives σ ≈ {n(q7_s5,0)} MPa at 5 % strain and E ≈ {n(q7_E/1000,1)} GPa, which gives slightly larger values."},

    {"src": "Workshop Q8", "title": "Choosing a rod material",
     "text": "A rod 380 mm long and 10.0 mm in diameter carries 24 500 N. It must not yield and must not stretch more than 0.9 mm. Which of these are possible? Aluminium alloy (E 70 GPa, yield 255 MPa, UTS 420), brass alloy (100, 345, 420), copper (135, 250, 290), steel alloy (207, 450, 550).",
     "steps": [
        ["Stress in the rod", f"σ = 24 500 / (π × 5²) = {n(q8_s,1)} MPa", ["M1"]],
        ["No yielding", f"Need σ_y > {n(q8_s,0)} MPa: brass (345) and steel (450) pass; aluminium (255) and copper (250) fail.", []],
        ["Stiffness", f"Allowed strain ε = 0.9/380 = {q8_e:.3e}\nNeed E ≥ σ/ε = {n(q8_s,1)} / {q8_e:.3e} = {n(q8_Emin,1)} GPa: copper (135) and steel (207) pass.", ["M2", "M3"]],
        ["Both conditions", "Only the steel alloy passes both. The tensile strength is not needed, because the limit is yielding, not fracture.", []],
     ],
     "ans": "Steel alloy only",
     "check": f"Same choice as the workshop slides. The slides print σ = 305.6 MPa and E ≥ 129 GPa, but 24 500/(π × 25) = {n(q8_s,1)} MPa and E ≥ {n(q8_Emin,1)} GPa; the conclusion is unchanged."},

    {"src": "Practice Q1", "title": "Force to stretch a polycarbonate rod",
     "text": "A polycarbonate rod has a 200 mm² cross-section and is 15 cm long. Its stress–strain curve is linear up to 40 MPa at a strain of 0.02. Find the force needed to stretch it elastically by 75 μm.",
     "fig": fig_p1(),
     "steps": [
        ["Modulus from the graph", f"E = 40 / 0.02 = {n(p1_E,0)} MPa", ["M3"]],
        ["Strain", f"ε = 0.075 / 150 = {p1_e:.1e}", ["M2"]],
        ["Stress", f"σ = Eε = {n(p1_E,0)} × {p1_e:.1e} = {n(p1_E*p1_e,0)} MPa", ["M3"]],
        ["Force", f"F = σA = 1 × 200 = {n(p1_F,0)} N", ["M1"]],
     ],
     "ans": f"F = {n(p1_F,0)} N",
     "check": "Matches the sheet."},

    {"src": "Practice Q2", "title": "Elongation of a steel specimen",
     "text": "A steel alloy specimen is 8.5 mm in diameter and 80 mm long. Using the steel's stress–strain curve (linear to well above 1000 MPa), find its elongation under 65 250 N.",
     "fig": fig_p2(),
     "steps": [
        ["Stress", f"σ = 65 250 / (π × 4.25²) = {n(p2_s,0)} MPa", ["M1"]],
        ["Strain from the curve", f"At {n(p2_s,0)} MPa the curve is still in its linear part, at ε ≈ {p2_e} (read from the graph).", []],
        ["Elongation", f"Δl = ε l₀ = {p2_e} × 80 = {n(p2_dl,2)} mm", ["M2"]],
     ],
     "ans": f"Δl ≈ {n(p2_dl,2)} mm",
     "check": "Matches the sheet (strain read as 0.0054)."},

    {"src": "Practice Q3", "title": "Sketching stress–strain and load–extension curves",
     "text": "(a) Sketch the tensile stress–strain curve of a material with yield stress 100 MPa, UTS 150 MPa, E = 10 GPa, ductility 20 %, uniform elongation 10 % and fracture stress 80 MPa. Label the known points. (b) Sketch the load–extension curve for a 30 cm rod, 1 cm in diameter.",
     "fig": fig_p3(),
     "steps": [
        ["Yield point", f"ε_y = σ_y/E = 100/10 000 = {p3_ey}  → point (0.01, 100 MPa)", ["M3"], S52 + ": Yield Stress"],
        ["UTS point", "Uniform elongation ends at the UTS: (0.10, 150 MPa).", [], S52 + ": Ultimate Tensile Strength & Uniform Elongation"],
        ["Fracture point", f"Ductility is the plastic strain after fracture, so add back the elastic part: ε_f = 0.20 + 80/10 000 = {n(p3_ef,3)}  → (0.208, 80 MPa)", ["MP1"], S52 + ": Fracture point and Ductility"],
        ["(b) Scale the axes", f"A₀ = π(5)² = {n(p3_A,1)} mm²; F = σA₀: {n(p3_F['yield'],2)} kN, {n(p3_F['UTS'],2)} kN, {n(p3_F['fracture'],2)} kN\nΔl = εl₀ with l₀ = 300 mm: 3 mm, 30 mm, 62.4 mm. The shape is identical.", ["M1", "M2"], S51 + ": Measuring mechanical properties (stress and strain remove the effect of specimen size)"],
     ],
     "ans": f"(a) Points (0.01, 100), (0.10, 150), (0.208, 80) MPa. (b) Same curve with (3 mm, {n(p3_F['yield'],2)} kN), (30 mm, {n(p3_F['UTS'],2)} kN), (62.4 mm, {n(p3_F['fracture'],2)} kN).",
     "check": "Matches the sheet (0.01, 0.208; 7.9, 11.8, 6.3 kN). The sheet does not list the extensions; they follow from Δl = εl₀."},

    {"src": "Practice Q4", "title": "Tie-rod material selection",
     "text": "Data (density kg/m³, E GPa, yield MPa, UTS MPa, price $/kg): low carbon steel 7800, 200, 255, 400, 2; age-hardening wrought aluminium alloy 2700, 70, 241, 288, 5; titanium alloy 4600, 110, 701, 800, 35; silicon carbide 3000, 390, 305, 305, 25; polypropylene 900, 1, 24, 26, 2.\n"
             "(i) Name the bonding in each. (ii) A 2 m solid round tie-rod carries 50 kN without yielding: find the minimum area for each. (iii) Find each rod's mass and cost. (iv) Find each specific strength σ_y/ρ. (v) Apart from cost, why is silicon carbide a poor choice?",
     "steps": [
        ["(i) Bonding", "Steel, aluminium alloy and titanium alloy: metallic. Silicon carbide (a ceramic): ionic and covalent. Polypropylene (a polymer): covalent along the chains with secondary bonds between chains.", [], S54 + ": Atomic Bonding table; Ionic, Covalent, Metallic and Secondary Bonding slides"],
        ["(ii) Minimum area", "A = F/σ_y = 50 000 N / σ_y\n" + "\n".join(f"{nm}: {dec(A,1)} mm²" for nm, A, m, c, ss in p4), ["M1"]],
        ["(iii) Mass and cost", "m = ρ A L with L = 2 m; cost = m × price\n" + "\n".join(f"{nm}: {dec(m,2)} kg, ${dec(c,2)}" for nm, A, m, c, ss in p4), []],
        ["(iv) Specific strength", "\n".join(f"{nm}: {dec(ss,4)} MPa per kg/m³" for nm, A, m, c, ss in p4) + "\nTitanium is best, then silicon carbide and aluminium; polypropylene and steel are lowest.", ["MP4"]],
        ["(v) Why not silicon carbide", "Its yield strength equals its UTS: it has no plastic region, so it is brittle and would fracture suddenly, with little warning and low toughness, from any flaw or overload. A tie should yield visibly before it breaks.", [], S52 + ": Toughness (tough versus brittle curves)"],
     ],
     "ans": "Lightest: titanium (" + dec(p4[2][2], 2) + " kg) but dearest ($" + dec(p4[2][3], 2) + "); cheapest: aluminium ($" + dec(p4[1][3], 2) + "). Areas: " + ", ".join(f"{dec(A,1)}" for _, A, *_ in p4) + " mm².",
     "check": "Matches the sheet. The sheet's titanium and SiC costs ($23.10, $24.50) use masses rounded to 0.66 and 0.98 kg; unrounded they are $" + dec(p4[2][3], 2) + " and $" + dec(p4[3][3], 2) + ". The 'identify on the plot' part of (iv) needs the sheet's chart and is not reproduced."},
]
