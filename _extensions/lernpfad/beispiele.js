// "Im Bild"-Reiter: mehrere Beispiele zum Durchblättern + weitere Beispiele per KI.
// Markup (aus den .qmd): .ib-beispiele > .ib-bsp (je SVG + .bsp-cap), daneben .be-text.
(function () {
  'use strict';
  const klasse = (location.pathname.match(/klasse-(\d+)/) || [])[1] || '';

  function setup(box) {
    const items = () => [...box.querySelectorAll(':scope > .ib-bsp')];
    let i = 0;
    const nav = document.createElement('div');
    nav.className = 'bsp-nav';
    nav.innerHTML = '<button type="button" class="bsp-prev" aria-label="Vorheriges Beispiel">‹</button>' +
      '<span class="bsp-pos" aria-live="polite"></span>' +
      '<button type="button" class="bsp-next" aria-label="Nächstes Beispiel">›</button>' +
      '<button type="button" class="bsp-ki" title="Die KI erfindet ein weiteres Beispiel (eigener API-Schlüssel nötig, siehe Zahnrad)">✨ Neues Beispiel (KI)</button>';
    box.append(nav);
    const pos = nav.querySelector('.bsp-pos');
    function show(n) {
      const all = items();
      i = (n + all.length) % all.length;
      all.forEach((el, k) => { el.hidden = k !== i; });
      pos.textContent = 'Beispiel ' + (i + 1) + ' von ' + all.length;
      nav.querySelector('.bsp-prev').disabled = nav.querySelector('.bsp-next').disabled = all.length < 2;
    }
    nav.querySelector('.bsp-prev').onclick = () => show(i - 1);
    nav.querySelector('.bsp-next').onclick = () => show(i + 1);
    nav.querySelector('.bsp-ki').onclick = () => kiBeispiel(box, nav, items, show);
    show(0);
  }

  async function kiBeispiel(box, nav, items, show) {
    const F = window.AIFeedback;
    const btn = nav.querySelector('.bsp-ki');
    const status = nav.querySelector('.bsp-status') || nav.appendChild(Object.assign(document.createElement('span'), { className: 'bsp-status' }));
    status.textContent = '';
    if (!F || !F.getClient) { status.textContent = 'Die KI ist auf dieser Seite nicht verfügbar.'; return; }
    const cfg = F.loadConfig();
    if (cfg.mode !== 'api' || !cfg.apiKey) {
      status.textContent = 'Trage zuerst im Zahnrad (Einstellungen → KI) deinen API-Schlüssel ein.';
      F.openSettings && F.openSettings();
      return;
    }
    const pane = box.closest('.tab-pane');
    const reiter = pane && document.querySelector('[data-bs-target="#' + pane.id + '"], [href="#' + pane.id + '"]');
    // Text mit Formeln als $LaTeX$ (MathJax der Seite, KaTeX der KI-Beispiele)
    const plain = el => {
      if (!el) return '';
      try {   // MathJax (Seitenformeln): TeX-Quelle am gesetzten Element merken
        window.MathJax?.startup?.document?.getMathItemsWithin(el).forEach(it => {
          if (it.typesetRoot && it.math) it.typesetRoot.setAttribute('data-tex', (it.display ? '$$' : '$') + it.math + (it.display ? '$$' : '$'));
        });
      } catch (e) {}
      const c = el.cloneNode(true);
      c.querySelectorAll('[data-tex]').forEach(k => k.replaceWith(document.createTextNode(k.getAttribute('data-tex'))));
      c.querySelectorAll('.katex-display, .katex').forEach(k => {
        const tex = k.querySelector('annotation[encoding="application/x-tex"]')?.textContent;
        if (tex != null) k.replaceWith(document.createTextNode(k.classList.contains('katex-display') ? '$$' + tex + '$$' : '$' + tex + '$'));
      });
      c.querySelectorAll('.bsp-ki-badge').forEach(b => b.remove());
      return (c.textContent || '').replace(/\n{3,}/g, '\n\n').trim();
    };
    const erklaerung = plain(box.parentElement.querySelector('.be-text'));
    const bisher = items().map(el => plain(el.querySelector('.bsp-cap'))).filter(Boolean);
    const system = 'Du bist Mathematiklehrkraft an einem Gymnasium in NRW und schreibst für Klasse ' + klasse +
      '. Erfinde genau EIN neues, konkretes Beispiel mit Zahlen zum angegebenen Begriff und rechne es kurz vor. ' +
      'Antworte auf Deutsch in Markdown, Formeln in $...$, höchstens 6 kurze Zeilen, ohne Überschrift, ohne Einleitung, ohne Bild. ' +
      'Beschreibe die Lage in Worten so, dass man sie sich vorstellen oder skizzieren kann. Achte darauf, dass alle Zahlen stimmen.';
    const user = 'Seite: ' + document.title + '\nBegriff: ' + (reiter?.textContent.trim() || '') +
      '\n\nErklärung auf der Seite:\n' + erklaerung +
      '\n\nDiese Beispiele gibt es schon (nimm andere Zahlen und eine andere Situation):\n- ' + bisher.join('\n- ');
    btn.disabled = true; status.textContent = 'Die KI denkt nach …';
    try {
      const res = await F.getClient().complete([{ role: 'system', content: system }, { role: 'user', content: user }], { maxTokens: 700 });
      const div = document.createElement('div');
      div.className = 'ib-bsp bsp-ki-ergebnis';
      const cap = document.createElement('div');
      cap.className = 'bsp-cap ai-feedback-body';
      cap.innerHTML = '<span class="bsp-ki-badge">KI-Beispiel – bitte selbst nachrechnen</span>' + F.renderMarkdown(res.text);
      div.append(cap);
      box.insertBefore(div, nav);
      if (F.typesetFeedback) await F.typesetFeedback(cap);
      show(items().length - 1);
      status.textContent = '';
    } catch (e) {
      status.textContent = 'Das hat nicht geklappt: ' + (e?.message || e);
    } finally { btn.disabled = false; }
  }

  function init() { document.querySelectorAll('.ib-beispiele').forEach(setup); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
