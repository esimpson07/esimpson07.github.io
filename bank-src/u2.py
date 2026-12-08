from qb_core import *

# ---------------- L08 ----------------
mc("08.01", "Which of these is a homonuclear diatomic molecule?",
   "Br₂", ["HCl", "CO", "P₄"], "Homonuclear diatomics contain two atoms of the same element: H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂. P₄ is a molecular element but has four atoms.")
mc("08.01", "Sodium chloride is described in terms of formula units rather than molecules because:",
   "It is an extended ionic lattice, not discrete molecules", ["It contains only one element",
   "It is a gas", "Its atoms share electrons"], "Ionic solids are repeating arrays of ions; the formula NaCl only gives the ratio of ions.")
mc("08.01", "Which elements exist as the molecules listed: P₄, S₈ and Se₈?",
   "Molecular elements (polyatomic, one element)", ["Ionic compounds", "Diatomic compounds", "Metallic solids"],
   "Each is a molecule built from a single element, like the diatomics but with more atoms.")
_so2 = mm({"S": 1, "O": 2})
num("08.02", "What is the molar mass of SO₂?", _so2, "g/mol", f"32.07 + 2(16.00) = {_so2:.2f} g/mol.", tol=0.002, diff=1)
_ib = mm({"C": 13, "H": 18, "O": 2})
num("08.02", "Ibuprofen is C₁₃H₁₈O₂. What is its molar mass?", _ib, "g/mol",
    f"13(12.01) + 18(1.008) + 2(16.00) = {_ib:.2f} g/mol.", tol=0.002)
mc("08.02", "CO and CO₂ illustrate which law?",
   "Multiple proportions", ["Definite proportions", "Conservation of mass", "Avogadro's law"],
   "For a fixed mass of C, the masses of O combined are in a small whole-number ratio (1:2), the law of multiple proportions.")
_pn = 2 * AM["N"] / mm({"N": 2, "H": 4, "O": 3}) * 100
num("08.03", "What is the mass percent of nitrogen in ammonium nitrate, NH₄NO₃?", _pn, "%",
    f"NH₄NO₃ contains 2 N: 2(14.01) / {mm({'N':2,'H':4,'O':3}):.2f} × 100 = {_pn:.1f}%.", tol=0.005)
mc("08.03", "Which pair has the same empirical formula?",
   "C₂H₂ and C₆H₆", ["H₂O and H₂O₂", "CO and CO₂", "C₂H₄ and C₂H₆"],
   "Both reduce to CH. H₂O₂ reduces to HO, not H₂O.")
tf("08.03", "The empirical formula of hydrogen peroxide (H₂O₂) is HO.", True, "Divide the subscripts by their greatest common factor (2): HO.")
frq("08.04", "Aspirin is 60.00% C, 4.48% H and 35.52% O by mass, and its molar mass is 180.16 g/mol.",
    [part_num("Assume 100 g. How many moles of C are present?", 60.00 / AM["C"], "mol C"),
     part_num("How many moles of O are present?", 35.52 / AM["O"], "mol O"),
     part_mc("What is the empirical formula?", "C₉H₈O₄", ["C₂H₂O", "C₄H₄O₂", "C₉H₄O₈"]),
     part_num("What is the ratio molar mass ÷ empirical formula mass?", 180.16 / mm({"C": 9, "H": 8, "O": 4}), "", tol=0.02)],
    f"100 g → C {60/AM['C']:.3f} mol, H {4.48/AM['H']:.3f} mol, O {35.52/AM['O']:.3f} mol. Dividing by the smallest (2.220) gives 2.25 : 2.00 : 1.00; multiply by 4 → 9 : 8 : 4. C₉H₈O₄ has mass 180.16, so the ratio is 1 and the molecular formula is also C₉H₈O₄.")
frq("08.04", "Lactic acid is 40.00% C, 6.71% H and 53.29% O, with molar mass 90.08 g/mol.",
    [part_mc("Empirical formula?", "CH₂O", ["CH₃O", "C₂H₄O", "CHO₂"]),
     part_mc("Molecular formula?", "C₃H₆O₃", ["CH₂O", "C₂H₄O₂", "C₆H₁₂O₆"])],
    f"Moles in 100 g: C {40/AM['C']:.3f}, H {6.71/AM['H']:.3f}, O {53.29/AM['O']:.3f} → 1 : 2 : 1 = CH₂O (30.03 g/mol). 90.08/30.03 = 3 → C₃H₆O₃.")
mc("08.04", "A nitrogen oxide is 30.4% N and 69.6% O; its molar mass is about 92 g/mol. What is its molecular formula?",
   "N₂O₄", ["NO₂", "N₂O", "NO"],
   f"Moles: N 30.4/14.01 = 2.17, O 69.6/16.00 = 4.35 → 1 : 2 = NO₂ (46.01 g/mol). 92/46 = 2 → N₂O₄.", diff=2)
_n = 1.00 * 0.250 / (R_L * 298); _M = 0.500 / _n
num("08.05", "0.500 g of a gas occupies 0.250 L at 1.00 atm and 298 K. Use PV = nRT (R = 0.08206 L·atm/mol·K) to find its molar mass.",
    _M, "g/mol", f"n = PV/RT = (1.00)(0.250)/(0.08206 × 298) = {_n:.5f} mol. M = 0.500 g / {_n:.5f} mol = {_M:.1f} g/mol.")
mc("08.05", "Why is an independent molar-mass measurement needed when finding a molecular formula from percent composition?",
   "Percent composition only gives the simplest ratio, not the actual number of atoms", ["Percent composition gives the wrong elements",
   "It is needed to find the empirical formula", "Combustion analysis does not give percentages"],
   "Percentages fix the empirical formula; the molar mass (e.g. from titration or PV = nRT) tells you the whole-number multiple.")
tf("08.06", "Bond formation lowers the potential energy of the atoms involved.", True,
   "Atoms bond because the bonded arrangement is lower in energy; the same amount of energy is needed to break the bond.")
mc("08.06", "How many unpaired dots does a nitrogen Lewis symbol have, and how many bonds does neutral N typically form?",
   "3 unpaired; 3 bonds", ["5 unpaired; 5 bonds", "2 unpaired; 2 bonds", "1 unpaired; 1 bond"],
   "N has 5 valence electrons: one pair and three single dots, so it usually forms three bonds (e.g. NH₃).")
mc("08.07", "What is the Lewis symbol of the oxide ion?",
   "[:Ö:]²⁻ with 8 dots (full octet) and a 2− charge", ["O with 6 dots", "O with 4 dots and 2+ charge", "O with 8 dots and no charge"],
   "O (6 valence electrons) gains 2 to reach an octet; the bracket and 2− charge show the extra electrons.")
mc("08.07", "Why does Na⁺ show no dots in its Lewis symbol?",
   "It lost its only valence electron; Lewis symbols show valence electrons only", ["Sodium has no electrons",
   "Its electrons are all in the nucleus", "Cations always have 8 dots"],
   "Na⁺ has a neon core, but core electrons are not drawn in Lewis notation.")
mc("08.08", "In the formation of NaCl from Na and Cl, which statement is correct?",
   "Na transfers one electron to Cl, and both ions reach noble-gas configurations", ["Na and Cl share a pair of electrons equally",
   "Cl transfers an electron to Na", "Electrons are delocalized across both atoms"],
   "Na (low ionization energy) gives an electron to Cl (favorable electron affinity); the ions attract electrostatically.")
mc("08.08", "Which bonding type involves electrons delocalized over many atoms?",
   "Metallic bonding", ["Ionic bonding", "Nonpolar covalent bonding", "Hydrogen bonding"],
   "Transfer = ionic, sharing = covalent, delocalized 'sea' of electrons = metallic.")
mc("08.09", "What is the formula of the ionic compound formed from Al³⁺ and O²⁻?",
   "Al₂O₃", ["AlO", "Al₃O₂", "AlO₃"], "Charges must balance: 2(+3) + 3(−2) = 0.")
mc("08.09", "What is the name of Fe₂S₃?",
   "Iron(III) sulfide", ["Iron(II) sulfide", "Diiron trisulfide", "Iron sulfate"],
   "Three S²⁻ give −6, so each of the 2 Fe is +3. Variable-charge metals use Roman numerals; the anion takes the –ide ending.")
mc("08.09", "What is the formula of magnesium nitride?",
   "Mg₃N₂", ["MgN", "Mg₂N₃", "MgN₂"], "Mg²⁺ and N³⁻: 3(+2) + 2(−3) = 0.")
mc("08.09", "The ferrous ion is:",
   "Fe²⁺", ["Fe³⁺", "Fe⁺", "Fe²⁻"], "Older names: ferrous = Fe²⁺ (lower charge), ferric = Fe³⁺.")
mc("08.10", "Which of these metals has a fixed (single) common ionic charge?",
   "Zn (Zn²⁺)", ["Fe", "Cu", "Mn"], "Zn²⁺, Ag⁺, Al³⁺ and Cd²⁺ have fixed charges; Fe, Cu and Mn are variable and need Roman numerals.")
mc("08.10", "What is the charge on the nitride ion?",
   "3−", ["2−", "1−", "3+"], "N (Group 15) gains 3 electrons: N³⁻. Oxide O²⁻, sulfide S²⁻, halides X⁻, hydride H⁻.")
mc("08.11", "Lattice energy is defined (in the course) as:",
   "The energy required to separate one mole of an ionic solid into gaseous ions", ["The energy to ionize the metal atoms",
   "The energy released when atoms gain electrons", "The energy to melt the solid"],
   "Separating the lattice costs energy; forming it from gaseous ions releases the same amount. Check which direction a table uses.")
tf("08.11", "Forming Li⁺(g) and F⁻(g) from the atoms costs energy overall, but forming the LiF crystal releases enough energy to make the process favorable.", True,
   "The lattice-formation step releases far more energy than ion formation costs, which stabilizes the ionic solid.")
mc("08.12", "Solid NaCl does not conduct electricity, but aqueous NaCl does. Why?",
   "Ions are fixed in the solid lattice but mobile in solution", ["Water contains free electrons",
   "Solid NaCl contains molecules", "NaCl reacts with water to form metal"],
   "Conduction requires mobile charge carriers; dissolving frees the ions to move.")
mc("08.12", "Which compound has the largest lattice energy magnitude?",
   "MgO", ["NaCl", "KBr", "NaF"], "Charge product dominates: MgO (+2 × −2) beats any +1/−1 salt. Among similar charges, smaller ions give larger lattice energy.")
mc("08.12", "Which has the larger lattice energy, SrO or BaO?",
   "SrO", ["BaO", "They are equal", "Cannot be predicted"], "Same charges (+2/−2), but Sr²⁺ is smaller, giving a shorter ion separation and stronger attraction.")
mc("08.13", "Why can metals be hammered into sheets while ionic crystals shatter?",
   "Metal cores slide within the electron sea; shifting an ionic layer brings like charges together", ["Metals have stronger bonds",
   "Ionic crystals contain free electrons", "Metals have no nuclei"],
   "Delocalized electrons keep a deformed metal bonded. In an ionic lattice, displacement aligns cation–cation and anion–anion, causing repulsion and cracking.")

# ---------------- L09 ----------------
mc("09.01", "What is the formula of calcium chloride?",
   "CaCl₂", ["CaCl", "Ca₂Cl", "CaCl₃"], "Ca²⁺ needs two Cl⁻ to balance.")
mc("09.01", "Which is a discrete covalent molecule rather than an extended lattice?",
   "CH₄", ["KCl", "CaO", "MgF₂"], "CH₄ is made of separate molecules held by covalent bonds; the others are ionic lattices.")
mc("09.02", "Which salt is expected to have the highest lattice energy?",
   "CaO", ["KCl", "NaCl", "LiF"], "The +2/−2 charge product of CaO (4) beats the +1/−1 salts (1).")
mc("09.03", "In a covalent bond, the valence electrons are:",
   "Shared between two atoms", ["Transferred from one atom to another", "Delocalized over a metal lattice", "Removed entirely"],
   "Ionic: transferred. Covalent: shared. Metallic: delocalized.")
mc("09.03", "How many lone pairs are on the oxygen in a water molecule?",
   "2", ["1", "0", "3"], "O has 6 valence electrons; 2 are used in O–H bonds, leaving 4 as two lone pairs.")
mc("09.04", "Which carbon–carbon bond is the shortest?",
   "C≡C", ["C=C", "C–C", "They are all the same length"], "Higher bond order (more shared pairs) gives a shorter, stronger bond: C≡C < C=C < C–C in length.")
tf("09.04", "A C=C double bond is stronger than a C–C single bond.", True, "Two shared pairs hold the atoms more strongly than one; bond energy increases with bond order.")
mc("09.05", "In an H–Cl bond, where are δ+ and δ−?",
   "δ+ on H, δ− on Cl", ["δ− on H, δ+ on Cl", "No partial charges", "δ+ on both"],
   "Cl is more electronegative, so shared electron density shifts toward it. The dipole arrow points H → Cl.")
mc("09.05", "Which bond is the most polar?",
   "H–F", ["H–Cl", "H–Br", "H–I"], "F is the most electronegative element, so the EN difference with H is largest.")
mc("09.06", "How many total valence electrons are used in the Lewis structure of NH₃?",
   "8", ["7", "10", "6"], "N 5 + 3(H 1) = 8: three N–H bonds (6) and one lone pair (2).")

# ---------------- L10 ----------------
mc("10.01", "On the H₂ potential-energy curve, the bond length corresponds to:",
   "The separation at the energy minimum", ["The separation where energy is highest", "Infinite separation", "Zero separation"],
   "At the minimum, nuclear–electron attraction and nucleus–nucleus repulsion are balanced.")
tf("10.01", "A covalent bond can be pictured as electron density concentrated between two nuclei.", True,
   "Shared density between the nuclei attracts both nuclei, holding them together.")
mc("10.02", "How many shared electrons are in a triple bond?",
   "6", ["3", "2", "4"], "Each bond line is a shared pair: a triple bond has 3 pairs = 6 electrons.")
mc("10.02", "Which atom normally needs only 2 electrons (a duet) in a Lewis structure?",
   "H", ["C", "O", "N"], "Hydrogen's valence shell (1s) holds only 2 electrons.")
mc("10.03", "Using the course's approximate boundaries, a bond with ΔEN = 1.2 is:",
   "Polar covalent", ["Nonpolar covalent", "Ionic", "Metallic"],
   "Roughly ΔEN < 0.5 nonpolar covalent, 0.5–2 polar covalent, > 2 ionic.")
mc("10.03", "A bond with ΔEN = 2.6 is best classified as:",
   "Ionic", ["Polar covalent", "Nonpolar covalent", "Coordinate covalent"], "ΔEN above about 2 means mostly ionic character.")
mc("10.03", "On an electrostatic potential map of water, the red region is:",
   "Around the oxygen (electron-rich, δ−)", ["Around the hydrogens (δ+)", "Between the hydrogens", "Uniform everywhere"],
   "Red indicates high electron density (negative), blue indicates low (positive).")
mc("10.04", "In the Lewis structure of HCN, the bond between C and N is:",
   "A triple bond, with one lone pair on N", ["A double bond with two lone pairs on N", "A single bond with three lone pairs on N", "A triple bond with a lone pair on C"],
   "10 valence electrons: H–C (2) + C≡N (6) + N lone pair (2). C has 4 bonds, N has 3 bonds + 1 lone pair.")
mc("10.04", "In neutral molecules, carbon typically forms:",
   "4 bonds and no lone pairs", ["3 bonds and 1 lone pair", "2 bonds and 2 lone pairs", "1 bond and 3 lone pairs"],
   "Typical neutral patterns: C 4 bonds; N 3 bonds + 1 lone pair; O 2 bonds + 2 lone pairs; halogen 1 bond + 3 lone pairs.")
mc("10.05", "Which functional group is –OH bonded to a saturated carbon?",
   "Alcohol", ["Carboxylic acid", "Amine", "Aldehyde"], "Alcohol: R–OH. Names end in –ol (e.g. ethanol).")
mc("10.05", "Which functional group contains a C≡C?",
   "Alkyne", ["Alkene", "Alkane", "Nitrile"], "Alkene C=C, alkyne C≡C, nitrile C≡N.")
mc("10.06", "A carbonyl carbon bonded to –OH is a:",
   "Carboxylic acid", ["Ketone", "Aldehyde", "Ester"],
   "Look at what is attached to C=O: H → aldehyde; two carbons → ketone; OH → carboxylic acid; OR → ester; N → amide.")
mc("10.06", "A carbonyl carbon bonded to two other carbon atoms is a:",
   "Ketone", ["Aldehyde", "Ester", "Amide"], "R–C(=O)–R′ is a ketone (e.g. acetone).")
mc("10.06", "Which functional group is acidic in water?",
   "Carboxylic acid (–COOH)", ["Ketone", "Ether", "Alkene"], "–COOH donates its O–H proton; amines are basic; ketones/ethers/alkenes are neutral.")
mc("10.07", "Amino acids are the building blocks (monomers) of:",
   "Proteins", ["DNA", "Phospholipids", "Polysaccharides"], "Amino acids → proteins; nucleotides → DNA/RNA; sugars → polysaccharides; fatty acids → phospholipids.")
mc("10.07", "Lysine has amino groups in two places. Where are they?",
   "On the α-carbon and at the end of the side chain", ["Only on the side chain", "Only on the carboxyl carbon", "Lysine has no amino groups"],
   "Lysine has the usual α-amino and α-carboxyl groups plus a side-chain –NH₂. It is essential because humans cannot make it.")
mc("10.08", "In a skeletal (line) structure, an unlabeled vertex represents:",
   "A carbon atom with enough H atoms to make 4 bonds", ["A hydrogen atom", "An oxygen atom", "A lone pair"],
   "Carbons sit at line ends and vertices; implied C–H bonds are not drawn. Heteroatoms (O, N…) are drawn explicitly.")
mc("10.08", "What is the condensed structure of ethanol?",
   "CH₃CH₂OH", ["CH₃OCH₃", "CH₃CHO", "CH₃COOH"], "Ethanol: two carbons with –OH. CH₃OCH₃ is dimethyl ether, an isomer.")
mc("10.09", "What is the formal charge on the central O in ozone (O₃), drawn with one single and one double bond?",
   "+1", ["0", "−1", "+2"],
   "Central O: 6 valence − 2 nonbonding − ½(6 bonding) = +1. The single-bonded O is −1 and the double-bonded O is 0; the sum is 0.")
mc("10.09", "In the Lewis structure of CO with a triple bond, what are the formal charges on C and O?",
   "C −1, O +1", ["C 0, O 0", "C +1, O −1", "C −2, O +2"],
   "C: 4 − 2 − 3 = −1. O: 6 − 2 − 3 = +1. The total is 0 for the neutral molecule.")
num("10.09", "What is the formal charge on the carbon in formaldehyde, H₂C=O?", 0, "", "C: 4 valence − 0 nonbonding − ½(8) = 0.", tol=0, abs_tol=0.01, diff=1)
mc("10.10", "Which Lewis structure for nitrate (NO₃⁻) is acceptable?",
   "N with one N=O and two N–O⁻ (N +1), respecting N's octet", ["N with three N=O double bonds", "N with two lone pairs and three single bonds", "N with five bonds and no formal charges"],
   "N is a second-row atom and cannot exceed an octet, so structures with 10 electrons around N are rejected even if the formal charges look smaller.")
tf("10.10", "Among valid structures, the best one generally has formal charges closest to zero, with any negative charge on the more electronegative atom.", True,
   "First require valid octets, then minimize formal charges and place negative charge on the most electronegative atoms.")
mc("10.11", "How many equivalent resonance structures does the carbonate ion (CO₃²⁻) have?",
   "3", ["1", "2", "4"], "The C=O double bond can be drawn to any of the three O atoms; connectivity never changes.")
mc("10.11", "In the resonance hybrid of carbonate, each C–O bond order is:",
   "1⅓", ["1", "1½", "2"], "Four bonding pairs shared over three equivalent bonds: 4/3 ≈ 1.33. All three bonds have equal length.")
tf("10.11", "Drawing resonance structures can involve moving atoms to new positions.", False,
   "Only electrons (lone pairs and π bonds) move. Moving an atom gives a different compound, not a resonance form.")

# ---------------- L11 ----------------
mc("11.01", "How many valence electrons are in the Lewis structure of the ammonium ion, NH₄⁺?",
   "8", ["9", "10", "7"], "N 5 + 4(H 1) − 1 (positive charge) = 8.")
mc("11.01", "How many valence electrons are in the sulfate ion, SO₄²⁻?",
   "32", ["30", "24", "34"], "S 6 + 4(O 6) + 2 (negative charge) = 32.")
mc("11.02", "Which molecule or ion is NOT described by multiple resonance structures?",
   "CH₄", ["O₃", "NO₃⁻", "CO₃²⁻"], "Methane has only single bonds and no alternative placement of π electrons.")
mc("11.03", "In nitrate's resonance hybrid, the three N–O bonds are:",
   "All equal, with bond order 1⅓", ["One double and two single", "All double", "All single"],
   "Equivalent contributors average to equal bonds: 4 bonding pairs / 3 bonds.")
tf("11.03", "The ozone molecule alternates rapidly between its two resonance structures.", False,
   "The real molecule is a single hybrid with two equivalent O–O bonds (bond order 1.5); it does not flip between forms.")
mc("11.04", "Which central atom has fewer than an octet in its common Lewis structure?",
   "B in BF₃", ["C in CO₂", "N in NH₃", "O in H₂O"], "Boron forms three bonds with 6 electrons around it; Be in BeCl₂ has 4.")
mc("11.04", "Which molecule has an expanded octet on the central atom (course model)?",
   "SF₆", ["CH₄", "NF₃", "BF₃"], "S is in period 3 and can hold 12 electrons in SF₆; PCl₅ has 10 around P.")
mc("11.05", "Why can't every atom in NO have an octet?",
   "NO has an odd number of valence electrons (11)", ["N and O are both metals", "NO is ionic", "Oxygen can only form one bond"],
   "With an odd electron count, at least one electron is unpaired (a radical).")
mc("11.06", "How many electron domains surround carbon in CO₂?",
   "2", ["4", "3", "6"], "Each C=O double bond counts as one domain, so CO₂ has two domains → linear.")

# ---------------- L12 ----------------
mc("12.01", "NH₃ has 4 electron domains around N. Its electron-domain geometry and molecular geometry are:",
   "Tetrahedral; trigonal pyramidal", ["Tetrahedral; tetrahedral", "Trigonal planar; trigonal pyramidal", "Trigonal pyramidal; bent"],
   "Electron-domain geometry counts all 4 domains (tetrahedral). Molecular geometry describes the atoms only: 3 bonds + 1 lone pair → trigonal pyramidal.")
mc("12.02", "What is the ideal bond angle for 3 electron domains?",
   "120°", ["109.5°", "180°", "90°"], "2 domains: 180° linear; 3: 120° trigonal planar; 4: 109.5° tetrahedral.")
mc("12.02", "What is the molecular geometry of CH₄?",
   "Tetrahedral", ["Square planar", "Trigonal pyramidal", "Trigonal planar"], "4 bonding domains, no lone pairs: tetrahedral, 109.5°.")
mc("12.03", "Why is the H–O–H angle in water (~104.5°) smaller than 109.5°?",
   "Lone pairs repel more strongly than bonding pairs and compress the angle", ["Water has only 3 electron domains",
   "Hydrogen atoms attract each other", "Oxygen is sp hybridized"],
   "Two lone pairs push the O–H bonds closer together. NH₃ (one lone pair) is ~107°.")
mc("12.03", "What is the molecular geometry of H₂O?",
   "Bent", ["Linear", "Trigonal planar", "Tetrahedral"], "4 domains (2 bonds, 2 lone pairs) → bent.")
mc("12.04", "In a trigonal bipyramidal molecule, the angle between an axial and an equatorial bond is:",
   "90°", ["120°", "180°", "109.5°"], "Equatorial–equatorial 120°, axial–equatorial 90°, axial–axial 180°.")
mc("12.04", "Six electron domains give which geometry?",
   "Octahedral", ["Trigonal bipyramidal", "Hexagonal planar", "Tetrahedral"], "Six domains: octahedral with 90° and 180° angles (e.g. SF₆).")
mc("12.05", "A central atom with 5 domains (4 bonds, 1 lone pair) has which molecular shape?",
   "Seesaw", ["Square planar", "T-shaped", "Trigonal pyramidal"],
   "The lone pair goes equatorial, giving a seesaw (e.g. SF₄). 3 bonds + 2 lone pairs is T-shaped; 2 bonds + 3 lone pairs is linear.")
mc("12.05", "A central atom with 6 domains (4 bonds, 2 lone pairs) has which molecular shape?",
   "Square planar", ["Seesaw", "Tetrahedral", "Square pyramidal"],
   "The two lone pairs sit opposite each other (180°), leaving a square plane of 4 atoms (e.g. XeF₄).")
mc("12.06", "Which molecule is nonpolar despite having polar bonds?",
   "CO₂", ["H₂O", "CH₂Cl₂", "NH₃"], "Linear CO₂ has two equal C=O dipoles pointing in opposite directions, so they cancel.")
mc("12.06", "Why is CH₂Cl₂ polar while CCl₄ is not?",
   "In CH₂Cl₂ the different substituents keep the bond dipoles from canceling", ["CH₂Cl₂ is not tetrahedral",
   "CCl₄ has no polar bonds", "CH₂Cl₂ has lone pairs on carbon"],
   "Both are tetrahedral. CCl₄'s four identical dipoles cancel; mixing H and Cl creates a net dipole.")
mc("12.07", "In ethanol (CH₃CH₂OH), what is the local geometry around the oxygen atom?",
   "Bent", ["Linear", "Trigonal planar", "Tetrahedral"], "O has 2 bonds and 2 lone pairs: bent, about 109°. Each carbon is tetrahedral.")
tf("12.07", "A 90° angle drawn in a 2D skeletal structure means the real 3D bond angle is 90°.", False,
   "Drawings flatten molecules; the true angle depends on the number of electron domains (e.g. ~109.5° for sp³ C).")

# ---------------- L13 ----------------
mc("13.01", "Which molecule has a net dipole moment?",
   "H₂O", ["CO₂", "BF₃", "CCl₄"], "Bent geometry prevents water's O–H dipoles from canceling. The others are symmetric.")
mc("13.01", "BF₃ has polar B–F bonds but is nonpolar because:",
   "Its trigonal-planar geometry makes the three bond dipoles cancel", ["B and F have equal electronegativity",
   "It has a lone pair on B", "It is linear"], "Three equal dipoles at 120° in a plane add to zero.")
mc("13.01", "The nitrite ion (NO₂⁻) is bent because:",
   "N has 3 electron domains, one of which is a lone pair", ["N has 2 domains", "N has 4 bonding domains", "Resonance makes it linear"],
   "Resonance gives two equivalent N–O bonds; the lone pair on N makes the ion bent (~115°).")
mc("13.02", "In valence-bond theory, the H–F bond forms from overlap of:",
   "H 1s and F 2p orbitals", ["H 1s and F 1s", "H 2p and F 2p", "H 1s and F 2s"],
   "A bond forms where two half-filled orbitals overlap with opposite-spin electrons: H 1s with F's singly occupied 2p.")
tf("13.02", "In valence-bond theory, greater orbital overlap generally means a stronger bond.", True,
   "More overlap concentrates more electron density between the nuclei, lowering the energy further.")
mc("13.03", "Why can't carbon's unhybridized 2s and 2p orbitals explain methane's four identical C–H bonds?",
   "The p orbitals are at 90° and the s orbital is different, so the bonds would not be equivalent", ["Carbon has no valence electrons",
   "Methane has only two bonds", "Hydrogen can't overlap with p orbitals"],
   "Observed: four identical bonds at 109.5°. Mixing (hybridizing) one s and three p orbitals gives four equivalent orbitals.")
mc("13.04", "How many sp³ hybrid orbitals form when one s and three p orbitals mix?",
   "4", ["3", "2", "1"], "Orbitals are conserved: 4 atomic orbitals in → 4 hybrid orbitals out.")
mc("13.04", "What is the hybridization of carbon in CH₄?",
   "sp³", ["sp²", "sp", "sp³d"], "4 electron domains → sp³, tetrahedral, 109.5°.")
mc("13.05", "What is the hybridization of nitrogen in NH₃?",
   "sp³", ["sp²", "sp", "None"], "4 domains (3 bonds, 1 lone pair) → sp³; the orbitals are tetrahedral even though the molecule is trigonal pyramidal.")
mc("13.06", "In BF₃, boron is sp² hybridized. What is left over?",
   "One empty unhybridized p orbital", ["Two unhybridized p orbitals", "One lone pair", "Nothing"],
   "s + 2p → three sp² hybrids (120°, planar); the third p orbital, perpendicular to the plane, is empty.")
mc("13.07", "What is the hybridization of Be in BeCl₂?",
   "sp", ["sp²", "sp³", "None"], "2 domains → two sp hybrids at 180° (linear), each 50% s / 50% p, with two p orbitals unhybridized.")
mc("13.07", "What is the hybridization of the central carbon in the carbonate ion, CO₃²⁻?",
   "sp²", ["sp", "sp³", "sp³d"], "C has 3 electron domains (three bonds to O, one with a π component): sp², trigonal planar.")
mc("13.08", "In the course's model, phosphorus in PCl₅ uses which hybrid orbitals?",
   "sp³d", ["sp³", "sp³d²", "sp²"], "5 domains → 5 hybrids: one s, three p, one d. Six domains (SF₆) → sp³d².")
mc("13.08", "What is the hybridization of S in SF₆?",
   "sp³d²", ["sp³d", "sp³", "d²sp"], "6 domains → sp³d², octahedral.")

# ---------------- L14 ----------------
mc("14.01", "A π bond is formed by:",
   "Side-on overlap of parallel unhybridized p orbitals", ["End-on overlap along the internuclear axis",
   "Overlap of two s orbitals", "Overlap of hybrid orbitals"],
   "σ bonds: end-on overlap along the axis. π bonds: side-by-side p overlap above and below the axis.")
mc("14.02", "A triple bond consists of:",
   "One σ bond and two π bonds", ["Three σ bonds", "Two σ bonds and one π bond", "Three π bonds"],
   "Single = 1σ; double = 1σ + 1π; triple = 1σ + 2π.")
mc("14.03", "What is the hybridization of each carbon in ethene (C₂H₄)?",
   "sp²", ["sp³", "sp", "sp³d"], "Each C has 3 domains (C=C counts once): sp² hybrids make σ bonds, and the leftover p orbitals form the π bond.")
mc("14.03", "The C–C σ bond in ethyne (C₂H₂) comes from overlap of:",
   "sp orbitals on each carbon", ["sp² orbitals", "sp³ orbitals", "Unhybridized p orbitals"],
   "Each C is sp (linear); sp–sp overlap makes the σ bond, and two pairs of p orbitals make two π bonds.")
frq("14.04", "Acetic acid has the condensed formula CH₃COOH.",
    [part_num("How many σ bonds are in the molecule?", 7, "σ bonds", tol=0),
     part_num("How many π bonds are in the molecule?", 1, "π bonds", tol=0)],
    "Bonds: 3 C–H, 1 C–C, 1 C=O, 1 C–O, 1 O–H. Every bond has one σ (7 total); only C=O has an extra π (1).")
num("14.04", "How many π bonds are in HCN?", 2, "π bonds", "C≡N is a triple bond: 1σ + 2π. The H–C bond is σ only.", tol=0, diff=1)
mc("14.05", "Why can't the two ends of a C=C double bond rotate freely?",
   "Rotation would break the side-on overlap of the π bond", ["The σ bond is too strong", "Carbon has no p orbitals", "Double bonds are ionic"],
   "π overlap requires the p orbitals to stay parallel; twisting destroys it. This is why cis/trans isomers exist.")
mc("14.05", "Which alkene can exist as cis and trans isomers?",
   "CH₃CH=CHCH₃", ["CH₂=CH₂", "CH₂=C(CH₃)₂", "CH₂=CHCH₃"],
   "Each alkene carbon must carry two different groups. In but-2-ene each carbon has H and CH₃.", diff=2)
tf("14.06", "In carbonate, the π electrons are delocalized over the C and all three O atoms.", True,
   "The parallel p orbitals on C and the three O atoms overlap, spreading the π density; Lewis resonance structures describe the same electrons.")

# ---------------- extra applied geometry/hybridization mix ----------------
mc(["12.01", "13.05"], "What are the electron-domain geometry and hybridization of S in SO₂ (with one lone pair on S)?",
   "Trigonal planar; sp²", ["Tetrahedral; sp³", "Linear; sp", "Bent; sp³"],
   "S has 3 domains (2 bonding domains + 1 lone pair) → trigonal-planar electron domains, sp², molecular shape bent.", diff=2)
