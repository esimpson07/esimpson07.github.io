from qb_core import *
import math

lg = math.log10

# ---------------- L36 ----------------
_ph = 8.07 + lg(0.060 / 0.040)
num("36.01", "A Tris buffer is made from 0.100 mol Tris (weak base; pKa of TrisH⁺ = 8.07) plus 0.040 mol HCl in 1.00 L. What is the pH?", _ph, "",
    f"HCl converts Tris → TrisH⁺: Tris 0.060 mol, TrisH⁺ 0.040 mol. pH = pKa + log([base]/[acid]) = 8.07 + log(1.5) = {_ph:.2f}.", abs_tol=0.02, diff=2)
_ph2 = 8.07 + lg((0.060 - 0.005) / (0.040 + 0.005))
mc("36.01", "An enzyme reaction releases 0.005 mol H⁺ into that Tris buffer (0.060 mol Tris, 0.040 mol TrisH⁺, 1.00 L). How does the pH change?",
   f"It drops only slightly, to about {_ph2:.2f}", ["It drops to about 2.3, as in unbuffered water", "It rises", "It does not change at all"],
   f"Tris absorbs the H⁺: Tris 0.055, TrisH⁺ 0.045 → pH = 8.07 + log(0.055/0.045) = {_ph2:.2f}. In unbuffered water, 0.005 M H⁺ would give pH 2.3.", diff=2)
num("36.02", "A snack contains 250 Calories (food Calories = kcal). How many kJ is that?", 250 * 4.184, "kJ",
    "1 Cal = 1 kcal = 4.184 kJ → 250 × 4.184 = 1046 kJ ≈ 1.05 × 10³ kJ.", diff=1)
mc("36.02", "Internal energy is:",
   "The sum of the kinetic and potential energies of all particles in the system", ["Only the heat in the system", "Only the kinetic energy of the container", "The work done on the surroundings"],
   "E includes the motion and interactions of every particle.")
mc("36.03", "A sealed, insulated thermos exchanges neither matter nor energy with its surroundings. It is:",
   "An isolated system", ["An open system", "A closed system", "Not a system"], "Open: matter and energy exchange. Closed: energy only. Isolated: neither.")
tf("36.03", "Internal energy is a state function, so ΔE depends only on the initial and final states.", True, "Path doesn't matter for state functions (E, H, S, G); q and w individually do depend on path.")
num("36.04", "A system absorbs 50 J of heat and does 20 J of work on the surroundings. What is ΔE?", 50 - 20, "J",
    "ΔE = q + w = (+50) + (−20) = +30 J. Work done BY the system is negative.", tol=0, abs_tol=0.5, diff=1)
num("36.04", "A gas expands by 2.00 L against a constant external pressure of 1.50 atm. What is w in J? (1 L·atm = 101.3 J)", -1.50 * 2.00 * 101.3, "J",
    "w = −PΔV = −(1.50)(2.00) = −3.00 L·atm × 101.3 = −304 J. Expansion → system does work → w < 0.", tol=0.01)
mc("36.05", "At constant pressure with only PV work, the heat absorbed by the system equals:",
   "ΔH", ["ΔE", "ΔS", "ΔG"], "ΔH = q_p. This is why enthalpy is the convenient heat quantity for open-beaker reactions.")
mc("36.05", "ΔH < 0 for a reaction means:",
   "Heat flows from the system to the surroundings (exothermic)", ["Heat flows into the system", "The reaction is spontaneous", "The reaction is slow"],
   "Negative ΔH = H(products) < H(reactants), so energy is released as heat.")
mc("36.06", "Dissolving NH₄NO₃ in water makes a cold pack feel cold. The dissolving process is:",
   "Endothermic: the system absorbs heat from the surroundings (your hand and the water)", ["Exothermic", "Neither", "Exothermic for the water and endothermic for the salt"],
   "The temperature drop you feel is the surroundings losing heat to the dissolving process.")
mc("36.06", "Which process is exothermic?",
   "Condensation of steam", ["Melting ice", "Evaporating water", "Subliming dry ice"], "Forming intermolecular attractions releases energy. Melting/vaporizing/subliming absorb energy.")
_mol = 15.5 / mm({"P": 4}); _q = _mol * -2984
num("36.07", "P₄(s) + 5O₂(g) → P₄O₁₀(s), ΔH = −2984 kJ. How much heat (kJ, with sign) accompanies burning 15.5 g P₄?", _q, "kJ",
    f"mol P₄ = 15.5/123.88 = {_mol:.4f}; q = {_mol:.4f} × (−2984 kJ/mol) = {_q:.0f} kJ.")
mc("36.07", "If 2H₂ + O₂ → 2H₂O has ΔH = −572 kJ, what is ΔH for H₂O → H₂ + ½O₂?",
   "+286 kJ", ["−286 kJ", "+572 kJ", "−572 kJ"], "Reverse the reaction (change the sign) and halve it (halve ΔH).")
mc("36.08", "Which has ΔH°f = 0?",
   "O₂(g)", ["O₃(g)", "H₂O(l)", "Diamond"], "Only an element in its reference (most stable) form at standard conditions has ΔH°f = 0. Graphite, not diamond, is carbon's reference form.")
tf("36.08", "ΔH for 2H₂ + O₂ → 2H₂O(l) is the same as for 2H₂ + O₂ → 2H₂O(g).", False, "Forming liquid releases additional heat of condensation, so the physical state matters.")

# ---------------- L37 ----------------
mc("37.01", "Why is ΔH°f of O₃(g) not zero?",
   "O₂(g), not O₃, is the reference form of oxygen", ["O₃ is a compound", "O₃ is a liquid", "Ozone has no enthalpy"],
   "Formation from the reference form (O₂) requires energy: ΔH°f(O₃) ≈ +143 kJ/mol.")
num("37.02", "Given C(s) + O₂ → CO₂, ΔH = −393.5 kJ and CO + ½O₂ → CO₂, ΔH = −283.0 kJ, find ΔH for C(s) + ½O₂ → CO.", -393.5 + 283.0, "kJ",
    "Keep reaction 1, reverse reaction 2 (CO₂ → CO + ½O₂, +283.0). Sum: C + ½O₂ → CO, ΔH = −393.5 + 283.0 = −110.5 kJ.", tol=0.005)
mc("37.02", "In Hess's law, if you multiply a step by 3, you must:",
   "Multiply its ΔH by 3", ["Leave ΔH unchanged", "Divide ΔH by 3", "Change the sign of ΔH"], "Enthalpy is extensive: it scales with the amount of reaction.")
_dh = 3 * -393.5 - (-824.2 + 3 * -110.5)
num("37.03", "Use ΔH°f (kJ/mol): Fe₂O₃(s) −824.2, CO(g) −110.5, CO₂(g) −393.5. Find ΔH° for Fe₂O₃ + 3CO → 2Fe + 3CO₂.", _dh, "kJ",
    f"ΔH° = [3(−393.5) + 2(0)] − [(−824.2) + 3(−110.5)] = −1180.5 + 1155.7 = {_dh:.1f} kJ.", tol=0.01, abs_tol=0.3)
mc("37.03", "ΔH°rxn = ΣνΔH°f(products) − ΣνΔH°f(reactants). The ν are:",
   "The stoichiometric coefficients", ["The molar masses", "The temperatures", "The phases"], "Each ΔH°f is per mole, so multiply by the coefficient.")
mc("37.04", "Diamond → graphite is thermodynamically favorable, yet diamonds last indefinitely. Why?",
   "The reaction has a very high activation barrier, so it is extremely slow", ["The reaction is nonspontaneous", "Graphite is less stable", "Diamond is in equilibrium with graphite"],
   "Spontaneity (thermodynamics) says nothing about speed (kinetics).")
tf("37.04", "A spontaneous reaction always proceeds quickly.", False, "Spontaneous means thermodynamically favored; the rate depends on the activation energy.")
mc("37.05", "Entropy is best described as a measure of:",
   "Energy and matter dispersal (the number of accessible microstates)", ["Heat content", "Reaction speed", "Bond strength"],
   "Spontaneous processes tend to disperse energy, e.g. a hot pan cooling or a gas expanding.")
mc("37.05", "Which process decreases the entropy of the system?",
   "Water freezing", ["Ice melting", "Water evaporating", "Dry ice subliming"], "Liquid → solid reduces molecular freedom.")
mc("37.06", "For the same substance, the order of molar entropy is:",
   "S(gas) > S(liquid) > S(solid)", ["S(solid) > S(liquid) > S(gas)", "S(liquid) > S(gas) > S(solid)", "All equal"], "More freedom of motion → more microstates.")
mc("37.06", "On a plot of S versus T for a substance, there are vertical jumps at:",
   "The melting and boiling points", ["0 K only", "Every 10 K", "Nowhere; S increases smoothly"], "Phase changes cause abrupt entropy increases at constant temperature.")
mc("37.07", "Dissolving a gas such as O₂ in water usually:",
   "Decreases the entropy of the gas", ["Greatly increases its entropy", "Has no effect on entropy", "Creates more gas molecules"],
   "Dissolved gas molecules are more confined than free gas. Dissolving solids/liquids usually increases entropy.")
mc("37.07", "Which has the higher standard molar entropy?",
   "C₂H₆(g)", ["CH₄(g)", "They are equal", "Cannot tell"], "In a similar series, larger, more complex molecules have more vibrational/rotational modes.")
mc("37.08", "Which has the higher entropy?",
   "1 mol CO₂(g)", ["1 mol CO₂(s)", "They are equal", "Cannot tell"], "Gas phase has far more microstates.")
mc("37.08", "Which has higher standard molar entropy, SO₂(g) or SO₃(g)?",
   "SO₃(g)", ["SO₂(g)", "They are equal", "Cannot tell"], "Same phase; SO₃ has more atoms and more vibrational modes (S° 256.8 vs 248.2 J/mol·K).")
mc("37.09", "Predict the sign of ΔS° for N₂(g) + 3H₂(g) → 2NH₃(g).",
   "Negative", ["Positive", "Zero", "Cannot tell"], "4 mol gas → 2 mol gas: fewer gas molecules, lower entropy.")
_ds = 2 * 192.5 - (191.6 + 3 * 130.7)
num("37.09", "S° (J/mol·K): N₂ 191.6, H₂ 130.7, NH₃ 192.5. Find ΔS° for N₂ + 3H₂ → 2NH₃.", _ds, "J/K",
    f"ΔS° = 2(192.5) − [191.6 + 3(130.7)] = 385.0 − 583.7 = {_ds:.1f} J/K. Elements have nonzero S°.", tol=0.01)

# ---------------- L38 ----------------
mc("38.01", "A process is spontaneous when:",
   "ΔS(universe) > 0", ["ΔS(system) > 0", "ΔH > 0", "ΔS(surroundings) = 0"], "Second law: the total entropy of the universe increases for a spontaneous process; zero at equilibrium.")
num("38.02", "A reaction has ΔH = −92.2 kJ at 298 K. What is ΔS(surroundings)?", 92.2e3 / 298, "J/K",
    f"ΔS(surr) = −ΔH(sys)/T = +92 200 J / 298 K = {92.2e3/298:.0f} J/K.", tol=0.01)
tf("38.03", "A perfect crystal at 0 K has zero entropy.", True, "Third law. This lets us tabulate absolute entropies (S°) – unlike H, where we only tabulate changes.")
mc("38.04", "At constant T and P, a process with ΔG < 0 is:",
   "Spontaneous in the forward direction", ["Nonspontaneous", "At equilibrium", "Always fast"], "ΔG = −TΔS(universe); negative ΔG ↔ positive ΔS(universe).")
_dg = -92.2 - 298 * (-198.7 / 1000)
num("38.04", "For N₂ + 3H₂ → 2NH₃, ΔH° = −92.2 kJ and ΔS° = −198.7 J/K. What is ΔG° at 298 K?", _dg, "kJ",
    f"ΔG° = ΔH° − TΔS° = −92.2 − 298(−0.1987) = {_dg:.1f} kJ. Convert ΔS to kJ/K first!", tol=0.02)
mc("38.05", "A reaction has ΔH > 0 and ΔS > 0. It is spontaneous:",
   "Only above a certain temperature", ["At all temperatures", "At no temperature", "Only below a certain temperature"],
   "ΔG = ΔH − TΔS becomes negative once TΔS outweighs ΔH (high T).")
mc("38.05", "ΔH < 0 and ΔS > 0. The reaction is spontaneous:",
   "At all temperatures", ["At no temperature", "Only at high T", "Only at low T"], "Both terms make ΔG negative.")
_T = 178.3e3 / 160.6
num("38.06", "CaCO₃(s) → CaO(s) + CO₂(g): ΔH° = +178.3 kJ, ΔS° = +160.6 J/K. Above what temperature is it spontaneous?", _T, "K",
    f"T = ΔH/ΔS = 178 300 J / 160.6 J/K = {_T:.0f} K (assuming ΔH and ΔS stay roughly constant).", tol=0.01)

# ---------------- L39 ----------------
_dh = -277.7 - (52.3 + -285.8); _ds = 160.7 - (219.3 + 69.9); _dg = _dh - 298 * _ds / 1000
frq("39.01", "Ethene hydration: C₂H₄(g) + H₂O(l) → C₂H₅OH(l). Data: ΔH°f (kJ/mol) C₂H₄ 52.3, H₂O(l) −285.8, C₂H₅OH(l) −277.7; S° (J/mol·K) C₂H₄ 219.3, H₂O(l) 69.9, C₂H₅OH(l) 160.7.",
    [part_num("ΔH° (kJ)?", _dh, "kJ", tol=0.02), part_num("ΔS° (J/K)?", _ds, "J/K", tol=0.01),
     part_num("ΔG° at 298 K (kJ)?", _dg, "kJ", tol=0.05),
     part_mc("Is the reaction spontaneous at 298 K under standard conditions?", "Yes", ["No", "Only at higher T", "Cannot tell"])],
    f"ΔH° = −277.7 − (52.3 − 285.8) = {_dh:.1f} kJ. ΔS° = 160.7 − (219.3 + 69.9) = {_ds:.1f} J/K. ΔG° = {_dh:.1f} − 298({_ds/1000:.4f}) = {_dg:.1f} kJ < 0.")
_T = _dh * 1000 / _ds
mc("39.02", "For ethene hydration (ΔH° ≈ −44.2 kJ, ΔS° ≈ −128.5 J/K), the reaction is spontaneous:",
   f"Only below about {_T:.0f} K", ["At all temperatures", f"Only above about {_T:.0f} K", "At no temperature"],
   f"Both negative: favored at low T. Crossover T = ΔH/ΔS = 44 200/128.5 = {_T:.0f} K.", diff=2)
_dg = 4 * -394.4 + 6 * -237.1 - 2 * -32.0
num("39.03", "2C₂H₆(g) + 7O₂(g) → 4CO₂(g) + 6H₂O(l). ΔG°f (kJ/mol): C₂H₆ −32.0, CO₂ −394.4, H₂O(l) −237.1. Find ΔG°.", _dg, "kJ",
    f"ΔG° = [4(−394.4) + 6(−237.1)] − [2(−32.0) + 7(0)] = {_dg:.1f} kJ.", tol=0.005)
mc("39.04", "Which linkages in ATP are phosphoanhydride bonds?",
   "The two P–O–P links between phosphate groups", ["The link between ribose and adenine", "The link between ribose and the first phosphate", "All three bonds to oxygen"],
   "The ribose–phosphate link is a phosphoester; the phosphate–phosphate links are phosphoanhydrides.")
mc("39.04", "ATP hydrolysis to ADP removes:",
   "The terminal phosphate group", ["Adenine", "Ribose", "Two phosphates (that gives AMP)"], "ATP → ADP + Pi; ATP → AMP + PPi removes two.")
mc("39.05", "Why is ATP hydrolysis favorable overall?",
   "The products are stabilized by resonance and less charge repulsion, and there are more particles", ["Breaking the P–O bond releases energy",
   "ATP is unstable because it is a gas", "ADP has more negative charges close together"],
   "Breaking any bond costs energy; the net release comes from the products being more stable than the reactants.")
tf("39.05", "The 'high-energy bond' in ATP releases energy when it breaks.", False, "Bond breaking always requires energy. The favorable ΔG comes from the overall reaction, including product stabilization.")
num("39.06", "Glucose + Pi → glucose-6-phosphate (ΔG°′ = +13.8 kJ) is coupled to ATP → ADP + Pi (ΔG°′ = −30.5 kJ). What is ΔG°′ overall?", 13.8 - 30.5, "kJ",
    "Add the reactions and their ΔG values: +13.8 + (−30.5) = −16.7 kJ, so the coupled reaction is favorable.", tol=0.01)
num("39.06", "PEP → pyruvate + Pi (ΔG°′ = −61.9 kJ) is coupled to ADP + Pi → ATP (ΔG°′ = +30.5 kJ). What is ΔG°′ overall?", -61.9 + 30.5, "kJ",
    "−61.9 + 30.5 = −31.4 kJ; PEP can drive ATP synthesis.", tol=0.01)
_T = 310.15; _Q = (0.80e-3 * 4.0e-3) / 3.0e-3; _dg = -30.5 + R_J * _T * math.log(_Q) / 1000
num("39.07", "At 37 °C, [ATP] = 3.0 mM, [ADP] = 0.80 mM, [Pi] = 4.0 mM, and ΔG°′ = −30.5 kJ/mol for ATP → ADP + Pi. What is ΔG?", _dg, "kJ/mol",
    f"Q = [ADP][Pi]/[ATP] (in M) = (8.0 × 10⁻⁴)(4.0 × 10⁻³)/(3.0 × 10⁻³) = {sci(_Q)}. RT ln Q = (8.314)(310.15) ln Q = {R_J*_T*math.log(_Q)/1000:.1f} kJ. ΔG = −30.5 + ({R_J*_T*math.log(_Q)/1000:.1f}) = {_dg:.1f} kJ/mol.", tol=0.02, diff=3)
mc("39.07", "ΔG differs from ΔG° because:",
   "ΔG applies to the actual concentrations through the RT ln Q term", ["ΔG° depends on concentration", "ΔG is always zero", "ΔG uses log base 10 only"],
   "ΔG = ΔG° + RT ln Q. Standard conditions have Q = 1, so ΔG = ΔG° only then.")
_K = math.exp(-4.7e3 / (R_J * 298))
num("39.08", "For N₂O₄ ⇌ 2NO₂, ΔG° = +4.7 kJ/mol at 298 K. What is K?", _K, "",
    f"K = exp(−ΔG°/RT) = exp(−4700/(8.314 × 298)) = {_K:.3f}. Positive ΔG° → K < 1.", tol=0.03)
mc("39.08", "If ΔG° < 0, then K is:",
   "Greater than 1", ["Less than 1", "Equal to 1", "Negative"], "ΔG° = −RT ln K: negative ΔG° ↔ ln K > 0 ↔ K > 1.")
mc("39.09", "At equilibrium:",
   "ΔG = 0 and Q = K", ["ΔG° = 0", "Q = 1", "ΔG < 0"], "ΔG = RT ln(Q/K), which is zero when Q = K. ΔG° is generally not zero.")
mc("39.09", "If Q < K, then ΔG for the forward reaction is:",
   "Negative, so the reaction proceeds forward", ["Positive", "Zero", "Equal to ΔG°"], "ΔG = RT ln(Q/K) < 0 when Q < K.")

# ---------------- L40 (catalog topics with uncertain placement) ----------------
mc("40.01", "What is the oxidation number of Cr in Cr₂O₇²⁻?",
   "+6", ["+7", "+3", "+12"], "2x + 7(−2) = −2 → 2x = 12 → x = +6.")
mc("40.01", "In Zn + Cu²⁺ → Zn²⁺ + Cu, which species is the reducing agent?",
   "Zn", ["Cu²⁺", "Zn²⁺", "Cu"], "Zn loses electrons (is oxidized), so it is the reducing agent. Cu²⁺ is reduced (oxidizing agent).")
mc("40.02", "A membrane potential arises mainly from:",
   "Unequal distribution of ions (charge separation) across the membrane", ["Covalent bonds in the membrane", "Water's high boiling point", "Uniform ion concentrations"],
   "Ion gradients maintained by pumps and selective channels create a voltage across the membrane.")
mc("40.03", "In [Cu(NH₃)₄]²⁺, the ligands are:",
   "NH₃ molecules, each donating a lone pair to Cu²⁺", ["Cu²⁺ ions", "Hydrogen atoms", "Electrons only"], "Ligands are Lewis bases bonded to a central metal (Lewis acid).")
num("40.04", "Estimate the freezing-point depression of 0.50 m NaCl in water (Kf = 1.86 °C/m, i = 2).", 2 * 1.86 * 0.50, "°C",
    "ΔTf = iKfm = 2 × 1.86 × 0.50 = 1.86 °C, so it freezes at about −1.86 °C.", diff=2)
num("40.04", "Estimate the osmotic pressure of 0.15 M NaCl at 310 K (i = 2, R = 0.08206 L·atm/mol·K).", 2 * 0.15 * R_L * 310, "atm",
    f"Π = iMRT = 2 × 0.15 × 0.08206 × 310 = {2*0.15*R_L*310:.1f} atm.", diff=2)
