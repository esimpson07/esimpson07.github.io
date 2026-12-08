from qb_core import *

# ---------------- L15 ----------------
mc("15.01", "When water boils, which interactions are overcome?",
   "Hydrogen bonds between water molecules", ["O–H covalent bonds within each molecule", "Ionic bonds", "Nuclear forces"],
   "Phase changes disrupt intermolecular attractions; the molecules stay intact as H₂O.")
tf("15.01", "Intermolecular forces are generally much weaker than covalent bonds.", True,
   "Breaking an O–H bond takes ~460 kJ/mol; a hydrogen bond is ~20 kJ/mol.")
mc("15.02", "Which molecules experience London dispersion forces?",
   "All atoms and molecules", ["Only polar molecules", "Only ions", "Only molecules with H bonded to N, O or F"],
   "Instantaneous dipoles arise in any electron cloud, so every particle has dispersion forces.")
mc("15.02", "Which has the strongest London dispersion forces?",
   "I₂", ["F₂", "Cl₂", "Br₂"], "Larger, more polarizable electron clouds give stronger dispersion forces: I₂ is largest (a solid at room temperature).")
mc("15.02", "n-Pentane (linear) boils higher than neopentane (branched, same formula) because:",
   "The linear shape gives more surface contact for dispersion forces", ["n-Pentane is polar",
   "Neopentane hydrogen bonds", "n-Pentane has a higher molar mass"],
   "Same molar mass, but elongated molecules contact each other over a larger area.", diff=2)
mc("15.03", "Which molecule has dipole–dipole forces but cannot hydrogen bond with itself?",
   "CH₃F", ["CH₄", "CH₃OH", "CH₃NH₂"], "C–F is polar, giving a net dipole, but the H atoms are bonded to C, not F, so there is no H-bond donor.")
tf("15.03", "Every molecule that contains polar bonds is a polar molecule.", False,
   "Symmetric molecules such as CO₂ and CCl₄ have polar bonds but no net dipole.")
mc("15.04", "Which molecule can act as a hydrogen-bond donor?",
   "CH₃OH", ["CH₃OCH₃", "CH₃F", "CH₃Cl"], "A donor needs H directly bonded to O, N or F. Methanol has an O–H; the ether only has an acceptor O.")
mc("15.04", "Dimethyl ether (CH₃OCH₃) can hydrogen bond:",
   "With water (as an acceptor), but not with itself", ["With itself and with water", "With neither", "Only with itself"],
   "Its O lone pairs accept H bonds from water's O–H, but it has no O–H donor of its own.")
mc("15.05", "Rank by boiling point (highest first): CH₃OH, CH₃F, CH₄.",
   "CH₃OH > CH₃F > CH₄", ["CH₄ > CH₃F > CH₃OH", "CH₃F > CH₃OH > CH₄", "CH₃OH > CH₄ > CH₃F"],
   "Similar size; methanol has hydrogen bonding, CH₃F dipole–dipole, CH₄ only dispersion.")
mc("15.05", "Which intermolecular force best explains why CH₃NH₂ boils higher than CH₃CH₃ (similar molar mass)?",
   "Hydrogen bonding through N–H", ["Dispersion forces", "Ion–dipole forces", "Covalent bonding"],
   "Both have dispersion forces, but only methylamine has an N–H donor and N lone-pair acceptor.")
mc("15.06", "When Na⁺ dissolves in water, the water molecules orient with:",
   "Oxygen pointing toward Na⁺", ["Hydrogen pointing toward Na⁺", "Random orientation", "The O–H bonds parallel to the ion"],
   "The δ− oxygen faces cations; for anions such as Cl⁻, the δ+ hydrogens face the ion. This is ion–dipole attraction (hydration).")
mc("15.06", "Which force is mainly responsible for dissolving KCl in water?",
   "Ion–dipole attraction", ["London dispersion", "Hydrogen bonding between K⁺ and Cl⁻", "Covalent bonding"],
   "Hydration of K⁺ and Cl⁻ by water dipoles offsets the lattice energy.")

# ---------------- L16 ----------------
mc("16.01", "Which liquid has the highest vapor pressure at 25 °C?",
   "Diethyl ether (only dipole–dipole/dispersion)", ["Water", "Glycerol (three –OH groups)", "Ethanol"],
   "Weaker intermolecular forces make a liquid more volatile, giving higher vapor pressure and lower boiling point.")
tf("16.01", "Stronger intermolecular forces mean a higher boiling point and lower vapor pressure.", True,
   "More energy is needed to separate the molecules, so fewer escape at a given temperature.")
mc("16.02", "Which phase is most compressible?",
   "Gas", ["Liquid", "Solid", "All are equally compressible"], "Gas particles are far apart with mostly empty space between them.")
mc("16.02", "Solid CO₂ (dry ice) turning directly into gas is called:",
   "Sublimation", ["Evaporation", "Condensation", "Deposition"], "Solid → gas is sublimation; gas → solid is deposition.")
mc("16.03", "Which compound is most soluble in water?",
   "Ethanol, CH₃CH₂OH", ["Hexane, C₆H₁₄", "Octane, C₈H₁₈", "Iodine, I₂"],
   "Like dissolves like: ethanol hydrogen bonds with water and is miscible. The others are nonpolar.")
mc("16.03", "As the hydrocarbon chain of an alcohol gets longer (methanol → octanol), water solubility:",
   "Decreases", ["Increases", "Stays the same", "First increases then decreases"],
   "The nonpolar portion grows while the single –OH stays the same, so the molecule becomes more hydrophobic.")
_mol = 5.85 / mm({"Na": 1, "Cl": 1}); _M = _mol / 0.2500
num("16.04", "5.85 g of NaCl is dissolved to make 250.0 mL of solution. What is the molarity?", _M, "M",
    f"mol = 5.85 / 58.44 = {_mol:.4f} mol; M = {_mol:.4f} mol / 0.2500 L = {_M:.3f} M.")
_g = 0.150 * 0.500 * mm({"C": 6, "H": 12, "O": 6})
num("16.04", "How many grams of glucose (C₆H₁₂O₆, 180.16 g/mol) are needed to make 500.0 mL of 0.150 M solution?", _g, "g",
    f"mol = 0.150 M × 0.5000 L = 0.0750 mol; mass = 0.0750 × 180.16 = {_g:.2f} g.")
num("16.05", "25.0 mL of 6.0 M HCl is diluted to 150.0 mL. What is the new concentration?", 6.0 * 25.0 / 150.0, "M",
    "M₁V₁ = M₂V₂ → M₂ = (6.0)(25.0)/150.0 = 1.0 M.", diff=1)
_n = 1.20 * 2.00 / (R_L * 310)
num("16.05", "How many moles of gas are in 2.00 L at 1.20 atm and 37 °C? (R = 0.08206 L·atm/mol·K)", _n, "mol",
    f"T = 310 K. n = PV/RT = (1.20)(2.00)/(0.08206 × 310) = {_n:.4f} mol. Always use kelvin.")
mc("16.06", "A 0.10 M solution of CaCl₂ contains what total concentration of dissolved ions?",
   "0.30 M", ["0.10 M", "0.20 M", "0.40 M"], "CaCl₂ → Ca²⁺ + 2Cl⁻: 3 ions per formula unit, so 3 × 0.10 = 0.30 M particles.")
mc("16.06", "Which is a nonelectrolyte?",
   "Glucose", ["NaCl", "HCl", "KNO₃"], "Glucose dissolves as intact molecules and does not form ions, so the solution does not conduct.")

# ---------------- L17 ----------------
mc("17.01", "In a soap micelle in water, the hydrophobic tails point:",
   "Toward the interior, around trapped grease", ["Outward into the water", "Randomly", "Toward the ionic heads of other micelles"],
   "Ionic heads face water; nonpolar tails cluster inside where they dissolve grease.")
mc("17.02", "A phospholipid contains:",
   "Glycerol, two fatty-acid chains and a phosphate-containing head", ["Three fatty acids and glycerol (a triglyceride)", "Only a phosphate group", "Amino acids linked by peptide bonds"],
   "Two hydrophobic tails + one polar phosphate head make it amphiphilic, so it forms bilayers.")
mc("17.02", "How do phospholipids arrange in a cell membrane?",
   "As a bilayer: heads face the water on both sides, tails face each other inside", ["As a single layer with tails in water",
   "As micelles only", "Randomly dissolved in water"],
   "Two-tailed phospholipids are too bulky for micelles and form bilayer sheets.")
mc("17.03", "Which crosses a lipid bilayer most easily without a protein?",
   "O₂", ["Na⁺", "Glucose", "Cl⁻"], "Small nonpolar molecules dissolve in the hydrophobic core; ions and large polar molecules need channels or transporters.")
mc("17.04", "During osmosis, water moves across a semipermeable membrane:",
   "From lower solute concentration to higher solute concentration", ["From higher solute concentration to lower",
   "Only when solute can cross too", "In the same direction as the solute"],
   "Water moves toward the side with more nonpenetrating solute particles (lower water concentration).")
mc("17.05", "A red blood cell placed in pure water will:",
   "Swell and possibly burst (hemolysis)", ["Shrink (crenate)", "Not change", "Lose all its water"],
   "Pure water is hypotonic: water enters the cell, which has more solute.")
mc("17.05", "A red blood cell placed in a hypertonic solution will:",
   "Shrink as water leaves", ["Swell", "Stay the same", "Burst immediately"], "The outside has more solute, so net water flows out.")
mc("17.06", "Which solution has the highest concentration of solute particles?",
   "0.10 M MgCl₂", ["0.10 M NaCl", "0.10 M glucose", "0.15 M sucrose"],
   "MgCl₂ gives 3 particles (0.30 M); NaCl 2 (0.20 M); glucose 0.10 M; sucrose 0.15 M.", diff=2)

# ---------------- L18 ----------------
mc("18.01", "Soap removes grease because:",
   "Its nonpolar tail dissolves grease while its ionic head interacts with water", ["It reacts with grease to form water",
   "It is completely nonpolar", "It is completely ionic"], "Dual polarity lets it bridge grease and water, carrying grease away in micelles.")
mc("18.01", "Membrane transport proteins are needed because:",
   "Ions and many polar molecules cannot pass through the hydrophobic core", ["The bilayer is permeable to everything",
   "Water cannot cross membranes at all", "Lipids are charged"], "Channels and transporters provide polar pathways through the bilayer.")
mc("18.02", "0.9% saline is used for IV fluids because it is:",
   "Isotonic with blood, causing no net water movement in red cells", ["Hypotonic, to hydrate cells",
   "Hypertonic, to shrink cells", "Free of ions"], "Its effective solute concentration matches cell contents.")
mc("18.02", "Gramicidin forms ion channels in membranes. Its effect on a cell is to:",
   "Let ions such as Na⁺ and K⁺ leak across, disrupting the cell's ion balance", ["Seal the membrane completely",
   "Pump water out", "Increase membrane thickness"], "The membrane normally maintains ion gradients; open channels let ions flow down their gradients.")
mc("18.03", "Which is the balanced equation for magnesium burning in oxygen?",
   "2Mg + O₂ → 2MgO", ["Mg + O₂ → MgO₂", "Mg + O → MgO", "2Mg + O₂ → Mg₂O₂"],
   "Balance with coefficients, never by changing formulas (MgO is fixed by ion charges).")
frq("18.03", "Balance the combustion of butyric acid: __C₄H₈O₂ + __O₂ → __CO₂ + __H₂O (smallest whole numbers).",
    [part_num("Coefficient of O₂?", 5, "", tol=0), part_num("Coefficient of CO₂?", 4, "", tol=0), part_num("Coefficient of H₂O?", 4, "", tol=0)],
    "C₄H₈O₂ + 5O₂ → 4CO₂ + 4H₂O. Check: C 4 = 4; H 8 = 8; O 2 + 10 = 12 = 8 + 4.")
_mc = 27.6 / mm({"C": 1, "O": 2}); _mh = 2 * 11.3 / mm({"H": 2, "O": 1})
_mo = (18.8 - _mc * AM["C"] - _mh * AM["H"]) / AM["O"]
frq("18.04", "Combustion of 18.8 g of a C/H/O compound gives 27.6 g CO₂ and 11.3 g H₂O.",
    [part_num("Moles of C in the sample?", _mc, "mol"),
     part_num("Moles of H in the sample?", _mh, "mol"),
     part_num("Mass of O in the sample (by difference)?", _mo * AM["O"], "g", tol=0.03),
     part_mc("Empirical formula?", "CH₂O", ["CHO", "CH₃O", "C₂H₂O"])],
    f"mol C = 27.6/44.01 = {_mc:.4f}; mol H = 2 × 11.3/18.02 = {_mh:.4f}. Mass C = {_mc*AM['C']:.2f} g and mass H = {_mh*AM['H']:.3f} g, so mass O = 18.8 − {_mc*AM['C']:.2f} − {_mh*AM['H']:.3f} = {_mo*AM['O']:.2f} g = {_mo:.4f} mol. Ratio ≈ 1 : 2 : 1 → CH₂O (glucose's empirical formula).")
num("18.05", "Fe₂O₃ + 3CO → 2Fe + 3CO₂. How many moles of Fe form from 0.500 mol Fe₂O₃?", 1.00, "mol",
    "Mole ratio 2 Fe : 1 Fe₂O₃ → 0.500 × 2 = 1.00 mol Fe.", diff=1)
mc("18.05", "Step 1: 4Cu + O₂ → 2Cu₂O. Step 2: 2Cu₂O + O₂ → 4CuO. What is the net equation (smallest whole numbers)?",
   "2Cu + O₂ → 2CuO", ["4Cu + 2O₂ → 2Cu₂O + 4CuO", "Cu + O₂ → CuO₂", "Cu₂O + O₂ → 2CuO"],
   "Add the steps; 2Cu₂O cancels: 4Cu + 2O₂ → 4CuO, then divide by 2.", diff=2)
_n2o = 10.0 / mm({"N": 2, "O": 1}); _an = _n2o * mm({"N": 2, "H": 4, "O": 3}); _w = 2 * _n2o * mm({"H": 2, "O": 1})
frq("18.06", "Ammonium nitrate decomposes: NH₄NO₃(s) → N₂O(g) + 2H₂O(g). You need 10.0 g of N₂O.",
    [part_num("Mass of NH₄NO₃ required?", _an, "g"), part_num("Mass of water produced at the same time?", _w, "g")],
    f"mol N₂O = 10.0/44.02 = {_n2o:.4f}. 1:1 → NH₄NO₃ = {_n2o:.4f} × 80.05 = {_an:.2f} g. 1:2 → H₂O = {2*_n2o:.4f} × 18.02 = {_w:.2f} g.")
_ch4 = 16.0 / mm({"C": 1, "H": 4}); _o2 = 48.0 / mm({"O": 2}); _co2 = min(_ch4, _o2 / 2) * mm({"C": 1, "O": 2})
frq("18.07", "16.0 g CH₄ reacts with 48.0 g O₂: CH₄ + 2O₂ → CO₂ + 2H₂O.",
    [part_mc("Which reactant is limiting?", "O₂", ["CH₄", "Neither", "Both"]),
     part_num("Mass of CO₂ formed?", _co2, "g"),
     part_num("Moles of CH₄ left over?", _ch4 - _o2 / 2, "mol", tol=0.03)],
    f"CH₄ = {_ch4:.3f} mol; O₂ = {_o2:.3f} mol. CH₄ would need {2*_ch4:.2f} mol O₂, so O₂ is limiting. CO₂ = {_o2/2:.3f} mol × 44.01 = {_co2:.1f} g. CH₄ used = {_o2/2:.3f}, left = {_ch4-_o2/2:.3f} mol.")
tf("18.07", "The limiting reactant is always the one with the smaller mass.", False,
   "Compare moles relative to the coefficients (or product each reactant could make), not masses.")
mc("18.08", "In the recap's limiting-reactant method, what do you compare to choose the limiting reactant?",
   "The amount of the same product each reactant could form, choosing the smaller", ["The masses of the reactants", "The coefficients alone", "The molar masses of the products"],
   "Calculate product from each reactant independently; the smaller amount identifies the limiting reactant and the theoretical yield.")

# ---------------- L19 ----------------
mc("19.01", "In 2H₂ + O₂ → 2H₂O, the coefficients represent:",
   "Mole (or particle) ratios", ["Mass ratios", "Volume ratios of liquids", "Percent yield"],
   "Coefficients give ratios of moles or molecules. Convert masses to moles before using them.")
mc("19.02", "In a particle picture, 6 H₂ molecules and 4 O₂ molecules react to form water. How many H₂O form, and what is left over?",
   "6 H₂O; 1 O₂ left", ["8 H₂O; no leftovers", "4 H₂O; 2 H₂ left", "6 H₂O; 2 O₂ left"],
   "2H₂ + O₂ → 2H₂O. 6 H₂ need 3 O₂ (have 4), so H₂ is limiting: 6 H₂O form and 1 O₂ remains.", diff=2)
tf("19.02", "The theoretical yield is determined by the reactant that is in excess.", False,
   "The limiting reactant runs out first and fixes the maximum product.")
_eth = 50.0 / mm({"C": 2, "H": 6, "O": 1}); _th = _eth / 2 * mm({"C": 4, "H": 10, "O": 1}); _py = 32.5 / _th * 100
frq("19.03", "Ethanol is converted to diethyl ether: 2C₂H₅OH → (C₂H₅)₂O + H₂O. 50.0 g ethanol gives 32.5 g ether.",
    [part_num("Theoretical yield of diethyl ether?", _th, "g"), part_num("Percent yield?", _py, "%")],
    f"mol ethanol = 50.0/46.07 = {_eth:.4f}; 2:1 → {_eth/2:.4f} mol ether × 74.12 = {_th:.1f} g. % yield = 32.5/{_th:.1f} × 100 = {_py:.1f}%.")
mc("19.03", "Which can never be true for a correctly measured product?",
   "Percent yield of 115%", ["Percent yield of 85%", "Actual yield less than theoretical", "Percent yield of 100%"],
   "Actual yield cannot exceed the theoretical maximum; > 100% means impure/wet product or an error.")
mc("19.04", "Which question does chemical kinetics answer?",
   "How fast a reaction proceeds", ["How far a reaction proceeds at equilibrium", "Whether a reaction is thermodynamically favorable", "The mass of product formed"],
   "Kinetics = speed. Equilibrium = extent. Thermodynamics = favorability. They are independent questions.")
mc("19.04", "On a concentration-versus-time graph, the reactant curve:",
   "Decreases over time", ["Increases over time", "Is always a straight line", "Is flat from the start"],
   "Reactants are consumed; products build up. The reaction rate is reported as a positive number.")
num("19.05", "[A] falls from 0.800 M to 0.500 M in 60.0 s. What is the average rate of disappearance of A?",
    (0.800 - 0.500) / 60.0, "M/s", "Rate = −Δ[A]/Δt = −(0.500 − 0.800)/60.0 = 0.00500 M/s.", diff=1)
mc("19.06", "Which is NOT required for an effective collision?",
   "The molecules must be the same size", ["The molecules must collide", "The collision must have at least the activation energy", "The molecules must be properly oriented"],
   "Collision theory: collide, with enough energy, in a suitable orientation.")
mc("19.06", "For Cl + NOCl → Cl₂ + NO, which orientation leads to reaction?",
   "Cl striking the Cl end of NOCl", ["Cl striking the O end", "Cl striking the N end", "Any orientation works"],
   "The Cl–Cl bond forms only if the incoming Cl hits NOCl's Cl atom.")
mc("19.07", "Steel wool burns in oxygen, but a steel nail does not. Why?",
   "Steel wool has a much larger exposed surface area", ["Steel wool is a different element", "The nail is a catalyst", "Steel wool has higher activation energy"],
   "For reactions at an interface, more exposed surface means more collisions per second.")
mc("19.08", "Raising the temperature increases the rate mainly because:",
   "A larger fraction of collisions have energy above Eₐ", ["The activation energy decreases", "The reaction becomes more exothermic", "Molecules become larger"],
   "Higher T shifts the energy distribution so more molecules exceed the barrier; Eₐ itself is unchanged.")
mc("19.08", "A catalyst increases reaction rate and:",
   "Is regenerated at the end of the reaction", ["Is consumed as a reactant", "Changes ΔH of the reaction", "Shifts the equilibrium position"],
   "Catalysts provide a lower-barrier pathway (sometimes by orienting reactants on a surface) and are not used up.")

# ---------------- L20 ----------------
num("20.01", "A product's concentration rises from 0.020 M at t = 10 s to 0.110 M at t = 40 s. What is the average rate of appearance?",
    (0.110 - 0.020) / 30, "M/s", "Δ[P]/Δt = (0.110 − 0.020)/(40 − 10) = 0.0030 M/s.", diff=1)
mc("20.02", "The instantaneous rate at time t is found from:",
   "The slope of the tangent to the concentration–time curve at t", ["The slope of a line between the first and last points",
   "The concentration at t divided by t", "The area under the curve"],
   "A secant gives an average rate; a tangent gives the instantaneous rate; the tangent at t = 0 gives the initial rate.")
tf("20.02", "For most reactions, the rate decreases as the reaction proceeds.", True,
   "Reactant concentrations fall, so collisions become less frequent and the tangent slope flattens.")
frq("20.03", "For 2N₂O₅ → 4NO₂ + O₂, N₂O₅ disappears at 0.040 M/s.",
    [part_num("Rate of appearance of NO₂?", 0.080, "M/s"), part_num("Rate of appearance of O₂?", 0.020, "M/s"),
     part_num("The reaction rate (divided by coefficients)?", 0.020, "M/s")],
    "Rate = −(1/2)Δ[N₂O₅]/Δt = (1/4)Δ[NO₂]/Δt = Δ[O₂]/Δt = 0.040/2 = 0.020 M/s. So NO₂ appears at 4 × 0.020 = 0.080 M/s.")
mc("20.04", "Adding more reactant at constant temperature increases the rate because:",
   "Collision frequency increases; the rate constant k is unchanged", ["k increases", "Activation energy decreases", "The reaction becomes exothermic"],
   "Concentration changes the rate through the [A]ᵐ term; k depends on temperature (and catalysts), not concentration.")
mc("20.05", "For rate = k[A]², doubling [A] multiplies the rate by:",
   "4", ["2", "8", "1"], "2² = 4. First order: ×2. Zero order: no change.")
mc("20.05", "For rate = k[A]⁰[B], tripling [A] while holding [B] constant:",
   "Leaves the rate unchanged", ["Triples the rate", "Multiplies the rate by 9", "Cuts the rate to a third"],
   "Zero order in A means the rate does not depend on [A].")
frq("20.06", "Initial rates for A + B → P: Run 1 [A] = 0.10, [B] = 0.10, rate 2.0 × 10⁻³ M/s. Run 2 [A] = 0.20, [B] = 0.10, rate 4.0 × 10⁻³. Run 3 [A] = 0.10, [B] = 0.20, rate 8.0 × 10⁻³.",
    [part_num("Order in A?", 1, "", tol=0), part_num("Order in B?", 2, "", tol=0),
     part_num("Value of k (in M⁻² s⁻¹)?", 2.0e-3 / (0.10 * 0.10 ** 2), "M⁻² s⁻¹")],
    "Runs 1→2: [A] ×2, rate ×2 → first order in A. Runs 1→3: [B] ×2, rate ×4 → second order in B. k = 2.0 × 10⁻³ / (0.10)(0.10)² = 2.0 M⁻² s⁻¹.")
