// weg.js – Lösungsweg-Umschalter (von Hand / Taschenrechner / Python), siehe loesungsweg.lua.
// Gespeichert in der lernpfad-Auswahl: weg (dauerhaft, ☰), wegKapitel[ordner] (Wahl oben auf der Seite),
// pystil ('test' | 'frei'). Aufgaben und Antwortfelder bleiben gleich.
(() => {
  'use strict';
  const meta = document.querySelector('meta[name="loesungsweg"]');
  let CONF = {};
  try { CONF = JSON.parse(meta.content); } catch (e) { /* Standardwerte */ }
  const SEL_KEY = `lernpfad:${CONF.key || 'python-path'}:auswahl`;
  const NAMEN = { hand: '✍️ Von Hand', tr: '🖩 Taschenrechner (TI-Nspire)', python: '🐍 Python' };
  const KAPITEL = location.pathname.replace(/[^/]*$/, '');

  function auswahl() {
    if (window.LpAuswahl) return window.LpAuswahl.get();
    try { return JSON.parse(localStorage.getItem(SEL_KEY)) || {}; } catch (e) { return {}; }
  }
  const seitenWeg = () => { const s = auswahl(); return (s.wegKapitel || {})[KAPITEL] || s.weg || 'hand'; };
  const pyStil = () => auswahl().pystil === 'frei' ? 'frei' : 'test';
  // Tests und `hilfsmittel: keine`: bis zur Abgabe nur „von Hand“
  const gesperrt = () => (CONF.hilfsmittel === 'keine' || !!document.querySelector('.lp-test')) &&
    !document.querySelector('.lp-test.lp-test-graded');

  const blocks = [...document.querySelectorAll('.weg')];
  if (!blocks.length) return;
  const gruppen = new Map();
  for (const b of blocks) {
    const g = b.dataset.wegGruppe;
    if (!gruppen.has(g)) gruppen.set(g, []);
    gruppen.get(g).push(b);
  }
  const ZELLEN = '.py-exercise-cell, [id^="qpyodide-insertion-location-"]';
  const hatZellen = blocks.some(b => b.dataset.weg === 'python' && b.querySelector(ZELLEN));

  // Lade-Tor: Editoren und Python-Extras starten erst, wenn Python gewählt ist (py-exercise.js und
  // pyodide-interaktiv fragen window.lpPyGate ab, lokal angepasst).
  if (hatZellen) {
    window.lpPyOffen = false;
    window.lpPyGate = new Promise((r) => { window.lpPyOeffnen = r; });
    document.body.classList.add('lp-py-zu');
  }
  function pythonLaden() {
    if (!hatZellen || window.lpPyOffen) return;
    window.lpPyOffen = true;
    document.body.classList.remove('lp-py-zu');
    window.lpPyOeffnen();
  }

  const proAufgabe = new Map();   // math-exercise-Zelle -> Weg (nur bis zum Neuladen)
  // Aufgabe, zu der ein Block gehört: die letzte Aufgabe davor im selben Abschnitt
  function aufgabeZu(el) {
    const panels = el.closest('.lp-help-panels');
    let anker = panels || el;
    const abschnitt = anker.closest('section, main');
    let treffer = null;
    for (const z of document.querySelectorAll('.math-exercise-cell')) {
      if (z.compareDocumentPosition(anker) & Node.DOCUMENT_POSITION_FOLLOWING) {
        if (z.closest('section, main') === abschnitt) treffer = z;
      } else break;
    }
    return treffer;
  }

  function anwenden() {
    const zu = gesperrt();
    const seite = seitenWeg();
    const stil = pyStil();
    let braucht = seite === 'python';
    for (const gruppe of gruppen.values()) {
      const z = proAufgabe.size ? aufgabeZu(gruppe[0]) : null;
      let weg = zu ? 'hand' : (z && proAufgabe.get(z)) || seite;
      if (!gruppe.some(b => b.dataset.weg === weg)) weg = 'hand';
      if (weg === 'python') braucht = true;
      for (const b of gruppe) {
        const an = b.dataset.weg === weg;
        b.classList.toggle('weg-an', an);
        b.classList.toggle('weg-aus', !an);
      }
    }
    for (const b of blocks) {
      if (b.dataset.weg !== 'python') continue;
      const aufgabe = b.querySelectorAll('.py-aufgabe'), frei = b.querySelectorAll('.py-frei');
      const zeigeFrei = frei.length && (stil === 'frei' || !aufgabe.length);
      aufgabe.forEach(e => { e.hidden = !!zeigeFrei; });
      frei.forEach(e => { e.hidden = !zeigeFrei; });
    }
    if (braucht && !zu) pythonLaden();
    for (const r of document.querySelectorAll('.weg-wahl input')) {
      r.checked = r.value === (zu ? 'hand' : seite);
      r.disabled = zu;
    }
    const hinweis = document.querySelector('.weg-wahl-hinweis');
    if (hinweis) hinweis.textContent = zu ? '🔒 Bis zur Abgabe nur von Hand.' : '';
    for (const s of document.querySelectorAll('.weg-je-aufgabe select')) s.disabled = zu;
    // Editoren, die versteckt entstanden sind, neu vermessen
    requestAnimationFrame(() => window.dispatchEvent(new Event('resize')));
  }
  anwenden();   // sofort, damit das Tor vor den Python-Skripten offen ist

  function seitenWahl() {
    const da = new Set(blocks.map(b => b.dataset.weg));
    const box = document.createElement('fieldset');
    box.className = 'weg-wahl';
    box.innerHTML = '<legend>Lösungsweg in diesem Kapitel</legend><div>' +
      Object.entries(NAMEN).filter(([w]) => w === 'hand' || da.has(w))
        .map(([w, n]) => `<label><input type="radio" name="weg-wahl" value="${w}"> <span>${n}</span></label>`).join('') +
      '</div><p class="weg-wahl-hinweis" role="status"></p>' +
      (da.has('python') ? '<details class="weg-py-start"><summary>Neu in Python?</summary><p>Du ergänzt die Lücken im Programm. Hinter <code>=</code> schreibst du statt <code>None</code> deine Rechnung, zum Beispiel <code>faktor = n</code>. Eingerückte Zeilen gehören zur Funktion, <code>return</code> gibt das Ergebnis zurück. Dann klickst du auf „Überprüfen“. Malnehmen ist <code>*</code>, „hoch“ ist <code>**</code>.</p></details>' : '');
    box.addEventListener('change', (e) => {
      const s = auswahl();
      const k = { ...(s.wegKapitel || {}), [KAPITEL]: e.target.value };
      if (window.LpAuswahl) window.LpAuswahl.set('wegKapitel', k);
      proAufgabe.clear();
      for (const sel of document.querySelectorAll('.weg-je-aufgabe select')) sel.value = '';
      anwenden();
    });
    const kopf = document.getElementById('title-block-header');
    if (kopf) kopf.after(box); else document.querySelector('main')?.prepend(box);
  }

  // je Aufgabe: Auswahl in der Leiste, die in der Kompaktansicht hinter ⋯ liegt
  function aufgabenWahl() {
    const wege = new Map();
    for (const b of blocks) {
      const z = aufgabeZu(b);
      if (!z || z.closest('.lp-test')) continue;
      if (!wege.has(z)) wege.set(z, new Set(['hand']));
      wege.get(z).add(b.dataset.weg);
    }
    for (const [z, set] of wege) {
      const leiste = z.querySelector('.math-exercise-controls');
      if (!leiste || leiste.querySelector('.weg-je-aufgabe')) continue;
      const l = document.createElement('label');
      l.className = 'weg-je-aufgabe';
      l.innerHTML = 'Lösungsweg <select><option value="">wie gewählt</option>' +
        Object.entries(NAMEN).filter(([w]) => set.has(w)).map(([w, n]) => `<option value="${w}">${n}</option>`).join('') + '</select>';
      l.querySelector('select').addEventListener('change', (e) => {
        if (e.target.value) proAufgabe.set(z, e.target.value); else proAufgabe.delete(z);
        // leere Zuordnung: einmal alles neu berechnen, auch die gerade zurückgesetzte Aufgabe
        anwenden();
      });
      leiste.appendChild(l);
    }
  }

  function start() {
    seitenWahl();
    aufgabenWahl();
    anwenden();
    document.addEventListener('lp:weg', () => {
      proAufgabe.clear();
      for (const sel of document.querySelectorAll('.weg-je-aufgabe select')) sel.value = '';
      anwenden();
    });
    const test = document.querySelector('.lp-test');
    if (test) new MutationObserver(anwenden).observe(test, { attributes: true, attributeFilter: ['class'] });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, { once: true });
  else start();
})();
