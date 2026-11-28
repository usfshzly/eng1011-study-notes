"""Week 11: Frames and machines II. Agent C."""
from common import *
from svg import Fig, diagram_pair
from c_helpers import mom, rel, unit, bars, pins, harrows
import w10

F = [
    ["FM5", "Tipping limit", "A body on two supports is about to tip when the reaction at one support falls to zero; it is stable while the resultant of the loads lies between the supports",
     "Standard result, not on the formula sheet (needed for W11 Workshop Q1)", 11],
    ["FM6", "Internal actions at a cut", "Cut the member and take one side as a free body: axial force N (along the member), shear V (across it) and bending moment M make that side balance",
     "Standard result, not on the formula sheet; 10.1 Introduction to Frame & Machines.pdf, Multi-force members (slide 7), says such members carry internal shear and bending", 11],
]

# ======================================================================= numbers
# ---- Workshop Q1: engine hoist (mm, N)
h_W = 200 * g
h_phi = 76.473                                       # given angle CAB
h_C, h_A, h_G = (0.0, 0.0), (-350.0, 0.0), (-1600.0, 0.0)
h_B = (-850 * sin(10), -850 * cos(10))
h_D = (-1400 * sin(10), -1400 * cos(10))
h_phi_geo = atan(-h_B[1] / (h_B[0] - h_A[0]))        # angle CAB from the drawn lengths
h_L = h_G[0] * -1 + h_D[0]                           # horizontal distance from G to D = L_min
h_F = 1600 * h_W / (350 * sin(h_phi))                # cylinder force (compression)
h_F_geo = 1600 * h_W / (350 * sin(h_phi_geo))
h_Cx, h_Cy = h_F * cos(h_phi), h_W - h_F * sin(h_phi)   # pin C on member GAC
h_N, h_V, h_M = h_W * cos(10), h_W * sin(10), h_W * h_L / 1000

# ---- Workshop Q2: drum lifter (mm, N)
d_P = 250 * g
d_D, d_B, d_F, d_H = (-250, 325), (-62.5, 75), (-350, 0), (-287.5, -100)
d_u = unit(d_B, d_D)                                 # B→D = (−0.6, 0.8)
d_T = d_P / (2 * d_u[1])                             # each link, compression
d_FD = (d_T * d_u[0], d_T * d_u[1])                  # on arm at D
d_Hy = -d_P / 2                                      # drum pulls the hook down
d_Hx = -(mom(rel(d_D, d_F), d_FD) + mom(rel(d_H, d_F), (0, d_Hy))) / mom(rel(d_H, d_F), (1, 0))
d_FG = -(d_FD[0] + d_Hx)                             # on arm at F, + = towards G (tension)
d_Hdrum = (-d_Hx, -d_Hy)
d_Hres = sqrt(d_Hx ** 2 + d_Hy ** 2)
d_sig = d_FG / 100
d_FoS = 250 / d_sig

# ---- Workshop Q3: four-member frame
f_u = unit((3, 0), (1, 2))                           # C→E
# unknowns T_EB (tension), T_EC (tension); DEG ΣM_G and ABC ΣM_A
# DEG: links pull E: EB down (0,−T_EB), EC toward C (−f_u)·T_EC ; UDL 2 kN at x = 0.5
f_TEB, f_TEC = solve(
    [[mom((-2, 0), (0, -1)), mom((-2, 0), (-f_u[0], -f_u[1]))],
     [mom((1, 0), (0, 1)), mom((3, 0), f_u)]],
    [-mom((-2.5, 0), (0, -2)), -mom((3, 0), (0, -5))])
f_Ax = -(f_TEC * f_u[0])
f_Ay = 5 - f_TEB - f_TEC * f_u[1]
f_Gx = f_TEC * f_u[0]
f_Gy = 2 - (-f_TEB - f_TEC * f_u[1])

# ---- Practice Q1 = W10 Practice Q4 (values from w10)

# ---- Practice Q2: L-member with couple, link AB
p2_K, p2_C, p2_B, p2_A, p2_L = (0, 2), (3, 2), (0, 1), (3, 0), (1, 2)
p2_u = unit(p2_B, p2_A)                              # B→A
p2_T = -(mom(rel(p2_L, p2_C), (0, -400)) + 800) / mom(rel(p2_B, p2_C), p2_u)
p2_Bf = (p2_T * p2_u[0], p2_T * p2_u[1])             # on the L-member at B
p2_Cx, p2_Cy = -p2_Bf[0], 400 - p2_Bf[1]
p2_Ax, p2_Ay = p2_T * p2_u[0], p2_T * p2_u[1]        # support reaction on AB

# ---- Practice Q3: fixed C, roller A
p3_Cx, p3_Cy = 0.0, 400.0
p3_MC = -(mom(rel(p2_L, p2_C), (0, -400)) + 800)

# ---- Practice Q4: portal with brace EF and side UDL
p4_q, p4_H, p4_w = 400, 4.5, 2.0
p4_By = (p4_q * p4_H * p4_H / 2 + 500 * 1) / p4_w
p4_Ay = 500 - p4_By
p4_Dy = p4_Cy = 250.0                                # on DC (symmetric load)
p4_e = unit((0, 3), (2, 1.5))                        # E→F
p4_Ey = -p4_Ay + p4_Dy                               # AED ΣFy: Ay − 250 + Ey = 0
p4_Fc = p4_Ey / (-p4_e[1])                           # EF compression
p4_Ex = -p4_Fc * p4_e[0]
p4_Dx = -(mom((0, 3), (p4_Ex, p4_Ey)) + mom((0, 2.25), (p4_q * p4_H, 0))) / mom((0, 4.5), (1, 0))  # on AED at D
p4_Ax = -(p4_q * p4_H + p4_Ex + p4_Dx)
p4_Bx = -(p4_q * p4_H + p4_Ax)
p4_CxDC = p4_Dx                                      # DC: −Dx at D, so +Dx at C on DC
p4_FonB = (p4_Fc * p4_e[0], p4_Fc * p4_e[1])         # EF pushes F away from E

# ---- Practice Q5: bolt cutter
p5_Cy = 50 * 20 / 1
p5_By = -(50 + p5_Cy)
p5_E = p5_Cy * 3 / 2
p5_D = p5_Cy + p5_E
p5_MA = p5_E / 50

# ---- Practice Q6: toggle press
p6_FDE = 100 * 30 / 8
p6_C, p6_Bf = solve([[cos(78), cos(67)], [-sin(78), sin(67)]], [p6_FDE, 0])   # compressions CD, BD
p6_FA = p6_Bf * sin(67)

# ---- Practice Q7: collar and bent bar
p7_N, p7_Bx, p7_By = solve([[cos(45), 1, 0], [sin(45), 0, 1], [0, -2 * sin(30), 2 * cos(30)]], [0, 750, -600])
p7_MA = 750 * 1.25 - 2.5 * p7_By
p7_Cx = p7_Bx - 600 * sin(30)
p7_Cy = p7_By + 600 * cos(30)
p7_FC = sqrt(p7_Cx ** 2 + p7_Cy ** 2)

# ---- Practice Q8: folding table
t_w, t_A, t_B = 300.0, (0, 1.2), (1.6, 1.2)
t_E = t_w * 1.0 * 1.1 / 1.6
t_D = t_w - t_E
t_Ay, t_By = t_D, t_E                                # on the top (A and B over D and E)
t_Axleg = -(mom((-0.8, 0.6), (0, -t_Ay)) + mom((0.8, -0.6), (0, t_E))) / mom((-0.8, 0.6), (1, 0))  # force on leg ACE at A (x)
t_Cx = -t_Axleg
t_Cy = t_Ay - t_E
t_lu = (0.8, -0.6)                                   # A→E unit
t_NAC = t_Axleg * t_lu[0] + (-t_Ay) * t_lu[1]        # + = into member at A (compression)
t_NCE = -(t_E * t_lu[1]) * -1 * -1                   # E force (0, E) along E→A (−t_lu): compression if +
t_NCE = 0 * t_E + t_E * 0.6
t_VCE = t_E * 0.8
t_MC = t_VCE * 1.0
t_NDC, t_NCB = t_D * 0.6, abs(-t_Axleg * 0.8 - t_E * 0.6)
t_MCdcb = t_D * 0.8 * 1.0
t_xmax = 0.6 + t_Ay / t_w
t_Mmax = t_Ay * t_xmax - t_w * (t_xmax - 0.6) ** 2 / 2


def t_VM():
    xs, V, M = [0, 0.6], [t_Ay, t_Ay], [0, t_Ay * 0.6]
    for i in range(1, 21):
        x = 0.6 + i / 20
        xs.append(x); V.append(t_Ay - t_w * (x - 0.6)); M.append(t_Ay * x - t_w * (x - 0.6) ** 2 / 2)
    return xs, V, M

# ---- Practice Q9: toggle clamp
c_th = atan(5 / 2)
c_FCD = 50 * 11.25 / (1.25 * cos(c_th))
c_Bx, c_By = 50 - c_FCD * cos(c_th), -c_FCD * sin(c_th)     # on the handle at B
c_F = -c_By * 2 / 4
c_MA = c_F / 50

# ---- Practice Q10: pallet puller (mm, kN)
pp_P = 2.1
pp = dict(H=(0, 20), I=(0, -20), G=(150, 0), E=(225, 80), Fp=(225, -80), D=(300, 0), B=(450, 160), C=(450, -160), A=(750, 0))
pp_th = atan(160 / 300)
pp_T = pp_P / (2 * cos(pp_th))
pp_Bf = (pp_T * cos(pp_th), -pp_T * sin(pp_th))     # chain pulls B toward A
pp_Fx = -pp_Bf[0]                                    # on FDB at F (Dx = 0 by symmetry)
pp_Fy = -(mom(rel(pp["B"], pp["D"]), pp_Bf) + mom(rel(pp["Fp"], pp["D"]), (pp_Fx, 0))) / mom(rel(pp["Fp"], pp["D"]), (0, 1))
pp_Dy = -(pp_Bf[1] + pp_Fy)
pp_Ft = (-pp_Fx, -pp_Fy)                             # on tong HGF at F
pp_Hx = -pp_Ft[0]
pp_Hy = -(mom(rel(pp["Fp"], pp["G"]), pp_Ft) + mom(rel(pp["H"], pp["G"]), (pp_Hx, 0))) / mom(rel(pp["H"], pp["G"]), (0, 1))
pp_Gy = -(pp_Hy + pp_Ft[1])
pp_H = sqrt(pp_Hx ** 2 + pp_Hy ** 2)
pp_Hang = atan(abs(pp_Hy) / abs(pp_Hx))


def check():
    # WQ1
    same(h_L, 1356.89, rel=1e-5, what="L")
    assert abs(h_phi_geo - 76.41) < 0.01 and abs(h_phi - h_phi_geo) < 0.07
    same(h_F, 9215.6, rel=2e-4, what="F_AB")
    assert abs(h_F / h_F_geo - 1) < 1e-3
    # column CBD with the geometric angle: D cut force = (0, W) and moment W·L (back-substitution)
    uAB = unit(h_A, h_B)
    Fc = h_F_geo
    Cx, Cy = Fc * -uAB[0] * -1, h_W - Fc * -uAB[1]
    Cx = -(-Fc * uAB[0])
    onC, onB = (-Cx, -Cy), (Fc * uAB[0], Fc * uAB[1])
    Dforce = (-(onC[0] + onB[0]), -(onC[1] + onB[1]))
    assert abs(Dforce[0]) < 1e-6 and abs(Dforce[1] - h_W) < 1e-6
    MD = -(mom(rel(h_C, h_D), onC) + mom(rel(h_B, h_D), onB))
    # MD is CCW-positive. W at G (left of D) turns the upper part CCW about D, so the base
    # must hold it with a clockwise (negative) moment of the same size as h_M = W·L.
    assert MD < 0, "moment at D should be clockwise on the upper part"
    same(-MD / 1000, h_M, rel=1e-9, what="M_D two ways")
    # WQ2
    same(d_T, 1531.25); same(d_FG, 4364.06, rel=1e-6); same(d_Hx, -3445.31, rel=1e-6)
    same(d_FoS, 5.729, rel=1e-3); assert not close(d_FoS, 5.72, rel=1e-3)
    assert abs(d_FD[1] + d_Hy) < 1e-9                                          # arm ΣFy (not used)
    # WQ3
    same(f_Ay, 7.5); same(f_Ax, 8.75); same(f_Gy, -0.5); same(f_Gx, -8.75)
    same(f_TEC, 12.37, rel=1e-3); same(f_TEB, -11.25)
    assert abs(f_Ay + f_Gy - 7) < 1e-9 and abs(f_Ax + f_Gx) < 1e-9             # whole frame ΣF
    assert abs(mom((3, 0), (0, -5)) + mom((0.5, 2), (0, -2)) + mom((3, 2), (f_Gx, f_Gy))) < 1e-9  # whole ΣM_A
    # PQ2
    same(p2_Ax, -800); same(p2_Ay, 800 / 3); same(p2_Cx, 800); same(p2_Cy, 133.33, rel=1e-4)
    assert abs(mom(rel(p2_A, p2_C), (p2_Ax, p2_Ay)) + mom(rel(p2_L, p2_C), (0, -400)) + 800) < 1e-9   # whole ΣM_C
    # PQ3
    same(p3_MC, -1600)
    # PQ4
    same(p4_By, 2275); same(p4_Ay, -1775); same(p4_Ax + 0.0, 0.0, abs_=1e-9); same(p4_Bx, -1800)
    same(p4_Ey, 2025); same(p4_Ex, -2700); same(p4_Dx, 900)
    bfc = [(-p4_CxDC, -p4_Cy), p4_FonB, (p4_Bx, p4_By)]
    assert abs(sum(v[0] for v in bfc)) < 1e-9 and abs(sum(v[1] for v in bfc)) < 1e-9    # BFC ΣF (not used)
    assert abs(mom((0, 4.5), bfc[0]) + mom((0, 1.5), bfc[1])) < 1e-9                   # BFC ΣM_B (not used)
    # PQ5
    same(p5_E, 1500); same(p5_MA, 30); same(p5_By, -1050)
    assert abs(p5_D * 3 - p5_E * 5) < 1e-9                                             # jaw ΣM_C (not used)
    # PQ6
    same(p6_FDE, 375); same(p6_Bf, 639.5, rel=1e-4); same(p6_C, 601.8, rel=1e-4); same(p6_FA, 588.7, rel=1e-4)
    # PQ7
    same(p7_N, 3668.6599, rel=1e-7); same(p7_MA, 5547.836, rel=1e-6)
    assert p7_Cx < 0                                                                  # C pulls BC to the left
    same(abs(p7_Cx), 2894.13, rel=5e-6); same(abs(p7_Cy), 1324.52, rel=5e-6); same(p7_FC, 3182.82, rel=5e-6)  # sheet gives 2 dp
    # whole system ΣFx, ΣFy (not used as such)
    assert abs(p7_N * cos(45) + 600 * sin(30) + p7_Cx) < 1e-6
    # PQ8
    same(t_D, 93.75); same(t_E, 206.25); same(abs(t_Axleg), 400); same(abs(t_Cx), 400); same(abs(t_Cy), 112.5)
    same(t_MC, 165); same(t_NAC, 376.25); same(t_NCE, 123.75); same(t_Mmax, 70.898, rel=1e-5)
    same(t_NCB, 443.75); same(t_MCdcb, 75)
    # DCB ΣM_C (not used): D (0, Dy) at (−0.8, −0.6), B (−Ax_top..) at (0.8, 0.6)
    assert abs(mom((-0.8, -0.6), (0, t_D)) + mom((0.8, 0.6), (-400, -t_E))) < 1e-9
    # PQ9
    same(c_FCD, 225 * sqrt(29), rel=1e-9);  # √(450² + 1125²); the old 1211.622 was a digit slip
    same(c_Bx, -400); same(c_By, -1125); same(c_F, 562.5); same(c_MA, 11.25)
    assert abs(mom((0, 1.25), (c_Bx, c_By)) + mom((0, -10), (-50, 0))) < 1e-9          # handle ΣM_C (not used)
    # PQ10
    same(pp_T, 1.19); same(pp_Fy, -4.48); same(pp_Hy, 2.94); same(pp_Gy, -7.42); same(pp_Hx, -1.05)
    assert abs(mom(rel(pp["G"], pp["H"]), (0, pp_Gy)) + mom(rel(pp["Fp"], pp["H"]), pp_Ft)) < 1e-9   # tong ΣM_H (not used)


# ======================================================================= figures
def fig_hoist():
    f = Fig(-1950, 520, -1700, 430, W=440, maxH=380)  # room above C for the 10° label
    G, A, C, B, D = h_G, h_A, h_C, h_B, h_D
    E = (D[0] - 1500, D[1])
    f.ground((E[0] - 150, D[1] - 120), (D[0] + 300, D[1] - 120))
    bars(f, [G, A, C, B, D], [E, D], [A, B])
    for p in (E, D):
        f.circle((p[0], p[1] - 70), 50, "pul")
    pins(f, A, C, B)
    f.line(G, (G[0], -420), "sup").block((G[0], -560), 420, 260, "200 kg")
    f.text(G, "G", dx=-12, dy=-8).text(A, "A", dy=-14).text(C, "C", dx=10, dy=-12).text(B, "B", dx=14).text(D, "D", dx=14, dy=-8).text(E, "E", dx=-12, dy=-10)
    f.dim((G[0], 230), (A[0], 230), "1250 mm", off=0).dim((A[0], 230), (0, 230), "350 mm", off=0)
    f.dim(C, B, "850 mm", off=-26, dx=26).dim(B, D, "550 mm", off=-26, dx=26)
    f.dash(C, (0, 260)).angle(C, 90, 100, r=60, label="10°", lr=74, dy=-4)
    f.dim((E[0], D[1] - 260), (D[0], D[1] - 260), "L", off=0, dy=18)
    return f.svg("Engine hoist: boom GAC pinned to column CD at C, hydraulic cylinder AB, base ED on wheels at E and D. The column leans 10° from the vertical.")


def fig_drum():
    f = Fig(-470, 470, -360, 450, W=440, maxH=380)
    for s in (1, -1):
        D, B, Fp, H = (250 * s, 325), (62.5 * s, 75), (350 * s, 0), (287.5 * s, -100)
        bars(f, [B, D], [D, Fp, (350 * s, -100), H])
        pins(f, D, B, Fp)
    f.line((-350, 0), (350, 0), "mem").hinge((-350, 0)).hinge((350, 0))
    f.rect((-100, 40), (100, 210))
    f.hinge((0, 170)).arrow((0, 170), (0, 300), None).text((0, 300), "P", dx=12)
    f.rect((-287.5, -340), (287.5, -100))
    for p, l, dx, dy in (((-250, 325), "D", -14, -6), ((250, 325), "E", 14, -6), ((-62.5, 75), "B", -14, 4), ((62.5, 75), "C", 14, 4),
                         ((-350, 0), "F", -14, -8), ((350, 0), "G", 14, -8), ((-287.5, -100), "H", -14, 10), ((287.5, -100), "I", 14, 10), ((0, 170), "A", 12, -8)):
        f.text(p, l, dx=dx, dy=dy)
    f.dim((-350, 420), (0, 420), "350", off=0).dim((0, 420), (350, 420), "350", off=0)
    f.dim((-250, 375), (0, 375), "250", off=0).dim((0, 375), (62.5, 375), "62.5", off=0, dx=14)
    f.dim((420, 325), (420, 0), "325", off=0, dx=10).dim((420, 0), (420, -100), "100", off=0, dx=10)
    f.dim((-430, 0), (-430, 75), "75", off=0, dx=-6)
    f.dim((-287.5, -340), (287.5, -340), "575", off=0, dy=18)
    return f.svg("Drum lifter (mm): lifting force P at A on the centre plate; links BD and CE; arms DFH and EGI hook under the drum rim at H and I; tie bar FG.")


def fig_fm():
    f = Fig(-0.7, 3.9, -0.9, 3.0, maxH=280)
    A, B, C, D, E, G = (0, 0), (1, 0), (3, 0), (0, 2), (1, 2), (3, 2)
    bars(f, [A, B, C], [D, E, G], [E, B], [E, C])
    f.pin(A).pin(G).hinge(B).hinge(C).hinge(E)
    f.udl(D, E, 0.45, "2 kN/m")
    f.arrow(C, (3, -0.8), "5 kN", dx=24)
    for p, l, dx, dy in ((A, "A", -12, -8), (B, "B", -10, -10), (C, "C", 12, -10), (D, "D", -12, 0), (E, "E", 10, -10), (G, "G", 12, -10)):
        f.text(p, l, dx=dx, dy=dy)
    f.dim((0, -0.6), (1, -0.6), "1 m", off=0, dy=18).dim((1, -0.6), (3, -0.6), "2 m", off=0, dy=18)
    f.dim((-0.45, 0), (-0.45, 2), "2 m", off=0, dx=-8)
    return f.svg("Four-member frame: beams ABC and DEG, links EB and EC. Pins at A and G; 2 kN/m on DE; 5 kN down at C.")


def fig_l(fixed=False):
    f = Fig(-0.9, 3.8, -0.4, 2.9, maxH=260)
    K, C, B, A = p2_K, p2_C, p2_B, p2_A
    bars(f, [B, K, C], [B, A])
    f.hinge(B)
    if fixed:
        f.wall(C, "right", h=40)
        f.roller(A)
    else:
        f.pin(C)
        f.hinge(A).wall((3.12, 0), "right", h=40).line(A, (3.12, 0), "sup")
    f.moment(K, "800 N·m", ccw=True, dx=-30, dy=-20)
    f.arrow((1, 2.75), (1, 2.02), "400 N", dx=28, dy=-6)
    f.text(C, "C", dx=14, dy=(-8 if not fixed else -16)).text(B, "B", dx=-12, dy=8).text(A, "A", dx=-12, dy=(-10 if not fixed else -12))
    f.dim((0, 2.75), (1, 2.75), "1 m", off=0).dim((1, 2.75), (3, 2.75), "2 m", off=0) if False else None
    f.dim((0, -0.25), (1, -0.25), "1 m", off=0, dy=18).dim((1, -0.25), (3, -0.25), "2 m", off=0, dy=18)
    f.dim((-0.6, 0), (-0.6, 1), "1 m", off=0, dx=-6).dim((-0.6, 1), (-0.6, 2), "1 m", off=0, dx=-6)
    cap = ("Same frame with a fixed support at C and a horizontal roller at A." if fixed else
           "L-shaped member from B up to the corner and across to pin C, carrying an 800 N·m counter-clockwise couple at the corner and 400 N at 1 m; link AB from B to wall pin A.")
    return f.svg(cap)


def fig_portal():
    f = Fig(-1.9, 3.2, -1.0, 5.5, maxH=330)
    A, B, C, D, E, Fp = (0, 0), (2, 0), (2, 4.5), (0, 4.5), (0, 3), (2, 1.5)
    bars(f, [A, E, D, C, Fp, B], [E, Fp])
    f.pin(A).pin(B)
    pins(f, D, C, E, Fp)
    harrows(f, 0, 0, 4.5, 0.6, n=9, label="400 N/m")
    f.arrow((1, 5.4), (1, 4.52), "500 N", dx=26, dy=-6)
    for p, l, dx, dy in ((A, "A", 14, -8), (B, "B", 14, -8), (C, "C", 12, -10), (D, "D", 12, -10), (E, "E", 12, -10), (Fp, "F", -12, -10)):
        f.text(p, l, dx=dx, dy=dy)
    f.dim((2.8, 4.5), (2.8, 1.5), "3 m", off=0, dx=12).dim((2.8, 1.5), (2.8, 0), "1.5 m", off=0, dx=16)
    f.dim((-1.6, 4.5), (-1.6, 3), "1.5 m", off=0, dx=-14).dim((-1.6, 3), (-1.6, 0), "3 m", off=0, dx=-8)
    f.dim((0, -0.6), (2, -0.6), "2 m", off=0, dy=18)
    return f.svg("Portal: post AED (pinned at A), beam DC, post BFC (pinned at B), brace EF. 400 N/m acts horizontally on AED; 500 N acts down at mid-span of DC. Width 2 m.")


def fig_cutter():
    f = Fig(-22, 8, -6.2, 3.2, W=440, maxH=240)
    A, B, C = (-20, 0), (0, 0), (1, 0)
    C2, D, E = (1, -3.5), (4, -3.5), (6, -3.5)
    bars(f, [A, B, C], [C2, D, E])
    pins(f, B, C, C2, D)
    f.node(E)
    f.arrow((-20, -2.6), (-20, -0.1), "50 N", dx=-26)
    f.text(A, "A", dy=-14).text(B, "B", dy=-14).text(C, "C", dx=8, dy=-14).text(C2, "C", dy=14).text(D, "D", dy=14).text(E, "E", dx=10, dy=14)
    f.dim((-20, 2.2), (0, 2.2), "20", off=0).dim((0, 2.2), (1, 2.2), "1", off=0, dy=-2)
    f.dim((1, -5.4), (4, -5.4), "3", off=0, dy=18).dim((4, -5.4), (6, -5.4), "2", off=0, dy=18)
    f.text((-9, -3.5), "jaw CDE (drawn separately)", dx=0)
    return f.svg("Lower half of the bolt cutter drawn as its two parts: handle ABC (pin B to the other handle, pin C to the jaw) and jaw CDE (pin D to the other jaw, bolt at E). Dimensions in cm.")


def fig_toggle():
    f = Fig(-6, 38, -16, 12, W=460, maxH=320)
    D = (0, 0)
    C = (-11 * cos(78), 11 * sin(78))
    B = (-7 * cos(67), -7 * sin(67))
    E, Fp, G = (5, 0), (5, -8), (35, -8)
    bars(f, [C, D, B], [D, E], [E, Fp, G])
    f.pin(C, down=False)
    pins(f, D, B, E)
    f.pin(Fp)
    f.rect((B[0] - 2.5, -15.5), (B[0] + 2.5, B[1] - 1.5))
    f.line(B, (B[0], B[1] - 1.5), "mem")
    f.text((B[0], -13.5), "can")
    f.arrow((35, -14.5), (35, -8.2), "P", dx=10)
    f.dash(D, (-5, 0)).angle(D, 102, 180, r=26, label="78°", lr=40).angle(D, 180, 247, r=20, label="67°", lr=34)
    for p, l, dx, dy in ((C, "C", 12, 4), (D, "D", 2, -14), (B, "B", -12, 2), (E, "E", 8, -12), (Fp, "F", 14, 8), (G, "G", 10, -10)):
        f.text(p, l, dx=dx, dy=dy)
    f.text((B[0], -15.5), "A", dy=14)
    f.dim((9, 0), (9, -8), "8 cm", off=0, dx=10).dim((5, -12.5), (35, -12.5), "30 cm", off=0, dy=18)
    return f.svg("Toggle press: link CD (78° to the horizontal) to a fixed pin C, link BD (67°) to the crushing piston B over the can A, horizontal link DE to lever EFG pivoted at F. P acts up at G.")


def fig_collar():
    f = Fig(-1.0, 5.0, -1.3, 1.8, maxH=240)
    A, B = (0, 0), (2.5, 0)
    C = (2.5 + 2 * cos(30), 2 * sin(30))
    M = (2.5 + cos(30), sin(30))
    f.line((-0.8, 0.8), (0.8, -0.8), "sup").line((-0.75, 0.75), (0.75, -0.75), "aux")
    f.poly([(-0.25, 0.05), (0.05, -0.25), (0.25, -0.05), (-0.05, 0.25)], "blk", closed=True)
    bars(f, [A, B, C])
    f.hinge(B).hinge(C).wall((C[0] + 0.2, C[1]), "right", h=40).line(C, (C[0] + 0.2, C[1]), "sup")
    f.arrow((1.25, 0.9), (1.25, 0.03), "750 N", dx=28)
    f.arrow(M, (M[0] + 0.45, M[1] - 0.78), "600 N", dx=36, dy=12)  # drawn from the mid-point outward: same direction, clear of the dimensions
    f.text(A, "A", dx=-4, dy=-16).text(B, "B", dy=14).text(C, "C", dx=-4, dy=-14)
    f.dim((0, -0.6), (1.25, -0.6), "1.25 m", off=0, dy=18).dim((1.25, -0.6), (2.5, -0.6), "1.25 m", off=0, dy=18)
    f.dim(B, M, "1 m", off=24, dy=4).dim(M, C, "1 m", off=24, dy=4)
    f.angle(B, 0, 30, r=40, label="30°", lr=52).dash(B, (3.4, 0))
    f.text((-0.8, 0.8), "rod at 45°", dy=-10)
    return f.svg("Bar AB (horizontal, 2.5 m) is fixed to a collar A that slides on a smooth rod at 45°. Bar BC rises at 30° to wall pin C; 600 N acts at right angles to BC at its mid-point.")


def fig_table():
    f = Fig(-0.5, 2.1, -0.45, 1.75, maxH=280)
    A, B, C, D, E = (0, 1.2), (1.6, 1.2), (0.8, 0.6), (0, 0), (1.6, 0)
    bars(f, [A, B], [A, C, E], [D, C, B])
    pins(f, A, B, C)
    f.roller(D).roller(E)
    f.udl((0.6, 1.2), (1.6, 1.2), 0.3, "300 N/m")
    for p, l, dx, dy in ((A, "A", -12, -4), (B, "B", 12, -4), (C, "C", 0, -14), (D, "D", -14, -4), (E, "E", 14, -4)):
        f.text(p, l, dx=dx, dy=dy)
    f.dim((0, -0.35), (0.8, -0.35), "0.8 m", off=0, dy=18).dim((0.8, -0.35), (1.6, -0.35), "0.8 m", off=0, dy=18)
    f.dim((-0.3, 0), (-0.3, 1.2), "1.2 m", off=0, dx=-14)
    f.dim((0, 1.62), (0.6, 1.62), "0.6 m", off=0)
    return f.svg("Folding table: top AB pinned to leg ACE at A and to leg DCB at B; legs pinned at C and standing on rollers D and E. 300 N/m over the right 1 m of the top.")


def fig_table_bmd():
    f = Fig(0, 1.6, -0.3, 0.6, W=340, pad=34, maxH=140)
    f.line((0, 0), (1.6, 0)).hinge((0, 0)).hinge((1.6, 0))
    f.udl((0.6, 0), (1.6, 0), 0.28, None, n=8)
    f.text((0, 0), "A", dy=14).text((1.6, 0), "B", dy=14)
    xs, V, M = t_VM()
    return diagram_pair(f.svg(""), xs, V, M, 1.6,
                        "Table top: shear (up on the left face +) in N, moment (sagging +, above the axis) in N·m. V = 0 at 0.6875 m from B, where M = 70.9 N·m.",
                        vlabels=[(0, t_Ay, n(t_Ay, 2), 26, 14), (1.6, -t_E, n(-t_E, 2), -24, 16)], vu="N", mu="N·m",
                        mlabels=[(0.6, t_Ay * 0.6, n(t_Ay * 0.6, 2), -10, -8), (t_xmax, t_Mmax, n(t_Mmax, 1), 10, -8)])


def fig_clamp():
    f = Fig(-7, 6, -13, 2.2, W=380, maxH=360)
    A, B, C = (0, 0), (2, 0), (2, -1.25)
    D = (0, -6.25)
    tip = (-4, 0)
    bars(f, [tip, A, B], [B, C, (2, -11.25)], [C, D], [A, D, (0, -11.25)], [(0, -5), (-4, -5), (-4, -3.2)])
    pins(f, A, B, C, D)
    f.rect((-4.6, -3.2), (-3.4, -0.1))
    f.text((-4, -1.65), "block", dx=-34)
    f.arrow((3.6, -11.25), (2.05, -11.25), "50 N", dx=24, dy=-6).arrow((-1.6, -11.25), (-0.05, -11.25), "50 N", dx=-24, dy=-6)
    for p, l, dx, dy in ((A, "A", -10, -10), (B, "B", 10, -10), (C, "C", 12, 2), (D, "D", -12, 4)):
        f.text(p, l, dx=dx, dy=dy)
    f.dim((-4, 1.4), (0, 1.4), "4 cm", off=0).dim((0, 1.4), (2, 1.4), "2 cm", off=0)
    f.dim((4.2, 0), (4.2, -1.25), "1.25 cm", off=0, dx=24).dim((4.2, -1.25), (4.2, -6.25), "5 cm", off=0, dx=14).dim((4.2, -6.25), (4.2, -11.25), "5 cm", off=0, dx=14)
    return f.svg("Toggle clamp (cm): top jaw (block at 4 cm left of pin A, handle pin B 2 cm right of A); handle BC down from B; link CD (2 across, 5 down) to the frame at D; 50 N squeezes the grips 11.25 cm below B.")


def fig_pallet():
    f = Fig(-80, 820, -240, 240, W=520, maxH=320)
    P = pp
    bars(f, [P["H"], P["G"], P["Fp"]], [P["I"], P["G"], P["E"]], [P["Fp"], P["D"], P["B"]], [P["E"], P["D"], P["C"]])
    f.line(P["B"], P["A"], "sup").line(P["C"], P["A"], "sup")
    pins(f, P["G"], P["E"], P["Fp"], P["D"], P["B"], P["C"])
    f.node(P["A"]).node(P["H"]).node(P["I"])
    f.arrow(P["A"], (840, 0), None).text((800, 0), "P", dy=-12)
    for k, l, dx, dy in (("H", "H", -12, -6), ("I", "I", -12, 6), ("G", "G", -4, -14), ("E", "E", 0, -14), ("Fp", "F", 0, 16), ("D", "D", 12, -10), ("B", "B", 0, -14), ("C", "C", 0, 16), ("A", "A", 0, -14)):
        f.text(P[k], l, dx=dx, dy=dy)
    xs = [0, 150, 300, 450, 750]
    for i, l in enumerate(["150", "150", "150", "300"]):
        f.dim((xs[i], -210), (xs[i + 1], -210), l, off=0, dy=18)
    f.dim((150, 150), (225, 150), "75", off=0)
    f.dim((790, 160), (790, 0), "160", off=0, dx=12).dim((790, 0), (790, -160), "160", off=0, dx=12)
    f.dim((-50, -20), (-50, 20), "40", off=0, dx=-6)
    return f.svg("Pallet puller (mm): tongs HGF and IGE pinned at G; scissor members FDB and EDC pinned at D; chains AB and AC; pull P at A.")


# ======================================================================= questions
q4 = w10
Q = [
    {"src": "Workshop Q1", "title": "Engine hoist: base length, cylinder force, actions at D",
     "text": "An engine hoist holds a 200 kg engine from G. Boom GAC is horizontal: G is 1250 mm left of A and A is 350 mm left of pin C. Column CBD leans 10° from the vertical (bottom end to the left); B is 850 mm down the column from C and D a further 550 mm. Hydraulic cylinder AB joins A and B, and ∠CAB = 76.473°. The base runs from D back to wheel E (length L). Ignoring the hoist's weight, find (a) the smallest L that stops the hoist tipping, (b) the force in cylinder AB and (c) the internal actions in the frame at D. Use g = 9.8 m/s².",
     "fig": fig_hoist(),
     "steps": [
        ["Two-force member and FBDs", "AB is a cylinder pinned at both ends with no load between: a two-force member, so its force lies along AB. FBDs: boom GAC (load W, cylinder at A, pin C), column CBD, and the whole hoist.", ["FM1", "FM2"]],
        ["Load and geometry", f"W = 200 × 9.8 = {n(h_W,0)} N\nD is 1400 sin 10° = {n(-h_D[0],1)} mm left of C, so G is 1600 − {n(-h_D[0],1)} = {n(h_L,1)} mm left of D (horizontally).", ["W1", "R1"]],
        ["(a) Tipping", f"About to tip forward, the rear wheel E lifts (zero reaction) and the hoist pivots on D. With no hoist weight, stability needs E to be at least as far back as the engine's line of action:\nL_min = {n(h_L,1)} mm ≈ {n(h_L/1000,3)} m", ["FM5", "E2"]],
        ["(b) Boom GAC, ΣM_C = 0", f"W at 1600 mm: +1600 × {n(h_W,0)}\nCylinder (compression pushes A up-left along BA): −350 × F_AB sin {n(h_phi,3)}°\nF_AB = 1600 × {n(h_W,0)} / (350 × sin {n(h_phi,3)}°) = {n(h_F,1)} N (compression)", ["E2", "RB1"]],
        ["Pin C on the boom", f"ΣFx: Cx − F_AB cos {n(h_phi,3)}° = 0 → Cx = {n(h_Cx,1)} N\nΣFy: Cy + F_AB sin {n(h_phi,3)}° − W = 0 → Cy = {n(h_Cy,1)} N", ["E1"]],
        ["(c) Cut the column just above D", f"Take everything above the cut as the free body: only W acts on it from outside, so the cut carries\nresultant force {n(h_W,0)} N up and moment M = {n(h_W,0)} × {n(h_L/1000,4)} = {n(h_M,1)} N·m, clockwise on the upper part (W alone would turn it anticlockwise about D).\nResolve along the column (10° from vertical): N = W cos 10° = {n(h_N,1)} N (compression), V = W sin 10° = {n(h_V,1)} N", ["FM6", "E1", "E2", "R1"]],
        ["Back-substitute (column CBD)", f"Put the pin force at C and the cylinder force at B on the column: the force left at D is (0, {n(h_W,0)}) N and the moment about D is {n(h_M,1)} N·m, the same as the cut through the whole upper part ✓ (done with the drawn geometry, where ∠CAB = {n(h_phi_geo,2)}°)", ["E1", "E2"]],
     ],
     "ans": f"(a) L_min = {n(h_L,0)} mm; (b) F_AB = {n(h_F,0)} N (compression); (c) at D: N = {n(h_N,0)} N compression, V = {n(h_V,0)} N, M = {n(h_M,0)} N·m",
     "check": f"No answers are printed and there is no W11 workshop deck in the unit files. Note: the drawn lengths (350 and 850 mm at 80°) give ∠CAB = {n(h_phi_geo,2)}°, not 76.473°; using the given angle as instructed changes F_AB by only {n(abs(h_F/h_F_geo-1)*100,2)} %. Part (c) is read as the axial force, shear and moment in the column at D (D is drawn as a rigid joint, not a pin)."},

    {"src": "Workshop Q2", "title": "Drum lifter: tie bar FG and contact force at H",
     "text": "A drum lifter is lifted by force P at A on a centre plate. Links BD and CE run from the plate (B and C are 62.5 mm either side of the centre and 75 mm above tie bar FG) to D and E (250 mm either side, 325 mm above FG). Arms D–F–H and E–G–I hook under the drum rim: F and G are 350 mm from the centre on the tie bar FG, and the hooks H and I are on the 575 mm-wide drum rim, 100 mm below FG. The heaviest drum is 250 kg. Find (a) the force at pin F and whether FG is in tension or compression, (b) the resultant force on the drum at H. (Extension: factor of safety of FG as a 10 × 10 mm steel bar, σ_y = 250 MPa.)",
     "fig": fig_drum(),
     "steps": [
        ["Two-force members", "Links BD and CE and tie bar FG are pinned at both ends and unloaded between: their forces lie along their lines. The arms DFH and EGI are multi-force members.", ["FM1"]],
        ["Load", f"P = 250 × 9.8 = {n(d_P,0)} N; by symmetry each hook carries P/2 = {n(d_P/2,0)} N vertically.", ["W1"]],
        ["Centre plate, ΣFy = 0", f"BD has direction (−187.5, 250)/312.5 = (−0.6, 0.8). Each link pushes the plate down with 0.8T:\nP − 2(0.8T) = 0 → T = {n(d_T,2)} N (compression)", ["E1", "R1"]],
        ["Arm DFH: force at D", f"Compression pushes D away from B: ({n(d_FD[0],2)}, {n(d_FD[1],0)}) N", ["FM2"]],
        ["Arm DFH, ΣM_F = 0", f"D is (100, 325) mm from F: 100 × {n(d_FD[1],0)} − 325 × ({n(d_FD[0],2)}) = {n(mom(rel(d_D,d_F),d_FD),1)} N·mm\nH is (62.5, −100) mm from F with (Hx, −{n(d_P/2,0)}): 62.5(−{n(d_P/2,0)}) + 100 Hx\nHx = {n(d_Hx,2)} N on the arm", ["E2", "RB1"]],
        ["(a) Arm DFH, ΣFx = 0", f"{n(d_FD[0],2)} + ({n(d_Hx,2)}) + F_FG = 0 → F_FG = {n(d_FG,2)} N, pointing from F toward G: FG pulls on F, so FG is in tension.", ["E1"]],
        ["Back-substitute (arm ΣFy, not used)", f"{n(d_FD[1],0)} − {n(d_P/2,0)} + 0 = {n(d_FD[1]+d_Hy,6)} ✓", ["E1"]],
        ["(b) Force on the drum at H", f"Equal and opposite to the force on the arm: ({n(d_Hdrum[0],1)}, {n(d_Hdrum[1],0)}) N\n|H| = √({n(d_Hdrum[0],1)}² + {n(d_Hdrum[1],0)}²) = {n(d_Hres,1)} N, pressing inward and lifting.", ["FM2", "R2"]],
        ["Extension: factor of safety of FG", f"σ = F/A = {n(d_FG,1)} / 100 = {n(d_sig,2)} MPa\nFoS = 250 / {n(d_sig,2)} = {n(d_FoS,2)} (tension, so buckling does not apply and E is not needed)", ["M1"]],
     ],
     "ans": f"(a) F_FG = {n(d_FG,0)} N, tension; (b) on the drum at H: {n(d_Hdrum[0],0)} N inward and {n(d_Hdrum[1],0)} N up, resultant {n(d_Hres,0)} N; FoS of FG = {n(d_FoS,2)}",
     "check": f"Only the extension answer is printed: FoS = 5.72 on the sheet; the unrounded value is {n(d_FoS,3)} (the sheet truncates). The dimensions were read from the drawing: H is taken on the drum rim at 575/2 = 287.5 mm from the centre and 100 mm below FG."},

    {"src": "Workshop Q3", "title": "Four-member frame: plan of attack and reactions",
     "text": "Beam ABC lies along the ground line with pin support A, B 1 m from A and C 3 m from A. Beam DEG is 2 m above it, with D above A, E above B and pin support G above C. Link EB is vertical and link EC is diagonal. A 2 kN/m load acts on DE and 5 kN hangs from C. Set out the order of FBDs and equations you would use to find the support reactions, then solve.",
     "fig": fig_fm(),
     "steps": [
        ["Spot the two-force members", "EB and EC have pins at both ends and no load: each carries one axial force (T_EB, T_EC, tension +) along its own line. That leaves 6 unknowns: Ax, Ay, Gx, Gy, T_EB, T_EC.", ["FM1"]],
        ["Plan", "1. Beam DEG: ΣM_G (eliminates Gx, Gy) gives the vertical pull of the links at E.\n2. Beam ABC: ΣM_A (eliminates Ax, Ay) gives a second equation in T_EB and T_EC.\n3. Solve the pair; then ΣFx, ΣFy on ABC give Ax, Ay and on DEG give Gx, Gy.\n4. Check with the whole frame.", ["FM2", "E2"]],
        ["1. DEG, ΣM_G = 0", f"UDL 2 kN at 2.5 m left of G: +5. Links at E (2 m left of G) pull E down with T_EB + (√2/2) T_EC:\n−2(−T_EB − (√2/2) T_EC) ... gives T_EB + (√2/2) T_EC = −2.5", ["E2", "RB2"]],
        ["2. ABC, ΣM_A = 0", "T_EB pulls B up (1 m): +1 T_EB; T_EC pulls C toward E (3 m): +3 × (√2/2) T_EC; 5 kN at 3 m: −15\nT_EB + (3√2/2) T_EC = 15", ["E2"]],
        ["3. Solve", f"Subtract: √2 T_EC = 17.5 → T_EC = {n(f_TEC,2)} kN (tension)\nT_EB = {n(f_TEB,2)} kN (compression)", []],
        ["Reactions", f"ABC ΣFx: Ax − (√2/2) × {n(f_TEC,2)} = 0 → Ax = {n(f_Ax,2)} kN\nABC ΣFy: Ay + T_EB + (√2/2) T_EC − 5 = 0 → Ay = {n(f_Ay,2)} kN\nDEG ΣFx: Gx = {n(f_Gx*-1*-1 if False else -f_Ax,2)} kN;  ΣFy: Gy = {n(f_Gy,2)} kN", ["E1"]],
        ["4. Whole-frame check", f"ΣFy: {n(f_Ay,2)} + ({n(f_Gy,2)}) = 7 = 2 + 5 ✓;  ΣFx: {n(f_Ax,2)} − {n(f_Ax,2)} = 0 ✓\nΣM_A: −5 × 3 − 2 × 0.5 − 3 × ({n(f_Gx,2)})... = {n(mom((3,0),(0,-5)) + mom((0.5,2),(0,-2)) + mom((3,2),(f_Gx,f_Gy)),6)} ✓", ["E1", "E2"]],
     ],
     "ans": f"Ax = {n(f_Ax,2)} kN, Ay = {n(f_Ay,2)} kN, Gx = {n(f_Gx,2)} kN, Gy = {n(f_Gy,2)} kN; EC = {n(f_TEC,2)} kN (T), EB = {n(f_TEB,2)} kN (C)",
     "check": "Matches the values printed on the sheet (Ay = 7.5, Ax = 8.75, Gy = −0.5, Gx = −8.75 kN, EC = 12.37 kN T, EB = −11.25 kN C)."},

    {"src": "Practice Q1", "title": "Pin force at B two ways (same as Week 10 Practice Q4)",
     "text": "Beam CBA is horizontal, pinned to a wall at A, with B 4 m from A and C 6 m beyond B; 500 kg hangs from C. Strut BD runs to wall pin D, 3 m below A. Find the pin force at B (a) by components, ignoring that BD is a two-force member, (b) using that fact. g = 9.8 m/s².",
     "fig": w10.fig_p4("Same frame as Week 10 Practice Q4: beam CBA, strut BD, 500 kg at C."),
     "steps": [
        ["(a) Beam CBA, ΣM_A = 0", f"10 × {n(w10.q4_W,0)} − 4 By = 0 → By = {n(w10.q4_By,1)} N", ["E2", "W1"]],
        ["(a) Strut BD, ΣM_D = 0", f"BD receives (−Bx, −By) at (−4, 3) from D: 4By + 3Bx = 0 → Bx = {n(w10.q4_Bx,1)} N", ["E2", "FM2"]],
        ["(b) Two-force member", f"Force along DB, direction (−4, 3)/5: 4 × 0.6F = 49 000 → F = {n(w10.q4_FBD,1)} N (compression)", ["FM1"]],
        ["Back-substitute", f"Ax = {n(w10.q4_Ax,1)} N, Ay = {n(w10.q4_Ay,1)} N; whole frame ΣM_D = 0 ✓ (see Week 10 Practice Q4)", ["E2"]],
     ],
     "ans": f"|Bx| = {n(abs(w10.q4_Bx),1)} N, |By| = {n(w10.q4_By,0)} N, |F_B| = {n(w10.q4_FBD,1)} N",
     "check": "Matches the sheet. Identical to Week 10 Practice Q4."},

    {"src": "Practice Q2", "title": "L-member with a couple and a link",
     "text": "An L-shaped member runs from B straight up 1 m to a corner, then 3 m right to pin support C. A 400 N load acts down 1 m from the corner and an 800 N·m counter-clockwise couple acts at the corner. Link AB runs from B to a wall pin A, which is 3 m right of B and 1 m below it (directly under C). Ignoring self-weight, find the reactions at A and C and the pin force at B.",
     "fig": fig_l(),
     "steps": [
        ["Two-force member", "AB is unloaded with pins at both ends: its force T (tension +) acts along BA, direction (3, −1)/√10.", ["FM1"]],
        ["L-member, ΣM_C = 0", f"B is (−3, −1) from C; T(3, −1)/√10 gives 6T/√10.\n400 N at 2 m left of C: +800; couple: +800\n6T/√10 + 1600 = 0 → T = {n(p2_T,2)} N (compression)", ["E2", "RB1"]],
        ["Pin force at B (on the L-member)", f"T(3, −1)/√10 = ({n(p2_Bf[0],2)}, {n(p2_Bf[1],2)}) N", ["R1", "FM2"]],
        ["L-member, forces", f"ΣFx: Cx + ({n(p2_Bf[0],2)}) = 0 → Cx = {n(p2_Cx,2)} N\nΣFy: Cy + {n(p2_Bf[1],2)} − 400 = 0 → Cy = {n(p2_Cy,2)} N", ["E1"]],
        ["Support A", f"The link carries the same force to A: Ax = {n(p2_Ax,2)} N, Ay = {n(p2_Ay,2)} N", ["FM1"]],
        ["Back-substitute (whole frame ΣM_C)", f"A at (0, −2) from C, 400 N, couple: {n(mom(rel(p2_A,p2_C),(p2_Ax,p2_Ay)) + mom(rel(p2_L,p2_C),(0,-400)) + 800,6)} ✓", ["E2"]],
     ],
     "ans": f"Ax = {n(p2_Ax,1)} N, Ay = {n(p2_Ay,2)} N; Cx = {n(p2_Cx,1)} N, Cy = {n(p2_Cy,2)} N; pin B: ({n(p2_Bf[0],1)}, {n(p2_Bf[1],2)}) N on the L-member (AB in compression, {n(abs(p2_T),1)} N)",
     "check": "Matches the sheet (Ax = −800 N, Ay = 800/3 N, Cx = 800 N, Cy = 133.33 N)."},

    {"src": "Practice Q3", "title": "Same frame, fixed at C and on a roller at A",
     "text": "The frame of Practice Q2 is changed: C becomes a fixed support and A a roller on a horizontal surface. Ignoring self-weight, find the reaction and pin forces.",
     "fig": fig_l(fixed=True),
     "steps": [
        ["Link AB", "AB is still a two-force member, so the force at A must lie along AB (3 across, 1 down). The horizontal roller can only push vertically. Both can only be true if the force is zero.", ["FM1", "RB3"]],
        ["Result for the link", "Ay = 0 and the pin force at B is zero: AB does nothing structurally.", []],
        ["L-member as a cantilever from C", f"ΣFx: Cx = {n(p3_Cx,0)}\nΣFy: Cy = {n(p3_Cy,0)} N\nΣM_C: M_C + 400 × 2 + 800 = 0 → M_C = {n(p3_MC,0)} N·m (clockwise)", ["E1", "E2"]],
     ],
     "ans": f"Ay = 0, B = 0; Cx = 0, Cy = {n(p3_Cy,0)} N, M_C = {n(abs(p3_MC),0)} N·m clockwise",
     "check": "Matches the solution scan (no answer is printed on the sheet)."},

    {"src": "Practice Q4", "title": "Braced portal with a side load",
     "text": "Posts AED and BFC are 4.5 m tall and 2 m apart, pinned to the ground at A and B. Beam DC joins their tops with pins and carries 500 N at mid-span. Brace EF runs from E (3 m up AED) to F (1.5 m up BFC). A 400 N/m load acts horizontally (to the right) on the full height of AED. AED runs continuously through E, and BFC through F. Find the reactions at A and B and the pin forces at C, D, E and F.",
     "fig": fig_portal(),
     "steps": [
        ["Two-force member", "Brace EF is pinned at both ends with no load: its force lies along EF, direction (2, −1.5)/2.5.", ["FM1"]],
        ["Whole frame, ΣM_A = 0", f"400 × 4.5 = 1800 N at 2.25 m: −4050; 500 N at 1 m: −500; By at 2 m:\n2By = 4550 → By = {n(p4_By,0)} N;   ΣFy: Ay = 500 − {n(p4_By,0)} = {n(p4_Ay,0)} N", ["E2", "E1", "RB2"]],
        ["Beam DC", f"Symmetric load: Dy = Cy = {n(p4_Dy,0)} N up on the beam.", ["E1"]],
        ["Post AED, ΣFy", f"{n(p4_Ay,0)} − 250 + Ey = 0 → Ey = {n(p4_Ey,0)} N. Along EF this means compression {n(p4_Fc,0)} N, so Ex = {n(p4_Ex,0)} N.", ["E1", "FM1"]],
        ["Post AED, ΣM_A", f"1800 × 2.25 = 4050 (clockwise: −4050); Ex at 3 m: −3 × ({n(p4_Ex,0)}) = 8100; Dx at 4.5 m: −4.5 Dx\nDx = {n(p4_Dx,0)} N on AED (so −900 N on the beam at D)", ["E2"]],
        ["Post AED, ΣFx and the whole frame", f"Ax + 1800 − 2700 + 900 = 0 → Ax = {n(p4_Ax+0.0,0)} N\nWhole frame ΣFx: 1800 + Ax + Bx = 0 → Bx = {n(p4_Bx,0)} N", ["E1"]],
        ["Beam DC, ΣFx", f"Cx = {n(p4_CxDC,0)} N on the beam (its post receives −900 N)", ["E1", "FM2"]],
        ["Back-substitute: post BFC (not used)", f"At C ({n(-p4_CxDC,0)}, {n(-p4_Cy,0)}), at F ({n(p4_FonB[0],0)}, {n(p4_FonB[1],0)}), at B ({n(p4_Bx,0)}, {n(p4_By,0)}):\nΣFx = 0 ✓, ΣFy = 0 ✓, ΣM_B = 4.5 × 900 − 1.5 × 2700 = 0 ✓", ["E1", "E2"]],
     ],
     "ans": f"A: Ax = 0, Ay = {n(p4_Ay,0)} N (down); B: Bx = {n(p4_Bx,0)} N, By = {n(p4_By,0)} N; C and D: 900 N horizontal, 250 N vertical; E and F: 2700 N horizontal, 2025 N vertical (EF compression {n(p4_Fc,0)} N)",
     "check": "Matches the sheet (By = 2275, Bx = 1800, Ax = 0, Ay = 1775 N) and the solution scan. The sheet does not give the width; the solution scan uses 2 m with 500 N at mid-span. (The scan's last sketch labels B with 2025 N where it means 2275 N.)"},

    {"src": "Practice Q5", "title": "Bolt cutter",
     "text": "Each handle of a bolt cutter is squeezed with 50 N, 20 cm from pin B. The handle ABC is pinned to the jaw at C, 1 cm beyond B. The jaw CDE pivots at D, 3 cm from C, and cuts the bolt at E, 2 cm beyond D. Find (a) the force on the bolt at E and all forces on handle ABC, (b) the mechanical advantage.",
     "fig": fig_cutter(),
     "steps": [
        ["FBDs", "Handle ABC: 50 N at A, pin B (to the other handle), pin C (to the jaw). Jaw CDE: pin C, pin D (to the other jaw), bolt force at E. Forces are vertical, so all x-components are zero.", ["FM2"]],
        ["Handle, ΣM_B = 0", f"−50 × 20 + Cy × 1 = 0 → Cy = {n(p5_Cy,0)} N", ["E2", "FM3"]],
        ["Handle, ΣFy = 0", f"By + 50 + {n(p5_Cy,0)} = 0 → By = {n(p5_By,0)} N", ["E1"]],
        ["Jaw, ΣM_D = 0", f"Cy acts down on the jaw 3 cm from D; E 2 cm on the other side:\n{n(p5_Cy,0)} × 3 − E × 2 = 0 → E = {n(p5_E,0)} N", ["E2", "FM2"]],
        ["(b) Mechanical advantage", f"MA = {n(p5_E,0)} / 50 = {n(p5_MA,0)} (= (20/1) × (3/2): two levers in series)", ["FM3", "P1"]],
        ["Back-substitute (jaw ΣM_C, not used)", f"Jaw ΣFy: D = {n(p5_Cy,0)} + {n(p5_E,0)} = {n(p5_D,0)} N. About C: {n(p5_D,0)} × 3 − {n(p5_E,0)} × 5 = 0 ✓", ["E2"]],
     ],
     "ans": f"E = {n(p5_E,0)} N; handle: 50 N at A, By = {n(p5_By,0)} N, Cy = {n(p5_Cy,0)} N, no x-components; MA = {n(p5_MA,0)}",
     "check": "Matches the sheet's numbers, but the sheet writes Ey = 1500 kN; the unit is N (the solution scan gives 1500 N)."},

    {"src": "Practice Q6", "title": "Toggle can crusher",
     "text": "In a can-crushing toggle, lever EFG pivots at F; P = 100 N acts up at G, 30 cm right of F, and E is 8 cm above F. Horizontal link DE joins E to pin D. From D, link CD runs up-left to a fixed pin C at 78° to the horizontal, and link BD runs down-left at 67° to the horizontal to the piston B, which presses on the can at A. Find the force on the can.",
     "fig": fig_toggle(),
     "steps": [
        ["Two-force members", "DE, CD and BD are all pinned links with no load between their ends: each carries an axial force only.", ["FM1"]],
        ["Lever EFG, ΣM_F = 0", f"100 × 30 − F_DE × 8 = 0 → F_DE = {n(p6_FDE,0)} N (DE pushes D to the left: compression)", ["E2", "FM3"]],
        ["Pin D", f"ΣFx: −{n(p6_FDE,0)} + F_CD cos 78° + F_BD cos 67° = 0\nΣFy: −F_CD sin 78° + F_BD sin 67° = 0\n(CD and BD in compression push D away from C and from B)", ["E1", "R1"]],
        ["Solve", f"F_CD = {n(p6_C,1)} N, F_BD = {n(p6_Bf,1)} N (both compression)", []],
        ["Piston B", f"Vertical push on the can: F = F_BD sin 67° = {n(p6_FA,1)} N", ["E1", "R1"]],
        ["Back-substitute (pin D, x-equation)", f"−375 + {n(p6_C,2)} × {n(cos(78),4)} + {n(p6_Bf,2)} × {n(cos(67),4)} = {n(-375 + p6_C*cos(78) + p6_Bf*cos(67),6)} ✓", ["E1"]],
     ],
     "ans": f"F = {n(p6_FA,1)} N on the can (down)",
     "check": "Matches the sheet's number and the solution scan (588.7 N), but the sheet writes 588.7 kN; the unit is N."},

    {"src": "Practice Q7", "title": "Collar on a smooth rod",
     "text": "Horizontal bar AB (2.5 m) is rigidly attached at A to a collar that slides on a smooth rod inclined at 45°. A 750 N load acts down at the middle of AB. Bar BC, pinned to AB at B, rises at 30° to a wall pin C, 2 m away; a 600 N force acts at the middle of BC at right angles to it (down and to the right). Find the reactions on the collar at A and the pin force at C.",
     "fig": fig_collar(),
     "steps": [
        ["Supports", "A smooth collar fixed to the bar gives a normal force N_A at right angles to the rod (direction (cos 45°, sin 45°)) and a couple M_A; it gives no force along the rod. C is a pin; B is a pin between the bars.", ["RB3"]],
        ["Bar AB", "ΣFx: N_A cos 45° + Bx = 0\nΣFy: N_A sin 45° − 750 + By = 0\nΣM_A: M_A − 750 × 1.25 + 2.5 By = 0", ["E1", "E2"]],
        ["Bar BC, ΣM_C = 0", "BC receives (−Bx, −By) at B, which is (−2 cos 30°, −2 sin 30°) from C; the 600 N gives +600 × 1:\n−2 sin 30° Bx + 2 cos 30° By + 600 = 0", ["E2", "FM2"]],
        ["Solve the three linear equations", f"N_A = {n(p7_N,2)} N, Bx = {n(p7_Bx,2)} N, By = {n(p7_By,2)} N", []],
        ["Couple at A", f"M_A = 937.5 − 2.5 × ({n(p7_By,2)}) = {n(p7_MA,2)} N·m", ["E2"]],
        ["Pin C", f"ΣFx on BC: −Bx + 600 sin 30° + Cx = 0 → Cx = {n(p7_Cx,2)} N (negative: C pulls BC to the left)\nΣFy on BC: −By − 600 cos 30° + Cy = 0 → Cy = {n(p7_Cy,2)} N\n|F_C| = {n(p7_FC,2)} N", ["E1", "R2"]],
        ["Back-substitute (whole system ΣFx)", f"N_A cos 45° + 600 sin 30° + Cx = {n(p7_N*cos(45),2)} + 300 + ({n(p7_Cx,2)}) = {n(p7_N*cos(45) + 300 + p7_Cx,6)} ✓", ["E1"]],
     ],
     "ans": f"N_A = {n(p7_N,1)} N, M_A = {n(p7_MA,1)} N·m; Cx = {n(p7_Cx,1)} N, Cy = {n(p7_Cy,1)} N, |F_C| = {n(p7_FC,1)} N",
     "check": "Matches the sheet (|N_A| = 3668.66 N, |M_A| = 5547.84 N·m, |Cx| = 2894.13 N, |Cy| = 1324.52 N, |F_C| = 3182.82 N)."},

    {"src": "Practice Q8", "title": "Folding table: reactions, top diagrams, leg actions",
     "text": "A folding table top AB is 1.6 m long and carries 300 N/m over its right 1 m (starting 0.6 m from A). Leg ACE runs from A down to the floor at E (under B); leg DCB runs from the floor at D (under A) up to B. The legs cross and are pinned at C, mid-height (0.6 m up). D and E are rollers; the table is 1.2 m high. (a) Find the reactions at D and E and the pin forces at A and C. (b) Draw the SFD and BMD of the top. (c) Find the largest moment and axial forces in the legs.",
     "fig": fig_table() + fig_table_bmd(),
     "steps": [
        ["Whole table", f"Load 300 × 1 = 300 N at 1.1 m from A.\nΣM_D: 1.6 E = 300 × 1.1 → E = {n(t_E,2)} N;  ΣFy: D = {n(t_D,2)} N", ["E2", "E1", "RB2"]],
        ["Top AB", f"Same geometry: Ay = {n(t_Ay,2)} N, By = {n(t_By,2)} N (up on the top). The horizontal pin forces are equal and opposite (Ax + Bx = 0).", ["E1", "E2"]],
        ["Leg ACE, ΣM_C = 0", f"A is (−0.8, 0.6) from C and receives (Ax, −{n(t_Ay,2)}); E is (0.8, −0.6) with (0, {n(t_E,2)}):\n0.8 × {n(t_Ay,2)} − 0.6 Ax + 0.8 × {n(t_E,2)} = 0 → Ax = {n(t_Axleg,0)} N on the leg (to the right; 400 N to the left on the top)", ["E2", "FM2"]],
        ["Leg ACE, forces at C", f"ΣFx: {n(t_Axleg,0)} + Cx = 0 → Cx = {n(t_Cx,0)} N\nΣFy: −{n(t_Ay,2)} + Cy + {n(t_E,2)} = 0 → Cy = {n(t_Cy,1)} N", ["E1"]],
        ["Back-substitute (leg DCB ΣM_C, not used)", f"D: (0, {n(t_D,2)}) at (−0.8, −0.6); B: (−400, −{n(t_E,2)}) at (0.8, 0.6): {n(mom((-0.8,-0.6),(0,t_D)) + mom((0.8,0.6),(-400,-t_E)),6)} ✓", ["E2"]],
        ["(b) Top: SFD and BMD", f"V = {n(t_Ay,2)} N from A to 0.6 m, then falls at 300 N/m to −{n(t_E,2)} N at B; V = 0 at {n(1.6-t_xmax,4)} m from B.\nM = {n(t_Ay*0.6,2)} N·m at 0.6 m; maximum {n(t_Mmax,1)} N·m at x = {n(t_xmax,4)} m. The top also carries 400 N tension.", ["V1"]],
        ["(c) Leg ACE", f"Below C, only E's 206.25 N acts. The leg is at 36.87° to the horizontal, so along the leg: 206.25 × 0.6 = {n(t_NCE,2)} N (compression); across it: 206.25 × 0.8 = {n(t_VCE,0)} N.\nM_C = {n(t_VCE,0)} × 1.0 m = {n(t_MC,0)} N·m (largest moment).\nAbove C, A's force (400, −93.75) gives axial {n(t_NAC,2)} N compression (largest axial force).", ["FM6", "R1"]],
        ["(c) Leg DCB", f"Moment at C = {n(t_MCdcb,0)} N·m; axial {n(t_NDC,2)} N (DC) and {n(t_NCB,2)} N (CB), both compression.", ["FM6"]],
     ],
     "ans": f"D = {n(t_D,2)} N, E = {n(t_E,2)} N; A: {n(abs(t_Axleg),0)} N horizontal, {n(t_Ay,2)} N vertical; C: {n(abs(t_Cx),0)} N, {n(abs(t_Cy),1)} N. Top: M_max = {n(t_Mmax,1)} N·m. Leg ACE: M_max = {n(t_MC,0)} N·m at C; axial N_AC = {n(t_NAC,2)} N, N_CE = {n(t_NCE,2)} N (both compression).",
     "check": f"Reactions, pin forces and M_max = 165 match. Differences: the sheet prints the moment as 165 kNm (it is 165 N·m) and the largest axial force in ACE as 155 N; the solution scan gives 165 N, but 165 N is the shear across the leg below C (206.25 cos 36.87°), and the axial component there is {n(t_NCE,2)} N. Above C the axial force is {n(t_NAC,2)} N, the largest in ACE. The scan also writes Cy = 112.25 N in one line (112.5 N elsewhere)."},

    {"src": "Practice Q9", "title": "Toggle clamp",
     "text": "A clamp's top jaw presses the wood block 4 cm left of pin A; the handle pin B is 2 cm right of A. The handle runs straight down from B; link CD joins C (1.25 cm below B) to D on the frame, going 2 cm across and 5 cm down. The 50 N grip forces act 11.25 cm below B (5 cm below D). Find the compressive force F on the clamp and the mechanical advantage.",
     "fig": fig_clamp(),
     "steps": [
        ["Two-force member", f"CD is a link: its force acts along CD at θ = tan⁻¹(5/2) = {n(c_th,4)}° to the horizontal.", ["FM1"]],
        ["Handle, ΣM_B = 0", f"Horizontal part of the link force at 1.25 cm below B, 50 N at 11.25 cm below B:\nF_CD cos θ × 1.25 − 50 × 11.25 = 0 → F_CD = {n(c_FCD,3)} N", ["E2", "R1"]],
        ["Handle, ΣF = 0", f"Bx = 50 − F_CD cos θ = {n(c_Bx,0)} N;  By = −F_CD sin θ = {n(c_By,0)} N (on the handle)", ["E1"]],
        ["Top jaw, ΣM_A = 0", f"The handle pushes the jaw at B with ({n(-c_Bx,0)}, {n(-c_By,0)}) N, 2 cm right of A; the block pushes up 4 cm left of A:\n−4F + 2 × {n(-c_By,0)} = 0 → F = {n(c_F,1)} N", ["E2", "FM2"]],
        ["Mechanical advantage", f"MA = {n(c_F,1)} / 50 = {n(c_MA,2)}", ["P1"]],
        ["Back-substitute (handle ΣM_C, not used)", f"B force at 1.25 cm above C: −1.25 × ({n(c_Bx,0)}) = 500; 50 N at 10 cm below C: −500. Sum 0 ✓", ["E2"]],
     ],
     "ans": f"F = {n(c_F,1)} N, MA = {n(c_MA,2)}",
     "check": "Matches the sheet and the solution scan."},

    {"src": "Practice Q10", "title": "Pallet puller",
     "text": "A pallet puller is pulled with P = 2.1 kN at A. Chains AB and AC run to B and C, 300 mm back from A and 160 mm either side of the centre line. Scissor members F–D–B and E–D–C cross at pin D on the centre line, 150 mm behind B and C; their other ends E and F are 75 mm further back and 80 mm either side of the line. Tongs H–G–F and I–G–E cross at pin G on the centre line, 150 mm behind D; jaws H and I are 150 mm behind G and 20 mm either side of the line (40 mm apart). Find (a) the vertical force on pin G and (b) the force on tong HGF at H.",
     "fig": fig_pallet(),
     "steps": [
        ["Two-force members and symmetry", "The chains are two-force members (tension). The linkage is symmetric about the centre line, so the pins on that line (D and G) can only carry vertical forces between the two halves.", ["FM1", "FM2"]],
        ["Joint A", f"θ = tan⁻¹(160/300) = {n(pp_th,4)}°.  ΣFx: 2T cos θ = 2.1 → T = {n(pp_T,2)} kN\nChain pull on B: ({n(pp_Bf[0],2)}, {n(pp_Bf[1],2)}) kN", ["E1", "R1"]],
        ["Member FDB", f"F is 80 mm below and 75 mm behind D (on line DB). ΣFx: Fx = {n(pp_Fx,2)} kN\nΣM_D: B (150, 160): 150(−0.56) − 160(1.05) = −252; F (−75, −80): −75Fy − 84\n→ Fy = {n(pp_Fy,2)} kN on FDB", ["E1", "E2"]],
        ["Tong HGF", f"At F it receives ({n(pp_Ft[0],2)}, {n(pp_Ft[1],2)}) kN. ΣFx: Hx = {n(pp_Hx,2)} kN\nΣM_G: F (75, −80): 75 × 4.48 + 80 × 1.05 = 420; H (−150, 20): −150Hy + 20 × 1.05\n→ Hy = 441/150 = {n(pp_Hy,2)} kN", ["E1", "E2", "FM2"]],
        ["(a) Pin G", f"ΣFy on the tong: {n(pp_Hy,2)} + {n(pp_Ft[1],2)} + Gy = 0 → Gy = {n(pp_Gy,2)} kN, magnitude {n(abs(pp_Gy),2)} kN", ["E1"]],
        ["(b) Force at H", f"{n(abs(pp_Hx),2)} kN horizontal and {n(pp_Hy,2)} kN vertical; resultant {n(pp_H,2)} kN at {n(pp_Hang,1)}° to the horizontal", ["R2", "R3"]],
        ["Back-substitute (tong ΣM_H, not used)", f"G and F forces about H: {n(mom(rel(pp['G'],pp['H']),(0,pp_Gy)) + mom(rel(pp['Fp'],pp['H']),pp_Ft),6)} ✓", ["E2"]],
     ],
     "ans": f"(a) |Gy| = {n(abs(pp_Gy),2)} kN; (b) at H: {n(abs(pp_Hx),2)} kN horizontal and {n(pp_Hy,2)} kN vertical (resultant {n(pp_H,2)} kN at {n(pp_Hang,1)}°)",
     "check": "Matches the sheet and the solution scan (Gy = 7.42 kN; H = 1.05 kN and 2.94 kN, 3.12 kN at 70.3°). The positions of E and F (80 mm off the line) follow from D–B by similar triangles, as in the scan."},
]
