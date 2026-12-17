// Headless-Test für Zufallsaufgaben (#| zufall:): geht bei jeder Pool-Aufgabe ALLE Varianten durch,
// trägt die hinterlegte Lösung ein, prüft auf „Richtig“ und kontrolliert, dass die eingeblendete
// Musterlösung (falls vorhanden) die Antwortzahlen enthält. Aufgaben ohne Pool werden einmal geprüft.
// Aufruf: WAIT=7000 node tools/headless-check.mjs <url> tools/zufall-pruefen.js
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
  for (let t = 0; t < (out.ok ? 120 : 480); t++) {   // erste Prüfung: Python lädt noch
    await wait(250);
    text = fb.innerText.trim();
    if (text && !/prüf|lade|check|loading/i.test(text)) break;
  }
  const frage = cell.querySelector('.math-exercise-question')?.innerText.replace(/\s+/g, ' ').slice(0, 80);
  if (/✗|ungültig/i.test(text) || !/richtig/i.test(text)) out.fehler.push(`${cell.dataset.label} #${nr}: ${frage} → ${text.replace(/\n/g, ' | ').slice(0, 120)}`);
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
  for (let k = 0; k < pool; k++) {
    await pruefe(cell, k + 1);
    out.varianten++;
    if (k < pool - 1) { cell.querySelector('.math-pool-reload').click(); await wait(150); }
  }
  if (dlg) dlg.close();
}
delete out.aktuell;
return out;
