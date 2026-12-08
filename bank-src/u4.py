from qb_core import *
import math

# ---------------- L21 ----------------
frq("21.01", "For 2H₂(g) + O₂(g) → 2H₂O(g), O₂ is consumed at 0.015 M/s.",
    [part_num("Rate of disappearance of H₂?", 0.030, "M/s"), part_num("Rate of appearance of H₂O?", 0.030, "M/s")],
    "−Δ[O₂]/Δt = −½Δ[H₂]/Δt = ½Δ[H₂O]/Δt. So H₂ disappears at 2 × 0.015 = 0.030 M/s and H₂O appears at 0.030 M/s.")
mc("21.01", "For aA + bB → cC, which expression is the reaction rate?",
   "−(1/a)Δ[A]/Δt", ["−aΔ[A]/Δt", "+(1/a)Δ[A]/Δt", "Δ[A]/(aΔ[C])"],
   "Divide each species' rate by its coefficient; use a minus sign for reactants so the rate is positive.")
mc("21.02", "In CH₄ + 2O₂ → CO₂ + 2H₂O, if CO₂ forms at 0.25 M/s, how fast does O₂ disappear?",
   "0.50 M/s", ["0.25 M/s", "0.125 M/s", "1.0 M/s"], "O₂ : CO₂ = 2 : 1, so O₂ disappears twice as fast: 0.50 M/s.")
tf("21.02", "When reporting a species rate, you should state which species it refers to.", True,
   "Different species change at different rates (set by the coefficients), so a number alone is ambiguous.")
mc("21.03", "For rate = k[A]⁰, the rate:",
   "Does not depend on [A]", ["Doubles when [A] doubles", "Quadruples when [A] doubles", "Is always zero"],
   "Anything to the zero power is 1, so rate = k regardless of [A].")
tf("21.03", "The exponents in a rate law can be found from the coefficients of the balanced overall equation.", False,
   "Orders for an overall reaction must be measured experimentally; they generally do not match the coefficients.")
mc("21.04", "A plot of rate versus [A] (other reactants fixed) is a horizontal line. The order in A is:",
   "0", ["1", "2", "3"], "Flat = zero order; straight rising line through the origin = first order; upward curve = second order.")
mc("21.04", "Doubling [A] increases the rate eightfold. The order in A is:",
   "3", ["2", "4", "8"], "2ⁿ = 8 → n = 3.")
mc("21.05", "What are the units of k for a reaction that is second order overall (concentration in M, time in s)?",
   "M⁻¹ s⁻¹", ["s⁻¹", "M s⁻¹", "M⁻² s⁻¹"], "Units of k = M^(1 − overall order)/s. Order 2 → M⁻¹ s⁻¹. Zero: M s⁻¹; first: s⁻¹; third: M⁻² s⁻¹.")
mc("21.05", "Rate = k[A][B]. This reaction is:",
   "First order in A, first order in B, second order overall", ["Second order in A", "First order overall", "Zero order in B"],
   "Overall order = sum of exponents = 1 + 1 = 2. This differs from rate = k[A]², which is second order in a single reactant.")
_k = 1.2e-3 / (0.10 * 0.10)
frq("21.06", "For 2NO + Br₂ → 2NOBr: Run 1 [NO] = 0.10 M, [Br₂] = 0.10 M, rate 1.2 × 10⁻³ M/s. Run 2 [NO] = 0.20, [Br₂] = 0.10, rate 4.8 × 10⁻³. Run 3 [NO] = 0.10, [Br₂] = 0.20, rate 2.4 × 10⁻³.",
    [part_num("Order in NO?", 2, "", tol=0), part_num("Order in Br₂?", 1, "", tol=0),
     part_num("k (M⁻² s⁻¹)?", 1.2e-3 / (0.10 ** 2 * 0.10), "M⁻² s⁻¹")],
    "1→2: [NO] ×2, rate ×4 → second order in NO. 1→3: [Br₂] ×2, rate ×2 → first order in Br₂. k = 1.2 × 10⁻³ / (0.10² × 0.10) = 1.2 M⁻² s⁻¹. Rate = 1.2[NO]²[Br₂].")
mc("21.06", "In two runs, [A] is tripled with [B] fixed and the rate does not change. What is the order in A?",
   "0", ["1", "3", "−1"], "3ⁿ = 1 → n = 0.")
mc("21.07", "Which question requires an integrated rate law rather than a differential rate law?",
   "How much reactant remains after 15 minutes?", ["How does the rate change if [A] doubles?", "What is the order in B?",
   "What are the units of k?"], "Differential laws relate rate to concentration; integrated laws give concentration as a function of time.")
mc("21.08", "For a first-order reaction, which plot is linear?",
   "ln[A] versus t", ["[A] versus t", "1/[A] versus t", "[A]² versus t"],
   "Zero order: [A] vs t (slope −k). First: ln[A] vs t (slope −k). Second: 1/[A] vs t (slope +k).")
mc("21.08", "A plot of 1/[A] versus t is linear with slope 0.25 M⁻¹ s⁻¹. What are the order and k?",
   "Second order; k = 0.25 M⁻¹ s⁻¹", ["First order; k = 0.25 s⁻¹", "Second order; k = −0.25 M⁻¹ s⁻¹", "Zero order; k = 0.25 M s⁻¹"],
   "1/[A] vs t linear → second order, and slope = +k.")
_t = math.log(0.80 / 0.20) / 0.0462
num("21.09", "A first-order reaction has k = 0.0462 min⁻¹. How long does it take [A] to fall from 0.80 M to 0.20 M?", _t, "min",
    f"ln([A]₀/[A]) = kt → t = ln(0.80/0.20)/0.0462 = {math.log(4):.4f}/0.0462 = {_t:.1f} min.")
_a2 = 1 / (1 / 0.20 + 0.50 * 30)
num("21.09", "A second-order reaction (rate = k[A]²) has k = 0.50 M⁻¹ s⁻¹ and [A]₀ = 0.20 M. What is [A] after 30 s?", _a2, "M",
    f"1/[A] = 1/[A]₀ + kt = 5.0 + 15 = 20 M⁻¹ → [A] = {_a2:.3f} M.")
num("21.09", "A zero-order reaction has k = 0.010 M/s and [A]₀ = 0.50 M. What is [A] after 20 s?", 0.50 - 0.010 * 20, "M",
    "[A] = [A]₀ − kt = 0.50 − 0.20 = 0.30 M.", diff=1)

# ---------------- L22 ----------------
mc("22.01", "A plot of ln[A] vs t gives a straight line with slope −0.035 s⁻¹. What is k?",
   "0.035 s⁻¹", ["−0.035 s⁻¹", "0.035 M s⁻¹", "28.6 s"], "For first order, slope = −k, so k = 0.035 s⁻¹ (always positive).")
_c = 0.36 / (1.2e4 * 1.00)
num("22.02", "A dye has ε = 1.2 × 10⁴ M⁻¹ cm⁻¹. A solution in a 1.00 cm cell reads A = 0.36. What is its concentration?", _c, "M",
    f"A = εℓc → c = A/(εℓ) = 0.36 / (1.2 × 10⁴ × 1.00) = {sci(_c, 2)} M.")
mc("22.02", "In Beer–Lambert, A = εℓc, what is ℓ?",
   "The path length of light through the sample", ["The wavelength", "The molar absorptivity", "The concentration"],
   "A: absorbance (unitless); ε: molar absorptivity; ℓ: path length (cm); c: concentration (M).")
mc("22.03", "In the crystal violet lab, why can absorbance track the reaction?",
   "CV⁺ is violet and the product is colorless, so absorbance is proportional to [CV⁺]", ["OH⁻ absorbs at 590 nm",
   "The product is more colored than CV⁺", "Absorbance measures temperature"],
   "At fixed wavelength (λmax) and path length, A ∝ [CV⁺].")
mc("22.03", "In the crystal violet lab, ln[CV⁺] vs t is linear. This means the reaction is:",
   "First order in CV⁺ (pseudo-first order with OH⁻ in excess)", ["Zero order in CV⁺", "Second order in CV⁺", "First order in OH⁻ only"],
   "With OH⁻ in large excess, its concentration is nearly constant. Changing [OH⁻] between runs then gives the order in OH⁻.", diff=2)
mc("22.04", "Three plots of C₄H₆ data give R² values: [A] vs t 0.912, ln[A] vs t 0.965, 1/[A] vs t 0.9998. The reaction is:",
   "Second order", ["First order", "Zero order", "Cannot be determined"], "The most linear plot (R² closest to 1) identifies the order: 1/[A] vs t → second order.")
_k = math.log(0.882 / 0.600) / 600
num("22.04", "H₂O₂ decomposes by first-order kinetics. [H₂O₂] falls from 0.882 M to 0.600 M in 600 s. What is k?", _k, "s⁻¹",
    f"k = ln([A]₀/[A])/t = ln(0.882/0.600)/600 = {sci(_k)} s⁻¹.")
num("22.05", "A first-order reaction has k = 0.0231 min⁻¹. What is its half-life?", math.log(2) / 0.0231, "min",
    f"t½ = ln 2 / k = 0.693/0.0231 = {math.log(2)/0.0231:.1f} min.", diff=1)
num("22.05", "A second-order reaction has k = 0.50 M⁻¹ s⁻¹ and [A]₀ = 0.20 M. What is the first half-life?", 1 / (0.50 * 0.20), "s",
    "t½ = 1/(k[A]₀) = 1/(0.50 × 0.20) = 10 s.", diff=1)
num("22.05", "A zero-order reaction has k = 0.010 M/s and [A]₀ = 0.50 M. What is its half-life?", 0.50 / (2 * 0.010), "s",
    "t½ = [A]₀/(2k) = 0.50/0.020 = 25 s.", diff=1)
mc("22.06", "Successive half-lives of a reaction are 10 s, 20 s, 40 s. The reaction is:",
   "Second order", ["First order", "Zero order", "Third order"],
   "Second-order t½ = 1/(k[A]) gets longer as [A] drops. First-order half-lives are constant; zero-order half-lives get shorter.")
tf("22.06", "For a first-order reaction, the half-life does not depend on the starting concentration.", True, "t½ = ln 2/k contains no concentration term.")
_m = 25.0 * 0.5 ** (20.0 / 8.02)
num("22.07", "I-131 has a half-life of 8.02 days. How much of a 25.0 mg sample remains after 20.0 days?", _m, "mg",
    f"k = 0.693/8.02 = {math.log(2)/8.02:.4f} d⁻¹. m = 25.0 e^(−k·20.0) = 25.0 × (½)^(20.0/8.02) = {_m:.2f} mg.")
mc("22.08", "On a reaction-coordinate diagram, the activation energy for the forward reaction is:",
   "The energy difference from the reactants up to the transition state", ["The energy difference between reactants and products",
   "The energy of the products", "The difference from the products to the transition state"],
   "Eₐ (forward) = E(transition state) − E(reactants). The product–reactant difference is ΔH.")
mc("22.08", "The activated complex (transition state) is:",
   "An unstable arrangement at the top of the energy barrier with bonds partially formed and broken", ["A stable intermediate that can be isolated",
   "The final product", "A catalyst"], "It exists only momentarily at the energy maximum.")

# ---------------- L23 ----------------
mc("23.01", "A radioactive sample starts at 80 mg. Its half-life is 5 years. How much remains after 15 years?",
   "10 mg", ["20 mg", "40 mg", "5 mg"], "15 years = 3 half-lives: 80 → 40 → 20 → 10 mg.")
tf("23.02", "Ordinary nuclear decay rates are strongly affected by temperature, like chemical reaction rates.", False,
   "Radioactive decay is first order with a constant that is essentially independent of temperature and chemical environment.")
mc("23.02", "Raising the temperature of a chemical reaction:",
   "Increases k", ["Decreases k", "Does not change k", "Changes the reaction order"],
   "k = A e^(−Eₐ/RT): larger T makes the exponent less negative, so k grows.")
_Ea = R_J * math.log(3) / (1 / 300 - 1 / 320)
num("23.03", "A rate constant triples when T rises from 300 K to 320 K. What is Eₐ (in kJ/mol)?", _Ea / 1000, "kJ/mol",
    f"ln(k₂/k₁) = (Eₐ/R)(1/T₁ − 1/T₂) → Eₐ = 8.314 × ln 3 / (1/300 − 1/320) = {_Ea:.0f} J/mol = {_Ea/1000:.1f} kJ/mol.")
num("23.03", "A plot of ln k versus 1/T has slope −5.00 × 10³ K. What is Eₐ (kJ/mol)?", 5.00e3 * R_J / 1000, "kJ/mol",
    f"slope = −Eₐ/R → Eₐ = 5.00 × 10³ × 8.314 = {5e3*R_J:.0f} J/mol = {5e3*R_J/1000:.1f} kJ/mol.")
mc("23.03", "In the Arrhenius equation k = A e^(−Eₐ/RT), A is:",
   "The frequency factor (related to collision frequency and orientation)", ["The absorbance", "The activation energy", "The concentration of A"],
   "A is the frequency/pre-exponential factor; on an ln k vs 1/T plot, the intercept is ln A.")
mc("23.04", "In a mechanism, an intermediate is:",
   "Formed in one step and consumed in a later step", ["Present at the start and the end", "The same as the transition state", "Added to speed up the reaction"],
   "Intermediates cancel when steps are added. Catalysts are present at the start and regenerated at the end.")
mc("23.04", "Step 1: NO₂ + NO₂ → NO₃ + NO. Step 2: NO₃ + CO → NO₂ + CO₂. What is the overall reaction?",
   "NO₂ + CO → NO + CO₂", ["2NO₂ + CO → NO₃ + CO₂", "NO₃ + CO → NO + CO₂", "NO₂ + NO₃ → 2NO + O₂"],
   "Add steps and cancel the NO₃ intermediate and one NO₂ that appears on both sides.")
mc("23.05", "What is the rate law for the elementary step 2NO₂ → NO₃ + NO?",
   "rate = k[NO₂]²", ["rate = k[NO₂]", "rate = k[NO₃][NO]", "Must be determined experimentally"],
   "For an elementary step only, the rate law follows directly from molecularity: bimolecular in NO₂ → second order.")
mc("23.05", "Why are termolecular steps rare?",
   "Three particles rarely collide simultaneously with the right energy and orientation", ["They release too much energy",
   "They violate conservation of mass", "Only two molecules can react at once by definition"],
   "Simultaneous three-body collisions are statistically uncommon.")
mc("23.06", "The rate law of a mechanism is set by:",
   "The rate-determining (slowest) step", ["The fastest step", "The last step", "The overall balanced equation"],
   "The overall rate cannot exceed the slowest step, like a traffic bottleneck.")
tf("23.06", "If a mechanism's predicted rate law matches experiment, the mechanism is proven correct.", False,
   "Agreement supports a mechanism but cannot prove it; other mechanisms might predict the same law.")
mc("23.07", "For NO₂ + CO → NO + CO₂, the experimental rate law is rate = k[NO₂]². Which mechanism fits?",
   "Slow 2NO₂ → NO₃ + NO, then fast NO₃ + CO → NO₂ + CO₂", ["A single step NO₂ + CO → NO + CO₂",
   "Fast 2NO₂ → NO₃ + NO, then slow NO₃ + CO → NO₂ + CO₂", "Slow NO₂ + CO → NO + CO₂ followed by fast decomposition"],
   "A slow first step bimolecular in NO₂ gives rate = k[NO₂]², with no CO in the law. The single-step mechanism predicts k[NO₂][CO].", diff=2)
mc("23.07", "A reaction-coordinate diagram shows three humps. How many elementary steps are in the mechanism?",
   "3", ["2", "1", "4"], "Each hump is one transition state = one elementary step; the valleys between them are intermediates.")
mc("23.08", "Mechanism: (1) 2NO ⇌ N₂O₂ (fast equilibrium); (2) N₂O₂ + O₂ → 2NO₂ (slow). What is the rate law?",
   "rate = k[NO]²[O₂]", ["rate = k[N₂O₂][O₂]", "rate = k[NO][O₂]", "rate = k[NO]²"],
   "Slow step: rate = k₂[N₂O₂][O₂]. Fast equilibrium: k₁[NO]² = k₋₁[N₂O₂] → [N₂O₂] = (k₁/k₋₁)[NO]². Substitute: rate = (k₂k₁/k₋₁)[NO]²[O₂].", diff=3)

# ---------------- L24 ----------------
mc("24.01", "In a mechanism with a slow first step, the observed rate law is:",
   "The rate law of that first step", ["The rate law of the last step", "Always first order", "Determined by the fast steps"],
   "When the first step is rate-determining, the overall rate law is that step's rate law; later fast steps don't affect it.")
mc("24.02", "A catalyst changes which quantity?",
   "The activation energy (and thus k)", ["ΔH of the reaction", "The energies of the reactants and products", "The equilibrium constant"],
   "Catalysts provide a new pathway with a lower barrier; the start and end points (and ΔH) are unchanged.")
mc("24.02", "ΔHrxn is calculated as:",
   "H(products) − H(reactants)", ["H(reactants) − H(products)", "Eₐ(forward) + Eₐ(reverse)", "H(transition state) − H(reactants)"],
   "ΔH = H(products) − H(reactants); negative = exothermic. Also ΔH = Eₐ(forward) − Eₐ(reverse).")
mc("24.03", "In the Cl-catalyzed destruction of ozone (Cl + O₃ → ClO + O₂; ClO + O → Cl + O₂), ClO is:",
   "An intermediate", ["The catalyst", "A product of the overall reaction", "A reactant of the overall reaction"],
   "Cl is consumed in step 1 and regenerated in step 2 (catalyst). ClO is formed then consumed (intermediate). Net: O₃ + O → 2O₂.")
tf("24.03", "One Cl atom can destroy many ozone molecules because it is regenerated in each cycle.", True, "That is what makes it a catalyst and so damaging in small amounts.")
mc("24.04", "Which is NOT a typical property of enzymes?",
   "They are consumed in the reactions they catalyze", ["They are highly specific", "They work under mild conditions", "Their activity can be regulated"],
   "Enzymes, like all catalysts, are regenerated. Most enzymes are proteins.")
mc("24.05", "The region of an enzyme where the substrate binds and reacts is the:",
   "Active site", ["Allosteric site", "Peptide bond", "Transition state"], "The active site is a pocket whose 3D shape and chemical groups determine specificity.")
mc("24.05", "Which weak interactions help bind a substrate in an active site?",
   "Hydrogen bonds, ionic interactions and hydrophobic interactions", ["Only covalent bonds", "Only metallic bonds", "Nuclear forces"],
   "Many weak, reversible interactions bind substrate specifically without permanently attaching it.")
mc("24.06", "Hexokinase changes shape when glucose binds. This supports the:",
   "Induced-fit model", ["Lock-and-key model", "Collision model", "Michaelis–Menten model"],
   "In induced fit, the active site molds around the substrate; a rigid lock-and-key site can't explain this conformational change.")

# ---------------- L25 ----------------
mc("25.01", "Enzymes can increase reaction rates by factors of:",
   "10⁶ or more (sometimes > 10¹²)", ["About 2", "About 10", "Less than 1"], "Enzyme rate enhancements are enormous, which is why metabolism can happen at body temperature.")
mc("25.02", "Which observation is the strongest evidence against a perfectly rigid lock-and-key site?",
   "The enzyme changes conformation when the substrate binds", ["The enzyme is specific", "The enzyme is a protein", "The enzyme is regenerated"],
   "Specificity alone fits both models; a binding-induced shape change requires induced fit.")
mc("25.03", "Enzymes speed reactions partly by:",
   "Binding and stabilizing the transition state more strongly than the substrate", ["Raising the activation energy",
   "Changing ΔG of the reaction", "Increasing the temperature"],
   "They also bring reactants together in the right orientation (proximity/orientation) and strain the substrate.")
mc("25.04", "In E + S ⇌ ES → E + P, which rate constant describes product formation?",
   "k₂", ["k₁", "k₋₁", "Km"], "k₁: ES formation; k₋₁: ES dissociation back to E + S; k₂: ES → E + P.")
mc("25.05", "At very high [S], the initial velocity v₀ levels off because:",
   "Essentially all active sites are occupied (the enzyme is saturated)", ["The substrate runs out", "The enzyme is destroyed", "The product inhibits the enzyme"],
   "When every enzyme molecule is busy, adding substrate cannot increase the rate: v₀ → Vmax.")
_v = 2.0 * 15 / (5.0 + 15)
num("25.06", "An enzyme has Vmax = 2.0 mM/min and Km = 5.0 mM. What is v₀ at [S] = 15 mM?", _v, "mM/min",
    f"v₀ = Vmax[S]/(Km + [S]) = 2.0 × 15/(5.0 + 15) = {_v:.2f} mM/min.")
mc("25.06", "At very low [S] (≪ Km), Michaelis–Menten kinetics is approximately:",
   "First order in [S]", ["Zero order in [S]", "Second order in [S]", "Independent of enzyme"],
   "When [S] ≪ Km, v₀ ≈ (Vmax/Km)[S]. At saturating [S] ≫ Km, v₀ ≈ Vmax (zero order).")
mc("25.07", "What is v₀ when [S] = Km?",
   "Vmax/2", ["Vmax", "2Vmax", "Vmax/4"], "v₀ = Vmax·Km/(Km + Km) = Vmax/2. This is how Km is read from a v₀ vs [S] plot.")
mc("25.07", "Enzyme A has Km = 0.1 mM and enzyme B has Km = 10 mM for the same substrate. Which has the higher apparent affinity?",
   "Enzyme A", ["Enzyme B", "They are equal", "Cannot be determined"], "A lower Km means half-maximal velocity is reached at lower [S], i.e. higher apparent affinity.")
frq("25.08", "A Lineweaver–Burk plot (1/v₀ vs 1/[S]) has y-intercept 0.50 min/mM and x-intercept −0.20 mM⁻¹.",
    [part_num("Vmax?", 1 / 0.50, "mM/min"), part_num("Km?", 1 / 0.20, "mM"), part_num("Slope (Km/Vmax)?", (1 / 0.20) / (1 / 0.50), "min")],
    "y-intercept = 1/Vmax → Vmax = 2.0 mM/min. x-intercept = −1/Km → Km = 5.0 mM. Slope = Km/Vmax = 2.5 min.")
mc("25.09", "In the invertase lab, the initial velocity for each run is obtained from:",
   "The initial slope of product formed versus time at that substrate concentration", ["The final amount of product",
   "The substrate concentration divided by time", "The absorbance of the enzyme"],
   "Each [S] gives one v₀; plotting v₀ vs [S] (and the reciprocal plot) gives Vmax and Km.")

# ---------------- L26 ----------------
mc("26.01", "Aspirin covalently modifies its target enzyme. This is:",
   "Irreversible inhibition", ["Competitive inhibition", "Noncompetitive reversible inhibition", "Allosteric activation"],
   "Covalent modification permanently inactivates the enzyme; activity returns only when new enzyme is made.")
mc("26.02", "A competitive inhibitor:",
   "Increases apparent Km but leaves Vmax unchanged", ["Decreases Vmax but leaves Km unchanged", "Decreases both", "Increases Vmax"],
   "It competes for the active site; enough substrate outcompetes it, so Vmax can still be reached. On a Lineweaver–Burk plot the lines share the y-intercept.")
mc("26.03", "A pure noncompetitive inhibitor:",
   "Lowers Vmax and leaves Km unchanged", ["Raises Km and leaves Vmax unchanged", "Has no effect at high [S]", "Raises Vmax"],
   "It binds elsewhere and disables a fraction of the enzyme; extra substrate cannot fix that. Lines share the x-intercept (−1/Km).")
mc("26.03", "On a Lineweaver–Burk plot, an inhibitor gives a line with the same x-intercept but a higher y-intercept. The inhibition is:",
   "Noncompetitive", ["Competitive", "Uncompetitive", "None"], "Same x-intercept = same Km; higher y-intercept = lower Vmax.")
mc("26.04", "With an inhibitor, Km goes from 2 mM to 6 mM while Vmax stays at 10 µM/s. What type of inhibition is this?",
   "Competitive", ["Noncompetitive", "Irreversible", "No inhibition"], "Higher apparent Km with unchanged Vmax is the signature of competitive inhibition.")
mc("26.05", "Which is a key difference between nuclear and chemical reactions?",
   "Nuclear reactions can change an element's identity", ["Chemical reactions change the nucleus", "Nuclear reactions involve only valence electrons", "Chemical reactions release more energy"],
   "Chemical reactions rearrange electrons; nuclear reactions change protons/neutrons and release far more energy.")
mc("26.06", "In any nuclear equation, which quantities must balance?",
   "The sums of mass numbers and the sums of atomic numbers", ["Only the masses in grams", "Only the number of electrons", "The number of neutrons only"],
   "Conserve A and Z separately on each side.")
