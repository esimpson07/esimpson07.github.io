from qb_core import *
import math

lg = math.log10

# ---------------- L31 ----------------
mc("31.01", "Which acid has the largest Ka at the same concentration: one that is 1%, 5% or 20% dissociated?",
   "The 20% dissociated acid", ["The 1% dissociated acid", "The 5% dissociated acid", "All have the same Ka"],
   "At comparable concentration, greater degree of dissociation means a stronger acid and a larger Ka.")
num("31.02", "What is the pH of a solution with [H₃O⁺] = 3.2 × 10⁻³ M?", -lg(3.2e-3), "",
    f"pH = −log(3.2 × 10⁻³) = {-lg(3.2e-3):.2f}.", abs_tol=0.02, diff=1)
num("31.02", "Diet Coke has a pH of about 3.1. What is its [H₃O⁺]?", 10 ** -3.1, "M",
    f"[H₃O⁺] = 10^(−pH) = 10^(−3.1) = {sci(10**-3.1, 2)} M.", tol=0.05, diff=1)
num("31.02", "At 25 °C, [H₃O⁺] = 2.5 × 10⁻⁴ M. What is [OH⁻]?", KW / 2.5e-4, "M",
    "[OH⁻] = Kw/[H₃O⁺] = 1.0 × 10⁻¹⁴ / 2.5 × 10⁻⁴ = 4.0 × 10⁻¹¹ M.", diff=1)
mc("31.02", "A solution has pH = 8.5 at 25 °C. It is:",
   "Basic", ["Acidic", "Neutral", "Cannot tell"], "pH < 7 acidic, = 7 neutral, > 7 basic (at 25 °C).")
num("31.03", "Acetic acid has Ka = 1.8 × 10⁻⁵. What is its pKa?", -lg(1.8e-5), "", f"pKa = −log Ka = {-lg(1.8e-5):.2f}.", abs_tol=0.02, diff=1)
mc("31.03", "Acid X has pKa 3.2; acid Y has pKa 9.2. Which statement is correct?",
   "X is the stronger acid (larger Ka)", ["Y is the stronger acid", "They are equally strong", "Y has the larger Ka"],
   "Smaller pKa = larger Ka = stronger acid. Each pKa unit is a factor of 10, so X has a Ka 10⁶ times larger.")
mc("31.03", "What is the Kb expression for a weak base B?",
   "[BH⁺][OH⁻]/[B]", ["[B][H₃O⁺]/[BH⁺]", "[BH⁺]/([B][OH⁻])", "[B]/[BH⁺][OH⁻]"], "B + H₂O ⇌ BH⁺ + OH⁻.")
mc("31.04", "What is the net ionic equation for HCl(aq) + NaOH(aq)?",
   "H₃O⁺(aq) + OH⁻(aq) → 2H₂O(l)", ["Na⁺ + Cl⁻ → NaCl(s)", "HCl + NaOH → NaCl + H₂O", "H⁺ + Na⁺ → NaH"],
   "Na⁺ and Cl⁻ are spectator ions and cancel from the complete ionic equation.")
mc("31.04", "In a titration, the solution in the buret that is added is the:",
   "Titrant", ["Analyte", "Indicator", "Buffer"], "Titrant is added from the buret to the analyte (the solution being analyzed) until equivalence.")
_M = 0.1000 * 25.00 / 22.45
num("31.05", "25.00 mL of 0.1000 M HCl requires 22.45 mL of NaOH to reach equivalence. What is [NaOH]?", _M, "M",
    f"mol HCl = 0.1000 × 0.02500 = 2.500 × 10⁻³ = mol NaOH (1:1). [NaOH] = 2.500 × 10⁻³ / 0.02245 = {_M:.4f} M.", tol=0.003)
mc("31.05", "What is the pH at the equivalence point of a strong acid–strong base titration at 25 °C?",
   "7.00", ["Above 7", "Below 7", "Equal to pKa"], "The resulting salt (e.g. NaCl) does not hydrolyze, so the solution is neutral.")
mc("31.06", "At the half-equivalence point in the titration of acetic acid with NaOH:",
   "pH = pKa", ["pH = 7", "pH = 14 − pKa", "[HA] = 0"], "Half the acid has become A⁻, so [HA] = [A⁻], [H₃O⁺] = Ka and pH = pKa.")
mc("31.06", "The equivalence point of acetic acid titrated with NaOH is above pH 7 because:",
   "Acetate (the conjugate base) hydrolyzes to make OH⁻", ["Excess NaOH is present", "Acetic acid is a strong acid", "Na⁺ is acidic"],
   "At equivalence the solution is sodium acetate: CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻.")
num("31.06", "25.0 mL of weak acid requires 30.0 mL of NaOH for equivalence. At what volume of NaOH is pH = pKa?", 15.0, "mL",
    "Half-equivalence: ½ × 30.0 = 15.0 mL.", diff=1)
mc("31.07", "Which definition describes a base as an electron-pair donor?",
   "Lewis", ["Arrhenius", "Brønsted–Lowry", "Le Châtelier"], "Arrhenius: makes OH⁻ in water. Brønsted–Lowry: proton acceptor. Lewis: electron-pair donor.")
mc("31.07", "In a curved-arrow drawing of proton transfer, the arrow starts at:",
   "The base's lone pair and points to the acidic H", ["The H and points to the base", "The acid's nucleus", "The conjugate acid"],
   "Arrows show electron movement: from the lone pair (nucleophile) to the electron-poor H; a second arrow moves the H–A bond electrons onto A.")
mc("31.08", "In CH₃COOH + NH₃ ⇌ CH₃COO⁻ + NH₄⁺, which are the conjugate acid–base pairs?",
   "CH₃COOH/CH₃COO⁻ and NH₄⁺/NH₃", ["CH₃COOH/NH₃ and CH₃COO⁻/NH₄⁺", "CH₃COOH/NH₄⁺ only", "NH₃/CH₃COO⁻ only"],
   "Conjugate pairs differ by exactly one H⁺ (and one unit of charge).")
mc("31.08", "In HBr + H₂O → Br⁻ + H₃O⁺, what is the conjugate base of HBr?",
   "Br⁻", ["H₃O⁺", "H₂O", "OH⁻"], "Remove one H⁺ from HBr: Br⁻.")
mc("31.08", "In H₂O + SO₃²⁻ ⇌ OH⁻ + HSO₃⁻, which species is the acid?",
   "H₂O", ["SO₃²⁻", "OH⁻", "HSO₃⁻ (on the reactant side)"], "Water donates a proton to sulfite, becoming OH⁻; sulfite becomes HSO₃⁻.")
mc("31.09", "Which is a cationic acid?",
   "NH₄⁺", ["NH₃", "OH⁻", "Cl⁻"], "NH₄⁺ (and H₃O⁺) are positively charged proton donors.")
mc("31.09", "Which is the stronger acid?",
   "H₃O⁺", ["H₂O", "They are equal", "Neither is an acid"], "Within a related pair, the more positive species (H₃O⁺ vs H₂O, NH₄⁺ vs NH₃) is the stronger acid.")

# ---------------- L32 ----------------
mc("32.01", "Which statement about a Lewis acid–base reaction is correct?",
   "The base donates an electron pair to the acid", ["The acid donates an electron pair", "A proton must always be transferred", "Only ions can react"],
   "Lewis acids accept electron pairs; Brønsted–Lowry proton transfer is one special case.")
mc("32.02", "In the salt NH₄Cl, which ion is the acid?",
   "NH₄⁺", ["Cl⁻", "Both", "Neither"], "Cl⁻ is a spectator (conjugate of a strong acid). NH₄⁺ donates a proton to water.")
mc("32.02", "Which is the stronger base?",
   "NH₂⁻", ["NH₃", "They are equal", "Neither is a base"], "In a related series, the more negative species (NH₂⁻ vs NH₃, OH⁻ vs H₂O) is the stronger base.")
mc("32.03", "A solution of NaF in water is:",
   "Basic, because F⁻ hydrolyzes to give OH⁻", ["Acidic, because F⁻ gives H₃O⁺", "Neutral", "Basic, because Na⁺ gives OH⁻"],
   "Na⁺ is a spectator. F⁻ is the conjugate base of the weak acid HF: F⁻ + H₂O ⇌ HF + OH⁻.")
mc("32.03", "Which salt gives an acidic solution?",
   "NH₄Cl", ["NaCl", "NaCH₃COO", "KF"], "NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺. NaCl is neutral; acetate and fluoride are basic.")
num("32.04", "HF has Ka = 6.8 × 10⁻⁴. What is Kb for F⁻ at 25 °C?", KW / 6.8e-4, "", f"Kb = Kw/Ka = 1.0 × 10⁻¹⁴ / 6.8 × 10⁻⁴ = {sci(KW/6.8e-4, 2)}.", diff=1)
num("32.04", "NH₄⁺ has pKa 9.25. What is pKb for NH₃?", 14 - 9.25, "", "pKa + pKb = 14.00 at 25 °C → pKb = 4.75.", abs_tol=0.01, diff=1)
tf("32.04", "The stronger an acid, the weaker its conjugate base.", True, "KaKb = Kw: a large Ka forces a small Kb.")
mc("32.05", "HCOOH (pKa 3.74) + CN⁻ ⇌ HCOO⁻ + HCN (pKa 9.21). Which side is favored?",
   "Products, because the reactant acid is stronger than the product acid", ["Reactants", "Neither", "Cannot tell without concentrations"],
   "ΔpKa = pKa(product acid) − pKa(reactant acid) = 9.21 − 3.74 = +5.47 > 0, so K = 10^5.47 and products are favored. Equilibrium lies toward the weaker acid.", diff=2)
num("32.05", "For HF (pKa 3.17) + HS⁻ ⇌ F⁻ + H₂S (pKa 7.04), what is K?", 10 ** (7.04 - 3.17), "",
    f"K = 10^(ΔpKa) = 10^(7.04 − 3.17) = 10^3.87 = {sci(10**3.87)}.", tol=0.05, diff=2)
mc("32.06", "Why is Ka₂ of a polyprotic acid usually smaller than Ka₁?",
   "It is harder to remove a proton from a negatively charged ion", ["The second proton is more acidic", "Ka₂ is measured at lower temperature", "The first proton is bonded more strongly"],
   "The anion attracts the remaining H⁺ more strongly, so each successive ionization is weaker.")
tf("32.06", "Both protons of H₂SO₄ ionize completely in water.", False, "The first ionization is strong; HSO₄⁻ is a weak acid (Ka₂ ≈ 1 × 10⁻²).")
mc("32.07", "Which phosphate species predominates at pH 7.20 (= pKa₂)?",
   "Equal amounts of H₂PO₄⁻ and HPO₄²⁻", ["Mostly H₃PO₄", "Mostly PO₄³⁻", "Only H₂PO₄⁻"], "At pH = pKa₂, the conjugate pair for that step is present in a 1:1 ratio.")
mc("32.08", "Glycine (pKa ≈ 2.3 for –COOH and 9.6 for –NH₃⁺) at pH 7 exists mainly as:",
   "The zwitterion, ⁺H₃N–CH₂–COO⁻ (net charge 0)", ["⁺H₃N–CH₂–COOH (net +1)", "H₂N–CH₂–COO⁻ (net −1)", "H₂N–CH₂–COOH (neutral, no charges)"],
   "pH 7 is above the carboxyl pKa (deprotonated) and below the amino pKa (protonated).")
mc("32.08", "At pH 1, an amino acid with a nonionizing side chain has net charge:",
   "+1", ["0", "−1", "+2"], "Both groups are protonated: –COOH (0) and –NH₃⁺ (+1).")
mc("32.08", "At pH 11, the same amino acid has net charge:",
   "−1", ["0", "+1", "−2"], "Both groups are deprotonated: –COO⁻ (−1) and –NH₂ (0).")

# ---------------- L33 ----------------
mc("33.01", "Which is the correct second ionization of H₃PO₄?",
   "H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺", ["H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺", "HPO₄²⁻ + H₂O ⇌ PO₄³⁻ + H₃O⁺", "H₃PO₄ ⇌ PO₄³⁻ + 3H⁺"],
   "Ka₁: H₃PO₄ → H₂PO₄⁻; Ka₂: H₂PO₄⁻ → HPO₄²⁻; Ka₃: HPO₄²⁻ → PO₄³⁻.")
mc("33.02", "On a titration curve of H₃PO₄ with NaOH, the pH equals pKa₂ at:",
   "1.5 equivalents of OH⁻", ["1 equivalent", "2 equivalents", "0.5 equivalents"],
   "pKa values sit at half-integer equivalents (0.5, 1.5, 2.5); equivalence points sit at integer equivalents.", diff=2)
mc("33.02", "At exactly 1 equivalent of OH⁻ added to H₃PO₄, the predominant species is:",
   "H₂PO₄⁻", ["H₃PO₄", "HPO₄²⁻", "PO₄³⁻"], "One proton has been fully removed.")
mc("33.03", "As an amino acid is titrated from low pH with OH⁻, which group is deprotonated first?",
   "The carboxyl group (–COOH)", ["The ammonium group (–NH₃⁺)", "Both at once", "Neither"], "–COOH has the lower pKa (~2), so it loses its proton first.")
mc("33.03", "For an amino acid titrated with OH⁻, at 1.0 equivalent the predominant form is the:",
   "Zwitterion", ["Cation", "Anion", "Fully protonated form"], "1 eq removes the carboxyl proton; 0.5 eq is pKa₁ and 1.5 eq is pKa₂.")
mc("33.04", "For an initially pure weak acid HA, the ICE table equilibrium row is:",
   "[HA] = C₀ − x, [H₃O⁺] = x, [A⁻] = x", ["[HA] = x, [H₃O⁺] = C₀", "[HA] = C₀, [A⁻] = 0", "[HA] = C₀ + x"],
   "Ka = x²/(C₀ − x); water's own H₃O⁺ can usually be neglected.")
_x = math.sqrt(1.3e-5 * 0.10)
num("33.05", "Propanoic acid has Ka = 1.3 × 10⁻⁵. What is the pH of a 0.10 M solution?", -lg(_x), "",
    f"x = √(KaC₀) = √(1.3 × 10⁻⁶) = {sci(_x)} M; pH = {-lg(_x):.2f}. Check: {100*_x/0.10:.1f}% < 5%.", abs_tol=0.02)
_x = math.sqrt(1.8e-5 * 1.0)
num("33.05", "What is the pH of 1.0 M acetic acid (Ka = 1.8 × 10⁻⁵)?", -lg(_x), "",
    f"x = √(1.8 × 10⁻⁵) = {sci(_x)}; pH = {-lg(_x):.2f}.", abs_tol=0.02)
_x = 10 ** -2.68; _Ka = _x ** 2 / (0.085 - _x)
num("33.06", "A 0.085 M solution of phenylacetic acid has pH 2.68. What is Ka?", _Ka, "",
    f"[H₃O⁺] = 10^(−2.68) = {sci(_x)} = x. Ka = x²/(0.085 − x) = {sci(_Ka)}.", tol=0.03)
mc("33.07", "For 0.0010 M of an acid with Ka = 1.0 × 10⁻³, can you use x ≈ √(KaC₀)?",
   "No, x would be far more than 5% of C₀, so solve the quadratic", ["Yes, always", "Yes, because Ka is small", "No, because the acid is strong"],
   "C₀/Ka = 1, far below ~400; √(KaC₀) = 0.0010 = 100% of C₀, which is absurd.", diff=2)
num("33.07", "0.20 M HA has Ka = 2.0 × 10⁻⁵. What is the percent dissociation?", 100 * math.sqrt(2.0e-5 * 0.20) / 0.20, "%",
    f"x = √(2.0 × 10⁻⁵ × 0.20) = {sci(math.sqrt(4e-6))}; % = 100x/C₀ = {100*math.sqrt(4e-6)/0.2:.1f}%.", tol=0.02)

# ---------------- L34 ----------------
tf("34.01", "Percent dissociation of a weak acid increases as the acid is diluted.", True,
   "% = 100√(Ka/C₀) under the approximation: smaller C₀ → larger percent dissociation.")
mc("34.02", "A buffer is best defined as a solution that:",
   "Resists changes in pH when small amounts of acid or base are added", ["Has pH 7", "Contains only a strong acid", "Neutralizes any amount of acid"],
   "Buffers contain both a weak acid and its conjugate base (or weak base + conjugate acid).")
mc("34.02", "In the buffering region of a weak acid–strong base titration curve:",
   "The pH changes slowly", ["The pH changes rapidly", "The pH equals 7", "Only strong acid is present"],
   "The region around half-equivalence contains both HA and A⁻ and is the flattest part of the curve.")
mc("34.03", "Which mixture is a buffer?",
   "CH₃COOH and NaCH₃COO", ["HCl and NaCl", "NaOH and NaCl", "HNO₃ and KNO₃"], "It needs a weak acid and its conjugate base; strong acids have no useful conjugate base.")
num("34.03", "A buffer contains 0.15 M NH₃ and 0.10 M NH₄Cl. What is the total formal buffer concentration?", 0.25, "M",
    "Total = [NH₃] + [NH₄⁺] = 0.25 M.", diff=1)
mc("34.04", "When HCl is added to an acetate buffer, which reaction occurs?",
   "CH₃COO⁻ + H₃O⁺ → CH₃COOH + H₂O", ["CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O", "Na⁺ + Cl⁻ → NaCl", "CH₃COOH + H₃O⁺ → products"],
   "The base component consumes added acid, so [A⁻] falls and [HA] rises slightly.")
mc("34.05", "Which enzyme speeds the conversion of CO₂ + H₂O to H₂CO₃ in blood?",
   "Carbonic anhydrase", ["Hexokinase", "Invertase", "Hemoglobin"], "CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻; carbonic anhydrase makes the first step fast.")
mc("34.05", "In working tissues, CO₂ levels are high. The bicarbonate equilibrium shifts to produce:",
   "More H⁺ and HCO₃⁻", ["Less H⁺", "More CO₂ gas", "More O₂"], "Le Châtelier: added CO₂ pushes CO₂ + H₂O ⇌ H⁺ + HCO₃⁻ to the right.")
mc("34.06", "If the lungs remove less CO₂ than normal, blood pH:",
   "Decreases (acidosis)", ["Increases (alkalosis)", "Stays at exactly 7.4", "Becomes 7.0"], "Retained CO₂ shifts the equilibrium toward H⁺.")
mc("34.07", "Hyperventilation leads to:",
   "Respiratory alkalosis", ["Respiratory acidosis", "Metabolic acidosis", "Metabolic alkalosis"], "Excess CO₂ loss lowers [H⁺], raising pH.")
mc("34.07", "Accumulation of fixed acids such as lactic acid causes:",
   "Metabolic acidosis", ["Respiratory acidosis", "Metabolic alkalosis", "Respiratory alkalosis"],
   "Metabolic disturbances involve acid/bicarbonate other than CO₂; respiratory ones involve CO₂.")
mc("34.08", "Prolonged vomiting (loss of stomach acid) leads to:",
   "Metabolic alkalosis", ["Metabolic acidosis", "Respiratory acidosis", "No change"], "Losing HCl removes acid from the body.")
mc("34.08", "Ethylene glycol (antifreeze) poisoning causes metabolic acidosis because:",
   "It is metabolized to glycolic acid", ["It removes CO₂", "It is a strong base", "It binds hemoglobin"],
   "Treatment with ethanol works because ethanol competes for the same enzyme (a competitive substrate), slowing glycolic-acid formation.", diff=2)
mc("34.09", "How do the kidneys compensate for metabolic acidosis?",
   "By excreting more H⁺ and retaining HCO₃⁻", ["By retaining H⁺", "By excreting HCO₃⁻", "By slowing breathing"],
   "Renal compensation adjusts H⁺/HCO₃⁻; respiratory compensation (faster breathing) removes CO₂.")
mc("34.09", "Why is urine buffered?",
   "So substantial acid can be excreted without the urine pH becoming too low", ["To keep urine at pH 7.4", "To store CO₂", "To prevent water loss"],
   "Buffers in urine bind H⁺, allowing large acid excretion in a manageable volume.")
mc("34.10", "In red blood cells in tissues, HCO₃⁻ leaves the cell in exchange for:",
   "Cl⁻ (the chloride shift)", ["Na⁺", "O₂", "H⁺"], "Bicarbonate/chloride exchange carries most CO₂ as HCO₃⁻ in plasma; the process reverses in the lungs.")
mc("34.10", "Most CO₂ is carried in blood as:",
   "Bicarbonate (HCO₃⁻)", ["CO₂ bound directly to hemoglobin", "Dissolved CO₂ gas", "Carbonic acid"], "Only a smaller fraction is bound directly to hemoglobin.")

# ---------------- L35 ----------------
_pka = -lg(1.9e-5); _pH = _pka + lg(0.070 / 0.050)
num("35.01", "A buffer is 0.050 M HN₃ (Ka = 1.9 × 10⁻⁵) and 0.070 M NaN₃. What is its pH?", _pH, "",
    f"pKa = {_pka:.2f}. pH = pKa + log([A⁻]/[HA]) = {_pka:.2f} + log(1.40) = {_pH:.2f}.", abs_tol=0.02)
mc("35.01", "A buffer has [A⁻]/[HA] = 0.5. Its pH is:",
   "Below the pKa", ["Above the pKa", "Equal to the pKa", "Exactly 7"], "log(0.5) < 0, so pH < pKa. More acid than base → pH below pKa.")
mc("35.02", "An acetic acid buffer (pKa 4.74) is useful in roughly what pH range?",
   "3.74 to 5.74", ["4.74 to 7.00", "1 to 14", "6.74 to 8.74"], "Useful range ≈ pKa ± 1, i.e. [A⁻]/[HA] between 0.1 and 10.")
mc("35.03", "Buffer A is 0.50 M HA / 0.50 M A⁻; buffer B is 0.05 M HA / 0.05 M A⁻. Which statement is true?",
   "Same pH, but A has 10× the buffer capacity", ["A has a lower pH", "B has a higher capacity", "They are identical in every way"],
   "pH depends on the ratio (equal here); capacity depends on the total amount of buffer components.")
mc("35.03", "At a fixed total concentration, which ratio gives the most balanced capacity against both acid and base?",
   "[A⁻]/[HA] = 1", ["[A⁻]/[HA] = 10", "[A⁻]/[HA] = 0.1", "[A⁻]/[HA] = 100"], "Equal components can absorb equal amounts of acid or base.")
mc("35.04", "To make a buffer at pH 4.50, which acid is the best choice?",
   "Acetic acid (pKa 4.74)", ["Formic acid (pKa 3.74)", "Dihydrogen phosphate (pKa 7.20)", "Ammonium (pKa 9.25)"], "Choose the pKa closest to the target pH.")
num("35.04", "What [A⁻]/[HA] ratio is needed for an acetate buffer (pKa 4.74) at pH 4.50?", 10 ** (4.50 - 4.74), "",
    f"[A⁻]/[HA] = 10^(pH − pKa) = 10^(−0.24) = {10**-0.24:.2f}.", tol=0.03)
_r = 10 ** (4.00 - 3.86); _ha = 0.100 / (1 + _r); _a = 0.100 - _ha
frq("35.05", "You need 1.00 L of a lactic acid / sodium lactate buffer (pKa 3.86) at pH 4.00 with total concentration 0.100 M. (Lactic acid 90.08 g/mol; sodium lactate 112.06 g/mol)",
    [part_num("[lactate]/[lactic acid] ratio?", _r, "", tol=0.02),
     part_num("[lactic acid]?", _ha, "M"),
     part_num("Mass of lactic acid?", _ha * 90.08, "g"),
     part_num("Mass of sodium lactate?", _a * 112.06, "g")],
    f"ratio = 10^(4.00 − 3.86) = {_r:.3f}. [HA] + [A⁻] = 0.100 → [HA] = 0.100/(1 + {_r:.3f}) = {_ha:.4f} M; [A⁻] = {_a:.4f} M. Masses: {_ha*90.08:.2f} g lactic acid and {_a*112.06:.2f} g sodium lactate.")
mc("35.06", "Which mixture produces an acetate buffer?",
   "0.20 mol CH₃COOH + 0.10 mol NaOH", ["0.10 mol CH₃COOH + 0.20 mol NaOH", "0.10 mol HCl + 0.10 mol NaOH", "0.20 mol CH₃COOH + 0.20 mol NaOH"],
   "Partial neutralization: NaOH converts half the acid to acetate, leaving 0.10 mol HA + 0.10 mol A⁻. Excess or equal NaOH leaves no HA.", diff=2)
_ph = -lg(1.0e-3 / 0.101)
num("35.07", "1.0 mL of 1.0 M HCl is added to 100.0 mL of pure water (pH 7.00). What is the new pH?", _ph, "",
    f"mol H₃O⁺ = 1.0 × 10⁻³; V = 0.101 L → [H₃O⁺] = {1e-3/0.101:.4f} M; pH = {_ph:.2f}. A change of 5 pH units.", abs_tol=0.02)
_p1 = 4.74 + lg(0.090 / 0.110)
num("35.07", "A 1.00 L buffer has 0.100 mol CH₃COOH and 0.100 mol CH₃COO⁻ (pKa 4.74). What is the pH after adding 0.010 mol HCl?", _p1, "",
    f"Neutralize first: A⁻ 0.100 − 0.010 = 0.090; HA 0.100 + 0.010 = 0.110. pH = 4.74 + log(0.090/0.110) = {_p1:.2f}.", abs_tol=0.02)
_p2 = 4.74 + lg(0.110 / 0.090)
num("35.08", "The same buffer (0.100 mol HA, 0.100 mol A⁻, pKa 4.74) instead receives 0.010 mol NaOH. New pH?", _p2, "",
    f"OH⁻ consumes HA: HA 0.090, A⁻ 0.110. pH = 4.74 + log(0.110/0.090) = {_p2:.2f}.", abs_tol=0.02)
_p3 = 4.74 + lg((0.0100 - 0.0050) / (0.0100 + 0.0050))
mc("35.08", "A tenfold more dilute buffer (0.0100 mol HA + 0.0100 mol A⁻, pKa 4.74) receives 0.0050 mol HCl. What happens?",
   f"pH falls to about {_p3:.2f}, a much larger change than in the concentrated buffer", ["pH stays at 4.74", "pH falls to about 4.65, same as the concentrated buffer", "The buffer is completely destroyed, so pH ≈ 1"],
   f"A⁻ 0.0050, HA 0.0150 → pH = 4.74 + log(0.333) = {_p3:.2f}. Lower capacity means the same addition makes a bigger change.", diff=3)
