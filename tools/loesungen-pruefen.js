// Headless-Test: trägt in jede Aufgabe der Seite ihre hinterlegte Lösung (data-answer) ein,
// Dezimalpunkte als Komma (wie Schüler tippen), drückt „Überprüfen“ und meldet alles, was nicht „Richtig“ ist.
// Aufruf: WAIT=7000 node tools/headless-check.mjs <url> tools/loesungen-pruefen.js
if (window.lpEtappenAuf) window.lpEtappenAuf();   // zugeklappte Etappen liefern kein innerText
const wait = (n) => new Promise((r) => setTimeout(r, n));
const out = { page: location.pathname, ok: 0, fehler: [] };
const cells = [...document.querySelectorAll('.math-exercise-cell')];
// LK-Pop-ups öffnen, damit ihre Aufgaben bedienbar sind
for (const cell of cells) {
  const inputs = [...cell.querySelectorAll('input[data-answer]')];
  if (!inputs.length) continue;
  const dlg = cell.closest('dialog');
  if (dlg && !dlg.open) dlg.show();
  const set = cell.dataset.mode === 'set';
  for (const inp of inputs) {
    let v = inp.dataset.answer.replace(/\*\*/g, '^');
    if (!set && /^-?\d+\.\d+$/.test(v)) v = v.replace('.', ',');
    inp.value = v;
    inp.dispatchEvent(new Event('input', { bubbles: true }));
  }
  const fb = cell.querySelector('.math-feedback-area');
  cell.querySelector('.math-check-btn').click();
  let text = '';
  for (let t = 0; t < 960; t++) {
    await wait(50);
    text = fb.innerText.trim();
    if (text && !/prüf|lade|check|loading/i.test(text)) break;
  }
  // jedes Feld muss als richtig markiert sein (das Wort „Richtig“ allein reicht nicht: bei mehreren Feldern
  // steht es auch da, wenn ein anderes Feld „nicht in der gesuchten Form“ ist)
  const nichtOk = [...cell.querySelectorAll('input[data-answer], textarea[data-answer]')].filter(e => !e.classList.contains('math-input-ok')).length;
  if (nichtOk || /✗|ungültig/i.test(text) || !/richtig/i.test(text)) out.fehler.push(`${cell.dataset.label}: ${text.replace(/\n/g, ' | ').slice(0, 160)}`);
  else out.ok++;
  if (dlg) dlg.close();
}
return out;
