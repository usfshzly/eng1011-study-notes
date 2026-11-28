"""Week introductions and explanations, written in my own words from the pre-workshop slides.

NOTES[week] = {
  "intro":    paragraph text,
  "outcomes": list of short goals,
  "sections": [(heading, text, [formula IDs], cite), ...],
}
Text markup (rendered by md() in layout.py):
  a line starting "- " is a list item, a line starting "> " is a formula line, other lines are paragraphs.
Every cite names the pre-workshop slide file the section is based on.
"""

W1 = "W1 Pre-workshop slides"
W2 = "W2 Pre-workshop video slides"
W3 = "W3 Pre-workshop slides"
W4 = "W4 Pre-workshop slides"
W5 = "W5 Pre-workshop slides"
W6 = "W6 Pre-workshop slides, Week 6 Online Lecture Slides"
W7 = "Week 7 pre-workshop slides"
W8 = "W8 Pre-workshop slides"
W9 = "W9 Pre-workshop slides"
W10 = "W10 Pre-workshop video slides"
W11 = "Week 11 Pre-workshop slides"

NOTES = {
1: {
"intro": "Week 1 sets up the toolkit for the whole statics half of the unit. Before you can analyse anything you need consistent units, a way to add forces that point in different directions, a clean picture of what acts on the body (the free-body diagram), and the condition that a body at rest has no net force. Everything from springs to trusses to frames reuses these four ideas.",
"outcomes": [
  "Check an equation for dimensional homogeneity and convert between units.",
  "Find the resultant of several forces, either with the cosine and sine rules or by adding components.",
  "Draw a free-body diagram for a chosen system.",
  "Apply ΣFx = 0 and ΣFy = 0 to a particle and solve for unknown forces.",
],
"sections": [
("Units, dimensions and precision",
"Every physical quantity is built from the base dimensions mass M, length L and time T (plus a few others). Derived units such as the newton are products and quotients of these: a newton is kg·m/s², so its dimensions are ML/T².\nA valid physical equation is dimensionally homogeneous: every term that is added, and both sides of the equals sign, must have the same dimensions. Checking this is a quick way to catch a wrong formula, and it also lets you find the units of an unknown constant.\nTo convert units, multiply by fractions equal to one (for example 1 km / 1000 m) so the unwanted units cancel.\nAnswer in the form the question asks for (units, decimal places, nearest degree). Otherwise, keep only the significant figures the data justifies.",
["D1", "D2"], W1 + ": 1.2 SI units and dimensions; 1.2B Significant figures"),
("Resultant forces",
"Force is a vector: it has a magnitude and a direction. The resultant is the single force that has the same effect as all the forces together.\nThere are two ways to find it:\n- Graphically: place the vectors tip to tail to form a triangle and solve it with the cosine rule (for the magnitude) and the sine rule (for the angle).\n- By components: split every force into x and y parts, add the parts, then recombine them.\n> Fx = F cos θ,  Fy = F sin θ\n> FR = √((ΣFx)² + (ΣFy)²),  tan θ = ΣFy / ΣFx\nThe component method scales to any number of forces, so it is the one to default to. Use the signs of ΣFx and ΣFy to pick the correct quadrant for the angle.",
["T1", "T2", "R1", "R2", "R3"], W1 + ": 1.3 Resultant forces"),
("Free-body diagrams",
"A free-body diagram (FBD) isolates the part of the system you care about and shows every external force acting on it. The procedure is:\n- Choose the system and draw an imaginary boundary around it.\n- Sketch the isolated body.\n- Add every force that crosses the boundary: weight, tensions, contact and support forces, friction.\n- Set up x and y axes.\nYou can draw an FBD of any part of a system. If the whole system is in equilibrium, every part of it is too. Choose the part that exposes the force you want without bringing in too many unknowns.",
[], W1 + ": 1.4 Free-body diagrams"),
("Equilibrium of a particle",
"A particle has mass but no size that matters: all the forces on it pass through one point (they are concurrent). By Newton's first law, a particle at rest or moving at constant velocity has zero net force.\n> ΣFx = 0,  ΣFy = 0\nThis gives two equations, so a particle problem can have at most two unknowns. Assume each cable is in tension (pulling away from the particle). A negative answer means the force acts the other way.",
["E1", "W1"], W1 + ": 1.5 Equilibrium of a particle"),
("A procedure for every problem",
"The unit uses the same problem-solving loop throughout:\n- State the objective and the constraints.\n- Set the system boundary and the assumptions (particle, weightless cables, uniform tension).\n- Build the model (FBDs plus equations).\n- Solve.\n- Check that the behaviour makes sense (signs, sizes).\n- Compare the result with the objective, then communicate it.\nThe crate example in the slides uses this loop to decide whether cables rated at 600 N can hold a 550 N crate.",
[], W1 + ": 1.6 Problem-solving procedure; 1.7 Problem-solving example"),
],
},

2: {
"intro": "Week 2 applies particle equilibrium to two common devices. Springs add one new relationship (force is proportional to stretch), so a spring connects the geometry of a system to the forces in it. Pulleys show how one cable with the same tension everywhere can multiply a force, at the cost of pulling more cable.",
"outcomes": [
  "Use Hooke's law to link a spring's force, stiffness and deformation.",
  "Combine springs in series and in parallel into one equivalent stiffness.",
  "Draw FBDs of pulleys and loads and find cable tensions.",
  "Work out the mechanical advantage and the cable travel of a pulley system.",
],
"sections": [
("Hooke's law",
"In its elastic range a linear spring stretches or compresses in proportion to the force on it:\n> F = kx\nHere k is the stiffness (N/m) and x is the change in length from the unstretched length, not the total length. The spring's material and shape set k, which you can measure as the slope of a force–deformation graph.\nIn geometry problems, first find the stretched length from the diagram, then subtract the unstretched length to get x.",
["S1", "S4"], W2 + ": 2.1 Springs; 2.2 Spring system example"),
("Springs in series and in parallel",
"- In series (end to end), every spring carries the same force and the deformations add, so the system is softer than any one spring:\n> 1/k_eq = 1/k₁ + 1/k₂ + …\n- In parallel (side by side, sharing one displacement), every spring has the same deformation and the forces add, so the system is stiffer:\n> k_eq = k₁ + k₂ + …\nOnce you have k_eq, treat the group as a single spring.",
["S2", "S3"], W2 + ": 2.1 Springs"),
("Pulleys and mechanical advantage",
"The usual assumptions are that cables carry only tension, have no weight and do not stretch, and that pulleys are weightless and frictionless. Then one continuous cable has the same tension T everywhere along it.\nTo solve a pulley system, draw an FBD of each moving pulley or of the load and count the cable segments pulling on it. A load held by n segments of one cable needs T = W/n.\nMechanical advantage compares the output force with the input force. Work is conserved, so a gain in force costs an equal factor in distance:\n> MA = F_out / F_in = d_in / d_out",
["P1", "P2"], W2 + ": 2.3 Pulleys; 2.4 Pulley system example"),
],
},

3: {
"intro": "From Week 3 bodies have size, so where a force acts matters as well as how big it is. A force away from a point makes the body turn about that point, which gives one more equilibrium equation. This week introduces moments, the idealised loads and supports used to model real structures, and the three equations that keep a rigid body still.",
"outcomes": [
  "Calculate the moment of a force and the resultant moment about a point.",
  "Replace a distributed load with an equivalent point force at the right position.",
  "Replace fixed, pinned and roller supports with their reactions in an FBD.",
  "Solve a rigid body with ΣFx = 0, ΣFy = 0 and ΣM = 0.",
],
"sections": [
("Moment of a force",
"A force tends to rotate a body about any point that is not on its line of action. The size of this turning effect is the force times the perpendicular distance from the point to the line of action (the moment arm):\n> M_O = F d\nThe convention is counter-clockwise positive and clockwise negative. To get the resultant moment, add each force's moment with its sign.\nFor an angled force it is often easier to split it into components and add the moment of each component.",
["RB1"], W3 + ": 3.1 Moments"),
("Idealised loads",
"External loads are modelled in three ways:\n- concentrated (point) forces in N,\n- distributed loads in N/m,\n- applied moments (couples) in N·m.\nFor equilibrium, a distributed load can be replaced by one equivalent force equal to the area under the load diagram, acting at the centroid of that area.\n> Uniform: R = wL at L/2\n> Triangular: R = ½wL at 2L/3 from the zero end\nAn applied moment is a free vector: it has the same effect wherever it sits on the body.",
["RB2"], W3 + ": 3.2 Idealised loads"),
("Supports and their reactions",
"A support stops movement by pushing back. Each direction it blocks gives one unknown reaction:\n- Fixed support: blocks both translations and rotation, so it gives Fx, Fy and a moment M (3 unknowns).\n- Pin: blocks both translations but lets the member rotate, so it gives Fx and Fy (2 unknowns).\n- Roller: blocks movement perpendicular to its surface only, so it gives one force (1 unknown).\nWhen you draw the FBD, remove each support and draw its reactions in its place.",
["RB3"], W3 + ": 3.3 Idealised supports and models; 3.4 FBDs with support reactions"),
("Equilibrium of a rigid body",
"A rigid body is assumed not to change shape under load. To stay still it must neither translate nor rotate:\n> ΣFx = 0,  ΣFy = 0,  ΣM_O = 0\nThis gives three equations in 2D, so up to three unknown reactions. Take moments about a point where two unknowns act, so the moment equation has only one unknown.\nA two-force member (loaded only at two points) carries a force along the line joining those points. It is in pure tension or compression.",
["E1", "E2"], W3 + ": 3.5 Equilibrium of a rigid body"),
],
},

4: {
"intro": "Week 4 applies rigid-body equilibrium to trusses: frameworks of straight members pinned at their ends and loaded only at the joints. Every member is then a two-force member carrying pure tension or compression. That makes trusses quick to solve, joint by joint or by cutting a section.",
"outcomes": [
  "Decide whether a structure is statically determinate and properly constrained.",
  "Find truss support reactions from an FBD of the whole truss.",
  "Find member forces with the method of joints and the method of sections.",
  "Spot zero-force members by inspection.",
],
"sections": [
("Determinacy and constraints",
"A body is statically determinate when it is stable and equilibrium alone gives every reaction. If there are more reactions than equations, it is statically indeterminate: it can still be stable, but you need more than statics to solve it.\nHaving enough reactions is not the whole story. If all the reactions are parallel, or all pass through one point, the body can still move. That is called improper constraint.\nFor a plane truss with m members, r reactions and j joints:\n> m + r = 2j  determinate;  m + r > 2j  indeterminate;  m + r < 2j  unstable",
["TR1"], W4 + ": 4.1 Static determinacy and constraints; 4.2 Trusses"),
("Method of joints",
"If the truss is in equilibrium, so is every joint. Each joint is a particle with two equations (ΣFx = 0 and ΣFy = 0).\nThe steps are:\n- Find the support reactions from the whole truss.\n- Start at a joint with at most two unknown member forces.\n- Draw every unknown member force pulling away from the joint (assume tension). A negative result means compression.\n- Move to the next joint using the forces you have found.",
["TR2", "E1"], W4 + ": 4.3 Method of joints; 4.4 Method of joints example"),
("Zero-force members",
"Some members carry no force under a given load. They still matter: they brace the truss and reduce buckling. Finding them first removes unknowns.\n- Rule 1: at an unloaded joint with only two members that are not in line, both members are zero-force.\n- Rule 2: at an unloaded joint with three members, two of them in line, the third member is zero-force.",
["TR3"], W4 + ": 4.5 Zero-force members"),
("Method of sections",
"To find one member in the middle of a truss, cut through it (and at most two other members), then take either side as a rigid body with three equations.\nTake moments about the point where two of the cut members meet, so the third member comes out in one equation. This is much faster than working joint by joint across the whole truss.",
["E1", "E2", "TR2"], W4 + ": 4.6 Method of sections; 4.7 Method of sections example"),
],
},

5: {
"intro": "Week 5 moves from forces to materials. A force means little on its own; what a material feels is stress (force per area), and how it responds is strain (stretch per length). A tensile test turns this into a stress–strain curve. Stiffness, strength, ductility and toughness are all read from that curve, and the type of atomic bonding explains why materials differ.",
"outcomes": [
  "Calculate nominal stress, nominal strain and Young's modulus.",
  "Read yield strength, 0.2% proof stress, tensile strength, ductility and toughness from a stress–strain curve.",
  "Find the permanent strain left after unloading.",
  "Link bonding type to modulus and melting point.",
],
"sections": [
("Stress and strain",
"Normal stress is the force per original cross-sectional area. Normal strain is the change in length divided by the original length (it has no units):\n> σ = F / A₀,  ε = (l − l₀) / l₀\nThese are engineering (nominal) values because they use the original dimensions. Units: 1 MPa = 1 N/mm².\nTension stretches a member; compression shortens it.",
["M1", "M2"], W5 + ": Video 5.1 Stress and Strain"),
("Reading the stress–strain curve",
"- Elastic region: a straight line whose slope is Young's modulus E = σ/ε (stiffness). Unloading here returns the material to zero strain.\n- Yield strength σy: where plastic (permanent) deformation starts. If there is no clear yield point, use the 0.2% proof stress: draw a line of slope E starting at ε = 0.002 and find where it meets the curve.\n- Tensile strength σTS: the highest point of the curve. Up to here deformation is uniform; after it a neck forms and the load falls until fracture.\n- Ductility: the plastic strain at fracture, as % elongation or % reduction in area.\n- Toughness: the energy absorbed per unit volume up to fracture, which is the area under the whole curve (J/m³).\nIf you unload from a point in the plastic region, the material springs back along a line parallel to the elastic line. The elastic part σ/E is recovered and the rest stays as permanent strain.",
["M3", "MP1", "MP2", "MP3"], W5 + ": Video 5.2 Measuring mechanical properties of materials"),
("Slip and dislocations",
"Plastic deformation in metals happens when planes of atoms slip past each other. Slipping a whole perfect plane at once would need a very high stress. Real crystals contain dislocations (an extra half-plane of atoms), which let slip happen one row at a time, so the actual yield stress is far lower than the theoretical one.",
[], W5 + ": Week 5 PreWorkshop Video Slides (Slip and Dislocations)"),
("Bonding sets stiffness",
"Different materials have different moduli because their bonds differ.\n- Ionic bonds: electrons are transferred, as in NaCl.\n- Covalent bonds: electrons are shared, giving the strongest and most directional bonds.\n- Metallic bonds: a sea of free electrons around the metal ions.\n- Secondary bonds: weak dipole attractions, as between polymer chains.\nThe stronger and stiffer the bond, the higher the modulus and the melting point. That is why ceramics are stiff and polymers are compliant.",
[], W5 + ": Video 5.4 Bonding in Materials"),
],
},

6: {
"intro": "Week 6 is about how processing changes a material's properties. For metals the key idea is that plastic deformation adds dislocations. These make the metal stronger but less ductile (work hardening), and heating reverses the effect (annealing). For polymers the chain structure decides whether the material can be re-melted. 3D printing shows how the build method itself can make a part's strength depend on direction.",
"outcomes": [
  "Explain work hardening in terms of dislocations and calculate percentage cold work.",
  "Describe the three stages of annealing and what each does to strength and ductility.",
  "Use the constant-volume assumption for plastic deformation.",
  "Tell thermoplastics from thermosets and explain why FDM parts are anisotropic.",
],
"sections": [
("Work hardening (cold work)",
"Plastic deformation multiplies the number of dislocations. They get in each other's way, so moving them, and so yielding, needs a higher stress. A cold-worked metal therefore has higher yield and tensile strength but lower ductility.\nThe amount of cold work is measured by the reduction in cross-sectional area:\n> %CW = (A₀ − A_f) / A₀ × 100\nPlastic deformation keeps the volume constant, so A₀L₀ = A_f L_f. A drawn wire gets longer as it gets thinner.",
["H2", "PR1"], W6 + " (Dislocations and work hardening; Plastic deformation and work hardening)"),
("Annealing reverses work hardening",
"Heating a cold-worked metal restores its ductility in three stages as the temperature rises:\n- Recovery: atoms diffuse and some dislocations cancel out, which relieves internal stress.\n- Recrystallisation: new grains with few dislocations replace the deformed ones. Strength falls sharply and ductility rises.\n- Grain growth: at higher temperatures the new grains coarsen.\nThis is how a metal can be shaped, annealed and shaped again.",
[], W6 + " (Reversing work hardening: annealing)"),
("Polymers",
"Polymer chains are held together by covalent bonds along each chain and weaker secondary bonds between chains.\n- Thermoplastics have linear or branched chains. They soften on heating (reversibly), are relatively ductile and can be recycled.\n- Thermosets have cross-linked or network chains. They decompose instead of melting, are hard and brittle, and cannot be re-melted.\nIn linear polymers, longer chains (higher molecular weight) tangle more, which raises strength.",
[], W6 + " (Polymers; Thermoplastic vs. thermoset)"),
("3D printing (FDM)",
"Fused deposition modelling melts a filament and extrudes it along a set path, one layer at a time, with each layer bonding to the one below.\nThe bonds between layers are weaker than the material inside each printed road. A printed part is therefore anisotropic: it is weakest when pulled across the layers, so the build direction is a design choice.",
[], W6 + " (Additive manufacturing: 3D printing; FDM structures are anisotropic)"),
("Thermal strain",
"A change in temperature makes a free material expand or contract by a strain proportional to the change:\n> ε = α ΔT\nIf the member is held so it cannot move, this strain becomes a stress instead.",
["H1"], "ENG1011 formula sheet: Materials processing"),
],
},

7: {
"intro": "Week 7 starts design. Earlier weeks found the force in a member; now you choose a member that carries that force safely and does not deform too much. Tension members are limited by yielding. Compression members can also buckle sideways at a load well below yield, and buckling depends on the shape of the cross-section through its second moment of area.",
"outcomes": [
  "Explain ultimate (strength) and serviceability (deformation) limit states and the factor of safety.",
  "Design a tension member for strength and for axial stiffness.",
  "Calculate the second moment of area of symmetric sections.",
  "Find the Euler buckling load for different end conditions and the critical load of a strut.",
],
"sections": [
("Limit state design",
"A member must be strong enough (ultimate limit state, ULS), must not deform too much in use (serviceability limit state, SLS), and must stay stable.\nLoads and material strengths are uncertain, so codes add margin. The factor of safety compares capacity with the applied load:\n> FOS = capacity / applied load\nA FOS of at least 1 is needed, and in practice it should be larger.",
["AX3"], W7 + ": 7.1 Engineering Design in General"),
("Axial tension members",
"Ductile steel is modelled as elastic up to the yield stress, then flat (bi-linear). A tension member is safe in strength while the stress stays below yield:\n> σ = P/A ≤ σy,  so  P_max = σy A\nIts elongation must also stay within the serviceability limit:\n> ΔL = PL / (AE)\nUse whichever condition needs the larger area.",
["AX1", "AX2", "M1"], W7 + ": 7.2 Axial tension member design"),
("Second moment of area",
"The second moment of area I measures how the area of a cross-section is spread away from an axis. Area far from the axis counts with the square of its distance, so I sets both bending stiffness and buckling resistance.\n> Rectangle: I = bd³/12  (d measured perpendicular to the axis)\n> Circle: I = πr⁴/4\nFor hollow or built-up sections whose parts share one centroidal axis, add the outer parts and subtract the holes. Every section has two axes, and a column buckles about the one with the smaller I.",
["I2"], W7 + ": 7.3 Second moment of area"),
("Buckling and compression members",
"Buckling is a sudden sideways bowing of a slender strut once the compressive load reaches a critical value. For an ideal elastic column:\n> Pe = π²EI / Le²,  Le = kL\nThe effective length Le depends on the end conditions: pin–pin k = 1, fixed–free k = 2, fixed–fixed k = 0.5, fixed–pin k ≈ 0.7.\nA short, stocky member instead fails by squashing, at P = σy A. The compression capacity is the smaller of the squash load and the buckling load. The slides' truss example then sizes each member from a CHS section table with FS = 2.",
["B1", "AX1"], W7 + ": 7.4 Buckling; 7.5 Axial compression design; 7.7 Truss member design"),
],
},

8: {
"intro": "Week 8 looks inside beams. A beam carries load sideways to its length, so a cut through it exposes an internal shear force V and an internal bending moment M as well as any axial force. Both change along the beam. The shear force diagram (SFD) and bending moment diagram (BMD) show where they peak, which is where a beam is designed in Week 9.",
"outcomes": [
  "Use the beam sign convention for V, M and axial force.",
  "Find V and M at any point by cutting the beam and applying equilibrium.",
  "Write V(x) and M(x) for each segment and plot the SFD and BMD.",
  "Draw the diagrams quickly with the graphical method (load → shear → moment).",
],
"sections": [
("Internal forces and the sign convention",
"Cut the beam at x and take either side as a free body. Three internal actions keep it in equilibrium: axial force N, shear force V and bending moment M.\nAlways draw them in their positive directions on the cut. Then a negative answer means the action acts the other way. Shear is what tries to slide one part of the beam past the other; bending is what curves the beam.",
["E1", "E2"], W8 + ": VIDEO 8.1 Introduction to beams; VIDEO 8.2 Sign conventions for beams; VIDEO 8.3 Deriving internal forces at a point in a beam"),
("Shear force and bending moment diagrams",
"V and M change wherever the loading changes, so write an equation for each segment between loads, supports and the ends of distributed loads.\n- ΣFy = 0 on the cut piece gives V(x).\n- ΣM = 0 about the cut gives M(x).\nPlot each as a function of x. The unit plots the BMD on the tension side of the beam. The largest moment in the BMD is the design moment.",
["V1"], W8 + ": VIDEO 8.4 Shear Force Diagrams (SFDs); VIDEO 8.5 Bending Moment Diagrams (BMDs)"),
("The graphical method",
"Load, shear and moment are linked by calculus, so you can sketch the diagrams without writing equations:\n> w = dV/dx  (load = slope of the SFD)\n> V = dM/dx  (shear = slope of the BMD)\nSome consequences:\n- No load: V is constant and M is linear.\n- A uniform load: V is linear and M is a parabola.\n- A point load: V jumps by the size of the load.\n- An applied moment: M jumps.\n- M has its maximum or minimum where V crosses zero.\n- The change in M between two points equals the area under the SFD between them.",
["V1", "BM1", "BM2"], W8 + ": VIDEO 8.6 Graphical method for deriving BMDs; VIDEO 8.7 and 8.8 Examples 3 and 4"),
],
},

9: {
"intro": "Week 9 turns the bending moment from Week 8 into a stress and a deflection, which is what beam design checks. Simple beam theory shows that bending stress grows linearly from zero at the neutral axis to a maximum at the outer edge. For asymmetric sections you first find the centroid and use the parallel axis theorem. A beam also has to be stiff enough, so its deflection is checked against span limits.",
"outcomes": [
  "State the Euler–Bernoulli assumptions and use σ = My/I.",
  "Find the centroid and second moment of area of built-up and asymmetric sections.",
  "Find the maximum tension and compression bending stresses in a beam.",
  "Check deflection with standard formulas against span/250 or span/125.",
],
"sections": [
("Simple (Euler–Bernoulli) beam theory",
"The assumptions are:\n- the beam is long compared with its depth;\n- plane sections stay plane;\n- the material is linear elastic, with the same E in tension and compression;\n- deflections are small.\nUnder these, strain varies linearly with distance y from the neutral axis, so stress does too. Moment equilibrium gives M = EIκ and the bending stress formula:\n> σ = M y / I\nThe stress is zero at the neutral axis (through the centroid) and largest at the fibre furthest from it. A sagging beam is in compression on top and tension underneath.",
["V2"], W9 + ": VIDEO 9.1 How are beams stressed; VIDEO 9.2 Simple Beam Theory, Euler-Bernoulli and Bending Stress Formulae"),
("Centroid and second moment of area",
"For a symmetric section the neutral axis is at mid-height. For an asymmetric section, such as a T, split it into rectangles and find the centroid first:\n> y_c = Σ Aᵢ yᵢ / Σ Aᵢ\nThen move each rectangle's own I to that axis with the parallel axis theorem:\n> I = Σ (Iᵢ + Aᵢ dᵢ²)\nBecause y_top ≠ y_bottom in an asymmetric section, the top and bottom stresses differ. Check both, and compare each with the right limit.",
["I1", "I2", "I3"], W9 + ": VIDEO 9.3 Second moment of area for symmetrical sections; VIDEO 9.4 Centroid and second moment of area of an asymmetrical section; VIDEO 9.5 Bending stress example"),
("Designing for strength (ULS)",
"Find M_max from the BMD. Then put the extreme-fibre distance into the bending stress formula and keep the result below the allowable stress:\n> σ_max = M_max y_max / I ≤ σy / FoS\nIt helps to remember the common maximum moments: wL²/8 for a simply supported beam with a full uniform load, PL/4 for a central point load, and PL or wL²/2 for a cantilever.",
["BD1", "BD3", "V2"], W9 + ": VIDEO 9.1 How are beams stressed, Bending Stress Design Formula"),
("Deflection (SLS)",
"A beam that is strong enough can still sag too much: it cracks finishes and feels unsafe. Integrating M = EI d²y/dx² gives standard deflection formulas. For example, 5wL⁴/(384EI) for a simply supported beam with a full uniform load, and PL³/(3EI) for a cantilever with an end load.\nTypical limits are span/250 for a simply supported span and span/125 for a cantilever. Deflections from separate loads add (superposition).",
["Y1", "Y2", "Y5", "Y7", "BD2", "BD5"], W9 + ": VIDEO 9.6 Beams, SLS design"),
],
},

10: {
"intro": "Week 10 extends statics to frames and machines: assemblies where at least one member carries more than two forces. Such a member can bend, so it is not a truss. You solve these by taking the assembly apart, drawing an FBD of each member, and using the fact that the force a pin applies to one member is equal and opposite to the force it applies to the other. Machines turn an input force into a larger or smaller output force, and levers are the simplest example.",
"outcomes": [
  "Tell frames from machines and two-force members from multi-force members.",
  "Find support reactions and pin forces by dismembering a frame.",
  "Classify levers and calculate their mechanical advantage.",
],
"sections": [
("Frames, machines and the members in them",
"A frame is a stationary structure that supports loads. A machine has moving parts and transforms an input force and motion into an output.\nA two-force member is loaded only at two pins and has no load in between. It carries an axial force along the line joining the pins, so it adds just one unknown. A multi-force member has three or more forces on it, or a load part way along. Its pin forces need two components each, and it can carry shear and bending.",
["FM1"], W10 + ": 10.1 Introduction to Frames & Machines"),
("Solving a frame",
"The steps are:\n- Draw an FBD of the whole frame and find as many support reactions as its three equations allow.\n- Take the frame apart. At each shared pin, draw equal and opposite forces on the two members (Newton's third law).\n- Solve each member with its own three equilibrium equations, starting with the one that has the fewest unknowns.\n- Check the answers with an equation you did not use.\nA three-pin arch is the classic example: the extra pin at the crown gives the extra equation (zero moment there) that makes it determinate.",
["FM2", "E1", "E2"], W10 + ": 10.2 Frame Example 1; 10.3 Frame Example 2"),
("Machines, levers and mechanical advantage",
"A machine makes work easier but does not reduce it: a larger output force comes with a smaller output movement. A lever pivots about a fixed fulcrum, and there are three classes:\n- First class: the fulcrum is between the input and the load.\n- Second class: the load is between the fulcrum and the input (MA > 1).\n- Third class: the input is between the fulcrum and the load (MA < 1, but it gains speed and travel).\nMoment equilibrium about the fulcrum gives:\n> MA = F_out / F_in = input arm / output arm",
["P1", "FM3"], W10 + ": 10.4 Machines and mechanical advantage; 10.5 Levers; 10.6 Machine worked example"),
],
},

11: {
"intro": "Week 11 adds no new theory. It is a set of harder frame and machine examples: a two-member frame, an excavator-style crane, a toggle clamp and a four-member frame. Each is solved with the same procedure, and the skill is picking the order of FBDs so that each step has at most three unknowns.",
"outcomes": [
  "Plan the order of FBDs for a multi-member frame or machine.",
  "Find pin forces, reactions and member forces, then the internal actions in a member.",
  "Explain how a toggle clamp's mechanical advantage changes with the linkage angle.",
],
"sections": [
("Procedure for multi-member problems",
"- Identify the two-force members first. Each one fixes the direction of the force at both of its pins.\n- Use the whole-structure FBD for the support reactions where you can.\n- Separate the members and carry pin forces across with equal and opposite arrows.\n- Once the pin forces are known, cut a member and use equilibrium to get its internal N, V and M.",
["FM1", "FM2", "FM6"], W11 + ": 11.1 Simple frame example; 11.4 Four member frame example"),
("Cranes and excavators",
"The arm is a chain of multi-force members driven by hydraulic cylinders, and each cylinder is a two-force member. Work from the load end towards the base, one FBD at a time. The cylinder force follows from the moment equation about the pin it rotates the arm around.",
["FM1", "E2"], W11 + ": 11.2 Crane example"),
("Toggle clamps",
"A toggle clamp uses a linkage that becomes almost straight when it locks. As the link angle approaches zero, the clamping force for a given handle force grows very large, so the mechanical advantage rises steeply.\nThe slides compare the forces for several angles, using the same pin-by-pin FBDs each time.",
["FM3", "FM1"], W11 + ": 11.3 Toggle clamp example"),
],
},
}

HOME = {
"about": "ENG1011 builds one idea at a time. Weeks 1–4 are statics: forces, equilibrium, springs and pulleys, rigid bodies and trusses. Weeks 5–6 look at the materials those structures are made of: stress, strain and how processing changes properties. Weeks 7–9 bring the two together in design: sizing axial members against yielding and buckling, then beams against bending stress and deflection. Weeks 10–11 return to statics for frames and machines, using every tool from the earlier weeks.",
"use": [
  "Start each week with its Introduction and explanation section. It summarises the pre-workshop videos and links every formula to the Formula references page.",
  "Then try each worked question yourself before you open the steps. Reveal one step at a time and only look at the answer when you are stuck.",
  "Check your result against the answer and the check line. A check line says whether the sheet's answer matches or where it differs.",
  "Use search (⌘K) to jump to a topic, question or formula ID.",
],
}
