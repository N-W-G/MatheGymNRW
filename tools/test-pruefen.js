// Headless: füllt einen Test (.lp-test) mit den hinterlegten Lösungen, gibt ab und meldet das Ergebnis.
// Aufruf: WAIT=7000 node tools/headless-check.mjs <url> tools/test-pruefen.js   – erwartet: pct 100
const wait = (n) => new Promise(r => setTimeout(r, n));
await wait(1500);
const box = document.querySelector('.lp-test');
if (!box) return { page: location.pathname, fehler: ['kein .lp-test'] };
for (const inp of box.querySelectorAll('input[data-answer], textarea[data-answer]')) {
  inp.value = inp.dataset.answer.replace(/\*\*/g, '^').replace(/(\d)\.(\d)/g, '$1,$2');
}
document.querySelector('.lp-test-submit').click();
for (const step of [1, 2]) {
  await wait(1700);
  const yes = document.querySelector('dialog[open] .lp-test-yes');
  if (!yes) return { page: location.pathname, fehler: [`Rückfrage ${step} fehlt`] };
  yes.click();
}
for (let i = 0; i < 200 && !document.querySelector('.lp-test-result'); i++) await wait(250);
const st = JSON.parse(localStorage.getItem('lernpfad:mathe-nrw:v1') || '{}');
const t = Object.values(st.tests || {})[0];
const fehler = [...box.querySelectorAll('.math-exercise-cell')].filter(c => !c.querySelector('.lp-test-points-full'))
  .map(c => `${c.dataset.label}: ${c.querySelector('.lp-test-points')?.innerText}`);
return { page: location.pathname, pct: t && t.last.pct, fehler };
