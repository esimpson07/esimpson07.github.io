from qb_core import *

# ---------------- L01 ----------------
mc("01.01", "Which later CHM 129 topic is a direct application of molecular interactions (polarity and intermolecular forces)?",
   "Why phospholipids assemble into membrane bilayers in water",
   ["Why radioactive decay is first order", "Why Avogadro's number is 6.022 × 10²³", "Why 1 kcal = 4.184 kJ"],
   "Bilayers form because polar heads interact with water while nonpolar tails avoid it, a consequence of polarity and intermolecular forces. The other choices are a kinetics result, a counting constant, and a unit definition.")
mc("01.02", "A beaker of water is described as \"H₂O(l)\". Which level of description is this?",
   "Symbolic", ["Macroscopic (observable)", "Particulate (molecular)", "Thermodynamic"],
   "Chemists describe matter at three levels: macroscopic (what you see, e.g. a clear liquid), particulate (molecules moving and interacting) and symbolic (formulas and equations like H₂O(l)).")
tf("01.02", "Drawing individual water molecules hydrogen-bonded to each other is a particulate-level description.", True,
   "Pictures of atoms and molecules are the particulate level; the symbol H₂O is the symbolic level; \"colorless liquid\" is macroscopic.")

# ---------------- L02 ----------------
mc("02.01", "Salt water (NaCl fully dissolved in water) is best classified as:",
   "A homogeneous mixture", ["A compound", "A heterogeneous mixture", "An element"],
   "Its composition can vary and it is uniform throughout, so it is a homogeneous mixture (a solution). NaCl and H₂O are each compounds, but the solution is not.")
mc("02.01", "Which of the following is a compound?",
   "Glucose, C₆H₁₂O₆", ["Oxygen gas, O₂", "Brass", "Air"],
   "A compound has two or more elements chemically combined in a fixed ratio. O₂ is an element (molecular element); brass and air are mixtures.")
mc("02.02", "Which is a chemical change?",
   "Iron rusting", ["Ice melting", "Sugar dissolving in water", "Water boiling"],
   "Rusting forms a new substance (iron oxide). Melting, boiling and dissolving change physical state or mixing but not chemical identity.")
mc("02.02", "In the equation NaCl(aq) → Na⁺(aq) + Cl⁻(aq), what does \"(aq)\" mean?",
   "Dissolved in water", ["Pure liquid", "Gas", "Solid precipitate"],
   "(s) solid, (l) pure liquid, (g) gas, (aq) aqueous – dissolved in water.")
num("02.03", "Convert 37.0 °C (body temperature) to kelvin.", 37.0 + 273.15, "K",
    "T(K) = T(°C) + 273.15 = 37.0 + 273.15 = 310.2 K. Addition keeps the fewest decimal places (one, from 37.0).", abs_tol=0.2, diff=1)
num("02.03", "A sample has a volume of 25.0 cm³. What is its volume in liters?", 25.0 / 1000, "L",
    "1 cm³ = 1 mL and 1 L = 1000 mL, so 25.0 cm³ = 25.0 mL = 0.0250 L.", diff=1)
num("02.04", "How many milligrams are in 2.5 × 10⁻³ kg?", 2.5e-3 * 1e6, "mg",
    "kg → g (×10³) → mg (×10³): 2.5 × 10⁻³ kg × 10⁶ mg/kg = 2.5 × 10³ mg = 2500 mg.", diff=1)
mc("02.04", "To convert 450 mL to L, the conversion factor should be written as:",
   "1 L / 1000 mL", ["1000 mL / 1 L", "1 mL / 1000 L", "1000 L / 1 mL"],
   "Orient the factor so the unwanted unit (mL) is in the denominator and cancels: 450 mL × (1 L / 1000 mL) = 0.450 L.")
mc("02.05", "Which quantity is exact (infinite significant figures)?",
   "The 1000 in 1 L = 1000 mL", ["A mass of 12.0 g read from a balance", "A buret reading of 23.45 mL", "A temperature of 25.0 °C"],
   "Defined conversions and counted numbers are exact. Every measured value carries limited precision.")
tf("02.05", "A ruler with markings every 1 mm should be read to the nearest 0.1 mm (one estimated digit).", True,
   "A measurement records all certain digits plus one estimated digit, so a mm-ruled scale is read to ~0.1 mm.")
mc("02.06", "How many significant figures are in 0.004050?",
   "4", ["3", "6", "7"],
   "Leading zeros (0.00) never count. The captive zero in 405 counts and the trailing zero after the decimal counts: 4, 0, 5, 0 → 4 sig figs.")
mc("02.06", "Three measurements of a 10.00 g standard give 9.52, 9.53, 9.51 g. The measurements are:",
   "Precise but not accurate", ["Accurate but not precise", "Both accurate and precise", "Neither accurate nor precise"],
   "They agree closely with each other (precise) but are about 0.5 g away from the true value (not accurate).")
mc("02.07", "What is 12.52 + 3.1 + 0.006 reported to the correct precision?",
   "15.6", ["15.626", "15.63", "16"],
   "Addition is limited by the fewest decimal places. 3.1 has one decimal place, so 15.626 rounds to 15.6.")
mc("02.07", "What is 4.56 × 1.4 reported to the correct number of significant figures?",
   "6.4", ["6.38", "6.384", "6"],
   "Multiplication is limited by the fewest significant figures. 1.4 has two, so 6.384 → 6.4.")
tf("02.07", "In a multistep calculation you should round to the correct significant figures after every intermediate step.", False,
   "Keep extra guard digits through intermediate steps and round only the final answer; rounding early accumulates error.")
num("02.08", "A 15.0 mL sample of a liquid has a mass of 11.84 g. What is its density?", 11.84 / 15.0, "g/mL",
    "d = m/V = 11.84 g / 15.0 mL = 0.789 g/mL (three sig figs, limited by 15.0).", diff=1)
mc("02.08", "Which property is intensive?",
   "Density", ["Mass", "Volume", "Total heat content"],
   "Intensive properties do not depend on sample size (density, temperature, concentration). Mass and volume scale with the amount (extensive).")

# ---------------- L03 ----------------
mc("03.01", "Which subatomic particle contributes essentially nothing to an atom's mass?",
   "Electron", ["Proton", "Neutron", "Both proton and neutron"],
   "Protons and neutrons each have mass ≈ 1 amu and sit in the nucleus; the electron's mass is about 1/1836 of a proton's.")
mc("03.01", "What are the relative charges of the proton, neutron and electron?",
   "+1, 0, −1", ["+1, −1, 0", "0, +1, −1", "−1, 0, +1"],
   "Proton +1 (nucleus), neutron 0 (nucleus), electron −1 (outside the nucleus).")
mc("03.02", "An atom has 17 protons. Which element is it?",
   "Chlorine", ["Oxygen", "Argon", "Sulfur"],
   "The atomic number Z (number of protons) identifies the element. Z = 17 is Cl.")
mc("03.02", "In the symbol ³⁴S²⁻, what does the 34 represent?",
   "Mass number (protons + neutrons)", ["Atomic number", "Number of electrons", "Average atomic mass"],
   "Nuclear notation: mass number A at upper left, atomic number Z at lower left, charge at upper right.")
num("03.03", "How many neutrons are in ⁵⁶Fe? (Z for Fe = 26)", 56 - 26, "neutrons",
    "Neutrons = A − Z = 56 − 26 = 30.", tol=0, diff=1)
num("03.03", "How many electrons are in ³²S²⁻? (Z for S = 16)", 16 + 2, "electrons",
    "A 2− charge means two extra electrons: 16 + 2 = 18 electrons.", tol=0, diff=1)
mc("03.03", "³⁵Cl changes into ³⁷Cl. What changed?",
   "The number of neutrons (an isotope change)", ["The number of protons", "The number of electrons (ionization)", "The element's identity"],
   "Same Z (17) with a different A means 2 more neutrons: a different isotope of the same element.")
_avg = 0.7577 * 34.969 + 0.2423 * 36.966
num("03.04", "Chlorine is 75.77% ³⁵Cl (34.969 amu) and 24.23% ³⁷Cl (36.966 amu). Calculate the average atomic mass.", _avg, "amu",
    f"Convert percentages to fractions and weight: 0.7577(34.969) + 0.2423(36.966) = {_avg:.2f} amu.", tol=0.001)
tf("03.04", "The mass number of an isotope and its measured isotopic mass are always identical.", False,
   "The mass number is an integer count of nucleons; the isotopic mass (in amu) is measured and is not a whole number (except ¹²C, which defines the scale).")
mc("03.05", "Which is a molecule but NOT a compound?",
   "N₂", ["CO₂", "NaCl", "H₂O"],
   "N₂ contains atoms bonded together (a molecule) but only one element, so it is not a compound. NaCl is an ionic compound made of formula units, not molecules.")
num("03.05", "How many oxygen atoms are in one formula unit of Ca₃(PO₄)₂?", 8, "atoms",
    "The subscript 2 multiplies everything in parentheses: 4 O × 2 = 8 O atoms.", tol=0, diff=1)
_n = 3.01e23 / NA
num("03.06", "How many moles of water are in 3.01 × 10²³ water molecules?", _n, "mol",
    f"mol = particles ÷ N_A = 3.01 × 10²³ / 6.022 × 10²³ = {_n:.3f} mol.", diff=1)
tf("03.06", "One mole of carbon atoms and one mole of magnesium atoms have the same mass.", False,
   "They contain the same number of atoms, but each Mg atom is heavier, so 1 mol Mg (24.31 g) has more mass than 1 mol C (12.01 g).")

# ---------------- L04 ----------------
mc("04.01", "How many neutrons are in ⁴⁰Ar? (Z = 18)",
   "22", ["18", "40", "58"], "n = A − Z = 40 − 18 = 22. ³⁶Ar has 18 and ³⁸Ar has 20; all three have 18 protons and 18 electrons.")
tf("04.01", "³⁶Ar, ³⁸Ar and ⁴⁰Ar have different numbers of electrons.", False,
   "Neutral isotopes share Z, so they have the same number of protons and electrons; only the neutron count differs.")
_c = 0.9893 * 12.0000 + 0.0107 * 13.00335
num("04.02", "Carbon is 98.93% ¹²C (12.0000 amu) and 1.07% ¹³C (13.00335 amu). Compute its average atomic mass.", _c, "amu",
    f"0.9893(12.0000) + 0.0107(13.00335) = {_c:.4f} amu ≈ 12.01 amu.", tol=0.0005)
tf("04.02", "The periodic-table mass of carbon (12.011) is not a whole number because it is a weighted average of isotopes.", True,
   "It averages ¹²C and ¹³C weighted by natural abundance, so it lands between 12 and 13, close to 12.")
_g = 12.000 * 1.661e-24
num("04.03", "Using 1 amu = 1.661 × 10⁻²⁴ g, what is the mass of one ¹²C atom (12.000 amu) in grams?", _g, "g",
    f"12.000 amu × 1.661 × 10⁻²⁴ g/amu = {sci(_g, 4)} g.")
mc("04.03", "The molar mass of water is 18.02 g/mol. Which statement is correct?",
   "One water molecule has a mass of 18.02 amu", ["One water molecule has a mass of 18.02 g",
   "One mole of water has a mass of 18.02 amu", "One water molecule has a mass of 18.02 g/mol"],
   "The numeric value is the same in amu per particle and g per mole; that is why the amu and the mole are defined the way they are.")
_mol = 95.8 / AM["Fe"]; _at = _mol * NA
num("04.04", "How many iron atoms are in 95.8 g Fe? (Fe = 55.85 g/mol)", _at, "atoms",
    f"g → mol → atoms: 95.8 g ÷ 55.85 g/mol = {_mol:.3f} mol; × 6.022 × 10²³ = {sci(_at)} atoms.")
_h = 2 * 0.250 * NA
num("04.04", "How many hydrogen ATOMS are in 0.250 mol H₂O?", _h, "atoms",
    f"Specify the counted entity: each H₂O has 2 H atoms. 0.250 mol × 2 × 6.022 × 10²³ = {sci(_h)} H atoms.")
mc("04.05", "When an electron drops from a higher energy level to a lower one, the atom:",
   "Emits a photon whose energy equals the gap between the levels", ["Absorbs a photon equal to the gap",
   "Emits a photon equal to the higher level's energy", "Releases a neutron"],
   "Relaxation releases energy as emitted light; ΔE = E(upper) − E(lower). Absorption drives excitation.")
tf("04.05", "Atoms can absorb light of any energy, because electron energy levels are continuous.", False,
   "Energy levels are discrete (quantized), so only photons matching a gap between levels are absorbed – the basis of line spectra.")
mc("04.06", "In the quantum model, |ψ|² gives:",
   "The probability density of finding the electron at a point", ["The exact path of the electron",
   "The electron's energy", "The number of electrons in the orbital"],
   "ψ itself has no direct physical meaning; its square is a probability density. An orbital is the region where that probability is high.")
mc("04.06", "The Heisenberg uncertainty principle states that:",
   "An electron's position and momentum cannot both be known precisely at the same time", ["Electrons have no mass",
   "Electron energies are continuous", "No two electrons have the same four quantum numbers"],
   "Because we cannot know both precisely, orbitals are probability regions rather than fixed orbits. The last choice is the Pauli principle.")
mc("04.07", "Which quantum number determines an orbital's shape?",
   "ℓ (angular momentum)", ["n (principal)", "mℓ (magnetic)", "mₛ (spin)"],
   "n: size and energy level; ℓ: subshell shape (s, p, d, f); mℓ: orientation; mₛ: spin of the electron.")
mc("04.07", "Which quantum number tells you the orbital's orientation in space?",
   "mℓ", ["n", "ℓ", "mₛ"], "mℓ ranges from −ℓ to +ℓ, giving one value per orientation (e.g. three p orientations).")
mc("04.08", "For n = 3, the allowed values of ℓ are:",
   "0, 1, 2", ["1, 2, 3", "0, 1, 2, 3", "−2 to +2"], "ℓ runs from 0 to n − 1. For n = 3: 0 (3s), 1 (3p), 2 (3d).")
num("04.08", "How many orbitals are in a subshell with ℓ = 3?", 2 * 3 + 1, "orbitals",
    "Orbitals per subshell = 2ℓ + 1 = 7 (the f subshell; mℓ = −3 … +3).", tol=0, diff=1)
mc("04.09", "How many orientations do p orbitals have, and what is their shape?",
   "3, two-lobed (dumbbell)", ["1, spherical", "5, cloverleaf", "3, spherical"],
   "s: 1 spherical orbital; p: 3 two-lobed orbitals (px, py, pz); d: 5; f: 7.")
tf("04.09", "A 3s orbital is larger than a 1s orbital.", True,
   "Both are spherical, but size increases with n: 1s < 2s < 3s.")
mc("04.10", "Which set of quantum numbers (n, ℓ, mℓ, mₛ) is possible for a 3d electron?",
   "(3, 2, −2, +½)", ["(3, 3, 0, +½)", "(3, 2, 3, −½)", "(3, 1, 0, +½)"],
   "3d means n = 3 and ℓ = 2, and mℓ must lie between −2 and +2. (3,3,…) violates ℓ ≤ n−1; mℓ = 3 exceeds ℓ; ℓ = 1 is a 3p electron.")
mc("04.10", "How many quantum numbers are needed to identify one ORBITAL, and how many to identify one ELECTRON?",
   "3 for an orbital, 4 for an electron", ["4 for an orbital, 3 for an electron", "3 for both", "4 for both"],
   "An orbital is fixed by n, ℓ, mℓ. An electron needs mₛ too; by Pauli, the two electrons in one orbital differ in mₛ.")
num("04.11", "What is the maximum number of electrons in the n = 4 shell?", 2 * 4 ** 2, "electrons",
    "Shell n has n² orbitals and at most 2n² electrons: 2(16) = 32.", tol=0, diff=1)
num("04.11", "What is the total number of electrons that can fit in shells n = 1, 2 and 3 combined?", 2 + 8 + 18, "electrons",
    "2n² for each: 2 + 8 + 18 = 28.", tol=0, diff=1)
mc("04.12", "Elements in the same vertical column of the periodic table are called a:",
   "Group (family)", ["Period", "Series", "Block row"], "Columns are groups/families with similar properties; rows are periods.")
mc("04.12", "Which group are the noble gases in?",
   "Group 18", ["Group 1", "Group 17", "Group 2"], "Noble gases (He, Ne, Ar…) occupy Group 18 and have filled valence shells.")
mc("04.12", "Where are the lanthanides and actinides found?",
   "In the f block, usually drawn as two rows below the main table", ["In Group 18", "In the p block", "At the far left (Group 1)"],
   "They fill 4f and 5f orbitals and are pulled out below the table to keep it narrow.")

# ---------------- L05 ----------------
mc("05.01", "Which set of quantum numbers is NOT allowed?",
   "n = 2, ℓ = 2, mℓ = 0", ["n = 2, ℓ = 1, mℓ = −1", "n = 3, ℓ = 0, mℓ = 0", "n = 4, ℓ = 3, mℓ = 2"],
   "ℓ must be ≤ n − 1, so n = 2 allows only ℓ = 0 or 1. The other sets satisfy every rule.")
mc("05.02", "Elements in which block have their last electron entering a d subshell?",
   "The transition metals (Groups 3–12)", ["Groups 1–2", "Groups 13–18", "Lanthanides only"],
   "s block = Groups 1–2; p block = 13–18; d block = 3–12 (transition metals); f block = lanthanides/actinides.")
tf("05.03", "In a many-electron atom, the 2s and 2p orbitals have the same energy.", False,
   "In hydrogen they are degenerate, but in many-electron atoms shielding and penetration split them: 2s lies lower than 2p.")
mc("05.03", "In an orbital diagram, a box with one up arrow represents:",
   "A singly occupied orbital", ["An empty orbital", "A paired orbital", "A full subshell"],
   "Each box is one orbital; each arrow is one electron with its spin direction.")
mc("05.04", "Why is a 2s electron lower in energy than a 2p electron in the same atom?",
   "The 2s electron penetrates closer to the nucleus and is less shielded", ["2s orbitals are larger than 2p",
   "2p electrons have more protons attracting them", "2s orbitals hold more electrons"],
   "Penetration order is s > p > d > f within a shell: s electrons spend more time near the nucleus, feel a higher effective nuclear charge and are lower in energy.")
mc("05.04", "Which electrons shield the valence electrons most effectively?",
   "Core (inner-shell) electrons", ["Other electrons in the same subshell", "Electrons in higher shells", "Protons"],
   "Inner electrons lie between the nucleus and the valence electrons and screen nuclear charge much better than same-shell electrons.")
mc("05.05", "Hund's rule says that in degenerate orbitals, electrons:",
   "Occupy separate orbitals with parallel spins before pairing", ["Pair up first", "Fill the highest-energy orbital first",
   "Must have opposite spins in different orbitals"],
   "Aufbau: fill lowest energy first. Pauli: at most two electrons per orbital, opposite spins. Hund: spread out with parallel spins before pairing.")
mc("05.05", "Which ground-state 2p orbital diagram for nitrogen is correct?",
   "↑ | ↑ | ↑", ["↑↓ | ↑ | _", "↑↓ | ↑↓ | _", "↑ | ↑ | ↓"],
   "N has 3 2p electrons; Hund's rule puts one in each orbital with parallel spins.")
mc("05.06", "What is the full ground-state electron configuration of silicon (Z = 14)?",
   "1s² 2s² 2p⁶ 3s² 3p²", ["1s² 2s² 2p⁶ 3s² 3p⁴", "1s² 2s² 2p⁶ 3p⁴", "1s² 2s² 2p⁸ 3s²"],
   "Fill in order 1s, 2s, 2p, 3s, 3p: 2 + 2 + 6 + 2 + 2 = 14. Noble-gas form: [Ne] 3s² 3p².")
mc("05.06", "Which is the noble-gas configuration of chlorine (Z = 17)?",
   "[Ne] 3s² 3p⁵", ["[Ne] 3s² 3p⁶", "[Ar] 3s² 3p⁵", "[Ne] 3p⁷"],
   "Ne accounts for 10 electrons; 7 remain: 3s² 3p⁵.")
mc("05.06", "Which configuration is magnesium (Z = 12)?",
   "[Ne] 3s²", ["[Ne] 3s¹", "[Ne] 3p²", "[Ar] 3s²"], "Mg has 2 valence electrons beyond neon: [Ne] 3s².")
mc("05.07", "What is the ground-state configuration of iron (Z = 26)?",
   "[Ar] 4s² 3d⁶", ["[Ar] 3d⁸", "[Ar] 4s² 4p⁶", "[Kr] 4s² 3d⁶"],
   "After Ar (18), fill 4s (2) then 3d (6): total 26.")
tf("05.07", "In the usual Aufbau filling order, 4s fills before 3d.", True,
   "4s is filled first because it is lower in energy in the neutral atoms that precede the transition metals (it penetrates more).")
mc("05.08", "What is the condensed configuration of lead (Z = 82)?",
   "[Xe] 6s² 4f¹⁴ 5d¹⁰ 6p²", ["[Xe] 6s² 5d¹⁰ 6p²", "[Xe] 6s² 4f¹⁴ 6p⁴", "[Kr] 5s² 4d¹⁰ 5p²"],
   "Xe = 54. Then 6s² (56), 4f¹⁴ (70), 5d¹⁰ (80), 6p² (82). Check: the exponents add to 82.")
num("05.08", "In the full configuration of Pb, how many electrons are in d subshells in total (3d + 4d + 5d)?", 30, "electrons",
    "Pb has filled 3d¹⁰, 4d¹⁰ and 5d¹⁰: 30 d electrons.", tol=0, diff=2)
mc("05.09", "What is the observed ground-state configuration of copper (Z = 29)?",
   "[Ar] 3d¹⁰ 4s¹", ["[Ar] 3d⁹ 4s²", "[Ar] 3d¹¹", "[Ar] 4s² 4p⁹"],
   "Cu is an exception: a filled 3d¹⁰ subshell is especially stable, so one 4s electron moves into 3d.")
mc("05.09", "Why is chromium's configuration [Ar] 3d⁵ 4s¹ instead of [Ar] 3d⁴ 4s²?",
   "A half-filled d subshell is especially stable", ["4s is higher in energy than 4p", "Cr has fewer electrons than predicted",
   "The Pauli principle forbids 4s²"],
   "Half-filled (d⁵) and filled (d¹⁰) subshells are extra stable, which is why Cr and Cu break the simple filling pattern.")

# ---------------- L06 ----------------
mc("06.01", "How many unpaired electrons does phosphorus (Z = 15) have in its ground state?",
   "3", ["1", "5", "0"], "P: [Ne] 3s² 3p³. Hund's rule places the three 3p electrons in separate orbitals: 3 unpaired.")
mc("06.02", "When iron forms Fe²⁺, which electrons are removed?",
   "The two 4s electrons", ["Two 3d electrons", "One 4s and one 3d electron", "Two 3p electrons"],
   "Transition metals lose their ns electrons first. Fe [Ar] 4s² 3d⁶ → Fe²⁺ [Ar] 3d⁶.")
tf("06.02", "Copper's observed configuration matches the simple Aufbau prediction.", False,
   "Predicted [Ar] 4s² 3d⁹; observed [Ar] 4s¹ 3d¹⁰ because the filled d subshell is extra stable.")
mc("06.03", "How many valence electrons does sulfur (Group 16) have?",
   "6", ["16", "2", "4"], "Main-group valence electrons are in the highest n: S is [Ne] 3s² 3p⁴, so 6.")
mc("06.03", "Why do Li, Na and K react similarly?",
   "They all have one ns¹ valence electron", ["They have the same number of protons",
   "They are all in the same period", "They have filled valence shells"],
   "Elements in a family share a valence configuration, so their chemistry is similar.")
mc("06.04", "Potassium reacts violently with water, while neon does not react. The best explanation is:",
   "K has one easily lost 4s electron; Ne has a closed shell", ["K has more neutrons than Ne",
   "Ne is a metal", "K has a filled valence shell"],
   "Group 1 ns¹ electrons are lost easily to reach a noble-gas core. Ne already has a closed 2s²2p⁶ shell.")
mc("06.05", "Why does He⁺ hold its electron more tightly than an H atom?",
   "He⁺ has a +2 nucleus attracting a single electron", ["He⁺ has more electrons shielding the nucleus",
   "He⁺ electron is in a higher shell", "H has more protons"],
   "Both are one-electron species, so there is no shielding; the larger nuclear charge of He⁺ pulls the electron closer and harder.")
mc("06.06", "Across a period (left to right), atomic radius generally decreases because:",
   "Effective nuclear charge increases while electrons are added to the same shell", ["More shells are added",
   "Electrons repel each other more strongly", "The number of neutrons decreases"],
   "Protons are added but same-shell electrons shield poorly, so Z_eff rises and pulls the shell in.")
mc("06.06", "Down a group, atomic radius increases mainly because:",
   "Valence electrons occupy higher principal energy levels (larger n)", ["Z_eff falls sharply",
   "Fewer protons are present", "Electrons pair up"],
   "Each new period adds a filled shell; the larger n outweighs the increased nuclear charge.")
mc("06.07", "Rank K, Ca and Ga by atomic radius (largest first).",
   "K > Ca > Ga", ["Ga > Ca > K", "Ca > K > Ga", "K > Ga > Ca"],
   "All are in period 4. Radius decreases left to right as Z_eff increases: K > Ca > Ga.")
mc("06.07", "Rank Sr, Ca and Rb by atomic radius (largest first).",
   "Rb > Sr > Ca", ["Ca > Sr > Rb", "Sr > Rb > Ca", "Rb > Ca > Sr"],
   "Rb and Sr are in period 5 (Rb further left, so larger); Ca is one period higher than Sr and smaller.")
mc("06.08", "Which equation represents the first ionization energy of sodium?",
   "Na(g) → Na⁺(g) + e⁻", ["Na(s) → Na⁺(aq) + e⁻", "Na(g) + e⁻ → Na⁻(g)", "Na⁺(g) → Na²⁺(g) + e⁻"],
   "Ionization energy is defined for removing an electron from a gaseous atom in its ground state; it is always positive (endothermic).")
mc("06.08", "General trend: first ionization energy",
   "Increases across a period and decreases down a group", ["Decreases across a period and increases down a group",
   "Increases across a period and down a group", "Is the same for all elements in a group"],
   "Smaller atoms with higher Z_eff hold electrons more tightly, so IE follows the reverse of the radius trend.")
mc("06.09", "Oxygen has a LOWER first ionization energy than nitrogen because:",
   "Oxygen's fourth 2p electron is paired, and electron–electron repulsion makes it easier to remove",
   ["Oxygen has fewer protons", "Oxygen's electron is in a higher shell", "Nitrogen's valence electron is in an s orbital"],
   "N 2p³ has three unpaired electrons; O 2p⁴ has one paired orbital. Pairing repulsion lowers O's IE.")
mc("06.09", "Boron has a LOWER first ionization energy than beryllium because:",
   "Boron's electron is removed from a 2p orbital, which is higher in energy than 2s", ["Boron has fewer protons",
   "Beryllium's electron is paired", "Boron's electron is in n = 3"],
   "Be loses a 2s electron; B loses a 2p electron, which is less penetrating and higher in energy.")
mc("06.09", "Rank Mg, Cl, P and Rb by first ionization energy (highest first).",
   "Cl > P > Mg > Rb", ["Rb > Mg > P > Cl", "P > Cl > Mg > Rb", "Cl > Mg > P > Rb"],
   "Across period 3, IE rises Mg < P < Cl; Rb is lower and to the left (period 5, Group 1) and has the lowest.")
mc("06.10", "For magnesium, the largest jump in successive ionization energies occurs between:",
   "IE₂ and IE₃", ["IE₁ and IE₂", "IE₃ and IE₄", "There is no jump"],
   "Mg has 2 valence electrons. The third electron must come from the 2p core, so IE₃ is far larger.")
mc("06.10", "An element shows IE₁ = 496, IE₂ = 4562, IE₃ = 6912 kJ/mol. Which group is it in?",
   "Group 1", ["Group 2", "Group 13", "Group 17"],
   "The huge jump after the first electron means one valence electron: Group 1 (this is Na).", diff=2)
_A = 0.412; _m, _b = 0.00400, 0.004
_c560 = (_A - _b) / _m
num("06.11", f"A ferrozine calibration line is A = {_m}·C + {_b}, with C in µg/dL. A serum sample reads A = {_A}. What is the Fe²⁺ concentration?",
    _c560, "µg/dL", f"Solve the calibration line for C: C = (A − b)/m = ({_A} − {_b}) / {_m} = {_c560:.0f} µg/dL.", diff=2)
mc("06.11", "Why is a blank used before measuring the ferrozine standards at 560 nm?",
   "To zero the instrument for absorbance from the solvent and reagents", ["To increase the absorbance of Fe²⁺",
   "To change the wavelength", "To remove iron from the sample"],
   "The blank contains everything except the analyte, so any remaining absorbance is due to the Fe²⁺–ferrozine complex.")

# ---------------- L07 ----------------
tf("07.01", "Ionization energy is the energy change when a gaseous atom GAINS an electron.", False,
   "That is electron affinity. Ionization energy is the energy required to remove an electron.")
mc("07.01", "Chlorine's electron affinity is often tabulated as −349 kJ/mol. The negative sign means:",
   "Energy is released when Cl(g) gains an electron", ["Energy must be absorbed to add an electron",
   "Cl cannot gain an electron", "Cl loses an electron easily"],
   "With the energy-change convention, negative means exothermic. Some tables report it as a positive 'energy released', so always check the convention.")
mc("07.02", "Which ion does sulfur most commonly form, and why?",
   "S²⁻, reaching the argon configuration", ["S²⁺, losing its 3p electrons", "S⁶⁺, losing all valence electrons", "S⁻, to pair its electrons"],
   "Nonmetals gain electrons to reach the next noble-gas configuration: S (Group 16) gains 2.")
mc("07.02", "Which element most readily forms a +1 cation?",
   "Cs", ["F", "Mg", "Ar"], "Group 1 metals lose their single ns electron easily; Cs is lowest in the group with the lowest IE.")
mc("07.03", "Element X has IE₁ = 738, IE₂ = 1451, IE₃ = 7733 kJ/mol. How many valence electrons does X have?",
   "2", ["1", "3", "7"], "The big jump comes after IE₂, so two electrons are easily removed. (This is Mg.)")
mc("07.04", "Compare the radius of Na⁺ with that of an Na atom.",
   "Na⁺ is smaller", ["Na⁺ is larger", "They are the same", "Cannot be predicted"],
   "Losing the 3s electron removes the outermost shell and the remaining electrons feel more nuclear charge, so cations contract.")
mc("07.04", "Compare the radius of Cl⁻ with that of a Cl atom.",
   "Cl⁻ is larger", ["Cl⁻ is smaller", "They are the same", "Cannot be predicted"],
   "Adding an electron increases electron–electron repulsion with the same nuclear charge, so anions expand.")
mc("07.05", "Rank the isoelectronic ions O²⁻, F⁻, Na⁺ and Mg²⁺ from largest to smallest.",
   "O²⁻ > F⁻ > Na⁺ > Mg²⁺", ["Mg²⁺ > Na⁺ > F⁻ > O²⁻", "F⁻ > O²⁻ > Mg²⁺ > Na⁺", "Na⁺ > Mg²⁺ > O²⁻ > F⁻"],
   "All have 10 electrons. More protons (O 8 → Mg 12) pull the same electron cloud tighter.")
mc("07.05", "What is the electron configuration of Ca²⁺?",
   "[Ar] (1s² 2s² 2p⁶ 3s² 3p⁶)", ["[Ar] 4s²", "[Ar] 4s¹", "[Ne] 3s²"],
   "Ca [Ar] 4s² loses both 4s electrons to give the argon configuration.")
mc("07.06", "Which pair is most likely to form an ionic compound?",
   "K and Br", ["C and O", "N and H", "S and O"],
   "A metal with low IE (K) and a nonmetal with high electron affinity (Br) transfer an electron. The other pairs are nonmetal–nonmetal (covalent).")
mc("07.06", "Metallic character increases toward the:",
   "Lower left of the periodic table", ["Upper right", "Lower right", "Upper left"],
   "Metallic character tracks low ionization energy: highest at the bottom left (Cs, Fr).")
