"""Week 6: Materials processing."""
from common import *

SL = "W6 Pre-Workshop slides, Week 6 Online Lecture Slides"

F = [
    ["PR1", "Constant volume in plastic deformation", "A₀L₀ = A_f L_f   →   A_f / A₀ = L₀ / L_f",
     "W6 Practice questions, Q1 (constant-volume assumption); W6 Workshop Q5(a)", 6],
]

LEAD = ("Week 6 is mostly concept work: polymers, 3D printing versus moulding, work hardening and annealing. "
        "Concept answers cite the pre-workshop slide that supports each point. Graph readings are estimates.")

# ---------------------------------------------------------------- numbers
# Workshop Q1: PLA rod 1000 × 20 × 20 mm, ΔT = 180 °C
w1_V0 = 100 * 2 * 2                      # cm³
w1_eps = 60e-6 * (200 - 20)
w1_V = w1_V0 * (1 + w1_eps) ** 3

# Workshop Q2: 3D printing vs injection moulding
w2_cost_N = 20000 / (30 - 0.10)          # cheaper when N exceeds this
w2_cost_min = math.floor(w2_cost_N) + 1
w2_print_per_day = 16 / 2
w2_im_per_day = 50 * 60 * 16
w2_time_N = 60 / (1 / w2_print_per_day - 1 / w2_im_per_day)
w2_time_min = math.floor(w2_time_N) + 1
w2_both = max(w2_cost_min, w2_time_min)

# Workshop Q4: equal %CW
w4_cw = 1 - (12 / 15) ** 2
w4_r2 = 11 * sqrt(1 - w4_cw)

# Workshop Q5: 1 m → 1.3 m
w5_ratio = 1 / 1.3
w5_dA = (1 - w5_ratio) * 100
w5_sy0, w5_sy1 = 450.0, 755.0            # graph readings (MPa), 0 % and ≈23 % CW
w5_d0, w5_d1 = 25.0, 13.0                # ductility readings (%EL)
w5_force = w5_sy1 * w5_ratio / w5_sy0 * 100

# Practice Q1
p1a = 1 / (1 - 0.20) - 1
p1c_cw = (1 - 1 / 1.1) * 100
p1c_sheet = (1 - 1.1 * 0.8) * 100


def check():
    same(w1_V, 400 * 1.0108 ** 3, rel=1e-9, what="W6 WQ1 volume")
    assert w2_cost_min == 669 and w2_time_min == 481 and w2_both == 669
    same(w4_cw, 0.36, what="W6 WQ4 CW")
    same(w4_r2, 8.8, what="W6 WQ4 r2")
    same(w5_dA, 23.077, rel=1e-4, what="W6 WQ5 area")
    same(p1a, 0.25, what="W6 PQ1a sheet 0.25")
    same(p1c_cw, 9.091, rel=1e-3, what="W6 PQ1c")
    same(p1c_sheet, 12.0, what="sheet's 12 %")
    # substitute back: constant volume holds
    assert abs(1.0 * 1.0 - 1.3 * w5_ratio) < 1e-12
    assert abs(15 ** 2 * (1 - w4_cw) - 12 ** 2) < 1e-9


# ---------------------------------------------------------------- figures
def fig_modulus():
    """Qualitative log E against temperature for the five polymer types (Practice Q2)."""
    W, H = 340, 230
    x0, x1, y0, y1 = 40, 320, 20, 200
    X = lambda t: x0 + t * (x1 - x0)          # t in 0..1 (temperature)
    Y = lambda e: y1 - e * (y1 - y0)          # e in 0..1 (log E)
    curves = {
        "a": [(0, .9), (.35, .88), (.45, .35), (.6, .28), (.75, .05)],
        "b": [(0, .9), (.25, .88), (.33, .3), (.95, .27)],
        "c": [(0, .93), (.55, .9), (.68, .65), (.95, .62)],
        "d": [(0, .9), (.35, .87), (.45, .5), (.7, .47), (.78, .05)],
        "e": [(0, .92), (.35, .9), (.45, .75), (.7, .72), (.78, .05)],
    }
    lab = {"a": (.78, .09), "b": (.95, .33), "c": (.95, .68), "d": (.66, .53), "e": (.6, .78)}
    o = [f'<line class="sup" x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}"/>',
         f'<line class="sup" x1="{x0}" y1="{y1}" x2="{x0}" y2="{y0}"/>',
         f'<text x="{(x0+x1)/2}" y="{H-8}" text-anchor="middle">temperature →</text>',
         f'<text x="14" y="{(y0+y1)/2}" text-anchor="middle" transform="rotate(-90 14 {(y0+y1)/2})">log E →</text>',
         f'<line class="aux" x1="{X(.4)}" y1="{y0}" x2="{X(.4)}" y2="{y1}"/>',
         f'<text x="{X(.4)+4}" y="{y0+10}" text-anchor="start">Tg</text>',
         f'<line class="aux" x1="{X(.74)}" y1="{y0}" x2="{X(.74)}" y2="{y1}"/>',
         f'<text x="{X(.74)+4}" y="{y0+10}" text-anchor="start">Tm</text>']
    for k, pts in curves.items():
        cls = "mem" if k in "ace" else "load"
        o.append(f'<polyline class="{cls}" fill="none" points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)}"/>')
        a, b = lab[k]
        o.append(f'<text x="{X(a)+6:.1f}" y="{Y(b)-4:.1f}" text-anchor="start">{k}</text>')
    return (f'<figure><svg viewBox="0 0 {W} {H}" role="img" aria-label="Sketch of log E against temperature for five polymers">'
            + "".join(o) + "</svg><figcaption>Qualitative sketch (no scale). a amorphous thermoplastic, b lightly crosslinked elastomer, "
            "c highly crosslinked network, d semicrystalline (little crystal), e semicrystalline (much crystal). Tg and Tm are drawn at one "
            "position for all curves only for clarity; real values differ by polymer.</figcaption></figure>")


# ---------------------------------------------------------------- questions
Q = [
    {"src": "Workshop Q1", "title": "Volume of a heated PLA rod",
     "text": "A PLA rod measuring 100 cm × 2 cm × 2 cm is heated from 20 °C to 200 °C. It does not melt but expands with a linear thermal expansion coefficient of 60 × 10⁻⁶ °C⁻¹. Find the final volume.",
     "steps": [
        ["Objective and assumptions", "Final volume after heating. Assume the expansion is the same in every direction (isotropic) and that α stays constant over the range.", []],
        ["Initial volume", f"V₀ = 100 × 2 × 2 = {n(w1_V0,0)} cm³", []],
        ["Thermal strain", f"ε = α ΔT = 60 × 10⁻⁶ × (200 − 20) = {n(w1_eps,4)}", ["H1"]],
        ["Each dimension grows by (1 + ε)", f"L = 100 × {n(1+w1_eps,4)} = {n(100*(1+w1_eps),2)} cm,   each side 2 × {n(1+w1_eps,4)} = {n(2*(1+w1_eps),4)} cm", ["H1"]],
        ["Final volume", f"V = V₀ (1 + ε)³ = {n(w1_V0,0)} × {n((1+w1_eps)**3,5)} = {n(w1_V,2)} cm³", []],
        ["Sanity check", f"Volume strain ≈ 3ε = {n(3*w1_eps*100,2)} %, and {n(w1_V0,0)} × 1.0324 ≈ {n(w1_V0*(1+3*w1_eps),1)} cm³, close to the exact value. A polymer's α is large, so a few per cent is expected.", []],
     ],
     "ans": f"V ≈ {n(w1_V,1)} cm³ (up from 400 cm³, about 3.2 %)",
     "check": "No printed answer in the unit files (Flux poll question); computed here only."},

    {"src": "Workshop Q2", "title": "When does injection moulding beat 3D printing?",
     "text": "3D printing costs $30 per piece and takes 2 hours per piece. Injection moulding costs 10c per piece at 50 pieces per minute, but a new mould costs $20 000 and takes 60 days to make. Both suppliers run 16 hours a day. Roughly how many pieces must be ordered for injection moulding to be both cheaper and faster?",
     "steps": [
        ["Objective and assumptions", "Smallest order N for which moulding wins on cost and on time. Assume one printer, production starts at day 0 for printing and after the 60-day mould lead time for moulding.", []],
        ["Cost condition", f"Printing: 30N.   Moulding: 20 000 + 0.10N\n30N > 20 000 + 0.10N   →   N > 20 000 / 29.9 = {n(w2_cost_N,1)}\nSo N ≥ {w2_cost_min}", []],
        ["Production rates", f"Printing: 16 h / 2 h = {n(w2_print_per_day,0)} pieces per day\nMoulding: 50 × 60 × 16 = {n(w2_im_per_day,0)} pieces per day", []],
        ["Time condition", f"Printing time N/8 days; moulding time 60 + N/48 000 days\nN/8 > 60 + N/48 000   →   N > {n(w2_time_N,1)}\nSo N ≥ {w2_time_min}", []],
        ["Both conditions", f"Need N ≥ {w2_cost_min} (cost governs; above {w2_time_min} moulding is already faster).", []],
        ["Link to the lecture", "This is the crossover on the cost-per-piece chart: additive manufacturing suits small runs and prototypes; formative processes such as moulding win at large quantities.", [], f"{SL}, slide 'Classes of Manufacturing'"],
     ],
     "ans": f"About {w2_both} pieces or more (≈ 670)",
     "check": "No printed answer in the unit files (Flux poll question); computed here only. A different assumption (for example several printers) changes the time condition but not the cost condition."},

    {"src": "Workshop Q3", "title": "What annealing does",
     "text": "Annealing is a common heat treatment for metals. Is it done above or below the melting temperature? Does it increase or reduce the number of dislocations? What other effects does it have?",
     "steps": [
        ["Temperature", "Annealing heats the metal well below its melting temperature: hot enough for atoms to diffuse, not hot enough to melt.", [], f"{SL}, slide 'Reversing Work Hardening - Annealing'"],
        ["Dislocations", "Atoms diffuse towards the regions of internal stress around dislocations; dislocations annihilate, so the dislocation density goes down.", [], f"{SL}, slide 'Reversing Work Hardening - Annealing'"],
        ["Strength and ductility", "Fewer dislocations can move freely, so the yield stress falls and ductility rises: annealing reverses work hardening.", [], f"{SL}, slide 'Dislocation movement'"],
        ["Why it is useful", "It recovers the ductility of a metal that has been shaped by cold work, so it can be formed further without cracking.", [], f"{SL}, slide 'Reversing Work Hardening - Annealing'"],
     ],
     "ans": "Below the melting temperature; it reduces the dislocation density, which lowers yield strength and hardness and restores ductility (reverses work hardening).",
     "check": "Model answer from the lecture slides; the unit files have no written solution for this Flux question."},

    {"src": "Workshop Q4", "title": "Matching cold work in two cylinders",
     "text": "Two cylindrical alloy bars are cold worked by reducing their cross-sections and must end with the same yield strength (the same %CW). Cylinder 1 goes from radius 15 mm to 12 mm. Cylinder 2 starts at radius 11 mm. Find its final radius.",
     "steps": [
        ["Objective and assumptions", "Same yield strength means the same %CW (same alloy, same starting state).", []],
        ["Cold work of cylinder 1", f"%CW = (A₀ − A_f)/A₀ = 1 − (r_f/r₀)² = 1 − (12/15)² = {n(w4_cw,2)} = {n(w4_cw*100,0)} %", ["H2"]],
        ["Set cylinder 2 equal", f"1 − (r_f/11)² = {n(w4_cw,2)}   →   r_f = 11 × √{n(1-w4_cw,2)} = 11 × 0.8", ["H2"]],
        ["Solve", f"r_f = {n(w4_r2,1)} mm", []],
        ["Sanity check", "Both bars keep the same radius ratio (0.8), so the area ratio and %CW match.", []],
     ],
     "ans": f"r_f = {n(w4_r2,1)} mm (both at 36 % CW)",
     "check": "No printed answer in the unit files (Flux poll question); computed here only."},

    {"src": "Workshop Q5", "title": "Stretching annealed 1040 steel by 30 %",
     "text": "A 1040 steel sample with 0 % cold work is plastically stretched from 1 m to 1.3 m. Using %CW = (A₀ − A_d)/A₀ × 100 % and the work-hardening charts for 1040 steel (yield strength and ductility against %CW):\n(a) predict the change in area, assuming constant volume;\n(b) predict the change in yield stress and ductility;\n(c) predict the force needed to make the steel yield again, as a percentage of the original yield force.",
     "steps": [
        ["Assumptions", "Volume stays constant during plastic deformation; the charts are read by eye, so values are approximate.", ["PR1"]],
        ["(a) Area ratio", f"A₀L₀ = A_d L_d   →   A_d/A₀ = 1/1.3 = {n(w5_ratio,4)}", ["PR1"]],
        ["(a) Change in area", f"ΔA = (1 − {n(w5_ratio,4)}) × 100 = {n(w5_dA,1)} % decrease, so %CW = {n(w5_dA,1)} %", ["H2"]],
        ["(b) Read the charts at 0 % and ≈ 23 %", f"Yield strength: about {n(w5_sy0,0)} MPa → about {n(w5_sy1,0)} MPa\nDuctility: about {n(w5_d0,0)} %EL → about {n(w5_d1,0)} %EL", []],
        ["(c) Yield force before and after", f"F = σ_y A\nF_new / F_old = (σ_y,new × A_d) / (σ_y,old × A₀) = ({n(w5_sy1,0)} × {n(w5_ratio,3)}) / {n(w5_sy0,0)} = {n(w5_force/100,2)}", ["M1"]],
        ["Interpretation", "The stress to yield rises by about 70 %, but the bar is thinner, so the force rises by only about 30 %. Ductility roughly halves: the bar is stronger but more brittle.", [], f"{SL}, slide 'Plastic Deformation and Work Hardening'"],
     ],
     "ans": f"(a) area down {n(w5_dA,1)} % (%CW ≈ 23 %); (b) σ_y ≈ 450 → 755 MPa, ductility ≈ 25 → 13 %EL; (c) about {n(w5_force,0)} % of the original yield force",
     "check": "No printed answer in the unit files. Part (a) is exact; (b) and (c) depend on reading the charts, so expect ±5 % differences."},

    {"src": "Workshop Q6", "title": "Recycling epoxy and PET",
     "text": "Can an epoxy resin adhesive be ground up and reused? Can PET (polyethylene terephthalate) bottles? Explain why or why not.",
     "steps": [
        ["Classify the polymers", "Epoxy is a thermoset (crosslinked network). PET is a thermoplastic (linear chains).", [], f"{SL}, slide 'Polymers'"],
        ["Epoxy", "Heating a thermoset does not soften it: the covalent crosslinks hold, so it decomposes instead of melting. Ground epoxy cannot be remelted and reshaped; at most it can be used as a filler.", [], f"{SL}, slide 'Thermoplastic vs. Thermoset'"],
        ["PET", "In a thermoplastic the chains are held together by secondary bonds, which break reversibly on heating. Ground PET can be melted and moulded again, so it is recyclable.", [], f"{SL}, slide 'Thermoplastic vs. Thermoset'"],
        ["Limit on PET reuse", "Each reprocessing cycle can shorten the chains (lower molecular weight), which lowers strength, so recycled PET is often blended or down-cycled.", [], f"{SL}, slide 'Molecular Weight (MW) Polymers'"],
     ],
     "ans": "Epoxy: no, it is a crosslinked thermoset that decomposes rather than melts. PET: yes, it is a thermoplastic that can be remelted and reshaped (with some loss of properties).",
     "check": "Model answer from the lecture slides; the unit files have no written solution for this Flux question."},

    {"src": "Workshop Q7", "title": "PMMA stress–strain curves at 20 °C and 60 °C",
     "text": "A plot (Callister) shows stress–strain curves for acrylic (PMMA) at 4, 20, 30, 40, 50 and 60 °C. Estimate Young's modulus, tensile strength and elongation at break at 20 °C and 60 °C. Explain the changes. Would a metal or ceramic change as much? Challenge: why is there a long plateau after yield at 60 °C?",
     "steps": [
        ["Read 20 °C", "The curve is steep and nearly straight to fracture at about 52 MPa and strain ≈ 0.035.\nE ≈ initial slope ≈ 2–3 GPa;  tensile strength ≈ 52 MPa;  elongation ≈ 3–4 %", ["M3"]],
        ["Read 60 °C", "The curve rises to a peak of about 20 MPa at strain ≈ 0.05, then flattens near 14 MPa and runs off the chart to strain 1.30.\nE ≈ 0.5–1 GPa;  tensile strength ≈ 20 MPa;  elongation ≈ 130 %", ["M3"]],
        ["Why", "PMMA's chains are held together by secondary bonds. Heating towards the glass transition gives the chains enough energy to slide past each other, so stiffness and strength fall and ductility rises sharply.", [], f"{SL}, slide 'Polymers' (secondary bonding between chains)"],
        ["Metals and ceramics", "No. Their stiffness comes from strong metallic, ionic or covalent bonds that are hardly affected 40 °C above room temperature.", [], "ENG1011 Workshop 6 slides, 'Which bonds control properties in a thermoplastic?' (bond type and modulus table)"],
        ["Challenge: the plateau", "After yield the chains straighten and slide, a neck forms and travels along the specimen at roughly constant stress (cold drawing) until the chains are aligned.", [], f"{SL}, slide 'Molecular Weight (MW) Polymers' (chain entanglement); standard result, not on the formula sheet"],
     ],
     "ans": "20 °C: E ≈ 2–3 GPa, TS ≈ 52 MPa, elongation ≈ 3–4 %. 60 °C: E ≈ 0.5–1 GPa, TS ≈ 20 MPa, elongation ≈ 130 %. Secondary bonds weaken with temperature; metals and ceramics change far less.",
     "check": "No printed answer in the unit files; values are graph readings and will vary slightly between readers."},

    {"src": "Practice Q1", "title": "Cold work, strain and yield strength of mild steel",
     "text": "%CW = (A₀ − A_f)/A₀ × 100 %, and volume is constant (L₀A₀ = L_fA_f). Charts give yield strength and ductility of mild steel against %CW.\n(a) For 20 % CW, find the equivalent strain.\n(b) Read the yield strength and ductility at 20 % CW.\n(c) Annealed mild steel (0 % CW), 1 m long, is stretched by 10 cm at room temperature. Estimate its new yield strength.",
     "steps": [
        ["(a) Area ratio", "0.20 = 1 − A_f/A₀   →   A_f/A₀ = 0.8", ["H2"]],
        ["(a) Strain", f"L_f/L₀ = A₀/A_f = 1/0.8 = 1.25\nε = L_f/L₀ − 1 = {n(p1a,2)}", ["PR1", "M2"]],
        ["(b) Chart reading at 20 % CW", "Yield strength ≈ 750 MPa; ductility ≈ 12 %", []],
        ["(c) Cold work from the stretch", f"L_f/L₀ = 1.1   →   A_f/A₀ = 1/1.1 = {n(1/1.1,4)}\n%CW = (1 − 1/1.1) × 100 = {n(p1c_cw,1)} %", ["PR1", "H2"]],
        ["(c) Chart reading", "At about 9 % CW the yield-strength curve is still rising steeply: σ_y ≈ 650 MPa.", []],
     ],
     "ans": f"(a) ε = {n(p1a,2)}; (b) σ_y ≈ 750 MPa, ductility ≈ 12 %; (c) %CW ≈ {n(p1c_cw,1)} %, σ_y ≈ 650 MPa",
     "check": f"(a), (b) and the final (c) value match the sheet (≈ 650 MPa). The solution's (c) working gets 12 % CW from 1 − 1.1 × 0.8, reusing the 0.8 from part (a); with constant volume A_f/A₀ = 1/1.1, so %CW = {n(p1c_cw,1)} %. Both read about 650 MPa on the steep part of the chart."},

    {"src": "Practice Q2", "title": "Sketching E against temperature for polymers",
     "text": "Sketch Young's modulus against temperature (no values needed) for: (a) an amorphous thermoplastic, (b) a lightly crosslinked amorphous elastomer, (c) a highly crosslinked amorphous polymer, (d) a semicrystalline polymer with little crystalline phase, (e) a semicrystalline polymer with much crystalline phase. Mark the expected service temperatures.",
     "fig": fig_modulus(),
     "steps": [
        ["Key temperatures", "Tg: reversible transition in the amorphous phase (glassy → rubbery). Tm: melting of the crystalline phase.", [], "W6 Practice questions sheet, Key points (Tg and Tm definitions)"],
        ["(a) Amorphous thermoplastic", "Glassy plateau, a large drop at Tg, a short rubbery region, then flow. Service: below Tg (rigid use).", [], f"{SL}, slide 'Thermoplastic vs. Thermoset'"],
        ["(b) Light crosslinks (elastomer)", "Drop at Tg, then a stable rubbery plateau: crosslinks stop flow. Service: above Tg (rubbery use).", [], f"{SL}, slide 'Polymers' (crosslinked structure)"],
        ["(c) Heavy crosslinks (network)", "Only a small drop at Tg; modulus stays high until the polymer decomposes. Service: wide range below decomposition.", [], f"{SL}, slide 'Thermoplastic vs. Thermoset'"],
        ["(d), (e) Semicrystalline", "A drop at Tg sized by the amorphous fraction (large for d, small for e), a plateau held up by the crystals, then a steep fall at Tm. Service: between Tg and Tm, and more crystalline means a higher plateau.", [], "W6 Practice questions sheet, Key points (Tg and Tm definitions)"],
     ],
     "ans": "See the sketch: (a) falls at Tg then flows; (b) falls at Tg to a rubbery plateau; (c) barely falls; (d) and (e) fall partly at Tg and fully at Tm, (e) holding a higher plateau.",
     "check": "The unit's solution page for this question is a sketch image; the shapes here follow the same idea. Exact curve heights are qualitative."},

    {"src": "Practice Q3", "title": "Why FDM parts are anisotropic",
     "text": "Why are the mechanical properties of FDM 3D-printed polymers anisotropic? For a part loaded along its printed strands and one loaded across them (layers stacked in the load direction), which should have the higher tensile strength, and how will each fail?",
     "steps": [
        ["Structure", "FDM lays down extruded strands; they bond to neighbours only through inter-strand regions, which are weaker than the strands. The part behaves like a fibre composite.", [], f"{SL}, slide 'FDM Structures are Anisotropic'"],
        ["Load along the strands", "Strands and bond regions stretch together (iso-strain), so the strong strands carry most of the load: higher tensile strength.", [], f"{SL}, slide 'FDM Structures are Anisotropic'"],
        ["Load across the strands", "Strands and bond regions carry the same stress (iso-stress), so the weak bonds govern: lower strength.", [], f"{SL}, slide 'FDM Structures are Anisotropic'"],
        ["Failure", "Across: delamination between layers, and the part fails suddenly. Along: some delamination, but the strands keep carrying load until they fracture.", [], f"{SL}, slide 'FDM Structures are Anisotropic'"],
     ],
     "ans": "Weak inter-strand bonding makes properties depend on direction. Loading along the strands gives higher strength (iso-strain); loading across fails by delamination at lower load (iso-stress).",
     "check": "Matches the sheet's solution (composite analogy, iso-strain versus iso-stress, delamination then strand fracture)."},
]
