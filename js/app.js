/* CHM 129 Study Lab — single-page app (no build step). */
(function () {
  "use strict";
  const GEN = window.CHEMGEN, FORM = window.CHEMFORMULAS;
  const KEY = "chm129-study-v1";
  const DAY = 86400000;
  const BOXES = [0, 1, 3, 7, 14]; // review intervals (days) by Leitner box
  const UNITS = [
    ["Atoms & electrons", 1, 7], ["Bonding & structure", 8, 14], ["IMFs, solutions & stoichiometry", 15, 20],
    ["Kinetics & enzymes", 21, 26], ["Nuclear & equilibrium", 27, 30], ["Acids, bases & buffers", 31, 35],
    ["Thermodynamics", 36, 39], ["Catalog extras (uncertain)", 40, 40],
  ];
  const PRESETS = [
    { id: "final", name: "Cumulative final", desc: "Every lecture, 1–39 plus catalog extras", from: 1, to: 40, a: 25, b: 10, min: 120 },
    { id: "u1", name: "Atoms & bonding", desc: "Lectures 1–14", from: 1, to: 14, a: 25, b: 10, min: 90 },
    { id: "u2", name: "Solutions, stoichiometry & kinetics", desc: "Lectures 15–26", from: 15, to: 26, a: 25, b: 10, min: 90 },
    { id: "u3", name: "Equilibrium, acids & bases", desc: "Lectures 27–35", from: 27, to: 35, a: 25, b: 10, min: 90 },
    { id: "u4", name: "Thermodynamics", desc: "Lectures 36–39", from: 36, to: 39, a: 20, b: 8, min: 60 },
    { id: "custom", name: "Custom", desc: "Pick any lectures", from: 0, to: 0, a: 20, b: 8, min: 60 },
  ];

  // ---------------------------------------------------------------- data
  let BANK = [], BYID = {}, CL = [], ITEMS = {}, LEC = {};
  const lecNum = (s) => String(s).padStart(2, "0");
  const lecName = (n) => (LEC[n] ? `L${Number(n)} · ${LEC[n].title}` : `L${Number(n)}`);
  const allLecs = () => CL.map((L) => L.n);

  // ---------------------------------------------------------------- storage
  const blank = () => ({ v: 1, q: {}, it: {}, gen: {}, rv: {}, flags: {}, self: {}, tests: [], days: {}, theme: "auto", prefs: {} });
  let S = blank(), memOnly = false;
  function load() {
    try { const raw = localStorage.getItem(KEY); if (raw) S = Object.assign(blank(), JSON.parse(raw)); } catch (e) { memOnly = true; }
  }
  function save() {
    if (memOnly) return;
    try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { memOnly = true; toast("Progress can't be saved in this browser (storage blocked)."); }
  }

  // ---------------------------------------------------------------- utils
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const pct = (x) => Math.round(x * 100) + "%";
  const today = () => new Date().toISOString().slice(0, 10);
  const fmt = GEN.fmt;
  function toast(msg) {
    const t = document.createElement("div"); t.className = "toast"; t.textContent = msg; t.setAttribute("role", "status");
    document.body.appendChild(t); setTimeout(() => t.remove(), 2600);
  }
  function confirmBox(title, body, okLabel) {
    return new Promise((res) => {
      const root = $("#modal-root");
      root.innerHTML = `<div class="modal-back"><div class="modal" role="dialog" aria-modal="true" aria-labelledby="mt"><h2 id="mt">${esc(title)}</h2><p class="muted">${esc(body)}</p><div class="row" style="justify-content:flex-end;margin-top:16px"><button class="btn" data-a="0">Cancel</button><button class="btn primary" data-a="1">${esc(okLabel || "OK")}</button></div></div></div>`;
      const done = (v) => { root.innerHTML = ""; res(v); };
      root.querySelector('[data-a="1"]').focus();
      root.querySelectorAll("[data-a]").forEach((b) => b.addEventListener("click", () => done(b.dataset.a === "1")));
      root.querySelector(".modal-back").addEventListener("click", (e) => { if (e.target.classList.contains("modal-back")) done(false); });
    });
  }

  /** Parse a typed numeric answer: accepts 1.2e-3, 1.2×10^-3, 1.2 x 10-3, 1.2*10⁻³, unicode minus, commas, trailing units. */
  function parseNum(raw) {
    if (raw == null) return NaN;
    let s = String(raw).trim().replace(/[−–—]/g, "-").replace(/,/g, "").replace(/\s+/g, "");
    const supMap = { "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁻": "-", "⁺": "+" };
    s = s.replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]/g, (c) => supMap[c]);
    s = s.replace(/[×xX*·]10\^?\(?([-+]?\d+)\)?/, "e$1");
    s = s.replace(/^10\^?\(?([-+]?\d+)\)?$/, "1e$1");
    const m = s.match(/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?/i);
    return m ? parseFloat(m[0]) : NaN;
  }
  function numOK(p, val) {
    if (!isFinite(val)) return false;
    const a = p.answer;
    if (p.abs_tol != null) return Math.abs(val - a) <= p.abs_tol + 1e-12;
    const tol = p.tol == null ? 0.02 : p.tol;
    if (tol === 0) return Math.abs(val - a) <= 1e-9 * Math.max(1, Math.abs(a));
    return Math.abs(val - a) <= tol * Math.abs(a) + 1e-15;
  }
  const showNum = (p) => fmt(p.answer, 3) + (p.unit ? " " + p.unit : "");

  // ---------------------------------------------------------------- mastery model
  function itemScore(id) { const r = S.it[id]; return r ? r.s : null; }
  function record(q, frac, unsure) {
    // frac: 0..1 fraction correct. unsure: user marked "not sure".
    const ok = frac >= 0.999;
    const r = ok ? (unsure ? 0.6 : 1) : frac * 0.5;
    const now = Date.now();
    for (const id of q.items) {
      const it = S.it[id] || (S.it[id] = { s: 0.5, n: 0, c: 0, last: 0 });
      it.s = it.n === 0 ? (ok ? (unsure ? 0.6 : 0.8) : 0.2 + frac * 0.2) : it.s + 0.4 * (r - it.s);
      it.n++; if (ok) it.c++; it.last = now;
    }
    if (q.gen) { const g = S.gen[q.gen] || (S.gen[q.gen] = { n: 0, c: 0 }); g.n++; if (ok) g.c++; }
    else { const s = S.q[q.id] || (S.q[q.id] = { n: 0, c: 0, last: 0 }); s.n++; if (ok) s.c++; s.last = now; s.lastOk = ok; }
    // review queue (Leitner)
    const key = q.gen ? "G:" + q.gen : q.id;
    const rv = S.rv[key];
    if (!ok || unsure) S.rv[key] = { box: 0, due: now };
    else if (rv) { rv.box++; if (rv.box >= BOXES.length) delete S.rv[key]; else rv.due = now + BOXES[rv.box] * DAY; }
    S.days[today()] = (S.days[today()] || 0) + 1;
    save(); updateBadge();
  }
  const dueKeys = () => Object.entries(S.rv).filter(([, v]) => v.due <= Date.now()).map(([k]) => k);
  function updateBadge() { const n = dueKeys().length, b = $("#due-badge"); if (!b) return; b.hidden = n === 0; b.textContent = n; }
  function weakItems() {
    const out = [];
    for (const id in ITEMS) {
      const r = S.it[id], self = S.self[id];
      const w = r && r.n > 0 && r.s < 0.6;
      if (w || self === 1 || (self === 0 && r)) out.push({ id, s: r ? r.s : 0.5, n: r ? r.n : 0, self });
    }
    return out.sort((a, b) => a.s - b.s);
  }
  const masteredCount = () => Object.keys(ITEMS).filter((id) => S.it[id] && S.it[id].s >= 0.8 && S.it[id].n >= 3).length;
  function lecStats(n) {
    const ids = LEC[n].items.map((i) => i.id); let sum = 0, cnt = 0;
    ids.forEach((id) => { const r = S.it[id]; if (r) { sum += r.s; cnt++; } });
    return { avg: cnt ? sum / cnt : null, seen: cnt, total: ids.length };
  }
  function streak() {
    let d = new Date(), n = 0;
    if (!S.days[today()]) d = new Date(Date.now() - DAY);
    for (;;) { const k = d.toISOString().slice(0, 10); if (S.days[k]) { n++; d = new Date(d.getTime() - DAY); } else break; }
    return n;
  }
  function heatColor(v) {
    if (v == null) return "";
    const c = v < 0.45 ? "var(--bad)" : v < 0.65 ? "var(--warn)" : v < 0.8 ? "#65a30d" : "var(--good)";
    return `background: color-mix(in srgb, ${c} ${Math.round(28 + 45 * Math.abs(v - 0.5) + 10)}%, var(--surface)); color: var(--ink);`;
  }
  const scoreColor = (v) => (v == null ? "var(--line)" : v < 0.45 ? "var(--bad)" : v < 0.65 ? "var(--warn)" : v < 0.8 ? "#65a30d" : "var(--good)");

  // ---------------------------------------------------------------- question selection
  function poolFor(lecs, types) {
    const L = new Set(lecs);
    return BANK.filter((q) => L.has(q.lec) && (!types || types.includes(q.type)));
  }
  function weightFor(q) {
    let w = 1;
    const items = q.items.map(itemScore);
    const worst = Math.min(...items.map((s) => (s == null ? 0.55 : s)));
    w += 3 * (1 - worst);
    if (!q.gen && !S.q[q.id]) w += 1.2;
    if (q.items.some((id) => S.self[id] === 1 || S.self[id] === 0)) w += 1;
    const key = q.gen ? "G:" + q.gen : q.id;
    if (S.rv[key] && S.rv[key].due <= Date.now()) w += 2;
    return w;
  }
  function weightedPick(arr, k, wf) {
    const a = arr.slice(), out = [];
    while (out.length < k && a.length) {
      const ws = a.map(wf), tot = ws.reduce((x, y) => x + y, 0);
      let r = Math.random() * tot, i = 0;
      while (r > ws[i] && i < a.length - 1) { r -= ws[i]; i++; }
      out.push(a.splice(i, 1)[0]);
    }
    return out;
  }
  function gensFor(lecs) { const L = new Set(lecs); return GEN.list.filter((g) => L.has(g.lec) || g.items.some((i) => L.has(i.slice(0, 2)))); }
  function makeGen(id) { return GEN.make(id); }

  /** Build a practice sequence. order: smart | random | unseen | weak. genShare: 0..1 */
  function buildSession(cfg) {
    const pool = poolFor(cfg.lecs, cfg.types);
    const gens = cfg.gen ? gensFor(cfg.lecs) : [];
    const n = cfg.count === "all" ? pool.length : cfg.count;
    const nGen = gens.length ? Math.round(n * (cfg.count === "all" ? 0 : cfg.genShare)) : 0;
    let picks;
    const nBank = Math.min(pool.length, n - nGen);
    if (cfg.order === "random" || cfg.count === "all") picks = shuffle(pool).slice(0, nBank);
    else if (cfg.order === "unseen") picks = shuffle(pool.filter((q) => !S.q[q.id])).concat(shuffle(pool.filter((q) => S.q[q.id]))).slice(0, nBank);
    else if (cfg.order === "weak") picks = weightedPick(pool, nBank, (q) => Math.pow(weightFor(q), 3));
    else picks = weightedPick(pool, nBank, weightFor);
    const seq = picks.map((q) => ({ bank: q.id }));
    const gw = (g) => 1 + 3 * (1 - Math.min(...g.items.map((i) => (itemScore(i) == null ? 0.55 : itemScore(i)))));
    for (let i = 0; i < nGen; i++) seq.push({ gen: weightedPick(gens, 1, gw)[0].id });
    return shuffle(seq);
  }
  const resolve = (ent) => (ent.bank ? BYID[ent.bank] : (ent.q || (ent.q = makeGen(ent.gen))));

  // ---------------------------------------------------------------- rendering: question
  /** Renders an interactive question into el. mode "practice": checks immediately; mode "exam": stores answers only. */
  function renderQuestion(el, q, opts) {
    const st = opts.state || { ans: null, parts: [], done: false };
    const order = st.order || (st.order = q.type === "mc" ? shuffle(q.choices.map((_, i) => i)) : null);
    const partOrders = st.partOrders || (st.partOrders = (q.parts || []).map((p) => (p.type === "mc" ? shuffle(p.choices.map((_, i) => i)) : null)));
    const reveal = opts.reveal;
    let h = `<p class="qtext">${esc(q.q)}</p>`;
    if (q.type === "mc" || q.type === "tf") {
      const opts2 = q.type === "mc" ? order.map((i) => ({ i, t: q.choices[i] })) : [{ i: true, t: "True" }, { i: false, t: "False" }];
      h += `<div class="choices" role="group" aria-label="Answer choices">` + opts2.map((o, k) => {
        let cls = "choice";
        const isAns = q.type === "mc" ? o.i === q.answer : o.i === q.answer;
        if (reveal) { if (isAns) cls += " right"; else if (st.ans === o.i) cls += " wrong"; }
        else if (st.ans === o.i) cls += " sel";
        return `<button type="button" class="${cls}" data-v="${o.i}" ${reveal ? "disabled" : ""}><span class="k">${k + 1}</span><span>${esc(o.t)}</span></button>`;
      }).join("") + `</div>`;
    } else if (q.type === "num") {
      h += numInput(q, st.ans, reveal, "n0");
    } else if (q.type === "frq") {
      h += q.parts.map((p, j) => {
        let inner = "";
        const pa = st.parts[j];
        if (p.type === "num") inner = numInput(p, pa, reveal, "p" + j);
        else inner = `<div class="choices">` + partOrders[j].map((i, k) => {
          let cls = "choice";
          if (reveal) { if (i === p.answer) cls += " right"; else if (pa === i) cls += " wrong"; } else if (pa === i) cls += " sel";
          return `<button type="button" class="${cls}" data-part="${j}" data-v="${i}" ${reveal ? "disabled" : ""}><span class="k">${String.fromCharCode(97 + k)}</span><span>${esc(p.choices[i])}</span></button>`;
        }).join("") + `</div>`;
        let mark = "";
        if (reveal) mark = partCorrect(p, pa) ? `<span class="mark ok">✓</span>` : `<span class="mark no">✗</span>`;
        return `<div class="part"><div class="part-q">(${String.fromCharCode(97 + j)}) ${esc(p.q)}${mark}</div>${inner}</div>`;
      }).join("");
    }
    el.innerHTML = h;
    // wire
    $$(".choice", el).forEach((b) => b.addEventListener("click", () => {
      if (reveal) return;
      const raw = b.dataset.v, v = raw === "true" ? true : raw === "false" ? false : Number(raw);
      if (b.dataset.part != null) { st.parts[Number(b.dataset.part)] = v; } else st.ans = v;
      opts.onChange && opts.onChange();
      renderQuestion(el, q, Object.assign({}, opts, { state: st }));
      if (opts.autoSubmit && (q.type === "mc" || q.type === "tf")) opts.autoSubmit();
    }));
    $$("input[data-in]", el).forEach((inp) => inp.addEventListener("input", () => {
      const k = inp.dataset.in;
      if (k === "n0") st.ans = inp.value; else st.parts[Number(k.slice(1))] = inp.value;
      opts.onChange && opts.onChange(true);
    }));
    return st;
  }
  function numInput(p, val, reveal, key) {
    let mark = "";
    if (reveal) mark = numOK(p, parseNum(val)) ? `<span class="mark ok">✓</span>` : `<span class="mark no">✗ ${esc(showNum(p))}</span>`;
    return `<div class="numrow"><input type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-in="${key}" value="${esc(val == null ? "" : val)}" placeholder="e.g. 4.2e-3" aria-label="Your answer" ${reveal ? "disabled" : ""}>${p.unit ? `<span class="unit">${esc(p.unit)}</span>` : ""}${mark}</div>`;
  }
  function partCorrect(p, a) { return p.type === "num" ? numOK(p, parseNum(a)) : a === p.answer; }
  /** Returns fraction correct 0..1, or null if unanswered. */
  function grade(q, st) {
    if (q.type === "mc" || q.type === "tf") return st.ans == null ? null : st.ans === q.answer ? 1 : 0;
    if (q.type === "num") return st.ans == null || String(st.ans).trim() === "" ? null : numOK(q, parseNum(st.ans)) ? 1 : 0;
    const answered = q.parts.filter((p, j) => st.parts[j] != null && String(st.parts[j]).trim() !== "").length;
    if (!answered) return null;
    return q.parts.filter((p, j) => partCorrect(p, st.parts[j])).length / q.parts.length;
  }
  const answered = (q, st) => {
    if (q.type === "frq") return q.parts.some((p, j) => st.parts[j] != null && String(st.parts[j]).trim() !== "");
    return st.ans != null && String(st.ans).trim() !== "";
  };
  function correctText(q) {
    if (q.type === "mc") return q.choices[q.answer];
    if (q.type === "tf") return q.answer ? "True" : "False";
    if (q.type === "num") return showNum(q);
    return q.parts.map((p, j) => `(${String.fromCharCode(97 + j)}) ${p.type === "num" ? showNum(p) : p.choices[p.answer]}`).join("   ");
  }
  function itemRefs(q) {
    return q.items.map((id) => { const it = ITEMS[id]; return it ? `<div><b>${id}</b> ${esc(it.text)}${it.pages ? ` <span class="muted">[${esc(it.pages)}]</span>` : ""}</div>` : ""; }).join("");
  }
  const typeLabel = (q) => ({ mc: "Multiple choice", tf: "True / false", num: "Calculation", frq: "Multi-part" }[q.type] + (q.gen ? " · generated" : ""));

  // ---------------------------------------------------------------- router
  const views = {};
  let cleanup = null;
  function route() {
    if (cleanup) { cleanup(); cleanup = null; }
    const [name, arg] = (location.hash.slice(1) || "home").split("/");
    const v = views[name] ? name : "home";
    $$(".nav a").forEach((a) => a.classList.toggle("active", a.dataset.nav === v));
    const main = $("#view");
    main.innerHTML = "";
    views[v](main, arg ? decodeURIComponent(arg) : null);
    window.scrollTo(0, 0);
  }

  // ---------------------------------------------------------------- HOME
  views.home = (main) => {
    const answeredN = Object.values(S.q).reduce((s, r) => s + r.n, 0) + Object.values(S.gen).reduce((s, r) => s + r.n, 0);
    const corrN = Object.values(S.q).reduce((s, r) => s + r.c, 0) + Object.values(S.gen).reduce((s, r) => s + r.c, 0);
    const due = dueKeys().length, weak = weakItems(), mastered = masteredCount(), total = Object.keys(ITEMS).length;
    const seenItems = Object.keys(ITEMS).filter((id) => S.it[id]).length;
    main.innerHTML = `
      <h1>CHM 129 Study Lab</h1>
      <p class="sub">${BANK.length} checked questions + ${GEN.list.length} problem generators across all ${total} checklist items. It tracks what you miss, so practice gets aimed at your weak spots.</p>
      <div class="hero-actions">
        <a class="action primary" href="#practice/quick"><b>Quick practice</b><span>10 questions, weighted to weak spots</span></a>
        <a class="action" href="#practice/weak"><b>Drill weak spots</b><span>${weak.length ? weak.length + " topics need work" : "Answer some questions first"}</span></a>
        <a class="action" href="#review"><b>Review due</b><span>${due ? due + " missed question" + (due > 1 ? "s" : "") + " ready" : "Nothing due right now"}</span></a>
        <a class="action" href="#test"><b>Practice test</b><span>Timed, graded at the end</span></a>
      </div>
      <div class="grid g4" style="margin-top:16px">
        <div class="card stat"><div class="v">${answeredN}</div><div class="l">Questions answered</div></div>
        <div class="card stat"><div class="v">${answeredN ? pct(corrN / answeredN) : "—"}</div><div class="l">Overall accuracy</div></div>
        <div class="card stat"><div class="v">${mastered}<span class="muted" style="font-size:16px"> / ${total}</span></div><div class="l">Topics mastered · ${seenItems} started</div></div>
        <div class="card stat"><div class="v">${streak()}</div><div class="l">Day streak</div></div>
      </div>
      <div class="card" style="margin-top:16px">
        <div class="row"><h2 style="margin:0">Mastery by lecture</h2><span class="spacer"></span>
          <div class="legend"><span><i style="background:var(--surface-2);border:1px solid var(--line)"></i>Not started</span><span><i style="background:var(--bad)"></i>Weak</span><span><i style="background:var(--warn)"></i>Shaky</span><span><i style="background:var(--good)"></i>Strong</span></div></div>
        <p class="muted small" style="margin:6px 0 14px">Click a lecture to practice it. The small number is how many of its checklist items you've tried.</p>
        <div class="heat">${allLecs().map((n) => { const s = lecStats(n); return `<button class="tile" style="${heatColor(s.avg)}" data-lec="${n}" title="${esc(lecName(n))}${s.avg != null ? " — mastery " + pct(s.avg) : ""}">${n === "40" ? "+" : Number(n)}<small>${s.seen}/${s.total}</small></button>`; }).join("")}</div>
      </div>
      <div class="grid g2" style="margin-top:16px">
        <div class="card"><h2>Weakest topics</h2>${weak.length ? `<div class="list">${weak.slice(0, 6).map(itemRow).join("")}</div><div class="row" style="margin-top:12px"><a class="btn small" href="#weak">See all weak spots</a></div>` : `<div class="empty"><b>No weak spots yet</b>Practice a few questions and this list fills in with the topics you miss most.</div>`}</div>
        <div class="card"><h2>Recent practice tests</h2>${S.tests.length ? `<div class="list">${S.tests.slice(-6).reverse().map((t) => `<div class="li" style="grid-template-columns:1fr auto"><div class="txt"><b>${esc(t.title)}</b><div class="muted small">${new Date(t.date).toLocaleDateString()} · ${t.n} questions · ${Math.round(t.secs / 60)} min</div></div><span class="tag ${t.pct >= 0.8 ? "good" : t.pct < 0.6 ? "bad" : "acc"}">${t.earned.toFixed(0)}/${t.max} · ${pct(t.pct)}</span></div>`).join("")}</div>` : `<div class="empty"><b>No tests yet</b>Take a timed practice test to see how ready you are.</div>`}</div>
      </div>
      <div class="card" style="margin-top:16px"><h2>Your progress data</h2>
        <p class="muted small" style="margin-top:0">Progress is saved in this browser only. Export it to move between devices.</p>
        <div class="row"><button class="btn small" id="exp">Export progress</button><label class="btn small" style="cursor:pointer">Import progress<input type="file" id="imp" accept="application/json" hidden></label><span class="spacer"></span><button class="btn small danger" id="reset">Reset all progress</button></div>
      </div>`;
    $$(".tile", main).forEach((t) => t.addEventListener("click", () => { location.hash = "#practice/lec-" + t.dataset.lec; }));
    wireItemRows(main);
    $("#exp", main).addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(S)], { type: "application/json" });
      const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = `chm129-progress-${today()}.json`; a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    });
    $("#imp", main).addEventListener("change", async (e) => {
      const f = e.target.files[0]; if (!f) return;
      try { const d = JSON.parse(await f.text()); if (!d || d.v !== 1) throw new Error(); if (await confirmBox("Import progress?", "This replaces the progress saved in this browser.", "Import")) { S = Object.assign(blank(), d); save(); route(); toast("Progress imported"); } }
      catch (err) { toast("That file isn't a CHM 129 progress export."); }
    });
    $("#reset", main).addEventListener("click", async () => {
      if (await confirmBox("Reset all progress?", "This erases every answer, test result, rating and flag saved in this browser. It can't be undone.", "Reset")) { const t = S.theme; S = blank(); S.theme = t; save(); route(); toast("Progress reset"); }
    });
  };

  function itemRow(w) {
    const it = ITEMS[w.id]; if (!it) return "";
    const r = S.it[w.id];
    const lab = r ? `${r.c}/${r.n} right` : "not tried";
    return `<div class="li"><span class="id">${w.id}</span><span class="txt">${esc(it.text.length > 150 ? it.text.slice(0, 147) + "…" : it.text)}<div class="muted small">${esc(lecName(w.id.slice(0, 2)))} · ${lab}${w.self === 1 ? " · you rated shaky" : w.self === 0 ? " · you rated not yet" : ""}</div></span><span class="row"><span class="dot" style="background:${scoreColor(r ? r.s : null)}" title="Mastery ${r ? pct(r.s) : "—"}"></span><button class="btn small" data-drill="${w.id}">Drill</button></span></div>`;
  }
  function wireItemRows(root) { $$("[data-drill]", root).forEach((b) => b.addEventListener("click", () => { location.hash = "#practice/item-" + b.dataset.drill; })); }

  // ---------------------------------------------------------------- PRACTICE (setup + session)
  views.practice = (main, arg) => {
    const pref = S.prefs.practice || {};
    const cfg = { lecs: pref.lecs || allLecs(), types: pref.types || ["mc", "tf", "num", "frq"], gen: pref.gen != null ? pref.gen : true, genShare: 0.25, order: pref.order || "smart", count: pref.count || 10 };
    if (arg === "quick") return startSession(main, Object.assign({}, cfg, { count: 10, order: "smart" }), "Quick practice");
    if (arg === "weak") {
      const w = weakItems().slice(0, 15);
      if (!w.length) return startSession(main, Object.assign({}, cfg, { count: 10, order: "smart" }), "Quick practice (no weak spots yet)");
      return startItemSession(main, w.map((x) => x.id), "Weak-spot drill", 15);
    }
    if (arg && arg.startsWith("lec-")) return startSession(main, Object.assign({}, cfg, { lecs: [arg.slice(4)], count: 10, order: "smart", types: ["mc", "tf", "num", "frq"] }), lecName(arg.slice(4)));
    if (arg && arg.startsWith("item-")) return startItemSession(main, [arg.slice(5)], "Drill " + arg.slice(5), 8);
    if (arg && arg.startsWith("gen-")) return startGenSession(main, arg.slice(4));

    main.innerHTML = `
      <h1>Practice</h1><p class="sub">Every answer gets instant feedback and an explanation. Missed questions go into your review queue automatically.</p>
      <div class="grid" style="grid-template-columns:minmax(0,1fr) 300px;align-items:start" id="pgrid">
        <div class="card"><div class="row" style="margin-bottom:10px"><h2 style="margin:0">Lectures</h2><span class="spacer"></span><button class="btn small" id="all">All</button><button class="btn small" id="none">None</button></div><div id="lecpick"></div></div>
        <div class="card stack">
          <label class="field">Questions<div class="seg" id="count">${[10, 20, 40, "all"].map((c) => `<button data-v="${c}" aria-pressed="${String(cfg.count) === String(c)}">${c === "all" ? "All" : c}</button>`).join("")}</div></label>
          <label class="field">Order<select id="order"><option value="smart">Smart (weak + unseen + due first)</option><option value="weak">Weakest topics only</option><option value="unseen">Unseen first</option><option value="random">Random</option></select></label>
          <div class="field">Question types<div class="chips" id="types">${[["mc", "Multiple choice"], ["tf", "True/false"], ["num", "Calculation"], ["frq", "Multi-part"]].map(([k, l]) => `<span class="chip" role="button" tabindex="0" data-v="${k}" aria-pressed="${cfg.types.includes(k)}">${l}</span>`).join("")}</div></div>
          <label class="check"><input type="checkbox" id="gen" ${cfg.gen ? "checked" : ""}> Mix in generated problems (fresh numbers)</label>
          <p class="muted small" id="poolinfo" style="margin:0"></p>
          <button class="btn primary" id="go">Start practice</button>
        </div>
      </div>
      <div class="card" style="margin-top:16px"><h2>Problem generators</h2><p class="muted small" style="margin-top:0">Unlimited calculation practice with new numbers every time. Pick one to drill it.</p>
        <div class="chips">${GEN.list.map((g) => `<a class="chip" style="text-decoration:none;color:inherit" href="#practice/gen-${g.id}">L${Number(g.lec)} · ${esc(g.title)}</a>`).join("")}</div></div>`;
    if (window.innerWidth < 820) $("#pgrid", main).style.gridTemplateColumns = "1fr";
    $("#order", main).value = cfg.order;
    const sel = new Set(cfg.lecs);
    const drawLecs = () => {
      $("#lecpick", main).innerHTML = UNITS.map(([name, a, b]) => {
        const ls = allLecs().filter((n) => +n >= a && +n <= b);
        const allOn = ls.every((n) => sel.has(n));
        return `<div class="unit-block"><div class="unit-head"><span>${esc(name)}</span><button class="btn small ghost" data-unit="${a}-${b}">${allOn ? "Clear" : "Select all"}</button></div><div class="chips">${ls.map((n) => `<span class="chip" role="button" tabindex="0" data-lec="${n}" aria-pressed="${sel.has(n)}" title="${esc(lecName(n))}">${n === "40" ? "Extras" : "L" + Number(n)}${LEC[n].reconstructed && n !== "40" ? "*" : ""}</span>`).join("")}</div></div>`;
      }).join("") + `<p class="muted small" style="margin:10px 0 0">* No slides for this lecture. Its topics are reconstructed from the checklist.</p>`;
      $$("[data-lec]", main).forEach((c) => c.addEventListener("click", () => { sel.has(c.dataset.lec) ? sel.delete(c.dataset.lec) : sel.add(c.dataset.lec); drawLecs(); info(); }));
      $$("[data-unit]", main).forEach((b) => b.addEventListener("click", () => {
        const [a, z] = b.dataset.unit.split("-").map(Number), ls = allLecs().filter((n) => +n >= a && +n <= z), allOn = ls.every((n) => sel.has(n));
        ls.forEach((n) => (allOn ? sel.delete(n) : sel.add(n))); drawLecs(); info();
      }));
    };
    const info = () => {
      const p = poolFor([...sel], cfg.types).length, g = cfg.gen ? gensFor([...sel]).length : 0;
      $("#poolinfo", main).textContent = `${p} questions${g ? ` + ${g} generators` : ""} match.`;
      $("#go", main).disabled = p === 0 && g === 0;
    };
    drawLecs(); info();
    $("#all", main).addEventListener("click", () => { allLecs().forEach((n) => sel.add(n)); drawLecs(); info(); });
    $("#none", main).addEventListener("click", () => { sel.clear(); drawLecs(); info(); });
    $$("#count button", main).forEach((b) => b.addEventListener("click", () => { cfg.count = b.dataset.v === "all" ? "all" : Number(b.dataset.v); $$("#count button", main).forEach((x) => x.setAttribute("aria-pressed", x === b)); }));
    $$("#types .chip", main).forEach((c) => { const t = () => { const k = c.dataset.v; cfg.types = cfg.types.includes(k) ? cfg.types.filter((x) => x !== k) : cfg.types.concat(k); c.setAttribute("aria-pressed", cfg.types.includes(k)); info(); }; c.addEventListener("click", t); c.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); t(); } }); });
    $("#gen", main).addEventListener("change", (e) => { cfg.gen = e.target.checked; info(); });
    $("#go", main).addEventListener("click", () => {
      cfg.lecs = [...sel]; cfg.order = $("#order", main).value;
      if (!cfg.lecs.length) return toast("Pick at least one lecture.");
      S.prefs.practice = { lecs: cfg.lecs, types: cfg.types, gen: cfg.gen, order: cfg.order, count: cfg.count }; save();
      startSession(main, cfg, cfg.lecs.length === allLecs().length ? "Practice: all lectures" : "Practice: " + cfg.lecs.map((n) => (n === "40" ? "Extras" : "L" + Number(n))).join(", "));
    });
  };

  function startItemSession(main, itemIds, title, n) {
    const set = new Set(itemIds);
    const pool = BANK.filter((q) => q.items.some((i) => set.has(i)));
    const gens = GEN.list.filter((g) => g.items.some((i) => set.has(i)));
    let seq = weightedPick(pool, Math.min(pool.length, n), weightFor).map((q) => ({ bank: q.id }));
    let k = 0;
    while (gens.length && seq.length < n && k < n) { seq.push({ gen: gens[k % gens.length].id }); k++; }
    if (gens.length && seq.length >= n && pool.length >= n) seq.splice(n - Math.min(3, gens.length), Math.min(3, gens.length), ...gens.slice(0, 3).map((g) => ({ gen: g.id })));
    runSession(main, shuffle(seq), title);
  }
  function startGenSession(main, gid) {
    const g = GEN.list.find((x) => x.id === gid);
    if (!g) { location.hash = "#practice"; return; }
    runSession(main, Array.from({ length: 10 }, () => ({ gen: gid })), "Generator: " + g.title, { endless: true });
  }
  function startSession(main, cfg, title) { runSession(main, buildSession(cfg), title); }

  function runSession(main, seq, title, extra) {
    extra = extra || {};
    if (!seq.length) { main.innerHTML = `<div class="card empty"><b>No questions match</b>Try selecting more lectures or question types.<div style="margin-top:12px"><a class="btn" href="#practice">Back to setup</a></div></div>`; return; }
    let i = 0;
    const log = [];
    const draw = () => {
      const ent = seq[i], q = resolve(ent);
      const st = ent.st || (ent.st = { ans: null, parts: [], done: false, unsure: false });
      const flagged = !!S.flags[q.id];
      main.innerHTML = `<div class="qwrap">
        <div class="row" style="margin-bottom:10px"><b>${esc(title)}</b><span class="spacer"></span><span class="muted small">${i + 1} / ${seq.length}${extra.endless ? "+" : ""}</span><button class="btn small ghost" id="quit">End session</button></div>
        <div class="progress"><i style="width:${(i / seq.length) * 100}%"></i></div>
        <div class="card">
          <div class="qmeta"><span class="tag acc">${esc(lecName(q.lec))}</span><span>${typeLabel(q)}</span>${q.gen ? `<span class="tag">${esc(q.title)}</span>` : ""}<span class="spacer"></span>${q.gen ? "" : `<button class="btn small flag-btn" id="flag" aria-pressed="${flagged}" title="Flag this question (F)">⚑ ${flagged ? "Flagged" : "Flag"}</button>`}</div>
          <div id="qbody"></div>
          <div id="fb" aria-live="polite"></div>
          <div class="qfoot" id="foot"></div>
        </div>
        <p class="muted small" style="text-align:center;margin-top:12px">Keys: <span class="kbd">1</span>–<span class="kbd">4</span> choose · <span class="kbd">Enter</span> check / next · <span class="kbd">F</span> flag</p>
      </div>`;
      const body = $("#qbody", main);
      const render = () => renderQuestion(body, q, { state: st, reveal: st.done, onChange: () => drawFoot() });
      const check = () => {
        if (st.done) return;
        if (!answered(q, st)) return toast("Enter an answer first.");
        const fr = grade(q, st) || 0;
        st.done = true; st.frac = fr;
        record(q, fr, st.unsure);
        log.push({ q, frac: fr, unsure: st.unsure });
        render(); drawFb(); drawFoot();
      };
      const drawFb = () => {
        if (!st.done) { $("#fb", main).innerHTML = ""; return; }
        const ok = st.frac >= 0.999;
        $("#fb", main).innerHTML = `<div class="feedback ${ok ? "ok" : "no"}"><div class="verdict">${ok ? (st.unsure ? "Correct, but you weren't sure, so it's queued for review" : "Correct") : st.frac > 0 ? `Partly right: ${Math.round(st.frac * q.parts.length)}/${q.parts.length} parts` : "Not quite"}</div>${ok ? "" : `<div class="ans"><b>Answer:</b> ${esc(correctText(q))}</div>`}<div class="why">${esc(q.explain)}</div><details class="reveal" style="margin-top:10px"><summary>Checklist topic${q.items.length > 1 ? "s" : ""}</summary><div class="item-ref">${itemRefs(q)}</div></details></div>`;
      };
      const drawFoot = () => {
        const f = $("#foot", main);
        if (!st.done) {
          f.innerHTML = `${q.type === "mc" || q.type === "tf" ? "" : `<button class="btn primary" id="chk">Check answer</button>`}<label class="check"><input type="checkbox" id="unsure" ${st.unsure ? "checked" : ""}> Not sure (counts toward weak spots)</label>`;
          const c = $("#chk", main); if (c) c.addEventListener("click", check);
          $("#unsure", main).addEventListener("change", (e) => (st.unsure = e.target.checked));
        } else {
          f.innerHTML = `<button class="btn primary" id="next">${i + 1 < seq.length || extra.endless ? "Next question →" : "See results"}</button>${q.gen ? `<button class="btn" id="again">Same type, new numbers</button>` : ""}`;
          $("#next", main).addEventListener("click", next);
          const a = $("#again", main); if (a) a.addEventListener("click", () => { seq.splice(i + 1, 0, { gen: q.gen }); next(); });
          $("#next", main).focus();
        }
      };
      const next = () => {
        if (i + 1 < seq.length) { i++; draw(); return; }
        if (extra.endless) { seq.push({ gen: seq[i].gen }); i++; draw(); return; }
        summary();
      };
      render(); drawFb(); drawFoot();
      if (q.type === "num") { const inp = $("input[data-in]", body); if (inp && !st.done) inp.focus(); }
      const fl = $("#flag", main);
      if (fl) fl.addEventListener("click", () => { if (S.flags[q.id]) delete S.flags[q.id]; else S.flags[q.id] = 1; save(); fl.setAttribute("aria-pressed", !!S.flags[q.id]); fl.textContent = S.flags[q.id] ? "⚑ Flagged" : "⚑ Flag"; });
      $("#quit", main).addEventListener("click", () => (log.length ? summary() : (location.hash = "#practice")));
      // keyboard
      cleanup && cleanup();
      const onKey = (e) => {
        if (e.target.tagName === "INPUT" && e.target.type === "text") { if (e.key === "Enter") { e.preventDefault(); st.done ? next() : check(); } return; }
        if (e.key === "Enter") { e.preventDefault(); st.done ? next() : (q.type === "mc" || q.type === "tf") ? check() : (answered(q, st) && check()); }
        else if (/^[1-4]$/.test(e.key) && !st.done && (q.type === "mc" || q.type === "tf")) { const b = $$(".choice", body)[Number(e.key) - 1]; if (b) b.click(); }
        else if ((e.key === "f" || e.key === "F") && fl) fl.click();
      };
      document.addEventListener("keydown", onKey);
      cleanup = () => document.removeEventListener("keydown", onKey);
      // MC/TF: clicking a choice selects; second Enter/click on Check submits — make it one-click for speed
      if ((q.type === "mc" || q.type === "tf") && !st.done) {
        renderQuestion(body, q, { state: st, reveal: false, autoSubmit: check });
      }
    };
    const summary = () => {
      if (cleanup) { cleanup(); cleanup = null; }
      const n = log.length, right = log.filter((x) => x.frac >= 0.999).length;
      const byLec = {};
      log.forEach((x) => { const b = byLec[x.q.lec] || (byLec[x.q.lec] = [0, 0]); b[1]++; if (x.frac >= 0.999) b[0]++; });
      const missed = log.filter((x) => x.frac < 0.999 || x.unsure);
      main.innerHTML = `<div class="qwrap"><div class="card">
        <h1>Session complete</h1><p class="sub">${esc(title)}</p>
        <div class="row" style="gap:24px;align-items:flex-end"><div><div class="score-big">${n ? pct(right / n) : "—"}</div><div class="muted">${right} of ${n} correct</div></div>
        <div class="spacer"></div><a class="btn" href="#practice">New session</a>${missed.length ? `<a class="btn primary" href="#review">Review ${missed.length} missed</a>` : ""}</div>
        <div class="section-label" style="margin-top:22px">By lecture</div>
        ${Object.entries(byLec).sort().map(([l, [c, t]]) => `<div class="row" style="margin:6px 0"><span style="width:52%" class="small">${esc(lecName(l))}</span><div class="bar" style="flex:1"><i style="width:${(c / t) * 100}%;background:${scoreColor(c / t)}"></i></div><span class="small muted" style="width:44px;text-align:right">${c}/${t}</span></div>`).join("")}
        ${missed.length ? `<div class="section-label" style="margin-top:22px">To revisit</div>${missed.map((x) => `<div class="bq"><div class="muted small">${esc(lecName(x.q.lec))}${x.unsure && x.frac >= 0.999 ? " · not sure" : ""}</div><div class="q">${esc(x.q.q)}</div><div class="small"><b>Answer:</b> ${esc(correctText(x.q))}</div><details class="reveal"><summary>Explanation</summary><p class="small">${esc(x.q.explain)}</p></details></div>`).join("")}` : ""}
      </div></div>`;
    };
    draw();
  }

  // ---------------------------------------------------------------- REVIEW
  views.review = (main) => {
    const due = dueKeys();
    const later = Object.entries(S.rv).filter(([, v]) => v.due > Date.now()).sort((a, b) => a[1].due - b[1].due);
    if (!due.length) {
      main.innerHTML = `<h1>Review</h1><p class="sub">Missed questions (and ones you marked "not sure") come back here: right away, then after 1, 3, 7 and 14 days until you get them right each time.</p>
        <div class="card empty"><b>Nothing due right now</b>${later.length ? `${later.length} question${later.length > 1 ? "s are" : " is"} scheduled. Next one is due ${new Date(later[0][1].due).toLocaleString([], { weekday: "short", hour: "numeric", minute: "2-digit" })}.` : "Miss a question in practice and it will show up here."}<div style="margin-top:14px"><a class="btn primary" href="#practice/quick">Quick practice</a></div></div>`;
      return;
    }
    const seq = shuffle(due).map((k) => (k.startsWith("G:") ? { gen: k.slice(2) } : { bank: k })).filter((e) => (e.bank ? BYID[e.bank] : GEN.list.some((g) => g.id === e.gen)));
    runSession(main, seq, `Review (${seq.length} due)`);
  };

  // ---------------------------------------------------------------- WEAK SPOTS
  views.weak = (main) => {
    const weak = weakItems(), total = Object.keys(ITEMS).length;
    const started = Object.keys(ITEMS).filter((id) => S.it[id]).length, mastered = masteredCount();
    const lecRows = allLecs().map((n) => ({ n, ...lecStats(n) })).filter((x) => x.seen).sort((a, b) => a.avg - b.avg);
    const notStarted = allLecs().filter((n) => !lecStats(n).seen);
    main.innerHTML = `<h1>Weak spots</h1><p class="sub">Each checklist item has a mastery score built from your recent answers, weighted toward the latest. Your own "shaky" and "not yet" ratings from the checklist count too.</p>
      <div class="grid g4"><div class="card stat"><div class="v">${weak.length}</div><div class="l">Topics flagged weak</div></div><div class="card stat"><div class="v">${mastered}</div><div class="l">Mastered (≥ 80%, 3+ tries)</div></div><div class="card stat"><div class="v">${started}</div><div class="l">Started</div></div><div class="card stat"><div class="v">${total - started}</div><div class="l">Not started</div></div></div>
      <div class="row" style="margin:16px 0"><a class="btn primary" href="#practice/weak" ${weak.length ? "" : 'aria-disabled="true"'}>Drill my weak spots</a><a class="btn" href="#checklist">Rate topics in the checklist</a></div>
      <div class="grid g2" style="align-items:start">
        <div class="card"><h2>Weakest checklist items</h2>${weak.length ? `<div class="list">${weak.slice(0, 40).map(itemRow).join("")}</div>` : `<div class="empty"><b>Nothing flagged yet</b>Topics show up here once you miss questions on them or rate them shaky.</div>`}</div>
        <div class="card"><h2>By lecture (weakest first)</h2>${lecRows.length ? lecRows.map((x) => `<div style="margin:10px 0"><div class="row small"><a href="#practice/lec-${x.n}" style="color:inherit;text-decoration:none"><b>${x.n === "40" ? "Extras" : "L" + Number(x.n)}</b> ${esc(LEC[x.n].title)}</a><span class="spacer"></span><span class="muted">${pct(x.avg)} · ${x.seen}/${x.total}</span></div><div class="bar" style="margin-top:4px"><i style="width:${x.avg * 100}%;background:${scoreColor(x.avg)}"></i></div></div>`).join("") : `<div class="empty"><b>No data yet</b>Answer a few questions to see per-lecture mastery.</div>`}
        ${notStarted.length ? `<div class="section-label" style="margin-top:18px">Not started</div><div class="chips">${notStarted.map((n) => `<a class="chip" style="text-decoration:none;color:inherit" href="#practice/lec-${n}">${n === "40" ? "Extras" : "L" + Number(n)}</a>`).join("")}</div>` : ""}</div>
      </div>`;
    wireItemRows(main);
  };

  // ---------------------------------------------------------------- CHECKLIST
  views.checklist = (main) => {
    main.innerHTML = `<h1>Lecture checklist</h1><p class="sub">All ${Object.keys(ITEMS).length} items from your topic checklist. Rate each one, and the dot shows your measured mastery. Lectures marked <span class="tag recon">reconstructed</span> had no slides, so their topics are inferred.</p>
      <div class="card" style="margin-bottom:16px"><div class="row"><input type="search" id="cs" placeholder="Search topics (e.g. buffer, Hund, Arrhenius)" style="flex:1;min-width:200px"><div class="seg" id="cf"><button data-v="all" aria-pressed="true">All</button><button data-v="todo">Not rated</button><button data-v="weak">Shaky / not yet</button><button data-v="got">Got it</button></div><button class="btn small" id="expand">Expand all</button></div></div>
      <div id="lecs"></div>`;
    let filter = "all", term = "";
    const draw = () => {
      const t = term.toLowerCase();
      $("#lecs", main).innerHTML = CL.map((L) => {
        const items = L.items.filter((it) => {
          const s = S.self[it.id];
          if (filter === "todo" && s != null) return false;
          if (filter === "weak" && !(s === 0 || s === 1)) return false;
          if (filter === "got" && s !== 2) return false;
          return !t || it.text.toLowerCase().includes(t) || it.id.includes(t);
        });
        if (!items.length) return "";
        const rated = L.items.filter((it) => S.self[it.id] === 2).length, nq = BANK.filter((q) => q.lec === L.n).length;
        return `<details class="lec" ${t || filter !== "all" ? "open" : ""}><summary><span class="num">${L.n === "40" ? "+" : L.n}</span><span><b>${esc(L.title)}</b><div class="muted small">${L.items.length} items · ${nq} questions · ${rated} rated "got it"</div></span><span class="row">${L.reconstructed ? `<span class="tag recon">${L.n === "40" ? "catalog" : "reconstructed"}</span>` : `<span class="tag">slides</span>`}<a class="btn small" href="#practice/lec-${L.n}" onclick="event.stopPropagation()">Practice</a></span></summary>
          <div class="body">${L.note ? `<div class="note">${esc(L.note)}</div>` : ""}${items.map((it) => { const r = S.it[it.id], s = S.self[it.id]; return `<div class="li"><span class="id">${it.id}</span><span class="txt">${esc(it.text)}${it.pages ? ` <span class="muted small">[${esc(it.pages)}]</span>` : ""}<div class="row small" style="margin-top:6px"><span class="selfrate" data-id="${it.id}">${[["0", "Not yet"], ["1", "Shaky"], ["2", "Got it"]].map(([v, l]) => `<button data-v="${v}" aria-pressed="${String(s) === v}">${l}</button>`).join("")}</span><span class="muted">${r ? `<span class="dot" style="background:${scoreColor(r.s)}"></span> ${r.c}/${r.n} right` : "not practiced"}</span></div></span><button class="btn small" data-drill="${it.id}">Drill</button></div>`; }).join("")}</div></details>`;
      }).join("") || `<div class="card empty"><b>No matching topics</b>Try a different search or filter.</div>`;
      $$(".selfrate button", main).forEach((b) => b.addEventListener("click", () => {
        const id = b.parentElement.dataset.id, v = Number(b.dataset.v);
        if (S.self[id] === v) delete S.self[id]; else S.self[id] = v;
        save(); $$("button", b.parentElement).forEach((x) => x.setAttribute("aria-pressed", String(S.self[id]) === x.dataset.v));
      }));
      wireItemRows(main);
    };
    draw();
    let tm; $("#cs", main).addEventListener("input", (e) => { clearTimeout(tm); tm = setTimeout(() => { term = e.target.value.trim(); draw(); }, 150); });
    $$("#cf button", main).forEach((b) => b.addEventListener("click", () => { filter = b.dataset.v; $$("#cf button", main).forEach((x) => x.setAttribute("aria-pressed", x === b)); draw(); }));
    $("#expand", main).addEventListener("click", (e) => { const open = e.target.textContent === "Expand all"; $$("details.lec", main).forEach((d) => (d.open = open)); e.target.textContent = open ? "Collapse all" : "Expand all"; });
  };

  // ---------------------------------------------------------------- BROWSE
  views.browse = (main) => {
    main.innerHTML = `<h1>Browse questions</h1><p class="sub">Search the whole bank. Answers stay hidden until you open them.</p>
      <div class="card" style="margin-bottom:16px"><div class="grid g4" style="align-items:end"><label class="field" style="grid-column:span 2">Search<input type="search" id="bs" placeholder="e.g. Henderson, half-life, formal charge"></label>
      <label class="field">Lecture<select id="bl"><option value="">All lectures</option>${allLecs().map((n) => `<option value="${n}">${esc(lecName(n))}</option>`).join("")}</select></label>
      <label class="field">Show<select id="bt"><option value="">All types</option><option value="mc">Multiple choice</option><option value="tf">True/false</option><option value="num">Calculation</option><option value="frq">Multi-part</option><option value="flag">Flagged only</option><option value="missed">Last answer wrong</option></select></label></div></div>
      <div class="card"><div class="muted small" id="bn"></div><div id="bres"></div><div class="row" style="justify-content:center;margin-top:12px"><button class="btn small" id="more" hidden>Show more</button></div></div>`;
    let limit = 40;
    const draw = () => {
      const t = $("#bs", main).value.trim().toLowerCase(), l = $("#bl", main).value, ty = $("#bt", main).value;
      const res = BANK.filter((q) => {
        if (l && q.lec !== l) return false;
        if (ty === "flag") { if (!S.flags[q.id]) return false; } else if (ty === "missed") { if (!(S.q[q.id] && S.q[q.id].lastOk === false)) return false; } else if (ty && q.type !== ty) return false;
        if (!t) return true;
        return (q.q + " " + q.explain + " " + (q.choices || []).join(" ") + " " + q.items.join(" ")).toLowerCase().includes(t);
      });
      $("#bn", main).textContent = `${res.length} question${res.length === 1 ? "" : "s"}`;
      $("#bres", main).innerHTML = res.slice(0, limit).map((q) => `<div class="bq"><div class="row small muted"><span>${q.id} · ${esc(lecName(q.lec))} · ${typeLabel(q)}</span>${S.flags[q.id] ? '<span class="tag" style="color:var(--warn)">⚑ flagged</span>' : ""}${S.q[q.id] ? `<span class="tag ${S.q[q.id].lastOk ? "good" : "bad"}">${S.q[q.id].c}/${S.q[q.id].n}</span>` : ""}</div><div class="q">${esc(q.q)}</div>${q.type === "mc" ? `<ol type="A">${q.choices.map((c) => `<li>${esc(c)}</li>`).join("")}</ol>` : ""}${q.type === "frq" ? `<ol type="a">${q.parts.map((p) => `<li>${esc(p.q)}</li>`).join("")}</ol>` : ""}<details class="reveal"><summary>Show answer</summary><p class="small"><b>Answer:</b> ${esc(correctText(q))}</p><p class="small">${esc(q.explain)}</p></details></div>`).join("") || `<div class="empty"><b>No matches</b></div>`;
      $("#more", main).hidden = res.length <= limit;
    };
    draw();
    let tm; $("#bs", main).addEventListener("input", () => { clearTimeout(tm); tm = setTimeout(() => { limit = 40; draw(); }, 150); });
    $("#bl", main).addEventListener("change", () => { limit = 40; draw(); });
    $("#bt", main).addEventListener("change", () => { limit = 40; draw(); });
    $("#more", main).addEventListener("click", () => { limit += 40; draw(); });
  };

  // ---------------------------------------------------------------- FORMULAS
  views.formulas = (main) => {
    main.innerHTML = `<h1>Formulas & constants</h1><p class="sub">The equations the checklist uses, grouped by unit. The right column lists the lectures where each one appears. Your exam's formula sheet decides what you get on test day; anything not on it, memorize.</p>
      ${FORM.map((g) => `<div class="card"><h2>${esc(g.unit)}</h2><table class="ftable">${g.rows.map((r) => `<tr><td>${esc(r[0])}</td><td>${esc(r[1])}</td><td>L${esc(r[2])}</td></tr>`).join("")}</table></div>`).join("")}`;
  };

  // ---------------------------------------------------------------- PRACTICE TEST
  let EXAM = null;
  views.test = (main) => {
    if (EXAM && !EXAM.submitted) return drawExam(main);
    let preset = PRESETS[0];
    const custom = new Set(allLecs());
    main.innerHTML = `<h1>Practice test</h1><p class="sub">Exam conditions: no feedback until you submit. Section A is multiple choice and true/false (2 points each). Section B is calculations and multi-part problems (10 points each). Results feed your weak-spot tracking and review queue.</p>
      <div class="grid g3" id="presets">${PRESETS.map((p, k) => `<button class="action" data-k="${k}" style="${k === 0 ? "border-color:var(--accent);outline:2px solid var(--accent)" : ""}"><b>${esc(p.name)}</b><span>${esc(p.desc)}</span></button>`).join("")}</div>
      <div class="card" style="margin-top:16px" id="customBox" hidden><h2>Lectures</h2><div class="chips" id="clecs"></div></div>
      <div class="card" style="margin-top:16px"><div class="grid g4" style="align-items:end">
        <label class="field">Section A (MC/TF)<input type="number" id="na" min="0" max="80"></label>
        <label class="field">Section B (calculations)<input type="number" id="nb" min="0" max="30"></label>
        <label class="field">Time limit (minutes, 0 = untimed)<input type="number" id="tm" min="0" max="300"></label>
        <label class="check" style="padding-bottom:10px"><input type="checkbox" id="tg" checked> Include generated problems in B</label>
      </div><div class="row" style="margin-top:16px"><span class="muted small" id="tinfo"></span><span class="spacer"></span><button class="btn primary" id="start">Start test</button></div></div>`;
    const setPreset = (p) => {
      preset = p;
      $$("#presets .action", main).forEach((b, k) => { const on = PRESETS[k] === p; b.style.borderColor = on ? "var(--accent)" : ""; b.style.outline = on ? "2px solid var(--accent)" : ""; });
      $("#na", main).value = p.a; $("#nb", main).value = p.b; $("#tm", main).value = p.min;
      $("#customBox", main).hidden = p.id !== "custom"; info();
    };
    const lecsOf = () => (preset.id === "custom" ? [...custom] : allLecs().filter((n) => +n >= preset.from && +n <= preset.to));
    const info = () => {
      const L = lecsOf(), a = poolFor(L, ["mc", "tf"]).length, b = poolFor(L, ["num", "frq"]).length, g = $("#tg", main).checked ? gensFor(L).length : 0;
      const na = +$("#na", main).value || 0, nb = +$("#nb", main).value || 0;
      $("#tinfo", main).textContent = `${L.length} lecture${L.length === 1 ? "" : "s"} · pool: ${a} MC/TF, ${b} calculation${g ? ` + ${g} generators` : ""} · ${na * 2 + nb * 10} points total`;
      $("#start", main).disabled = !L.length || (na === 0 && nb === 0);
    };
    const drawCustom = () => {
      $("#clecs", main).innerHTML = allLecs().map((n) => `<span class="chip" role="button" tabindex="0" data-lec="${n}" aria-pressed="${custom.has(n)}" title="${esc(lecName(n))}">${n === "40" ? "Extras" : "L" + Number(n)}</span>`).join("");
      $$("#clecs .chip", main).forEach((c) => c.addEventListener("click", () => { custom.has(c.dataset.lec) ? custom.delete(c.dataset.lec) : custom.add(c.dataset.lec); drawCustom(); info(); }));
    };
    drawCustom();
    $$("#presets .action", main).forEach((b) => b.addEventListener("click", () => setPreset(PRESETS[+b.dataset.k])));
    ["#na", "#nb", "#tm", "#tg"].forEach((s) => $(s, main).addEventListener("input", info));
    setPreset(PRESETS[0]);
    $("#start", main).addEventListener("click", () => {
      const L = lecsOf(), na = Math.max(0, +$("#na", main).value || 0), nb = Math.max(0, +$("#nb", main).value || 0), mins = Math.max(0, +$("#tm", main).value || 0);
      const A = stratified(poolFor(L, ["mc", "tf"]), na).map((q) => ({ bank: q.id, sec: "A", pts: 2 }));
      let bpool = stratified(poolFor(L, ["num", "frq"]), nb).map((q) => ({ bank: q.id }));
      if ($("#tg", main).checked) {
        const gens = shuffle(gensFor(L)), nGen = Math.min(gens.length, Math.round(nb * 0.4), nb);
        bpool = shuffle(bpool).slice(0, Math.max(0, nb - nGen)).concat(gens.slice(0, nGen).map((g) => ({ gen: g.id })));
        while (bpool.length < nb && gens.length) bpool.push({ gen: gens[bpool.length % gens.length].id });
      }
      const B = bpool.slice(0, nb).map((e) => Object.assign(e, { sec: "B", pts: 10 }));
      B.forEach((e) => resolve(e));
      EXAM = { title: preset.id === "custom" ? "Custom test" : preset.name, list: A.concat(B), cur: 0, start: Date.now(), limit: mins * 60000, submitted: false };
      EXAM.list.forEach((e) => (e.st = { ans: null, parts: [], flag: false }));
      if (!EXAM.list.length) { EXAM = null; return toast("No questions match those lectures."); }
      drawExam(main);
    });
  };
  /** Pick n questions spread evenly across lectures. */
  function stratified(pool, n) {
    const by = {}; shuffle(pool).forEach((q) => (by[q.lec] = by[q.lec] || []).push(q));
    const lecs = shuffle(Object.keys(by)), out = [];
    while (out.length < n && lecs.some((l) => by[l].length)) for (const l of lecs) { if (out.length >= n) break; if (by[l].length) out.push(by[l].pop()); }
    return out.sort((a, b) => a.lec.localeCompare(b.lec));
  }
  function drawExam(main) {
    if (cleanup) { cleanup(); cleanup = null; }
    const E = EXAM, ent = E.list[E.cur], q = resolve(ent);
    const secIdx = E.list.filter((e) => e.sec === ent.sec).indexOf(ent) + 1;
    main.innerHTML = `<div class="exam-top"><b>${esc(E.title)}</b><span class="spacer"></span><span class="timer" id="timer"></span><button class="btn small" id="sub">Submit test</button></div>
      <div class="grid" style="grid-template-columns:minmax(0,1fr) 260px;align-items:start" id="eg">
        <div class="card"><div class="qmeta"><span class="tag acc">Section ${ent.sec} · ${secIdx}</span><span>${ent.pts} pts</span><span>${esc(lecName(q.lec))}</span><span class="spacer"></span><button class="btn small flag-btn" id="fl" aria-pressed="${ent.st.flag}">⚑ ${ent.st.flag ? "Marked" : "Mark for review"}</button></div>
          <div id="eq"></div>
          <div class="qfoot"><button class="btn" id="prev" ${E.cur === 0 ? "disabled" : ""}>← Previous</button><span class="spacer"></span><button class="btn primary" id="nx">${E.cur + 1 < E.list.length ? "Next →" : "Review & submit"}</button></div></div>
        <div class="card"><h3>Questions</h3><div id="ng"></div><p class="muted small" style="margin-bottom:0">Filled = answered · dot = marked</p></div>
      </div>`;
    if (window.innerWidth < 820) $("#eg", main).style.gridTemplateColumns = "1fr";
    const drawNav = () => {
      let h = "";
      ["A", "B"].forEach((sec) => {
        const ents = E.list.map((e, k) => [e, k]).filter(([e]) => e.sec === sec);
        if (!ents.length) return;
        h += `<div class="section-label">Section ${sec}</div><div class="navgrid">${ents.map(([e, k], j) => `<button class="${answered(resolve(e), e.st) ? "done" : ""} ${k === E.cur ? "cur" : ""} ${e.st.flag ? "flag" : ""}" data-k="${k}" aria-label="Question ${j + 1}">${j + 1}</button>`).join("")}</div>`;
      });
      const ng = $("#ng", main); if (!ng) return;
      ng.innerHTML = h;
      $$("#ng button", main).forEach((b) => b.addEventListener("click", () => { E.cur = +b.dataset.k; drawExam(main); }));
    };
    renderQuestion($("#eq", main), q, { state: ent.st, reveal: false, onChange: (typing) => { if (!typing) drawNav(); else drawNavSoon(); } });
    let nt; const drawNavSoon = () => { clearTimeout(nt); nt = setTimeout(drawNav, 250); };
    drawNav();
    $("#prev", main).addEventListener("click", () => { E.cur--; drawExam(main); });
    $("#nx", main).addEventListener("click", () => { if (E.cur + 1 < E.list.length) { E.cur++; drawExam(main); } else trySubmit(); });
    $("#fl", main).addEventListener("click", () => { ent.st.flag = !ent.st.flag; drawExam(main); });
    const trySubmit = async () => {
      const blank = E.list.filter((e) => !answered(resolve(e), e.st)).length;
      if (await confirmBox("Submit test?", blank ? `${blank} question${blank > 1 ? "s are" : " is"} unanswered and will score zero.` : "All questions answered. You can't change answers after submitting.", "Submit")) submitExam(main);
    };
    $("#sub", main).addEventListener("click", trySubmit);
    const tick = () => {
      const el = $("#timer", main); if (!el) return;
      const used = Date.now() - E.start;
      if (E.limit) {
        const left = Math.max(0, E.limit - used), m = Math.floor(left / 60000), s = Math.floor((left % 60000) / 1000);
        el.textContent = `${m}:${String(s).padStart(2, "0")} left`; el.classList.toggle("low", left < 5 * 60000);
        if (left <= 0) { submitExam(main); toast("Time's up! Test submitted."); }
      } else { const m = Math.floor(used / 60000), s = Math.floor((used % 60000) / 1000); el.textContent = `${m}:${String(s).padStart(2, "0")} elapsed`; }
    };
    tick();
    const iv = setInterval(tick, 1000);
    cleanup = () => clearInterval(iv);
  }
  function submitExam(main) {
    const E = EXAM; if (!E || E.submitted) return;
    if (cleanup) { cleanup(); cleanup = null; }
    E.submitted = true; E.secs = Math.round((Date.now() - E.start) / 1000);
    let earned = 0, max = 0; const sec = { A: [0, 0], B: [0, 0] }, byLec = {};
    E.list.forEach((e) => {
      const q = resolve(e), fr = grade(q, e.st);
      e.frac = fr == null ? 0 : fr; e.blank = fr == null;
      const pts = e.pts * e.frac; earned += pts; max += e.pts; sec[e.sec][0] += pts; sec[e.sec][1] += e.pts;
      const b = byLec[q.lec] || (byLec[q.lec] = [0, 0]); b[0] += pts; b[1] += e.pts;
      record(q, e.frac, false);
    });
    E.earned = earned; E.max = max; E.byLec = byLec; E.sec = sec;
    S.tests.push({ date: Date.now(), title: E.title, earned, max, pct: max ? earned / max : 0, n: E.list.length, secs: E.secs });
    if (S.tests.length > 50) S.tests = S.tests.slice(-50);
    save();
    drawResults(main);
  }
  function drawResults(main, onlyMissed) {
    const E = EXAM, p = E.max ? E.earned / E.max : 0;
    const lecs = Object.entries(E.byLec).sort((a, b) => a[1][0] / a[1][1] - b[1][0] / b[1][1]);
    const missedItems = new Set();
    E.list.forEach((e) => { if (e.frac < 0.999) resolve(e).items.forEach((i) => missedItems.add(i)); });
    main.innerHTML = `<div class="card"><div class="row" style="gap:28px;align-items:flex-end"><div><div class="muted small">${esc(E.title)} · ${Math.floor(E.secs / 60)} min ${E.secs % 60} s</div><div class="score-big">${pct(p)}</div><div class="muted">${E.earned.toFixed(1)} / ${E.max} points</div></div>
      <div><div class="section-label">Section A</div><b>${E.sec.A[1] ? `${E.sec.A[0].toFixed(0)} / ${E.sec.A[1]}` : "—"}</b></div><div><div class="section-label">Section B</div><b>${E.sec.B[1] ? `${E.sec.B[0].toFixed(1)} / ${E.sec.B[1]}` : "—"}</b></div>
      <span class="spacer"></span><div class="row"><button class="btn" id="again">New test</button>${missedItems.size ? `<button class="btn primary" id="drill">Drill missed topics (${missedItems.size})</button>` : ""}</div></div></div>
      <div class="grid g2" style="align-items:start;margin-top:16px">
        <div class="card"><h2>By lecture (weakest first)</h2>${lecs.map(([l, [c, t]]) => `<div style="margin:8px 0"><div class="row small"><span>${esc(lecName(l))}</span><span class="spacer"></span><span class="muted">${c.toFixed(1)}/${t}</span></div><div class="bar" style="margin-top:4px"><i style="width:${(c / t) * 100}%;background:${scoreColor(c / t)}"></i></div></div>`).join("")}</div>
        <div class="card"><h2>Answer map</h2>${["A", "B"].map((s) => { const ents = E.list.map((e, k) => [e, k]).filter(([e]) => e.sec === s); return ents.length ? `<div class="section-label">Section ${s}</div><div class="navgrid">${ents.map(([e, k], j) => `<button class="${e.frac >= 0.999 ? "right" : e.frac > 0 ? "partial" : "wrong"}" data-k="${k}" title="${e.blank ? "Unanswered" : ""}">${j + 1}</button>`).join("")}</div>` : ""; }).join("")}<p class="muted small">Green = full credit, amber = partial, red = wrong or blank. Click to jump to a question.</p></div>
      </div>
      <div class="card" style="margin-top:16px"><div class="row"><h2 style="margin:0">Question review</h2><span class="spacer"></span><label class="check small"><input type="checkbox" id="om" ${onlyMissed ? "checked" : ""}> Missed only</label></div><div id="rv"></div></div>`;
    $("#rv", main).innerHTML = E.list.map((e, k) => {
      if (onlyMissed && e.frac >= 0.999) return "";
      const q = resolve(e), ents = E.list.filter((x) => x.sec === e.sec), j = ents.indexOf(e) + 1;
      return `<div class="bq" id="r${k}"><div class="row small"><b>${e.sec}${j}</b><span class="muted">${esc(lecName(q.lec))} · ${(e.pts * e.frac).toFixed(e.sec === "B" ? 1 : 0)}/${e.pts} pts</span>${e.blank ? '<span class="tag bad">blank</span>' : ""}</div><div class="rq" data-k="${k}"></div><div class="feedback ${e.frac >= 0.999 ? "ok" : "no"}" style="margin-top:10px"><div class="ans"><b>Answer:</b> ${esc(correctText(q))}</div><div class="why small">${esc(q.explain)}</div></div></div>`;
    }).join("");
    $$(".rq", main).forEach((el) => { const e = E.list[+el.dataset.k]; renderQuestion(el, resolve(e), { state: e.st, reveal: true }); });
    $$(".navgrid button", main).forEach((b) => b.addEventListener("click", () => { const t = $("#r" + b.dataset.k, main); if (!t) { drawResults(main, false); } const t2 = $("#r" + b.dataset.k, main); t2 && t2.scrollIntoView({ behavior: "smooth", block: "start" }); }));
    $("#om", main).addEventListener("change", (ev) => drawResults(main, ev.target.checked));
    $("#again", main).addEventListener("click", () => { EXAM = null; route(); });
    const d = $("#drill", main); if (d) d.addEventListener("click", () => { const ids = [...missedItems]; EXAM = null; startItemSession(main, ids, "Drill: topics missed on the test", Math.min(20, Math.max(10, ids.length))); });
  }

  // ---------------------------------------------------------------- theme + boot
  function applyTheme() {
    const t = S.theme;
    if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t);
  }
  function wireTheme() {
    $("#theme-btn").addEventListener("click", () => {
      const sysDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
      const curDark = S.theme === "dark" || (S.theme === "auto" && sysDark);
      S.theme = curDark ? "light" : "dark"; save(); applyTheme();
    });
  }
  window.addEventListener("beforeunload", (e) => { if (EXAM && !EXAM.submitted) { e.preventDefault(); e.returnValue = ""; } });

  async function boot() {
    load(); applyTheme(); wireTheme();
    try {
      const [b, c] = await Promise.all([fetch("data/bank.json").then((r) => r.json()), fetch("data/checklist.json").then((r) => r.json())]);
      BANK = b; CL = c;
    } catch (e) {
      $("#view").innerHTML = `<div class="card empty"><b>Couldn't load the question bank</b>Open this site from its web address (GitHub Pages), not as a local file.</div>`;
      return;
    }
    BANK.forEach((q) => (BYID[q.id] = q));
    CL.forEach((L) => { LEC[L.n] = L; L.items.forEach((it) => (ITEMS[it.id] = it)); });
    // drop review entries for questions that no longer exist
    Object.keys(S.rv).forEach((k) => { if (!(k.startsWith("G:") ? GEN.list.some((g) => "G:" + g.id === k) : BYID[k])) delete S.rv[k]; });
    updateBadge();
    window.addEventListener("hashchange", route);
    route();
  }
  boot();
})();
