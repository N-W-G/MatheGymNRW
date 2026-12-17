const wait = ms => new Promise(r => setTimeout(r, ms));
const nav = performance.getEntriesByType('navigation')[0].type;
const seit = Math.round(performance.now());
const c1 = document.querySelector('[data-label="k5-rechnen-mal-1"]');
const inp = c1.querySelector('input[data-answer]'); inp.value = inp.dataset.answer; inp.dispatchEvent(new Event('input', {bubbles: true}));
const t0 = performance.now();
c1.querySelector('.math-check-btn').click();
let fb = '';
while (performance.now() - t0 < 180000) { fb = (c1.querySelector('.math-feedback-area')||{}).textContent||''; if (/Richtig|korrekt/.test(fb)) break; await wait(50); }
const errs = [...document.querySelectorAll('.math-feedback, .math-status, [class*=status]')].map(e=>e.className+': '+e.textContent.trim().slice(0,80)).slice(0,6);
return {errs, nav, seitMs: seit, isoliert: crossOriginIsolated, reloadFlag: sessionStorage.getItem('qpyodide-coi-reload-pending'), erstePruefungMs: Math.round(performance.now() - t0), fb: fb.trim().slice(0,30)};
