// Headless-Test für Zufallsaufgaben (#| zufall:): geht bei jeder Pool-Aufgabe ALLE Varianten durch,
// trägt die hinterlegte Lösung ein, prüft auf „Richtig“ und kontrolliert, dass die eingeblendete
// Musterlösung (falls vorhanden) die Antwortzahlen enthält. Aufgaben ohne Pool werden einmal geprüft.
// Aufruf: WAIT=7000 node tools/headless-check.mjs <url> tools/zufall-pruefen.js
// Stichprobe: STICHPROBE=3 WAIT=7000 node … – je Aufgabe nur 3 Varianten (erste, mittlere, letzte).
// Die vollständige Prüfung aller Varianten macht tools/native-pruefen.py ohne Browser in Sekunden;
// hier geht es um das, was nur der Browser sieht (Darstellung, Bedienung, eingeblendete Lösung).
if (window.lpEtappenAuf) window.lpEtappenAuf();   // zugeklappte Etappen liefern kein innerText
const wait = (n) => new Promise((r) => setTimeout(r, n));
window.confirm = () => true;
const out = { page: location.pathname, aufgaben: 0, varianten: 0, ok: 0, fehler: [], loesung: [] };
const ziffern = (s) => String(s).replace(/[^\d]/g, '');
const zelle = (label) => document.querySelector(`.math-exercise-cell[data-label="${label}"]`);
async function pruefe(cell, nr) {
  const inputs = [...cell.querySelectorAll('input[data-answer]')];
  const set = cell.dataset.mode === 'set';
  const antworten = [];
  for (const inp of inputs) {
    let v = inp.dataset.answer.replace(/\*\*/g, '^');
    antworten.push(v);
    if (!set && /^-?\d+\.\d+$/.test(v)) v = v.replace('.', ',');
    inp.value = v;
    inp.dispatchEvent(new Event('input', { bubbles: true }));
  }
  const fb = cell.querySelector('.math-feedback-area');
  fb.innerHTML = '';
  cell.querySelector('.math-check-btn').click();
  let text = '';
  for (let t = 0; t < (out.ok ? 1200 : 4800); t++) {   // erste Prüfung: Python lädt noch
    await wait(25);
    text = fb.innerText.trim();
    if (text && !/prüf|lade|check|loading/i.test(text)) break;
  }
  const frage = cell.querySelector('.math-exercise-question')?.innerText.replace(/\s+/g, ' ').slice(0, 80);
  // jedes Feld muss als richtig markiert sein (das Wort „Richtig“ allein reicht nicht: bei mehreren Feldern
  // steht es auch da, wenn ein anderes Feld „nicht in der gesuchten Form“ ist)
  const nichtOk = [...cell.querySelectorAll('input[data-answer], textarea[data-answer]')].filter(e => !e.classList.contains('math-input-ok')).length;
  if (nichtOk || /✗|ungültig/i.test(text) || !/richtig/i.test(text)) out.fehler.push(`${cell.dataset.label} #${nr}: ${frage} → ${text.replace(/\n/g, ' | ').slice(0, 120)}`);
  else out.ok++;
  const huelle = document.querySelector(`.zufall-loesungen[data-fuer="${cell.dataset.label}"]`);
  if (huelle) {
    await wait(50);
    const aktiv = huelle.querySelector('.zufall-loesung.aktiv');
    const z = ziffern(aktiv ? aktiv.textContent : '');
    const fehlt = antworten.filter((a) => /^-?[\d.]+$/.test(a) && !z.includes(ziffern(a)));
    if (!aktiv || fehlt.length) out.loesung.push(`${cell.dataset.label} #${nr}: Lösung passt nicht (${fehlt.join(', ')})`);
  }
}
for (const cell of document.querySelectorAll('.math-exercise-cell')) {
  if (!cell.querySelector('input[data-answer]')) continue;
  out.aktuell = cell.dataset.label;
  const dlg = cell.closest('dialog');
  if (dlg && !dlg.open) dlg.show();
  const pool = cell.dataset.pool ? JSON.parse(cell.dataset.pool).length : 1;
  out.aufgaben++;
  const n = Math.min(pool, Number(ENV.STICHPROBE) || pool);
  const auswahl = new Set(n >= pool ? [...Array(pool).keys()] : [...Array(n).keys()].map(i => Math.round(i * (pool - 1) / Math.max(1, n - 1))));
  for (let k = 0; k < pool; k++) {
    if (auswahl.has(k)) { await pruefe(cell, k + 1); out.varianten++; }
    if (k < pool - 1 && [...auswahl].some(x => x > k)) {
      const frage = cell.querySelector('.math-exercise-question');
      const vorher = frage && frage.innerHTML;
      cell.querySelector('.math-pool-reload').click();
      for (let t = 0; t < 40 && frage && frage.innerHTML === vorher; t++) await wait(10);   // neue Variante da?
      await wait(20);
    }
  }
  if (dlg) dlg.close();
}
delete out.aktuell;
return out;
