/*
 * Funktionsplotter (GeoGebra-Stil) auf Basis von JSXGraph.
 *
 * Aufbau je Plotter: Werkzeugleiste · Zeichenfläche · ein-/ausklappbare Seitenleiste mit den Funktionen.
 * Je Funktion: Gleichung (antippen = bearbeiten), „Parameter“ (Regler für m, b bzw. a, b, c / a, d, e …)
 * und „Werte durchgehen“ (Punkt gleitet auf dem Graphen, Hilfslinien zu beiden Achsen, Wertetabelle).
 * Skizzen-Modus: Graph mit Maus/Finger zeichnen → Funktionsart erkennen, Koeffizienten runden, einrasten.
 *
 * Eingaben werden mit einem eigenen kleinen Parser gelesen (kein eval): 2x+1, x^2-3, 1/2x, 3(x-1)^2,
 * 0,5x, sin(x), sqrt(x), 2^x, |x|, pi, e.
 */
(function () {
  'use strict';

  const COLORS = ['#3b5bdb', '#e8590c', '#2b8a3e', '#ae3ec9', '#c92a2a', '#0c8599'];
  const NAMES = ['f', 'g', 'h', 'k', 'p', 'q', 'r', 's'];
  const FUNCS = { sin: Math.sin, cos: Math.cos, tan: Math.tan, sqrt: Math.sqrt, wurzel: Math.sqrt, exp: Math.exp,
    ln: Math.log, log: Math.log10, lg: Math.log10, abs: Math.abs, betrag: Math.abs };
  const CONSTS = { pi: Math.PI, e: Math.E };

  // ------------------------------------------------------------------ Zahlen hübsch (deutsch)
  function num(v, digits = 2) {
    if (!Number.isFinite(v)) return '–';
    const r = Math.round(v * 10 ** digits) / 10 ** digits;
    return (Object.is(r, -0) ? 0 : r).toLocaleString('de-DE', { maximumFractionDigits: digits });
  }
  const minus = s => String(s).replace(/^-/, '−');

  // ------------------------------------------------------------------ Parser
  function tokenize(src) {
    const s = src.replace(/·|×/g, '*').replace(/÷|:/g, '/').replace(/−|–/g, '-').replace(/²/g, '^2').replace(/³/g, '^3')
      .replace(/√/g, 'sqrt').replace(/π/g, 'pi');
    const out = [];
    let i = 0;
    while (i < s.length) {
      const c = s[i];
      if (/\s/.test(c)) { i++; continue; }
      const m = s.slice(i).match(/^(\d+(?:[.,]\d+)?|[.,]\d+)/);
      if (m) { out.push({ t: 'num', v: parseFloat(m[1].replace(',', '.')) }); i += m[1].length; continue; }
      const w = s.slice(i).match(/^[A-Za-zäöüÄÖÜ]+/);
      if (w) {
        // „mx“ → m·x, „sinx“ → sin·x; bekannte Namen zuerst
        let word = w[0];
        i += word.length;
        while (word) {
          const known = Object.keys(FUNCS).concat(Object.keys(CONSTS)).filter(k => word.toLowerCase().startsWith(k)).sort((a, b) => b.length - a.length)[0];
          if (known) { out.push({ t: FUNCS[known] ? 'fn' : 'const', v: known }); word = word.slice(known.length); }
          else { out.push({ t: 'id', v: word[0] }); word = word.slice(1); }
        }
        continue;
      }
      if ('+-*/^()|'.includes(c)) { out.push({ t: c }); i++; continue; }
      throw new Error(`Unbekanntes Zeichen „${c}“`);
    }
    return out;
  }
  function parse(src) {
    const toks = tokenize(src);
    let p = 0;
    const peek = () => toks[p] || { t: 'end' };
    const take = (t) => { if (peek().t !== t) throw new Error(t === ')' ? 'Klammer fehlt' : `„${t}“ erwartet`); return toks[p++]; };
    const startsFactor = tk => ['num', 'id', 'fn', 'const', '('].includes(tk.t) || (tk.t === '|' && !inAbs);
    let inAbs = 0;
    function expr() {
      let a = term();
      while (peek().t === '+' || peek().t === '-') { const op = toks[p++].t; a = { k: 'bin', op, a, b: term() }; }
      return a;
    }
    function term() {
      let a = unary();
      for (;;) {
        const tk = peek();
        if (tk.t === '*' || tk.t === '/') { p++; a = { k: 'bin', op: tk.t, a, b: unary() }; }
        else if (startsFactor(tk)) a = { k: 'bin', op: '*', a, b: power(), implicit: true };
        else return a;
      }
    }
    function unary() {
      if (peek().t === '-') { p++; return { k: 'neg', a: unary() }; }
      if (peek().t === '+') { p++; return unary(); }
      return power();
    }
    function power() {
      const base = atom();
      if (peek().t === '^') { p++; return { k: 'pow', a: base, b: unary() }; }
      return base;
    }
    function atom() {
      const tk = toks[p++];
      if (!tk) throw new Error('Term ist unvollständig');
      switch (tk.t) {
        case 'num': return { k: 'num', v: tk.v };
        case 'const': return { k: 'const', v: tk.v };
        case 'id': return tk.v === 'x' ? { k: 'x' } : { k: 'par', v: tk.v };
        case 'fn': {
          if (peek().t === '(') { p++; const a = expr(); take(')'); return { k: 'call', f: tk.v, a }; }
          return { k: 'call', f: tk.v, a: power() };
        }
        case '(': { const a = expr(); take(')'); return a; }
        case '|': { inAbs++; const a = expr(); inAbs--; take('|'); return { k: 'call', f: 'abs', a }; }
        default: throw new Error(`„${tk.t}“ an dieser Stelle verstehe ich nicht`);
      }
    }
    const tree = expr();
    if (p < toks.length) throw new Error(`„${toks[p].t === 'num' ? toks[p].v : toks[p].v || toks[p].t}“ passt hier nicht`);
    return tree;
  }
  function compile(node) {
    switch (node.k) {
      case 'num': return () => node.v;
      case 'const': { const v = CONSTS[node.v]; return () => v; }
      case 'x': return (x) => x;
      case 'par': return (x, P) => (P[node.v] ?? 0);
      case 'neg': { const a = compile(node.a); return (x, P) => -a(x, P); }
      case 'pow': { const a = compile(node.a), b = compile(node.b); return (x, P) => Math.pow(a(x, P), b(x, P)); }
      case 'call': { const f = FUNCS[node.f], a = compile(node.a); return (x, P) => f(a(x, P)); }
      case 'bin': {
        const a = compile(node.a), b = compile(node.b);
        return node.op === '+' ? (x, P) => a(x, P) + b(x, P) : node.op === '-' ? (x, P) => a(x, P) - b(x, P)
          : node.op === '*' ? (x, P) => a(x, P) * b(x, P) : (x, P) => a(x, P) / b(x, P);
      }
    }
    throw new Error('?');
  }
  function params(node, set = new Set()) {
    if (node.k === 'par') set.add(node.v);
    for (const c of ['a', 'b']) if (node[c]) params(node[c], set);
    return set;
  }
  // Term als HTML (Hochzahlen, Malpunkt nur wo nötig)
  const PREC = { '+': 1, '-': 1, '*': 2, '/': 2 };
  function show(node, P) {
    const prec = n => n.k === 'bin' ? PREC[n.op] : n.k === 'neg' ? 1.5 : n.k === 'pow' ? 3 : 4;
    const wrap = (n, min) => prec(n) < min ? `(${show(n, P)})` : show(n, P);
    switch (node.k) {
      case 'num': return minus(num(node.v, 4));
      case 'const': return node.v === 'pi' ? 'π' : 'e';
      case 'x': return '<i>x</i>';
      case 'par': return `<i>${node.v}</i>`;
      case 'neg': return `−${wrap(node.a, 2)}`;
      case 'pow': return `${wrap(node.a, 4)}<sup>${show(node.b, P)}</sup>`;
      case 'call':
        if (node.f === 'abs') return `|${show(node.a, P)}|`;
        if (node.f === 'exp') return `e<sup>${show(node.a, P)}</sup>`;
        if (node.f === 'sqrt' || node.f === 'wurzel') return `√(${show(node.a, P)})`;
        return `${node.f}(${show(node.a, P)})`;
      case 'bin': {
        if (node.op === '*') {
          const dot = node.a.k === 'num' && (node.b.k === 'num' || node.b.k === 'neg') || node.b.k === 'num';
          const gap = dot ? ' · ' : node.b.k === 'call' && node.b.f !== 'abs' ? '\u2009' : '';   // a sin(x), nicht „asin(x)“
          // führende negative Zahl ohne Klammer: −0,2x statt (−0,2)x
          const left = node.a.k === 'neg' && node.a.a.k === 'num' ? show(node.a, P) : wrap(node.a, 2);
          return `${left}${gap}${wrap(node.b, 2.5)}`;
        }
        if (node.op === '/') return `${wrap(node.a, 2)} : ${wrap(node.b, 2.5)}`;
        const right = show(node.b, P);
        return `${show(node.a, P)} ${node.op === '-' ? '−' : '+'} ${prec(node.b) <= 1 && node.op === '-' ? `(${right})` : right}`;
      }
    }
    return '';
  }

  // ------------------------------------------------------------------ Funktionsarten
  // Jede Art kennt ihre Parameter, wertet aus und schreibt die Gleichung.
  const coef = (v, first, sym) => {     // Koeffizient vor einem Symbol: 1x → x, −1x → −x
    const a = Math.abs(v), s = v < 0 ? (first ? '−' : ' − ') : (first ? '' : ' + ');
    return s + (a === 1 && sym ? '' : num(a)) + (sym || '');
  };
  const X = '<i>x</i>';
  const KINDS = {
    linear: {
      label: 'lineare Funktion', form: '<i>m</i> · <i>x</i> + <i>b</i>', params: ['m', 'b'],
      f: (x, P) => P.m * x + P.b,
      eq: P => P.m === 0 ? minus(num(P.b)) : coef(P.m, true, X) + (P.b ? coef(P.b, false) : ''),
      info: P => `Steigung <i>m</i> = ${minus(num(P.m))}, y-Achsenabschnitt <i>b</i> = ${minus(num(P.b))}`,
    },
    quad: {
      label: 'quadratische Funktion', form: '<i>a</i> · <i>x</i><sup>2</sup> + <i>b</i> · <i>x</i> + <i>c</i>', params: ['a', 'b', 'c'],
      f: (x, P) => P.a * x * x + P.b * x + P.c,
      eq: P => coef(P.a, true, `${X}<sup>2</sup>`) + (P.b ? coef(P.b, false, X) : '') + (P.c ? coef(P.c, false) : ''),
      info: P => { const d = -P.b / (2 * P.a), e = P.c - P.b * P.b / (4 * P.a); return `Scheitelpunkt S(${minus(num(d))} | ${minus(num(e))}), nach ${P.a > 0 ? 'oben' : 'unten'} geöffnet`; },
    },
    vertex: {
      label: 'quadratische Funktion', form: '<i>a</i> · (<i>x</i> − <i>d</i>)<sup>2</sup> + <i>e</i>', params: ['a', 'd', 'e'],
      f: (x, P) => P.a * (x - P.d) ** 2 + P.e,
      eq: P => (P.a === 1 ? '' : P.a === -1 ? '−' : minus(num(P.a))) + (P.d ? `(${X} ${P.d > 0 ? '−' : '+'} ${num(Math.abs(P.d))})` : X) + '<sup>2</sup>' + (P.e ? coef(P.e, false) : ''),
      info: P => `Scheitelpunkt S(${minus(num(P.d))} | ${minus(num(P.e))}), nach ${P.a > 0 ? 'oben' : 'unten'} geöffnet${Math.abs(P.a) > 1 ? ', gestreckt' : Math.abs(P.a) < 1 ? ', gestaucht' : ''}`,
    },
    exp: {
      label: 'Exponentialfunktion', form: '<i>a</i> · <i>b</i><sup><i>x</i></sup>', params: ['a', 'b'],
      f: (x, P) => P.a * Math.pow(P.b, x),
      eq: P => (P.a === 1 ? '' : P.a === -1 ? '−' : `${minus(num(P.a))} · `) + `${num(P.b)}<sup><i>x</i></sup>`,
      info: P => `Startwert <i>a</i> = ${minus(num(P.a))}, Wachstumsfaktor <i>b</i> = ${num(P.b)}${P.b > 1 ? ' (Wachstum)' : P.b < 1 ? ' (Abnahme)' : ''}`,
    },
  };
  // Regler-Bereiche
  const RANGE = { m: [-10, 10, .1], b: [-10, 10, .1], a: [-5, 5, .05], c: [-10, 10, .1], d: [-10, 10, .1], e: [-10, 10, .1] };
  const rangeOf = (kind, p) => kind === 'exp' && p === 'b' ? [0.05, 5, .05] : RANGE[p] || [-10, 10, .1];

  // Art einer (parameterfreien) Funktion an Stützstellen erkennen
  function recognize(fn) {
    const xs = [-3, -2, -1, 0, 1, 2, 3, 0.5, -1.5];
    const ys = xs.map(x => fn(x));
    if (ys.some(y => !Number.isFinite(y))) return null;
    const scale = Math.max(1, ...ys.map(Math.abs));
    const ok = g => xs.every((x, i) => Math.abs(g(x) - ys[i]) < 1e-9 * scale);
    const r = v => Math.round(v * 1e9) / 1e9;
    const f0 = fn(0), f1 = fn(1), fm = fn(-1);
    const m = r(f1 - f0), b = r(f0);
    if (ok(x => m * x + b)) return { kind: 'linear', P: { m, b } };
    const a = r((f1 + fm - 2 * f0) / 2), bb = r((f1 - fm) / 2), c = r(f0);
    if (a !== 0 && ok(x => a * x * x + bb * x + c)) return { kind: 'quad', P: { a, b: bb, c } };
    if (f0 !== 0 && f1 / f0 > 0 && Math.abs(f1 / f0 - 1) > 1e-9) {
      const q = r(f1 / f0);
      if (ok(x => f0 * Math.pow(q, x))) return { kind: 'exp', P: { a: r(f0), b: q } };
    }
    return null;
  }
  function toVertex(P) { const d = -P.b / (2 * P.a); return { a: P.a, d, e: P.c - P.a * d * d }; }
  function toNormal(P) { return { a: P.a, b: -2 * P.a * P.d, c: P.a * P.d * P.d + P.e }; }

  // ------------------------------------------------------------------ Skizze → Funktion
  function solve3(M, v) {   // Gauß für 3×3
    const A = M.map((row, i) => [...row, v[i]]);
    for (let i = 0; i < 3; i++) {
      let piv = i;
      for (let r = i + 1; r < 3; r++) if (Math.abs(A[r][i]) > Math.abs(A[piv][i])) piv = r;
      [A[i], A[piv]] = [A[piv], A[i]];
      if (Math.abs(A[i][i]) < 1e-12) return null;
      for (let r = 0; r < 3; r++) if (r !== i) { const f = A[r][i] / A[i][i]; for (let c = i; c < 4; c++) A[r][c] -= f * A[i][c]; }
    }
    return [0, 1, 2].map(i => A[i][3] / A[i][i]);
  }
  const roundTo = (v, step) => Math.round(v / step) * step;
  function fitSketch(pts, view) {
    const n = pts.length;
    if (n < 6) return null;
    const span = Math.max(...pts.map(p => p[0])) - Math.min(...pts.map(p => p[0]));
    if (span < (view.xmax - view.xmin) * 0.12) return null;   // zu kurz / senkrecht
    const yr = view.ymax - view.ymin;
    const rmse = g => Math.sqrt(pts.reduce((s, [x, y]) => s + (g(x) - y) ** 2, 0) / n) / yr;
    const cands = [];
    // linear
    let sx = 0, sy = 0, sxx = 0, sxy = 0;
    for (const [x, y] of pts) { sx += x; sy += y; sxx += x * x; sxy += x * y; }
    const m = (n * sxy - sx * sy) / (n * sxx - sx * sx), b = (sy - m * sx) / n;
    const lin = { kind: 'linear', P: { m: roundTo(m, Math.abs(m) < 2 ? 0.25 : 0.5), b: roundTo(b, 0.5) } };
    cands.push({ ...lin, raw: rmse(x => m * x + b), err: rmse(x => KINDS.linear.f(x, lin.P)) });
    // quadratisch (Scheitelpunktform gerundet)
    const S = [0, 0, 0, 0, 0], T = [0, 0, 0];
    for (const [x, y] of pts) { for (let k = 0; k <= 4; k++) S[k] += x ** k; for (let k = 0; k <= 2; k++) T[k] += y * x ** k; }
    const q = solve3([[S[4], S[3], S[2]], [S[3], S[2], S[1]], [S[2], S[1], S[0]]], [T[2], T[1], T[0]]);
    if (q && Math.abs(q[0]) > 1e-6) {
      const V = toVertex({ a: q[0], b: q[1], c: q[2] });
      const a = Math.abs(V.a) < 1 ? roundTo(V.a, 0.25) || Math.sign(V.a) * 0.25 : roundTo(V.a, 0.5);
      const P = { a, d: roundTo(V.d, 0.5), e: roundTo(V.e, 0.5) };
      cands.push({ kind: 'vertex', P, raw: rmse(x => q[0] * x * x + q[1] * x + q[2]), err: rmse(x => KINDS.vertex.f(x, P)) });
    }
    // exponentiell (nur wenn alle y gleiches Vorzeichen)
    if (pts.every(p => p[1] > 0.05) || pts.every(p => p[1] < -0.05)) {
      const sgn = Math.sign(pts[0][1]);
      let lx = 0, ly = 0, lxx = 0, lxy = 0;
      for (const [x, y] of pts) { const L = Math.log(sgn * y); lx += x; ly += L; lxx += x * x; lxy += x * L; }
      const k = (n * lxy - lx * ly) / (n * lxx - lx * lx), c = (ly - k * lx) / n;
      const bq = Math.exp(k), a0 = sgn * Math.exp(c);
      if (Math.abs(bq - 1) > 0.08) {
        const P = { a: roundTo(a0, 0.5) || sgn * 0.5, b: roundTo(bq, bq < 1 ? 0.1 : 0.5) || 0.1 };
        cands.push({ kind: 'exp', P, raw: rmse(x => a0 * bq ** x), err: rmse(x => KINDS.exp.f(x, P)) });
      }
    }
    // Einfachstes Modell, das (fast) so gut passt wie das beste
    const best = Math.min(...cands.map(c => c.raw));
    if (best > 0.12) return null;   // passt zu keiner bekannten Art
    const order = ['linear', 'vertex', 'exp'];
    cands.sort((x, y) => order.indexOf(x.kind) - order.indexOf(y.kind));
    const pick = cands.find(c => c.raw <= best * 1.6 + 0.012) || cands[0];
    return pick;
  }

  // ------------------------------------------------------------------ ein Plotter
  let uid = 0;
  function Plotter(host) {
    const conf = JSON.parse(host.dataset.config || '{}');
    const O = conf.options || {};
    const flag = (k, d) => (O[k] === undefined ? d : !/^(false|nein|no|0)$/i.test(O[k]));
    const bb = (O.bereich || '-6, 6, -4, 6').split(/[,;]\s*|\s+/).map(Number);
    const view = { xmin: bb[0], xmax: bb[1], ymin: bb[2], ymax: bb[3] };
    const height = parseInt(O.hoehe || O.height || '420', 10);
    const canEdit = flag('bearbeiten', true), canSketch = flag('skizze', true);
    const id = `fp-board-${++uid}`;
    const funcs = [];
    let board = null, sketching = false;

    host.innerHTML = `
      <div class="fp-toolbar">
        ${canSketch ? '<button type="button" class="fp-btn fp-sketch" title="Graph mit Maus oder Finger einzeichnen">✏️ Skizzieren</button>' : ''}
        ${canEdit ? '<button type="button" class="fp-btn fp-add" title="Neue Funktion">＋ Funktion</button>' : ''}
        <span class="fp-spacer"></span>
        <button type="button" class="fp-btn fp-icon fp-home" title="Ansicht zurücksetzen">⌂</button>
        <button type="button" class="fp-btn fp-icon fp-max" title="Vergrößern (Esc: zurück)">⛶</button>
        <button type="button" class="fp-btn fp-icon fp-side-toggle" title="Seitenleiste ein-/ausblenden">☰</button>
      </div>
      <div class="fp-main">
        <div class="fp-board-wrap"><div id="${id}" class="jxgbox fp-board" style="height:${height}px"></div>
          <div class="fp-hint" hidden></div></div>
        <aside class="fp-side"><div class="fp-list"></div></aside>
      </div>`;
    const $ = sel => host.querySelector(sel);
    const list = $('.fp-list');
    const side = $('.fp-side');
    side.style.maxHeight = height + 'px';
    if (/^(zu|closed|false)$/i.test(O.seitenleiste || '')) host.classList.add('fp-side-closed');

    board = JXG.JSXGraph.initBoard(id, {
      boundingbox: [view.xmin, view.ymax, view.xmax, view.ymin], axis: true, grid: false,
      showCopyright: false, showNavigation: false, keepAspectRatio: false,
      pan: { enabled: true, needTwoFingers: false, needShift: false },
      zoom: { enabled: true, wheel: true, needShift: false, pinch: true },
      defaultAxes: { x: { ticks: { insertTicks: true, majorHeight: 8, minorTicks: 0, label: { fontSize: 12 } }, name: 'x', withLabel: true, label: { position: 'rt', offset: [-14, 14] } },
        y: { ticks: { insertTicks: true, majorHeight: 8, minorTicks: 0, label: { fontSize: 12 } }, name: 'y', withLabel: true, label: { position: 'rt', offset: [10, -6] } } },
    });

    // ---------- Funktionen
    function makeFunc(text, startP) {
      // „f(x) = …“, „y = …“ oder nur der Term; Parameter-Startwerte „| m = 2, b = 1“
      let [termPart, parPart] = text.split('|');
      let name = null;
      const head = termPart.match(/^\s*([a-zA-Z])\s*\(\s*x\s*\)\s*=\s*/) || termPart.match(/^\s*(y)\s*=\s*/);
      if (head) { name = head[1] === 'y' ? null : head[1]; termPart = termPart.slice(head[0].length); }
      const tree = parse(termPart);
      const names = [...params(tree)];
      const P = {};
      for (const n of names) P[n] = 1;
      if (parPart) for (const kv of parPart.split(/[,;]/)) {
        const m = kv.match(/^\s*([a-zA-Z])\s*=\s*(-?[\d.,]+)\s*$/);
        if (m) P[m[1]] = parseFloat(m[2].replace(',', '.'));
      }
      Object.assign(P, startP || {});
      const fn = compile(tree);
      const F = { src: termPart.trim(), tree, P, kind: null };
      // Terme mit e (e^x, exp) nicht in a · bˣ umwandeln – sonst stünde dort 2,72ˣ
      const hasE = n => !!n && ((n.k === 'const' && n.v === 'e') || (n.k === 'call' && n.f === 'exp') || hasE(n.a) || hasE(n.b));
      if (!names.length && !hasE(tree)) {
        const rec = recognize(x => fn(x, {}));
        if (rec) { F.kind = rec.kind; F.P = rec.P; }
        // in Scheitelpunktform eingegeben (… (x − d)^2 …)? Dann diese Form behalten
        if (rec && rec.kind === 'quad' && /\(\s*x\s*[-+−][^()]*\)\s*(\^\s*2|²)/.test(termPart)) {
          F.kind = 'vertex';
          F.P = toVertex(rec.P);
          for (const k of Object.keys(F.P)) F.P[k] = Math.round(F.P[k] * 1e9) / 1e9;
        }
      }
      F.name = name;
      F.eval = F.kind ? (x => KINDS[F.kind].f(x, F.P)) : (x => fn(x, F.P));
      return F;
    }
    function freeName() { return NAMES.find(n => !funcs.some(f => f.name === n)) || 'f'; }
    function addFunc(text, opts = {}) {
      let F;
      try { F = makeFunc(text, opts.P); } catch (err) { return err; }
      if (opts.kind) { F.kind = opts.kind; F.P = opts.P; F.eval = x => KINDS[F.kind].f(x, F.P); }
      if (!F.name || funcs.some(f => f.name === F.name)) F.name = freeName();
      F.color = COLORS[funcs.length % COLORS.length];
      F.visible = true;
      F.preset = !!opts.preset;
      F.curve = board.create('functiongraph', [x => F.eval(x)], { strokeColor: F.color, strokeWidth: 3, highlight: false, name: '' });
      funcs.push(F);
      renderList();
      return F;
    }
    function replaceFunc(F, text) {
      let G;
      try { G = makeFunc(text); } catch (err) { return err; }
      Object.assign(F, { src: G.src, tree: G.tree, P: G.P, kind: G.kind, eval: G.eval });
      if (F.walk) stopWalk(F);
      board.update();
      renderList();
      return null;
    }
    function removeFunc(F) {
      if (F.walk) stopWalk(F);
      board.removeObject(F.curve);
      funcs.splice(funcs.indexOf(F), 1);
      renderList();
    }
    function equation(F) {
      let body;
      if (F.kind) body = KINDS[F.kind].eq(F.P);
      else {   // Term mit eigenen Parametern: mit eingesetzten Werten anzeigen, wenn die Art erkennbar ist
        const rec = Object.keys(F.P).length ? recognize(x => F.eval(x)) : null;
        body = rec ? KINDS[rec.kind].eq(rec.P) : show(F.tree, F.P);
      }
      return `<i>${F.name}</i>(<i>x</i>) = ${body}`;
    }

    // ---------- Seitenleiste
    function renderList() {
      const open = new Set([...list.querySelectorAll('details[open]')].map(d => d.dataset.key));
      for (const F of funcs) if (F.walk) { open.add(`${F.name}-walk`); stopWalk(F); }
      list.innerHTML = '';
      for (const F of funcs) list.appendChild(funcCard(F, open));
      if (!funcs.length) list.innerHTML = `<p class="fp-empty">Noch keine Funktion. ${canEdit ? 'Tippe auf „＋ Funktion“' : ''}${canEdit && canSketch ? ' oder ' : ''}${canSketch ? 'skizziere einen Graphen' : ''}.</p>`;
    }
    function funcCard(F, open) {
      const card = document.createElement('div');
      card.className = 'fp-func' + (F.visible ? '' : ' fp-func-hidden');
      card.style.setProperty('--fp-color', F.color);
      const pnames = F.kind ? KINDS[F.kind].params : Object.keys(F.P);
      card.innerHTML = `
        <div class="fp-func-head">
          <button type="button" class="fp-dot" title="ein-/ausblenden" aria-pressed="${F.visible}"></button>
          <button type="button" class="fp-eq" ${canEdit ? 'title="Antippen zum Bearbeiten"' : 'disabled'}>${equation(F)}</button>
          <button type="button" class="fp-hide" title="${F.visible ? 'Ausblenden' : 'Einblenden'}" aria-label="${F.name} ${F.visible ? 'ausblenden' : 'einblenden'}">${F.visible ? '👁' : '🙈'}</button>
          ${canEdit && !F.preset ? '<button type="button" class="fp-del" title="Entfernen">✕</button>' : ''}
        </div>
        ${F.kind ? `<div class="fp-kind">${KINDS[F.kind].label}</div>` : ''}
        ${pnames.length ? `<details class="fp-sec" data-key="${F.name}-par"${open.has(F.name + '-par') || F.openPar ? ' open' : ''}>
          <summary>Parameter</summary><div class="fp-params"></div></details>` : ''}
        <details class="fp-sec" data-key="${F.name}-walk"${open.has(F.name + '-walk') ? ' open' : ''}>
          <summary>Werte durchgehen</summary><div class="fp-walk"></div></details>`;
      F.openPar = false;
      const toggle = () => {
        F.visible = !F.visible;
        F.curve.setAttribute({ visible: F.visible });
        if (F.walk) stopWalk(F);
        renderList();
      };
      card.querySelector('.fp-dot').addEventListener('click', toggle);
      card.querySelector('.fp-hide').addEventListener('click', toggle);
      if (canEdit) {
        card.querySelector('.fp-eq').addEventListener('click', () => editEq(F, card));
        card.querySelector('.fp-del')?.addEventListener('click', () => removeFunc(F));
      }
      const par = card.querySelector('.fp-params');
      if (par) buildParams(F, par, card);
      const walkSec = card.querySelector('.fp-sec[data-key$="-walk"]');
      const walkBox = card.querySelector('.fp-walk');
      walkSec.addEventListener('toggle', () => {
        if (!walkSec.isConnected) return;   // Karte wurde inzwischen neu gezeichnet
        if (walkSec.open) startWalk(F, walkBox); else stopWalk(F);
      });
      if (walkSec.open) setTimeout(() => { if (walkSec.isConnected) startWalk(F, walkBox); });
      return card;
    }
    function buildParams(F, box, card) {
      const kind = F.kind;
      let html = '';
      html += `<div class="fp-form">Form: <i>${F.name}</i>(<i>x</i>) = ${kind ? KINDS[kind].form : show(F.tree, F.P)}</div>`;
      if (kind === 'quad' || kind === 'vertex') {
        html += `<div class="fp-switch" role="group" aria-label="Form">
          <button type="button" data-k="quad" class="${kind === 'quad' ? 'on' : ''}">Normalform</button>
          <button type="button" data-k="vertex" class="${kind === 'vertex' ? 'on' : ''}">Scheitelpunktform</button></div>`;
      }
      const names = kind ? KINDS[kind].params : Object.keys(F.P);
      for (const p of names) {
        const [lo, hi, step] = rangeOf(kind, p);
        const v = F.P[p];
        html += `<label class="fp-slider"><span class="fp-pname"><i>${p}</i></span>
          <input type="range" min="${Math.min(lo, v)}" max="${Math.max(hi, v)}" step="${step}" value="${v}" data-p="${p}">
          <input type="text" inputmode="decimal" class="fp-pval" value="${num(v, 3)}" data-p="${p}" aria-label="${p}"></label>`;
      }
      if (kind) html += `<div class="fp-info">${KINDS[kind].info(F.P)}</div>`;
      box.innerHTML = html;
      const eq = card.querySelector('.fp-eq'), info = box.querySelector('.fp-info');
      const apply = () => {
        board.update();
        eq.innerHTML = equation(F);
        if (info) info.innerHTML = KINDS[kind].info(F.P);
        if (F.walk) F.walk.refresh();
      };
      for (const r of box.querySelectorAll('input[type=range]')) {
        r.addEventListener('input', () => {
          const p = r.dataset.p;
          let v = parseFloat(r.value);
          if (kind === 'exp' && p === 'b' && v <= 0) v = 0.05;
          if (kind && kind !== 'linear' && p === 'a' && v === 0) v = 0.05;   // sonst keine quadratische/exp. Funktion mehr
          F.P[p] = Math.round(v * 1000) / 1000;
          box.querySelector(`.fp-pval[data-p="${p}"]`).value = num(F.P[p], 3);
          apply();
        });
      }
      for (const t of box.querySelectorAll('.fp-pval')) {
        t.addEventListener('change', () => {
          const v = parseFloat(t.value.replace(',', '.').replace('−', '-'));
          if (!Number.isFinite(v)) { t.value = num(F.P[t.dataset.p], 3); return; }
          F.P[t.dataset.p] = v;
          const r = box.querySelector(`input[type=range][data-p="${t.dataset.p}"]`);
          r.min = Math.min(r.min, v); r.max = Math.max(r.max, v); r.value = v;
          apply();
        });
      }
      for (const b of box.querySelectorAll('.fp-switch button')) {
        b.addEventListener('click', () => {
          if (b.dataset.k === F.kind) return;
          F.P = b.dataset.k === 'vertex' ? toVertex(F.P) : toNormal(F.P);
          for (const k of Object.keys(F.P)) F.P[k] = Math.round(F.P[k] * 1000) / 1000;
          F.kind = b.dataset.k;
          F.eval = x => KINDS[F.kind].f(x, F.P);
          F.openPar = true;
          renderList();
        });
      }
    }
    function editEq(F, card) {
      const btn = card.querySelector('.fp-eq');
      const form = document.createElement('form');
      form.className = 'fp-edit';
      const current = F.kind ? KINDS[F.kind].eq(F.P).replace(/<sup>(.*?)<\/sup>/g, '^$1').replace(/<[^>]+>/g, '').replace(/−/g, '-').replace(/\s+/g, '') : F.src;
      form.innerHTML = `<span><i>${F.name}</i>(<i>x</i>) =</span><input type="text" value="${current.replace(/"/g, '&quot;')}" spellcheck="false" autocomplete="off" aria-label="Funktionsterm">
        <button type="submit" class="fp-btn">OK</button><div class="fp-err" hidden></div>`;
      btn.replaceWith(form);
      const inp = form.querySelector('input');
      inp.focus(); inp.select();
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        const err = replaceFunc(F, inp.value);
        if (err) { const el = form.querySelector('.fp-err'); el.hidden = false; el.textContent = err.message; }
      });
      inp.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.stopPropagation(); renderList(); } });
    }

    // ---------- Werte durchgehen
    function startWalk(F, box) {
      if (F.walk && F.walk.box === box) return;
      if (F.walk) stopWalk(F);
      if (!F.visible) { if (!F.visible) box.innerHTML = '<p class="fp-empty">Funktion ist ausgeblendet.</p>'; return; }
      const bbx = board.getBoundingBox();
      const x0 = Math.max(bbx[0], Math.min(bbx[2], 1));
      const glider = board.create('glider', [x0, F.eval(x0), F.curve], { name: '', size: 6, strokeColor: F.color, fillColor: '#fff', strokeWidth: 3, highlight: false, showInfobox: false });
      const fx = () => glider.X(), fy = () => F.eval(glider.X());
      const dash = { strokeColor: F.color, strokeWidth: 1.5, dash: 2, fixed: true, highlight: false };
      const lx = board.create('segment', [[fx, 0], [fx, fy]], dash);
      const ly = board.create('segment', [[0, fy], [fx, fy]], dash);
      const px = board.create('point', [fx, 0], { name: '', size: 4, fillColor: F.color, strokeColor: F.color, fixed: true, highlight: false, showInfobox: false });
      const py = board.create('point', [0, fy], { name: '', size: 4, fillColor: F.color, strokeColor: F.color, fixed: true, highlight: false, showInfobox: false });
      const tx = board.create('text', [fx, 0, () => num(fx())], { anchorX: 'middle', anchorY: 'top', cssClass: 'fp-axis-label', highlightCssClass: 'fp-axis-label', fixed: true, offset: [0, -8], strokeColor: F.color });
      const ty = board.create('text', [0, fy, () => minus(num(fy()))], { anchorX: 'right', anchorY: 'middle', cssClass: 'fp-axis-label', highlightCssClass: 'fp-axis-label', fixed: true, offset: [-8, 0], strokeColor: F.color });
      const [lo, hi] = [Math.ceil(bbx[0]), Math.floor(bbx[2])];
      box.innerHTML = `
        <label class="fp-slider"><span class="fp-pname"><i>x</i></span>
          <input type="range" min="${bbx[0]}" max="${bbx[2]}" step="0.1" value="${x0}">
          <input type="text" inputmode="decimal" class="fp-pval" value="${num(x0)}" aria-label="x"></label>
        <div class="fp-value"></div>
        <details class="fp-table-sec"><summary>Wertetabelle</summary><div class="fp-table"></div></details>`;
      const range = box.querySelector('input[type=range]'), txt = box.querySelector('.fp-pval'), out = box.querySelector('.fp-value');
      const table = () => {
        const xs = []; for (let x = lo; x <= hi; x++) xs.push(x);
        box.querySelector('.fp-table').innerHTML = `<table><tr><th><i>x</i></th>${xs.map(x => `<td>${minus(num(x))}</td>`).join('')}</tr>
          <tr><th><i>${F.name}</i>(<i>x</i>)</th>${xs.map(x => `<td>${minus(num(F.eval(x)))}</td>`).join('')}</tr></table>`;
      };
      const refresh = () => {
        const x = glider.X(), y = F.eval(x);
        range.value = x;
        if (document.activeElement !== txt) txt.value = num(x);
        out.innerHTML = `<i>${F.name}</i>(${minus(num(x))}) = <strong>${minus(num(y))}</strong> &nbsp;·&nbsp; Punkt (${minus(num(x))} | ${minus(num(y))})`;
        table();
      };
      const moveTo = (x) => { glider.moveTo([x, F.eval(x)]); board.update(); refresh(); };
      range.addEventListener('input', () => moveTo(parseFloat(range.value)));
      txt.addEventListener('change', () => { const v = parseFloat(txt.value.replace(',', '.').replace('−', '-')); if (Number.isFinite(v)) moveTo(v); });
      glider.on('drag', refresh);
      F.walk = { objs: [glider, lx, ly, px, py, tx, ty], refresh, box };
      refresh();
    }
    function stopWalk(F) {
      if (!F.walk) return;
      for (const o of F.walk.objs.reverse()) board.removeObject(o);
      F.walk = null;
    }

    // ---------- Skizzieren
    const hint = $('.fp-hint');
    function showHint(html, ms) {
      hint.innerHTML = html; hint.hidden = false;
      clearTimeout(showHint.t);
      if (ms) showHint.t = setTimeout(() => { hint.hidden = true; }, ms);
    }
    function setSketch(on) {
      sketching = on;
      host.classList.toggle('fp-sketching', on);
      const b = $('.fp-sketch');
      if (b) { b.classList.toggle('on', on); b.textContent = on ? '✏️ Skizzieren beenden' : '✏️ Skizzieren'; }
      board.attr.pan.enabled = !on;
      board.attr.zoom.enabled = !on;
      if (on) showHint('Zeichne den Graphen in einem Zug mit Maus oder Finger.'); else hint.hidden = true;
    }
    const boardEl = $(`#${id}`);
    const wrap = boardEl.parentElement;
    let stroke = null, strokeCurve = null;
    const usr = e => { const c = board.getUsrCoordsOfMouse(e); return [c[0], c[1]]; };
    wrap.addEventListener('pointerdown', (e) => {
      if (!sketching) return;
      e.preventDefault(); e.stopImmediatePropagation();
      wrap.setPointerCapture(e.pointerId);
      stroke = [usr(e)];
      strokeCurve = board.create('curve', [[stroke[0][0]], [stroke[0][1]]], { strokeColor: '#868e96', strokeWidth: 4, dash: 0, highlight: false, fixed: true });
    }, true);
    wrap.addEventListener('pointermove', (e) => {
      if (!sketching || !stroke) return;
      e.preventDefault(); e.stopImmediatePropagation();
      stroke.push(usr(e));
      strokeCurve.dataX = stroke.map(p => p[0]); strokeCurve.dataY = stroke.map(p => p[1]);
      board.update();
    }, true);
    const endStroke = (e) => {
      if (!sketching || !stroke) return;
      e.preventDefault(); e.stopImmediatePropagation();
      const pts = stroke; stroke = null;
      const bbx = board.getBoundingBox();
      const fit = fitSketch(pts, { xmin: bbx[0], xmax: bbx[2], ymin: bbx[3], ymax: bbx[1] });
      setTimeout(() => { board.removeObject(strokeCurve); strokeCurve = null; }, fit ? 700 : 1600);
      if (!fit) { showHint('Das passt zu keiner Funktionsart, die ich kenne (linear, quadratisch, exponentiell). Versuch es noch einmal – von links nach rechts.', 4000); return; }
      const F = addFunc('0', { kind: fit.kind, P: fit.P });
      F.openPar = true;
      renderList();
      showHint(`Erkannt: <strong>${KINDS[fit.kind].label}</strong> &nbsp; ${equation(F)}`, 4500);
    };
    wrap.addEventListener('pointerup', endStroke, true);
    wrap.addEventListener('pointercancel', endStroke, true);

    // ---------- Werkzeugleiste
    $('.fp-sketch')?.addEventListener('click', () => setSketch(!sketching));
    $('.fp-add')?.addEventListener('click', () => {
      const F = addFunc('x');
      const card = [...list.children][funcs.indexOf(F)];
      if (card) editEq(F, card);
    });
    $('.fp-home').addEventListener('click', () => board.setBoundingBox([view.xmin, view.ymax, view.xmax, view.ymin], false));
    $('.fp-side-toggle').addEventListener('click', () => { host.classList.toggle('fp-side-closed'); resize(); });
    function resize() {
      requestAnimationFrame(() => {
        const w = boardEl.parentElement.clientWidth;
        const h = host.classList.contains('fp-maxed') ? boardEl.parentElement.clientHeight : height;
        boardEl.style.height = h + 'px';
        board.resizeContainer(w, h, false, true);
        board.setBoundingBox(board.getBoundingBox(), false);
        board.fullUpdate();
      });
    }
    function setMax(on) {
      // Fixiert unter <body>, sonst liegt ein Eltern-Stapelkontext (Quarto-Layout) unter der Navbar
      if (on && !host._placeholder) { host._placeholder = document.createComment('fp'); host.before(host._placeholder); document.body.appendChild(host); }
      if (!on && host._placeholder) { host._placeholder.replaceWith(host); host._placeholder = null; }
      host.classList.toggle('fp-maxed', on);
      side.style.maxHeight = on ? '' : height + 'px';
      document.documentElement.classList.toggle('fp-noscroll', on);
      $('.fp-max').textContent = on ? '✕' : '⛶';
      $('.fp-max').title = on ? 'Verkleinern (Esc)' : 'Vergrößern (Esc: zurück)';
      resize();
    }
    $('.fp-max').addEventListener('click', () => setMax(!host.classList.contains('fp-maxed')));
    document.addEventListener('keydown', (e) => {
      if (e.key !== 'Escape') return;
      if (sketching) setSketch(false);
      else if (host.classList.contains('fp-maxed')) setMax(false);
    });
    window.addEventListener('resize', resize);
    if ('ResizeObserver' in window) new ResizeObserver(resize).observe(boardEl.parentElement);

    // ---------- Start
    // Lua schreibt eine leere Liste als {} – dann einfach ohne Funktionen starten
    for (const line of Array.isArray(conf.functions) ? conf.functions : []) {
      const r = addFunc(line, { preset: true });
      if (r instanceof Error) console.warn('[funktionsplotter]', line, r.message);
    }
    const openFor = (opt, key) => (O[opt] || '').split(/[,\s]+/).filter(Boolean).forEach((n) => {
      const d = list.querySelector(`details[data-key="${n}-${key}"]`);
      if (d) d.open = true;
    });
    openFor('parameter', 'par');
    openFor('werte', 'walk');
    renderList();
    if (/^(an|on|start)$/i.test(O.skizze || '')) setSketch(true);
  }

  function init() {
    if (!window.JXG) { console.warn('[funktionsplotter] JSXGraph fehlt'); return; }
    for (const host of document.querySelectorAll('.fp-plotter:not(.fp-ready)')) {
      host.classList.add('fp-ready');
      try { Plotter(host); } catch (err) { host.textContent = `Funktionsplotter: ${err.message}`; console.error(err); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  window.Funktionsplotter = { parse, recognize, fitSketch, init };
})();
