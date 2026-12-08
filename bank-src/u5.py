from qb_core import *
import math

# ---------------- L27 ----------------
mc("27.01", "With an inhibitor, an enzyme's Km stays at 5 mM but Vmax falls from 2.0 to 0.5 mM/min. This is:",
   "Pure noncompetitive inhibition", ["Competitive inhibition", "Irreversible activation", "Substrate saturation"],
   "Unchanged Km with lower Vmax means the inhibitor binds at another site and removes active enzyme. On a reciprocal plot the lines share the x-intercept.")
tf("27.01", "Adding a large excess of substrate overcomes competitive inhibition.", True,
   "Substrate outcompetes the inhibitor for the active site, so Vmax is restored (at a higher apparent Km).")
mc("27.02", "After aspirin irreversibly inactivates an enzyme, activity recovers when:",
   "The cell synthesizes new enzyme molecules", ["Aspirin diffuses away", "More substrate is added", "The temperature rises"],
   "Covalent modification can't be reversed by dilution or substrate; new enzyme must be made.")
mc("27.03", "Which radionuclide from the course is used therapeutically (to destroy thyroid tissue) rather than only for imaging?",
   "I-131", ["I-123", "Na-24", "Tc-99m"], "I-131 emits β particles that damage tissue; I-123 is used for imaging; Na-24 is a tracer.")
mc("27.03", "Which is true of nuclear reactions but not chemical reactions?",
   "Rates are essentially independent of temperature and chemical form", ["Only valence electrons are involved",
   "Elements never change identity", "Energy changes are small"], "Decay rates depend on the nucleus, not the chemical environment.")
mc("27.04", "Which symbol represents a positron?",
   "⁰₊₁e (β⁺)", ["⁰₋₁e (β⁻)", "⁴₂He", "¹₀n"], "Positron: mass number 0, charge +1. Beta (electron): 0, −1. Alpha: ⁴₂He.")
num("27.04", "How many neutrons are in ²³⁸₉₂U?", 238 - 92, "neutrons", "n = A − Z = 238 − 92 = 146.", tol=0, diff=1)
mc("27.05", "Alpha emission changes (A, Z) by:",
   "(A − 4, Z − 2)", ["(A, Z + 1)", "(A, Z − 1)", "(A − 2, Z − 4)"],
   "α = ⁴₂He leaves. β⁻: (A, Z + 1); β⁺ or electron capture: (A, Z − 1); γ: no change.")
mc("27.05", "In β⁻ decay, what happens inside the nucleus?",
   "A neutron changes into a proton (and an electron is emitted)", ["A proton changes into a neutron", "An alpha particle is emitted", "An electron is captured"],
   "n → p + e⁻, so Z increases by 1 and A is unchanged. β⁺ and electron capture convert p → n.")
mc("27.05", "In an electron-capture equation, the electron appears:",
   "On the reactant side", ["On the product side", "On both sides", "Nowhere"],
   "The nucleus captures an inner electron: ⁷₄Be + ⁰₋₁e → ⁷₃Li.")
mc("27.06", "What is the daughter when ²³⁸₉₂U undergoes α decay?",
   "²³⁴₉₀Th", ["²³⁴₉₂U", "²³⁸₉₀Th", "²³⁴₉₃Np"], "A: 238 − 4 = 234; Z: 92 − 2 = 90 → thorium.")
mc("27.06", "What is the daughter when ²⁴₁₀Ne undergoes β⁻ decay?",
   "²⁴₁₁Na", ["²⁴₉F", "²⁰₈O", "²⁴₁₀Ne"], "β⁻: A unchanged, Z + 1 = 11 → sodium.")
mc("27.06", "¹³₇N emits a positron. What is the daughter?",
   "¹³₆C", ["¹³₈O", "⁹₅B", "¹³₇N"], "β⁺: A unchanged, Z − 1 = 6 → carbon.")
mc("27.06", "²³²₉₀Th undergoes α decay. What is the daughter?",
   "²²⁸₈₈Ra", ["²²⁸₉₀Th", "²³²₉₁Pa", "²³⁰₈₉Ac"], "A 232 − 4 = 228; Z 90 − 2 = 88 → radium.")
mc("27.07", "At equilibrium:",
   "The forward and reverse rates are equal", ["All reactions stop", "Reactant and product concentrations are equal", "The rate constants are equal"],
   "Equilibrium is dynamic: both reactions continue at equal rates, so concentrations are constant (but generally not equal).")
mc("27.07", "0.10 M HCl and 0.10 M acetic acid differ at equilibrium because:",
   "HCl dissociates essentially completely, while acetic acid dissociates only partially", ["Acetic acid reacts faster",
   "HCl doesn't reach equilibrium", "They have the same [H₃O⁺]"], "Extent (how far) is different from speed (how fast).")
mc("27.08", "In the two-city traffic analogy for equilibrium, the populations stop changing when:",
   "The number of cars going each way per hour is equal", ["All cars are in one city", "The two cities have equal populations", "Traffic stops"],
   "Constant populations with ongoing traffic = dynamic equilibrium; the populations need not be equal.")
tf("27.08", "The same equilibrium state can be reached starting from pure reactants or pure products.", True,
   "Equilibrium can be approached from either direction in a closed system.")
mc("27.09", "For the elementary reversible reaction 2NO₂ ⇌ N₂O₄, setting forward = reverse rates gives:",
   "K = k_f/k_r = [N₂O₄]/[NO₂]²", ["K = k_r/k_f", "K = [NO₂]²/[N₂O₄]", "K = k_f × k_r"],
   "k_f[NO₂]² = k_r[N₂O₄] → [N₂O₄]/[NO₂]² = k_f/k_r = K.")

# ---------------- L28 ----------------
mc("28.01", "At equilibrium, the macroscopic composition of a closed system:",
   "Remains constant", ["Keeps changing", "Always favors products", "Is zero"], "Rates are equal, so concentrations stop changing.")
_kc = 0.50 ** 2 / (0.20 * 0.30)
num("28.02", "For Br₂ + Cl₂ ⇌ 2BrCl, equilibrium concentrations are [Br₂] = 0.20 M, [Cl₂] = 0.30 M, [BrCl] = 0.50 M. Calculate Kc.", _kc, "",
    f"Kc = [BrCl]²/([Br₂][Cl₂]) = 0.25/0.060 = {_kc:.2f}.")
mc("28.02", "What is the Kc expression for N₂(g) + 3H₂(g) ⇌ 2NH₃(g)?",
   "[NH₃]²/([N₂][H₂]³)", ["[N₂][H₂]³/[NH₃]²", "2[NH₃]/([N₂]·3[H₂])", "[NH₃]/([N₂][H₂])"],
   "Products over reactants, each raised to its coefficient.")
_kp = 0.50 * (R_L * 400) ** (-2)
num("28.03", "For N₂(g) + 3H₂(g) ⇌ 2NH₃(g), Kc = 0.50 at 400 K. Calculate Kp (R = 0.08206).", _kp, "",
    f"Δn = 2 − 4 = −2. Kp = Kc(RT)^Δn = 0.50 × (0.08206 × 400)⁻² = {sci(_kp)}.")
mc("28.03", "For H₂(g) + I₂(g) ⇌ 2HI(g), how do Kp and Kc compare?",
   "Kp = Kc", ["Kp > Kc", "Kp < Kc", "Cannot be compared"], "Δn(gas) = 2 − 2 = 0, so (RT)⁰ = 1.")
mc("28.04", "What is the equilibrium expression for CaCO₃(s) ⇌ CaO(s) + CO₂(g)?",
   "K = [CO₂]", ["K = [CaO][CO₂]/[CaCO₃]", "K = 1/[CO₂]", "K = [CaO]/[CaCO₃]"],
   "Pure solids are omitted (constant activity). Some solid must still be present for equilibrium to exist.")
tf("28.04", "Water is omitted from aqueous equilibrium expressions because its concentration stays essentially constant (~55.5 M).", True,
   "As the solvent (pure liquid), its activity is effectively 1.")
mc("28.05", "Write K for PbO(s) + CO(g) ⇌ Pb(l) + CO₂(g).",
   "K = [CO₂]/[CO]", ["K = [Pb][CO₂]/([PbO][CO])", "K = [CO]/[CO₂]", "K = [CO₂]"],
   "Omit the solid PbO and the pure liquid Pb; keep the gases.")
mc("28.05", "Write K for Cu²⁺(aq) + 4NH₃(aq) ⇌ Cu(NH₃)₄²⁺(aq).",
   "[Cu(NH₃)₄²⁺]/([Cu²⁺][NH₃]⁴)", ["[Cu²⁺][NH₃]⁴/[Cu(NH₃)₄²⁺]", "[Cu(NH₃)₄²⁺]/([Cu²⁺]·4[NH₃])", "[Cu(NH₃)₄²⁺]"],
   "All species are aqueous, so all appear; NH₃ is raised to its coefficient 4.")
num("28.06", "K = 4.0 × 10² for A ⇌ B. What is K for B ⇌ A?", 1 / 4.0e2, "", "Reversing a reaction inverts K: 1/(4.0 × 10²) = 2.5 × 10⁻³.", diff=1)
num("28.06", "K = 4.0 × 10² for A ⇌ B. What is K for 2A ⇌ 2B?", 4.0e2 ** 2, "", "Multiplying coefficients by n raises K to the n: (4.0 × 10²)² = 1.6 × 10⁵.", diff=1)
num("28.06", "Reaction 1 has K₁ = 2.0; reaction 2 has K₂ = 5.0. What is K for the sum of the two reactions?", 10.0, "",
    "Adding reactions multiplies their constants: 2.0 × 5.0 = 10.", diff=1)
mc("28.07", "A reaction has K = 1 × 10⁻¹⁵. At equilibrium:",
   "Reactants are strongly favored", ["Products are strongly favored", "The reaction is very slow", "Reactants and products are equal"],
   "Small K → mostly reactants. K says nothing about speed.")
_Q = 0.80 ** 2 / (0.20 ** 2 * 0.10)
mc("28.08", f"For 2NO + Cl₂ ⇌ 2NOCl, K = 6.5 × 10⁴. A mixture has [NO] = 0.20, [Cl₂] = 0.10, [NOCl] = 0.80 M. Which way does it shift?",
   "Forward (toward NOCl), because Q < K", ["Reverse, because Q > K", "No shift, because Q = K", "Reverse, because Q < K"],
   f"Q = [NOCl]²/([NO]²[Cl₂]) = 0.64/(0.040 × 0.10) = {_Q:.0f}. Q < K, so the reaction proceeds forward.", diff=2)
mc("28.08", "If Q > K, the reaction:",
   "Shifts toward reactants (reverse)", ["Shifts toward products (forward)", "Is at equilibrium", "Stops"],
   "Too much product relative to equilibrium, so the reverse reaction dominates until Q = K.")
mc("28.09", "PCl₃ + Cl₂ ⇌ PCl₅ is at equilibrium. Cl₂ is added. After the system re-equilibrates, [PCl₅] is:",
   "Higher than before, and K is unchanged", ["Lower than before", "Unchanged", "Higher, and K has increased"],
   "Adding a reactant makes Q < K, so the reaction shifts forward. Only temperature changes K.")

# ---------------- L29 ----------------
mc("29.01", "K for A ⇌ 2B is 0.25. What is K for ½A ⇌ B?",
   "0.50", ["0.125", "0.0625", "4.0"], "Multiplying coefficients by ½ raises K to the ½: √0.25 = 0.50.", diff=2)
mc("29.02", "NH₄HS(s) ⇌ NH₃(g) + H₂S(g) is at equilibrium. Adding more solid NH₄HS:",
   "Has no effect on the equilibrium", ["Shifts it forward", "Shifts it backward", "Increases K"],
   "Pure solids don't appear in Q or K, so changing their amount doesn't shift the equilibrium (as long as some is present).")
mc("29.02", "For CH₄(g) + 2H₂S(g) ⇌ CS₂(g) + 4H₂(g) at equilibrium, removing H₂ will:",
   "Shift the reaction toward products", ["Shift the reaction toward reactants", "Have no effect", "Change K"],
   "Removing a product lowers Q below K, so the system makes more products.")
mc("29.03", "For an exothermic reaction, increasing the temperature:",
   "Shifts toward reactants and decreases K", ["Shifts toward products and increases K", "Shifts toward reactants with no change in K", "Has no effect"],
   "Treat heat as a product: adding heat pushes the reaction backward and K decreases.")
mc("29.03", "For an endothermic reaction, cooling the system:",
   "Decreases K and shifts toward reactants", ["Increases K", "Shifts toward products", "Has no effect"],
   "Heat is a reactant in an endothermic reaction; removing it shifts the reaction left and lowers K.")
mc("29.04", "For N₂(g) + 3H₂(g) ⇌ 2NH₃(g), decreasing the volume (raising pressure) shifts the reaction:",
   "Toward NH₃ (fewer gas moles)", ["Toward N₂ and H₂", "No shift", "It changes K"], "Compression favors the side with fewer moles of gas: 2 < 4.")
mc("29.04", "Compressing H₂(g) + I₂(g) ⇌ 2HI(g):",
   "Does not shift the equilibrium", ["Shifts it forward", "Shifts it backward", "Increases K"], "Equal gas moles (2 = 2), so pressure has no effect.")
mc("29.05", "Adding a catalyst to a system at equilibrium:",
   "Does not change the equilibrium composition", ["Shifts it toward products", "Increases K", "Shifts it toward reactants"],
   "Catalysts speed forward and reverse reactions equally; they only help reach equilibrium faster.")
mc("29.05", "2SO₂(g) + O₂(g) ⇌ 2SO₃(g), ΔH < 0. Which pair of changes BOTH favor SO₃?",
   "Lower temperature and higher pressure", ["Higher temperature and higher pressure", "Lower temperature and lower pressure", "Adding a catalyst and raising temperature"],
   "Exothermic → cooling favors products. Fewer gas moles on the right (2 vs 3) → compression favors products.", diff=2)
mc("29.06", "In Hb + O₂ ⇌ HbO₂, oxygen is released in active tissues because:",
   "[O₂] is low there, so the equilibrium shifts toward Hb + O₂", ["[O₂] is high there", "K changes in tissues", "Hemoglobin is destroyed"],
   "In the lungs high [O₂] drives loading; in O₂-poor tissues the equilibrium shifts left and releases O₂.")
mc("29.06", "Carbon monoxide is dangerous because:",
   "It binds hemoglobin with a much larger K than O₂, displacing O₂", ["It destroys red blood cells", "It is acidic", "It has a smaller binding constant than O₂"],
   "HbCO is strongly favored, so even small CO levels occupy O₂ binding sites.")
_K = 0.28; _cs2 = 0.250 / 4.70; _h2 = 1.10 / 4.70; _h2s = 0.500 / 4.70
_ch4 = _K * _cs2 * _h2 ** 4 / _h2s ** 2
num("29.07", "CS₂(g) + 4H₂(g) ⇌ CH₄(g) + 2H₂S(g), K = 0.28. A 4.70 L flask at equilibrium contains 0.250 mol CS₂, 1.10 mol H₂ and 0.500 mol H₂S. What is [CH₄]?",
    _ch4, "M", f"Convert to M: CS₂ {_cs2:.4f}, H₂ {_h2:.4f}, H₂S {_h2s:.4f}. [CH₄] = K[CS₂][H₂]⁴/[H₂S]² = {sci(_ch4)} M.", diff=3)
_hi0 = 1.00 / 2.00; _x = _hi0 - 0.390; _kc = (_x / 2) ** 2 / 0.390 ** 2
frq("29.08", "1.00 mol HI is placed in a 2.00 L flask: 2HI(g) ⇌ H₂(g) + I₂(g). At equilibrium [HI] = 0.390 M.",
    [part_num("Initial [HI]?", _hi0, "M"), part_num("Equilibrium [H₂]?", _x / 2, "M"), part_num("Kc?", _kc, "")],
    f"[HI]₀ = 0.500 M. HI consumed = 0.500 − 0.390 = 0.110 M; by 2 : 1 : 1, [H₂] = [I₂] = 0.0550 M. Kc = (0.0550)²/(0.390)² = {_kc:.4f}.")

# ---------------- L30 ----------------
mc("30.01", "Which stress increases the equilibrium amount of HbO₂ in the lungs?",
   "Higher O₂ partial pressure", ["Lower O₂ partial pressure", "Adding CO", "Removing hemoglobin"],
   "More O₂ shifts Hb + O₂ ⇌ HbO₂ to the right.")
num("30.02", "For A ⇌ 2B, K = 0.040. At equilibrium [A] = 0.25 M. What is [B]?", math.sqrt(0.040 * 0.25), "M",
    "K = [B]²/[A] → [B] = √(0.040 × 0.25) = 0.10 M.", diff=2)
_x = 0.200 * 7 / 9
frq("30.03", "H₂(g) + I₂(g) ⇌ 2HI(g), Kc = 49.0. Initially [H₂] = [I₂] = 0.200 M and no HI.",
    [part_num("Equilibrium [HI]?", 2 * _x, "M"), part_num("Equilibrium [H₂]?", 0.200 - _x, "M")],
    f"(2x)²/(0.200 − x)² = 49 → take the square root: 2x/(0.200 − x) = 7.0 → x = 1.4/9 = {_x:.4f}. [HI] = 2x = {2*_x:.3f} M; [H₂] = {0.200-_x:.4f} M.")
_x = math.sqrt(1.0e-5 * 0.80 * 0.20 / 4)
num("30.04", "N₂ + O₂ ⇌ 2NO, Kc = 1.0 × 10⁻⁵. Starting with [N₂] = 0.80 M and [O₂] = 0.20 M, what is [NO] at equilibrium? (Use the small-x approximation.)",
    2 * _x, "M", f"(2x)²/((0.80)(0.20)) = 1.0 × 10⁻⁵ → x = {sci(_x)}. [NO] = 2x = {sci(2*_x)} M. Check: x is ≪ 5% of 0.20.", diff=3)
_a, _b, _c = 3, -1.2, 0.08
_x = (-_b - math.sqrt(_b * _b - 4 * _a * _c)) / (2 * _a)
num("30.04", "CO + H₂O ⇌ CO₂ + H₂, Kc = 4.0. Initially [CO] = 0.100 M, [H₂O] = 0.200 M. What is [CO₂] at equilibrium?",
    _x, "M", f"x²/((0.100 − x)(0.200 − x)) = 4.0 → 3x² − 1.2x + 0.080 = 0 → x = {_x:.4f} or 0.3155. Reject 0.3155 (more than the CO present). [CO₂] = {_x:.4f} M.", diff=3)
mc("30.05", "When several concentrations are changed at once, the first step to find the direction of shift is:",
   "Calculate Q and compare it to K", ["Assume the reaction goes forward", "Use the 5% rule", "Change the value of K"],
   "Q tells you which way x runs: Q < K forward, Q > K reverse.")
tf("30.05", "The small-x approximation is acceptable when x is less than 5% of the initial concentration.", True,
   "If x/C₀ × 100 < 5%, dropping x from (C₀ − x) introduces negligible error; otherwise solve the quadratic.")
mc("30.06", "Which describes a weak acid?",
   "It ionizes only partially in water", ["It is always dilute", "It ionizes completely", "It has no H atoms"],
   "Strength (extent of ionization) is different from concentration (how much is dissolved).")
mc("30.06", "What is the Ka expression for HA + H₂O ⇌ H₃O⁺ + A⁻?",
   "[H₃O⁺][A⁻]/[HA]", ["[HA]/([H₃O⁺][A⁻])", "[H₃O⁺][A⁻]/([HA][H₂O])", "[H₃O⁺]/[A⁻]"], "Water (the solvent) is omitted.")
mc("30.07", "Which is NOT a strong acid?",
   "HF", ["HCl", "HNO₃", "HClO₄"], "Strong acids: HCl, HBr, HI, HNO₃, HClO₄ and the first proton of H₂SO₄. HF is weak.")
num("30.07", "How many moles of H₃O⁺ are in 25.0 mL of 0.100 M HCl?", 0.0250 * 0.100, "mol",
    "Strong acid ionizes completely: mol = MV = 0.100 × 0.0250 L = 2.50 × 10⁻³ mol.", diff=1)
mc("30.07", "Which is a strong base?",
   "Ba(OH)₂", ["NH₃", "Al(OH)₃", "CH₃NH₂"],
   "Group 1 hydroxides and the heavier Group 2 hydroxides (Ca, Sr, Ba) are strong bases. NH₃ and amines are weak.")
mc("30.08", "Which hydrogen in acetic acid, CH₃COOH, is acidic?",
   "The H on the –OH of the carboxyl group", ["Any H on the CH₃ group", "All four H atoms", "None"],
   "Only the O–H proton is lost: CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺.")
mc("30.08", "When NH₃ dissolves in water, which ions form?",
   "NH₄⁺ and OH⁻", ["NH₂⁻ and H₃O⁺", "NH₄⁺ and H₃O⁺", "N³⁻ and H⁺"], "NH₃ + H₂O ⇌ NH₄⁺ + OH⁻; ammonia accepts a proton from water.")
mc("30.09", "In 2H₂O ⇌ H₃O⁺ + OH⁻, water acts as:",
   "Both an acid and a base (amphoteric)", ["Only an acid", "Only a base", "Neither"], "One water donates a proton (acid); the other accepts it (base).")
