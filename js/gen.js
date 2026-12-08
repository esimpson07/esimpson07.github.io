/* CHM 129 problem generators: each returns a fresh question with new numbers.
   Answers are computed here; explanations show the worked steps. */
(function () {
  "use strict";
  const R_J = 8.314, R_L = 0.08206, KW = 1.0e-14, NA = 6.022e23;
  const AM = { H: 1.008, C: 12.01, N: 14.01, O: 16.0, Na: 22.99, Mg: 24.31, S: 32.07, Cl: 35.45, K: 39.1, Ca: 40.08, Fe: 55.85, P: 30.97 };
  const SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻" };

  const rnd = (a, b) => a + Math.random() * (b - a);
  const ri = (a, b) => Math.floor(rnd(a, b + 1));
  const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];
  const step = (a, b, s) => Math.round(rnd(a, b) / s) * s;
  const neg = (s) => s.replace(/(^|[\s(=×])-(?=\d)/g, "$1−");

  /** Significant-figure formatting with unicode × 10ⁿ for very large/small numbers. */
  function fmt(x, sf = 3) {
    if (!isFinite(x)) return String(x);
    if (x === 0) return "0";
    let e = Math.floor(Math.log10(Math.abs(x)));
    let m = x / Math.pow(10, e);
    m = Number(m.toFixed(sf - 1));
    if (Math.abs(m) >= 10) { m /= 10; e += 1; }
    if (e >= -2 && e <= 3) return neg(x.toFixed(Math.max(sf - 1 - e, 0)));
    const ex = String(e).split("").map((c) => SUP[c]).join("");
    return neg(m.toFixed(sf - 1)) + " × 10" + ex;
  }
  const dp = (x, n = 2) => neg(x.toFixed(n));
  const sub = (s) => s.replace(/(\d+)/g, (d) => d.split("").map((c) => "₀₁₂₃₄₅₆₇₈₉"[c]).join(""));

  const COMPOUNDS = [
    { f: "H₂O", m: { H: 2, O: 1 } }, { f: "CO₂", m: { C: 1, O: 2 } }, { f: "NaCl", m: { Na: 1, Cl: 1 } },
    { f: "C₆H₁₂O₆", m: { C: 6, H: 12, O: 6 } }, { f: "NH₃", m: { N: 1, H: 3 } }, { f: "CaCO₃", m: { Ca: 1, C: 1, O: 3 } },
    { f: "C₂H₅OH", m: { C: 2, H: 6, O: 1 } }, { f: "KCl", m: { K: 1, Cl: 1 } }, { f: "MgSO₄", m: { Mg: 1, S: 1, O: 4 } },
    { f: "H₂SO₄", m: { H: 2, S: 1, O: 4 } }, { f: "Fe₂O₃", m: { Fe: 2, O: 3 } }, { f: "NaHCO₃", m: { Na: 1, H: 1, C: 1, O: 3 } },
  ];
  const mm = (c) => Object.entries(c.m).reduce((s, [e, n]) => s + AM[e] * n, 0);
  const mmStr = (c) => Object.entries(c.m).map(([e, n]) => (n > 1 ? n + "(" + AM[e].toFixed(2) + ")" : AM[e].toFixed(2))).join(" + ");

  const ACIDS = [
    { n: "acetic acid", ha: "CH₃COOH", a: "CH₃COO⁻", Ka: 1.8e-5 }, { n: "formic acid", ha: "HCOOH", a: "HCOO⁻", Ka: 1.8e-4 },
    { n: "hydrofluoric acid", ha: "HF", a: "F⁻", Ka: 6.8e-4 }, { n: "propanoic acid", ha: "CH₃CH₂COOH", a: "CH₃CH₂COO⁻", Ka: 1.3e-5 },
    { n: "hypochlorous acid", ha: "HOCl", a: "OCl⁻", Ka: 3.0e-8 }, { n: "benzoic acid", ha: "C₆H₅COOH", a: "C₆H₅COO⁻", Ka: 6.3e-5 },
    { n: "lactic acid", ha: "HC₃H₅O₃", a: "C₃H₅O₃⁻", Ka: 1.4e-4 }, { n: "hydrocyanic acid", ha: "HCN", a: "CN⁻", Ka: 6.2e-10 },
  ];
  const ELEM = { 1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C", 7: "N", 8: "O", 9: "F", 10: "Ne", 11: "Na", 12: "Mg", 13: "Al", 14: "Si", 15: "P", 16: "S", 17: "Cl", 18: "Ar", 19: "K", 20: "Ca", 26: "Fe", 27: "Co", 28: "Ni", 29: "Cu", 38: "Sr", 39: "Y", 53: "I", 54: "Xe", 55: "Cs", 56: "Ba", 82: "Pb", 83: "Bi", 84: "Po", 86: "Rn", 88: "Ra", 89: "Ac", 90: "Th", 91: "Pa", 92: "U", 93: "Np", 94: "Pu" };
  const supN = (n) => String(n).split("").map((c) => SUP[c]).join("");
  const subN = (n) => String(n).split("").map((c) => "₀₁₂₃₄₅₆₇₈₉"[c]).join("");
  const nuc = (A, Z) => supN(A) + subN(Z) + (ELEM[Z] || "X");

  const num = (o) => Object.assign({ type: "num", tol: 0.02 }, o);
  const pn = (q, answer, unit, extra) => Object.assign({ type: "num", q, answer, unit, tol: 0.02 }, extra || {});
  const pm = (q, correct, wrong) => ({ type: "mc", q, choices: [correct].concat(wrong), answer: 0 });

  const G = [];
  const def = (id, title, lec, items, fn) => G.push({ id, title, lec, items, fn });

  // ---------- Unit 1–3: moles, composition, solutions, stoichiometry ----------
  def("mass-mol-particles", "Grams → moles → particles", "04", ["04.04", "03.06"], () => {
    const c = pick(COMPOUNDS), g = step(2, 120, 0.1), M = mm(c), n = g / M;
    return num({ q: `How many molecules (or formula units) are in ${dp(g, 1)} g of ${c.f}?`, answer: n * NA, unit: "particles",
      explain: `Molar mass = ${mmStr(c)} = ${dp(M)} g/mol. n = ${dp(g, 1)} / ${dp(M)} = ${fmt(n, 4)} mol. Particles = ${fmt(n, 4)} × 6.022 × 10²³ = ${fmt(n * NA)}.` });
  });
  def("percent-comp", "Mass percent of an element", "08", ["08.03"], () => {
    const c = pick(COMPOUNDS.filter((x) => Object.keys(x.m).length > 1)), els = Object.keys(c.m), e = pick(els), M = mm(c);
    const p = (AM[e] * c.m[e]) / M * 100;
    return num({ q: `What is the mass percent of ${e} in ${c.f}?`, answer: p, unit: "%", tol: 0.01,
      explain: `${c.m[e]} × ${AM[e].toFixed(2)} / ${dp(M)} × 100 = ${dp(p, 1)}%.` });
  });
  def("molarity", "Molarity from mass and volume", "16", ["16.04"], () => {
    const c = pick(COMPOUNDS.filter((x) => ["NaCl", "KCl", "C₆H₁₂O₆", "MgSO₄", "NaHCO₃"].includes(x.f)));
    const g = step(1, 40, 0.01), V = pick([100.0, 250.0, 500.0, 1000.0]), M = mm(c), n = g / M;
    return num({ q: `${dp(g)} g of ${c.f} is dissolved to make ${dp(V, 1)} mL of solution. What is the molarity?`, answer: n / (V / 1000), unit: "M",
      explain: `mol = ${dp(g)} / ${dp(M)} = ${fmt(n, 4)} mol. M = ${fmt(n, 4)} / ${dp(V / 1000, 4)} L = ${fmt(n / (V / 1000))} M.` });
  });
  def("dilution", "Dilution M₁V₁ = M₂V₂", "16", ["16.05"], () => {
    const M1 = step(1, 12, 0.1), V1 = step(5, 50, 0.5), V2 = step(V1 * 2, V1 * 20, 5);
    return num({ q: `${dp(V1, 1)} mL of ${dp(M1, 1)} M stock is diluted to ${dp(V2, 1)} mL. What is the new concentration?`, answer: (M1 * V1) / V2, unit: "M",
      explain: `M₂ = M₁V₁/V₂ = (${dp(M1, 1)})(${dp(V1, 1)}) / ${dp(V2, 1)} = ${fmt((M1 * V1) / V2)} M.` });
  });
  def("ideal-gas", "Ideal gas: moles from P, V, T", "16", ["16.05", "08.05"], () => {
    const P = step(0.5, 3, 0.01), V = step(0.5, 20, 0.01), tC = ri(0, 60), T = tC + 273.15, n = (P * V) / (R_L * T);
    return num({ q: `How many moles of gas occupy ${dp(V)} L at ${dp(P)} atm and ${tC} °C? (R = 0.08206 L·atm/mol·K)`, answer: n, unit: "mol",
      explain: `T = ${tC} + 273.15 = ${dp(T)} K. n = PV/RT = (${dp(P)})(${dp(V)}) / (0.08206 × ${dp(T)}) = ${fmt(n)} mol.` });
  });
  const RXNS = [
    { eq: "2H₂ + O₂ → 2H₂O", A: ["H₂", 2, { H: 2 }], B: ["O₂", 1, { O: 2 }], P: ["H₂O", 2, { H: 2, O: 1 }] },
    { eq: "N₂ + 3H₂ → 2NH₃", A: ["N₂", 1, { N: 2 }], B: ["H₂", 3, { H: 2 }], P: ["NH₃", 2, { N: 1, H: 3 }] },
    { eq: "CH₄ + 2O₂ → CO₂ + 2H₂O", A: ["CH₄", 1, { C: 1, H: 4 }], B: ["O₂", 2, { O: 2 }], P: ["CO₂", 1, { C: 1, O: 2 }] },
    { eq: "2Mg + O₂ → 2MgO", A: ["Mg", 2, { Mg: 1 }], B: ["O₂", 1, { O: 2 }], P: ["MgO", 2, { Mg: 1, O: 1 }] },
    { eq: "4Fe + 3O₂ → 2Fe₂O₃", A: ["Fe", 4, { Fe: 1 }], B: ["O₂", 3, { O: 2 }], P: ["Fe₂O₃", 2, { Fe: 2, O: 3 }] },
  ];
  const fm = (m) => Object.entries(m).reduce((s, [e, n]) => s + AM[e] * n, 0);
  def("limiting", "Limiting reactant and product mass", "18", ["18.07", "19.02"], () => {
    const r = pick(RXNS), gA = step(5, 60, 0.1), gB = step(5, 60, 0.1);
    const MA = fm(r.A[2]), MB = fm(r.B[2]), MP = fm(r.P[2]);
    const pA = (gA / MA) * (r.P[1] / r.A[1]), pB = (gB / MB) * (r.P[1] / r.B[1]);
    const lim = pA <= pB ? r.A[0] : r.B[0], other = pA <= pB ? r.B[0] : r.A[0], molP = Math.min(pA, pB);
    return { type: "frq", q: `${dp(gA, 1)} g ${r.A[0]} reacts with ${dp(gB, 1)} g ${r.B[0]}: ${r.eq}.`,
      parts: [pm("Which reactant is limiting?", lim, [other, "Neither (exact ratio)"]), pn(`Theoretical yield of ${r.P[0]} (g)?`, molP * MP, "g")],
      explain: `From ${r.A[0]}: ${fmt(gA / MA, 4)} mol × (${r.P[1]}/${r.A[1]}) = ${fmt(pA, 4)} mol ${r.P[0]}. From ${r.B[0]}: ${fmt(gB / MB, 4)} mol × (${r.P[1]}/${r.B[1]}) = ${fmt(pB, 4)} mol ${r.P[0]}. The smaller amount comes from ${lim}, so it is limiting. Mass = ${fmt(molP, 4)} × ${dp(MP)} = ${fmt(molP * MP)} g.` };
  });
  def("percent-yield", "Percent yield", "19", ["19.03"], () => {
    const th = step(10, 80, 0.1), act = th * rnd(0.55, 0.97);
    return num({ q: `A reaction's theoretical yield is ${dp(th, 1)} g. You isolate ${dp(act, 1)} g of product. What is the percent yield?`, answer: (Number(act.toFixed(1)) / th) * 100, unit: "%", tol: 0.01,
      explain: `% yield = actual/theoretical × 100 = ${dp(act, 1)} / ${dp(th, 1)} × 100 = ${dp((Number(act.toFixed(1)) / th) * 100, 1)}%.` });
  });

  // ---------- Unit 4: kinetics ----------
  def("species-rate", "Converting species rates", "21", ["21.01", "20.03"], () => {
    const r = pick([
      { eq: "2N₂O₅ → 4NO₂ + O₂", sp: [["N₂O₅", 2, -1], ["NO₂", 4, 1], ["O₂", 1, 1]] },
      { eq: "2H₂ + O₂ → 2H₂O", sp: [["H₂", 2, -1], ["O₂", 1, -1], ["H₂O", 2, 1]] },
      { eq: "N₂ + 3H₂ → 2NH₃", sp: [["N₂", 1, -1], ["H₂", 3, -1], ["NH₃", 2, 1]] },
      { eq: "CH₄ + 2O₂ → CO₂ + 2H₂O", sp: [["CH₄", 1, -1], ["O₂", 2, -1], ["CO₂", 1, 1], ["H₂O", 2, 1]] },
    ]);
    const i = ri(0, r.sp.length - 1); let j = ri(0, r.sp.length - 1); while (j === i) j = ri(0, r.sp.length - 1);
    const a = r.sp[i], b = r.sp[j], v = step(0.01, 0.5, 0.001), ans = (v / a[1]) * b[1];
    const verb = (s) => (s[2] < 0 ? "disappears" : "appears"), verbQ = (s) => (s[2] < 0 ? "disappearance" : "appearance");
    return num({ q: `For ${r.eq}, ${a[0]} ${verb(a)} at ${fmt(v)} M/s. What is the rate of ${verbQ(b)} of ${b[0]}?`, answer: ans, unit: "M/s",
      explain: `Reaction rate = (${fmt(v)})/${a[1]} = ${fmt(v / a[1])} M/s. Multiply by ${b[0]}'s coefficient (${b[1]}): ${fmt(ans)} M/s.` });
  });
  def("initial-rates", "Order and k from initial rates", "21", ["21.06", "20.06"], () => {
    const m = ri(0, 2), n = ri(1, 2), k = step(0.1, 5, 0.1), A1 = step(0.05, 0.2, 0.01), B1 = step(0.05, 0.2, 0.01);
    const fa = pick([2, 3]), fb = pick([2, 3]);
    const r = (A, B) => k * Math.pow(A, m) * Math.pow(B, n);
    const units = (o) => (o === 1 ? "s⁻¹" : o === 0 ? "M s⁻¹" : "M" + supN(1 - o) + " s⁻¹");
    return { type: "frq", q: `For A + B → products: Run 1 [A] = ${dp(A1)} M, [B] = ${dp(B1)} M, rate = ${fmt(r(A1, B1))} M/s. Run 2 [A] = ${dp(A1 * fa)} M, [B] = ${dp(B1)} M, rate = ${fmt(r(A1 * fa, B1))} M/s. Run 3 [A] = ${dp(A1)} M, [B] = ${dp(B1 * fb)} M, rate = ${fmt(r(A1, B1 * fb))} M/s.`,
      parts: [pn("Order in A?", m, "", { tol: 0, abs_tol: 0.01 }), pn("Order in B?", n, "", { tol: 0, abs_tol: 0.01 }), pn(`k (in ${units(m + n)})?`, k, units(m + n), { tol: 0.03 })],
      explain: `Runs 1→2: [A] ×${fa}, rate ×${fmt(Math.pow(fa, m))} → order ${m} in A. Runs 1→3: [B] ×${fb}, rate ×${fmt(Math.pow(fb, n))} → order ${n} in B. k = rate₁ / ([A]^${m}[B]^${n}) = ${fmt(k)} ${units(m + n)}.` };
  });
  def("first-order", "First-order: time or amount remaining", "21", ["21.09", "22.07"], () => {
    const k = step(0.005, 0.2, 0.001), A0 = step(0.2, 2, 0.01);
    if (Math.random() < 0.5) {
      const t = step(5, 120, 1), A = A0 * Math.exp(-k * t);
      return num({ q: `A first-order reaction has k = ${fmt(k)} min⁻¹. If [A]₀ = ${dp(A0)} M, what is [A] after ${t} min?`, answer: A, unit: "M",
        explain: `[A] = [A]₀e^(−kt) = ${dp(A0)} × e^(−${fmt(k)} × ${t}) = ${fmt(A)} M.` });
    }
    const frac = pick([0.5, 0.25, 0.1, 0.2, 0.75]), t = Math.log(1 / frac) / k;
    return num({ q: `A first-order reaction has k = ${fmt(k)} min⁻¹. How long until ${Math.round(frac * 100)}% of the reactant remains?`, answer: t, unit: "min",
      explain: `ln([A]₀/[A]) = kt → t = ln(1/${frac}) / ${fmt(k)} = ${fmt(Math.log(1 / frac), 4)} / ${fmt(k)} = ${fmt(t)} min.` });
  });
  def("second-order", "Second-order integrated law", "21", ["21.09"], () => {
    const k = step(0.05, 2, 0.01), A0 = step(0.1, 1, 0.01), t = step(5, 100, 1), A = 1 / (1 / A0 + k * t);
    return num({ q: `A second-order reaction (rate = k[A]²) has k = ${dp(k)} M⁻¹ s⁻¹ and [A]₀ = ${dp(A0)} M. What is [A] after ${t} s?`, answer: A, unit: "M",
      explain: `1/[A] = 1/[A]₀ + kt = ${fmt(1 / A0, 4)} + ${fmt(k * t, 4)} = ${fmt(1 / A0 + k * t, 4)} M⁻¹ → [A] = ${fmt(A)} M.` });
  });
  def("half-life", "Half-life (zero, first, second order)", "22", ["22.05"], () => {
    const ord = ri(0, 2), A0 = step(0.1, 1.5, 0.01);
    if (ord === 1) { const k = step(0.001, 0.3, 0.001); return num({ q: `A first-order reaction has k = ${fmt(k)} s⁻¹. What is its half-life?`, answer: Math.LN2 / k, unit: "s", explain: `t½ = ln 2/k = 0.6931 / ${fmt(k)} = ${fmt(Math.LN2 / k)} s.` }); }
    if (ord === 0) { const k = step(0.001, 0.05, 0.001); return num({ q: `A zero-order reaction has k = ${fmt(k)} M/s and [A]₀ = ${dp(A0)} M. What is the half-life?`, answer: A0 / (2 * k), unit: "s", explain: `t½ = [A]₀/(2k) = ${dp(A0)} / (2 × ${fmt(k)}) = ${fmt(A0 / (2 * k))} s.` }); }
    const k = step(0.05, 2, 0.01); return num({ q: `A second-order reaction has k = ${dp(k)} M⁻¹ s⁻¹ and [A]₀ = ${dp(A0)} M. What is the first half-life?`, answer: 1 / (k * A0), unit: "s", explain: `t½ = 1/(k[A]₀) = 1/(${dp(k)} × ${dp(A0)}) = ${fmt(1 / (k * A0))} s.` });
  });
  def("radioactive", "Radioactive decay (mass remaining)", "22", ["22.07", "23.01"], () => {
    const iso = pick([["I-131", 8.02, "days"], ["P-32", 14.3, "days"], ["Tc-99m", 6.01, "hours"], ["Co-60", 5.27, "years"], ["C-14", 5730, "years"], ["Na-24", 15.0, "hours"]]);
    const m0 = step(5, 200, 0.1), t = Number((iso[1] * rnd(0.3, 4.5)).toPrecision(3)), m = m0 * Math.pow(0.5, t / iso[1]);
    return num({ q: `${iso[0]} has a half-life of ${iso[1]} ${iso[2]}. How many mg of a ${dp(m0, 1)} mg sample remain after ${t} ${iso[2]}?`, answer: m, unit: "mg",
      explain: `k = ln 2 / ${iso[1]} = ${fmt(Math.LN2 / iso[1])} ${iso[2]}⁻¹. m = ${dp(m0, 1)} × e^(−kt) = ${dp(m0, 1)} × (½)^(${t}/${iso[1]}) = ${fmt(m)} mg.` });
  });
  def("arrhenius", "Activation energy from two rate constants", "23", ["23.03"], () => {
    const T1 = ri(280, 330), T2 = T1 + ri(10, 40), Ea = step(30, 120, 0.1) * 1000, k1 = step(0.001, 0.5, 0.001);
    const k2 = k1 * Math.exp((Ea / R_J) * (1 / T1 - 1 / T2));
    const k2r = Number(k2.toPrecision(3));
    const EaR = (R_J * Math.log(k2r / k1)) / (1 / T1 - 1 / T2);
    return num({ q: `k = ${fmt(k1)} s⁻¹ at ${T1} K and ${fmt(k2r)} s⁻¹ at ${T2} K. What is Eₐ (kJ/mol)?`, answer: EaR / 1000, unit: "kJ/mol",
      explain: `Eₐ = R ln(k₂/k₁) / (1/T₁ − 1/T₂) = 8.314 × ln(${fmt(k2r / k1, 4)}) / (${fmt(1 / T1 - 1 / T2, 4)}) = ${fmt(EaR, 4)} J/mol = ${fmt(EaR / 1000)} kJ/mol.` });
  });
  def("michaelis", "Michaelis–Menten velocity", "25", ["25.06", "25.07"], () => {
    const Vm = step(0.5, 10, 0.1), Km = step(0.5, 20, 0.1), S = step(0.2, 50, 0.1), v = (Vm * S) / (Km + S);
    return num({ q: `An enzyme has Vmax = ${dp(Vm, 1)} mM/min and Km = ${dp(Km, 1)} mM. What is v₀ when [S] = ${dp(S, 1)} mM?`, answer: v, unit: "mM/min",
      explain: `v₀ = Vmax[S]/(Km + [S]) = ${dp(Vm, 1)} × ${dp(S, 1)} / (${dp(Km, 1)} + ${dp(S, 1)}) = ${fmt(v)} mM/min (${fmt((100 * v) / Vm)}% of Vmax).` });
  });
  def("lineweaver", "Lineweaver–Burk intercepts", "25", ["25.08"], () => {
    const Vm = step(0.5, 10, 0.1), Km = step(0.5, 20, 0.1), y = 1 / Vm, x = -1 / Km;
    return { type: "frq", q: `A Lineweaver–Burk plot (1/v₀ vs 1/[S]) has y-intercept ${fmt(y)} min/mM and x-intercept ${fmt(x)} mM⁻¹.`,
      parts: [pn("Vmax (mM/min)?", Vm, "mM/min"), pn("Km (mM)?", Km, "mM"), pn("Slope (min)?", Km / Vm, "min")],
      explain: `Vmax = 1/y-intercept = ${fmt(Vm)} mM/min. Km = −1/x-intercept = ${fmt(Km)} mM. Slope = Km/Vmax = ${fmt(Km / Vm)} min.` };
  });

  // ---------- Unit 5: nuclear + equilibrium ----------
  def("nuclear", "Nuclear decay: find the daughter", "27", ["27.05", "27.06"], () => {
    const opts = [
      ["α", 238, 92], ["α", 232, 90], ["α", 226, 88], ["α", 210, 84], ["α", 222, 86], ["α", 239, 94],
      ["β⁻", 24, 11], ["β⁻", 14, 6], ["β⁻", 32, 15], ["β⁻", 131, 53], ["β⁻", 60, 27], ["β⁻", 90, 38],
      ["β⁺", 13, 7], ["β⁺", 11, 6], ["β⁺", 18, 9], ["β⁺", 15, 8], ["electron capture", 7, 4], ["electron capture", 55, 26],
    ];
    const [mode, A, Z] = pick(opts);
    const [dA, dZ] = mode === "α" ? [A - 4, Z - 2] : mode === "β⁻" ? [A, Z + 1] : [A, Z - 1];
    const rule = mode === "α" ? "α removes ⁴₂He: A − 4, Z − 2" : mode === "β⁻" ? "β⁻ turns n → p: A unchanged, Z + 1" : `${mode} turns p → n: A unchanged, Z − 1`;
    return { type: "frq", q: `${nuc(A, Z)} undergoes ${mode} decay. Identify the daughter nuclide.`,
      parts: [pn("Mass number A of the daughter?", dA, "", { tol: 0, abs_tol: 0.01 }), pn("Atomic number Z of the daughter?", dZ, "", { tol: 0, abs_tol: 0.01 })],
      explain: `${rule}. Daughter: ${nuc(dA, dZ)}${ELEM[dZ] ? " (" + ELEM[dZ] + ")" : ""}.` };
  });
  def("kc", "Kc from equilibrium concentrations", "28", ["28.02"], () => {
    const r = pick([
      { eq: "N₂(g) + 3H₂(g) ⇌ 2NH₃(g)", R: [["N₂", 1], ["H₂", 3]], P: [["NH₃", 2]] },
      { eq: "H₂(g) + I₂(g) ⇌ 2HI(g)", R: [["H₂", 1], ["I₂", 1]], P: [["HI", 2]] },
      { eq: "2SO₂(g) + O₂(g) ⇌ 2SO₃(g)", R: [["SO₂", 2], ["O₂", 1]], P: [["SO₃", 2]] },
      { eq: "PCl₅(g) ⇌ PCl₃(g) + Cl₂(g)", R: [["PCl₅", 1]], P: [["PCl₃", 1], ["Cl₂", 1]] },
      { eq: "2NO₂(g) ⇌ N₂O₄(g)", R: [["NO₂", 2]], P: [["N₂O₄", 1]] },
    ]);
    const c = {}; [...r.R, ...r.P].forEach(([s]) => (c[s] = step(0.02, 1.5, 0.01)));
    const prod = (L) => L.reduce((t, [s, n]) => t * Math.pow(c[s], n), 1);
    const K = prod(r.P) / prod(r.R);
    const term = (L) => L.map(([s, n]) => `(${dp(c[s])})${n > 1 ? supN(n) : ""}`).join("");
    return num({ q: `For ${r.eq}, the equilibrium concentrations are ${[...r.R, ...r.P].map(([s]) => `[${s}] = ${dp(c[s])} M`).join(", ")}. Calculate Kc.`, answer: K, unit: "",
      explain: `Kc = products/reactants, each raised to its coefficient = ${term(r.P)} / ${term(r.R)} = ${fmt(K)}.` });
  });
  def("kp", "Kp from Kc", "28", ["28.03"], () => {
    const r = pick([["N₂(g) + 3H₂(g) ⇌ 2NH₃(g)", -2], ["2SO₂(g) + O₂(g) ⇌ 2SO₃(g)", -1], ["PCl₅(g) ⇌ PCl₃(g) + Cl₂(g)", 1], ["N₂O₄(g) ⇌ 2NO₂(g)", 1], ["CaCO₃(s) ⇌ CaO(s) + CO₂(g)", 1]]);
    const Kc = Number(rnd(0.01, 50).toPrecision(2)), T = ri(300, 900);
    const Kp = Kc * Math.pow(R_L * T, r[1]);
    return num({ q: `For ${r[0]}, Kc = ${fmt(Kc, 2)} at ${T} K. Calculate Kp (R = 0.08206).`, answer: Kp, unit: "",
      explain: `Δn(gas) = ${r[1]}. Kp = Kc(RT)^Δn = ${fmt(Kc, 2)} × (0.08206 × ${T})^${r[1]} = ${fmt(Kp)}.` });
  });
  def("q-vs-k", "Q versus K: which direction?", "28", ["28.08"], () => {
    const K = Number(rnd(0.5, 50).toPrecision(2)), A = step(0.05, 1, 0.01), B = step(0.05, 1, 0.01), C = step(0.05, 1.5, 0.01);
    const Q = (C * C) / (A * B);
    if (Math.abs(Math.log(Q / K)) < 0.05) return G.find((g) => g.id === "q-vs-k").fn();
    const fwd = Q < K;
    return { type: "frq", q: `For A(g) + B(g) ⇌ 2C(g), K = ${K}. A mixture contains [A] = ${dp(A)} M, [B] = ${dp(B)} M, [C] = ${dp(C)} M.`,
      parts: [pn("Q?", Q, ""), pm("Which way does the reaction shift?", fwd ? "Forward (toward C)" : "Reverse (toward A and B)", [fwd ? "Reverse (toward A and B)" : "Forward (toward C)", "No shift"])],
      explain: `Q = [C]²/([A][B]) = (${dp(C)})² / (${dp(A)} × ${dp(B)}) = ${fmt(Q)}. Q ${fwd ? "<" : ">"} K, so the reaction shifts ${fwd ? "forward" : "in reverse"}.` };
  });
  def("ice-sqrt", "ICE table (perfect-square case)", "30", ["30.03", "29.08"], () => {
    const K = Number(rnd(4, 100).toPrecision(2)), c0 = step(0.1, 1, 0.01), s = Math.sqrt(K), x = (s * c0) / (2 + s);
    return { type: "frq", q: `H₂(g) + I₂(g) ⇌ 2HI(g), Kc = ${K}. Initially [H₂] = [I₂] = ${dp(c0)} M and [HI] = 0.`,
      parts: [pn("Equilibrium [HI]?", 2 * x, "M"), pn("Equilibrium [H₂]?", c0 - x, "M")],
      explain: `(2x)²/(${dp(c0)} − x)² = ${K} → square root: 2x/(${dp(c0)} − x) = ${fmt(s, 4)} → x = ${fmt(s, 4)} × ${dp(c0)} / (2 + ${fmt(s, 4)}) = ${fmt(x, 4)} M. [HI] = 2x = ${fmt(2 * x)} M; [H₂] = ${fmt(c0 - x)} M.` };
  });

  // ---------- Unit 6: acids, bases, buffers ----------
  def("ph-strong", "pH of a strong acid or base", "31", ["31.02", "30.07"], () => {
    const c = Number(Math.pow(10, -rnd(1, 4)).toPrecision(2));
    if (Math.random() < 0.5) {
      const a = pick(["HCl", "HNO₃", "HBr", "HClO₄"]);
      return num({ q: `What is the pH of ${fmt(c, 2)} M ${a}?`, answer: -Math.log10(c), unit: "", tol: 0, abs_tol: 0.02,
        explain: `Strong acid: [H₃O⁺] = ${fmt(c, 2)} M. pH = −log(${fmt(c, 2)}) = ${dp(-Math.log10(c))}.` });
    }
    const b = pick([["NaOH", 1], ["KOH", 1], ["Ba(OH)₂", 2], ["Ca(OH)₂", 2]]), oh = c * b[1], ph = 14 + Math.log10(oh);
    return num({ q: `What is the pH of ${fmt(c, 2)} M ${b[0]} at 25 °C?`, answer: ph, unit: "", tol: 0, abs_tol: 0.02,
      explain: `[OH⁻] = ${b[1]} × ${fmt(c, 2)} = ${fmt(oh, 2)} M. pOH = ${dp(-Math.log10(oh))}; pH = 14.00 − pOH = ${dp(ph)}.` });
  });
  def("ph-weak", "pH of a weak acid", "33", ["33.05", "33.07"], () => {
    const a = pick(ACIDS), C = step(0.01, 1.5, 0.01), x = (-a.Ka + Math.sqrt(a.Ka * a.Ka + 4 * a.Ka * C)) / 2, approx = Math.sqrt(a.Ka * C);
    const pct = (100 * approx) / C;
    const xu = pct < 5 ? approx : x;
    return num({ q: `What is the pH of ${dp(C)} M ${a.n} (${a.ha}, Ka = ${fmt(a.Ka, 2)})?`, answer: -Math.log10(xu), unit: "", tol: 0, abs_tol: 0.03,
      explain: `Ka = x²/(${dp(C)} − x). Approximation: x ≈ √(KaC₀) = ${fmt(approx)} M, which is ${dp(pct, 1)}% of C₀${pct < 5 ? " (under 5%, so the approximation holds)" : ". That's over 5%, so solve the quadratic instead: x = " + fmt(x) + " M"}. pH = −log(${fmt(xu)}) = ${dp(-Math.log10(xu))}.` });
  });
  def("ka-from-ph", "Ka from measured pH", "33", ["33.06", "34.01"], () => {
    const a = pick(ACIDS.filter((z) => z.Ka > 1e-6)), C = step(0.02, 1, 0.01), x0 = (-a.Ka + Math.sqrt(a.Ka * a.Ka + 4 * a.Ka * C)) / 2;
    const pH = Number((-Math.log10(x0)).toFixed(2)), x = Math.pow(10, -pH), Ka = (x * x) / (C - x);
    return num({ q: `A ${dp(C)} M solution of a weak acid HA has pH ${pH.toFixed(2)}. What is Ka?`, answer: Ka, unit: "", tol: 0.03,
      explain: `x = [H₃O⁺] = 10^(−${pH.toFixed(2)}) = ${fmt(x)} M. Ka = x²/(C₀ − x) = (${fmt(x)})² / (${dp(C)} − ${fmt(x)}) = ${fmt(Ka)}. Percent dissociation = ${dp((100 * x) / C, 1)}%.` });
  });
  def("kb-from-ka", "Kb from Ka (conjugate pair)", "32", ["32.04"], () => {
    const a = pick(ACIDS);
    return num({ q: `${a.ha} has Ka = ${fmt(a.Ka, 2)}. What is Kb of ${a.a} at 25 °C?`, answer: KW / a.Ka, unit: "",
      explain: `KaKb = Kw → Kb = 1.0 × 10⁻¹⁴ / ${fmt(a.Ka, 2)} = ${fmt(KW / a.Ka, 2)}.` });
  });
  def("buffer-ph", "Buffer pH (Henderson–Hasselbalch)", "35", ["35.01", "35.04"], () => {
    const a = pick(ACIDS.filter((z) => z.Ka > 1e-9)), ha = step(0.05, 1, 0.01), A = step(0.05, 1, 0.01), pKa = -Math.log10(a.Ka), ph = pKa + Math.log10(A / ha);
    return num({ q: `A buffer contains ${dp(ha)} M ${a.ha} and ${dp(A)} M ${a.a} (Ka = ${fmt(a.Ka, 2)}). What is its pH?`, answer: ph, unit: "", tol: 0, abs_tol: 0.02,
      explain: `pKa = ${dp(pKa)}. pH = pKa + log([A⁻]/[HA]) = ${dp(pKa)} + log(${dp(A)}/${dp(ha)}) = ${dp(ph)}.` });
  });
  def("buffer-add", "Buffer after adding HCl or NaOH", "35", ["35.07", "35.08"], () => {
    const a = pick(ACIDS.filter((z) => z.Ka > 1e-9 && z.Ka < 1e-3)), pKa = -Math.log10(a.Ka);
    const nHA = step(0.05, 0.3, 0.005), nA = step(0.05, 0.3, 0.005), add = step(0.005, Math.min(nHA, nA) * 0.6, 0.001), acid = Math.random() < 0.5;
    const HA2 = acid ? nHA + add : nHA - add, A2 = acid ? nA - add : nA + add, ph = pKa + Math.log10(A2 / HA2);
    return num({ q: `A 1.00 L buffer contains ${fmt(nHA)} mol ${a.ha} and ${fmt(nA)} mol ${a.a} (pKa = ${dp(pKa)}). What is the pH after adding ${fmt(add)} mol ${acid ? "HCl" : "NaOH"}?`, answer: ph, unit: "", tol: 0, abs_tol: 0.02,
      explain: `${acid ? "H₃O⁺ reacts with " + a.a + ": A⁻ → " + fmt(A2) + " mol, HA → " + fmt(HA2) + " mol" : "OH⁻ reacts with " + a.ha + ": HA → " + fmt(HA2) + " mol, A⁻ → " + fmt(A2) + " mol"}. pH = ${dp(pKa)} + log(${fmt(A2)}/${fmt(HA2)}) = ${dp(ph)}.` });
  });
  def("titration-std", "Titration: unknown concentration", "31", ["31.05"], () => {
    const Ma = step(0.05, 0.5, 0.0001), Va = pick([10.0, 20.0, 25.0, 50.0]), Mb = step(0.05, 0.5, 0.0001), Vb = (Ma * Va) / Mb;
    if (Vb < 5 || Vb > 50) return G.find((g) => g.id === "titration-std").fn();
    return num({ q: `${dp(Va, 2)} mL of ${dp(Ma, 4)} M HCl requires ${dp(Vb, 2)} mL of NaOH to reach equivalence. What is [NaOH]?`, answer: (Ma * Va) / Number(Vb.toFixed(2)), unit: "M", tol: 0.005,
      explain: `mol HCl = ${dp(Ma, 4)} × ${dp(Va / 1000, 5)} L = ${fmt((Ma * Va) / 1000, 4)} mol = mol NaOH (1:1). [NaOH] = ${fmt((Ma * Va) / 1000, 4)} / ${dp(Vb / 1000, 5)} L = ${fmt((Ma * Va) / Number(Vb.toFixed(2)), 4)} M.` });
  });

  // ---------- Unit 7: thermodynamics ----------
  def("first-law", "ΔE = q + w", "36", ["36.04"], () => {
    const q = ri(-500, 500), w = ri(-300, 300);
    const qd = q >= 0 ? `absorbs ${q} J of heat` : `releases ${-q} J of heat`, wd = w >= 0 ? `has ${w} J of work done on it` : `does ${-w} J of work on the surroundings`;
    return num({ q: `A system ${qd} and ${wd}. What is ΔE?`, answer: q + w, unit: "J", tol: 0, abs_tol: 0.5,
      explain: `ΔE = q + w = (${q >= 0 ? "+" : ""}${neg(String(q))}) + (${w >= 0 ? "+" : ""}${neg(String(w))}) = ${neg(String(q + w))} J. Heat absorbed and work done ON the system are positive.` });
  });
  def("rxn-heat", "Heat from a thermochemical equation", "36", ["36.07"], () => {
    const r = pick([
      ["CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l)", -890.3, "CH₄", { C: 1, H: 4 }, 1],
      ["C₆H₁₂O₆(s) + 6O₂(g) → 6CO₂(g) + 6H₂O(l)", -2803, "C₆H₁₂O₆", { C: 6, H: 12, O: 6 }, 1],
      ["2H₂(g) + O₂(g) → 2H₂O(l)", -571.6, "H₂", { H: 2 }, 2],
      ["N₂(g) + 3H₂(g) → 2NH₃(g)", -92.2, "N₂", { N: 2 }, 1],
      ["CaCO₃(s) → CaO(s) + CO₂(g)", 178.3, "CaCO₃", { Ca: 1, C: 1, O: 3 }, 1],
    ]);
    const g = step(1, 100, 0.1), M = fm(r[3]), n = g / M, q = (n / r[4]) * r[1];
    return num({ q: `${r[0]}, ΔH = ${neg(String(r[1]))} kJ. What is the heat (kJ, with sign) for ${dp(g, 1)} g of ${r[2]}?`, answer: q, unit: "kJ",
      explain: `mol ${r[2]} = ${dp(g, 1)} / ${dp(M)} = ${fmt(n, 4)}. ΔH is per ${r[4]} mol ${r[2]}: q = ${fmt(n, 4)} × (${neg(String(r[1]))} / ${r[4]}) = ${fmt(q)} kJ.` });
  });
  def("gibbs", "ΔG = ΔH − TΔS", "38", ["38.04", "39.01"], () => {
    const dH = step(-200, 200, 0.1), dS = step(-300, 300, 0.1), T = ri(250, 1200), dG = dH - (T * dS) / 1000;
    return { type: "frq", q: `A reaction has ΔH° = ${dp(dH, 1)} kJ and ΔS° = ${dp(dS, 1)} J/K. Consider T = ${T} K.`,
      parts: [pn("ΔG° at this temperature (kJ)?", dG, "kJ", { tol: 0.02, abs_tol: 0.3 }), pm("Is it spontaneous at this T?", dG < 0 ? "Yes" : "No", [dG < 0 ? "No" : "Yes", "Only at equilibrium"])],
      explain: `ΔG° = ΔH° − TΔS° = ${dp(dH, 1)} − ${T}(${fmt(dS / 1000, 4)}) = ${fmt(dG)} kJ. Convert ΔS to kJ/K first.` };
  });
  def("crossover", "Crossover temperature T = ΔH/ΔS", "38", ["38.06", "39.02"], () => {
    const sign = pick([1, -1]), dH = sign * step(10, 250, 0.1), dS = sign * step(20, 300, 0.1), T = (dH * 1000) / dS;
    return { type: "frq", q: `A reaction has ΔH° = ${dp(dH, 1)} kJ and ΔS° = ${dp(dS, 1)} J/K.`,
      parts: [pn("Crossover temperature (K)?", T, "K"), pm("It is spontaneous…", sign > 0 ? "Above the crossover T" : "Below the crossover T", [sign > 0 ? "Below the crossover T" : "Above the crossover T", "At all temperatures"])],
      explain: `T = ΔH/ΔS = ${fmt(dH * 1000, 4)} J / ${dp(dS, 1)} J/K = ${fmt(T)} K. ${sign > 0 ? "Both positive: the −TΔS term wins at high T." : "Both negative: ΔH wins at low T."}` };
  });
  def("k-from-dg", "K from ΔG° (and back)", "39", ["39.08"], () => {
    const dG = step(-40, 40, 0.1), T = pick([298, 310, 350, 400]), K = Math.exp((-dG * 1000) / (R_J * T));
    return num({ q: `ΔG° = ${dp(dG, 1)} kJ/mol at ${T} K. What is K?`, answer: K, unit: "", tol: 0.03,
      explain: `K = exp(−ΔG°/RT) = exp(${fmt((-dG * 1000) / (R_J * T), 4)}) = ${fmt(K)}. ${dG < 0 ? "ΔG° < 0 → K > 1." : "ΔG° > 0 → K < 1."}` });
  });
  def("dg-nonstd", "ΔG = ΔG° + RT ln Q", "39", ["39.07", "39.09"], () => {
    const atp = step(1, 8, 0.1), adp = step(0.1, 3, 0.05), pi = step(0.5, 10, 0.1), T = 310.15, Q = (adp * pi * 1e-3) / atp, dG = -30.5 + (R_J * T * Math.log(Q)) / 1000;
    return num({ q: `At 37 °C, [ATP] = ${dp(atp, 1)} mM, [ADP] = ${dp(adp)} mM and [Pi] = ${dp(pi, 1)} mM. ΔG°′ = −30.5 kJ/mol for ATP → ADP + Pi. What is ΔG?`, answer: dG, unit: "kJ/mol", tol: 0.02,
      explain: `Q = [ADP][Pi]/[ATP] in M = (${fmt(adp / 1000)})(${fmt(pi / 1000)}) / (${fmt(atp / 1000)}) = ${fmt(Q)}. RT ln Q = 8.314 × 310.15 × ln(${fmt(Q)}) = ${fmt((R_J * T * Math.log(Q)) / 1000)} kJ. ΔG = −30.5 + (${fmt((R_J * T * Math.log(Q)) / 1000)}) = ${fmt(dG)} kJ/mol.` });
  });

  /** Build one generated question with metadata. */
  function make(id) {
    const g = G.find((x) => x.id === id);
    const q = g.fn();
    q.id = "G:" + g.id;
    q.gen = g.id;
    q.lec = g.lec;
    q.items = g.items;
    q.diff = 2;
    q.title = g.title;
    q.q = neg(q.q);
    q.explain = neg(q.explain);
    return q;
  }

  window.CHEMGEN = { list: G.map(({ id, title, lec, items }) => ({ id, title, lec, items })), make, fmt };
})();
