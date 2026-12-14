// nachschlagen.js – Formelsammlung/Spickzettel und Glossar als Seitenleiste (Teil von lernbausteine).
// Inhalt kommt aus einer normalen Quarto-Seite: ## = Reiter, ### = Eintrag, {ab="9"} = ab Stufe 9.
(() => {
  'use strict';
  const metaEl = document.querySelector('meta[name="lb-nachschlagen"]');
  if (!metaEl) return;
  let conf = {};
  try { conf = JSON.parse(metaEl.content); } catch (e) { return; }
  const en = (document.documentElement.lang || '').toLowerCase().startsWith('en');
  const T = en ? {
    button: conf.titel || 'Look up', title: conf.titel || 'Look up', search: 'Search …', close: 'Close',
    none: 'Nothing found.', upTo: n => `Up to grade ${n}`, all: 'Show everything', from: n => `from grade ${n}`,
    locked: 'Not allowed in this test – available after you hand in.', page: 'Open as page', loading: 'Loading …',
    error: 'Could not load the reference.', notFound: 'No entry for this term yet.', more: 'More in the reference',
  } : {
    button: conf.titel || 'Nachschlagen', title: conf.titel || 'Nachschlagen', search: 'Suchen …', close: 'Schließen',
    none: 'Nichts gefunden.', upTo: n => `Bis Klasse ${n}`, all: 'Alles zeigen', from: n => `ab Kl. ${n}`,
    locked: 'In diesem Test nicht erlaubt – nach der Abgabe wieder frei.', page: 'Als Seite öffnen', loading: 'Wird geladen …',
    error: 'Nachschlagen konnte nicht geladen werden.', notFound: 'Zu diesem Begriff gibt es noch keinen Eintrag.', more: 'Mehr dazu beim Nachschlagen',
  };
  const offset = (document.querySelector('meta[name="quarto:offset"]') || {}).content || './';
  const pageUrl = new URL(offset + conf.seite, location.href);
  const onRefPage = new URL(location.href).pathname === pageUrl.pathname;
  let level = null;
  if (conf.stufe) {
    const esc = conf.stufe.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const m = location.pathname.match(new RegExp(esc + '(\\d+)'));
    if (m) level = +m[1];
  }
  const locked = () => conf.hilfsmittel === 'keine' && !document.querySelector('.lp-test.lp-test-graded');

  // ── Daten laden (einmal) ──────────────────────────────────────────────
  let dataPromise = null;
  function load() {
    if (!dataPromise) {
      dataPromise = fetch(pageUrl).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(html => {
        const doc = new DOMParser().parseFromString(html, 'text/html');
        const main = doc.querySelector('main') || doc.body;
        const tabs = [...main.querySelectorAll('section.level2')].map(sec => ({
          id: sec.id,
          title: sec.querySelector(':scope > h2')?.textContent.trim() || '',
          intro: [...sec.children].filter(c => !c.matches('h2, section')).map(c => c.outerHTML).join(''),
          entries: [...sec.querySelectorAll(':scope > section.level3')].map(e => {
            const h = e.querySelector(':scope > h3');
            const body = [...e.children].filter(c => c !== h).map(c => c.outerHTML).join('');
            const title = h ? h.textContent.trim() : '';
            return { id: e.id, title, ab: e.dataset.ab ? +e.dataset.ab : null, body, short: e.textContent.trim().length - title.length < 200,
                     text: (title + ' ' + e.textContent).toLowerCase() };
          }),
        }));
        return tabs;
      });
    }
    return dataPromise;
  }
  // relative Links/Bilder aus der Nachschlage-Seite auf die aktuelle Seite umbiegen
  function fixUrls(root) {
    for (const a of root.querySelectorAll('a[href]')) {
      const h = a.getAttribute('href');
      if (h.startsWith('#')) { a.href = pageUrl.href.split('#')[0] + h; continue; }
      a.href = new URL(h, pageUrl).href;
    }
    for (const img of root.querySelectorAll('img[src]')) img.src = new URL(img.getAttribute('src'), pageUrl).href;
  }
  function typeset(root) {
    if (window.MathJax && MathJax.typesetPromise) return MathJax.typesetPromise([root]).catch(() => {});
    if (window.renderMathInElement) window.renderMathInElement(root);
    return Promise.resolve();
  }

  // ── Knopf und Leiste ─────────────────────────────────────────────────
  if (!onRefPage) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'ns-fab';
    btn.setAttribute('aria-haspopup', 'dialog');
    btn.innerHTML = `<span aria-hidden="true">📖</span><span class="ns-fab-text">${T.button}</span>`;
    btn.addEventListener('click', () => open());
    document.body.append(btn);
    const sync = () => {
      const l = locked();
      btn.classList.toggle('ns-locked', l);
      btn.title = l ? T.locked : T.title;
      btn.setAttribute('aria-label', l ? `${T.button} – ${T.locked}` : T.button);
    };
    sync();
    if (conf.hilfsmittel === 'keine') new MutationObserver(sync).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['class'] });
  }

  let panel = null, state = { tab: 0, q: '', all: level == null };
  function build() {
    panel = document.createElement('div');
    panel.className = 'ns-panel';
    panel.setAttribute('role', 'dialog');
    panel.setAttribute('aria-modal', 'true');
    panel.setAttribute('aria-label', T.title);
    panel.innerHTML = `
      <div class="ns-backdrop"></div>
      <aside class="ns-drawer">
        <header class="ns-top">
          <strong class="ns-title">📖 ${T.title}</strong>
          <a class="ns-page" href="${pageUrl.href}">${T.page} ↗</a>
          <button type="button" class="ns-close" aria-label="${T.close}">✕</button>
        </header>
        <div class="ns-tools">
          <input type="search" class="ns-search" placeholder="${T.search}" aria-label="${T.search}">
          ${level != null ? `<label class="ns-level"><input type="checkbox"> ${T.upTo(level)}</label>` : ''}
        </div>
        <nav class="ns-tabs" role="tablist"></nav>
        <div class="ns-content" tabindex="-1"><p class="ns-muted">${T.loading}</p></div>
      </aside>`;
    document.body.append(panel);
    panel.querySelector('.ns-backdrop').addEventListener('click', close);
    panel.querySelector('.ns-close').addEventListener('click', close);
    panel.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
    const search = panel.querySelector('.ns-search');
    search.addEventListener('input', () => { state.q = search.value.trim().toLowerCase(); render(); });
    const lv = panel.querySelector('.ns-level input');
    if (lv) { lv.checked = !state.all; lv.addEventListener('change', () => { state.all = !lv.checked; render(); }); }
  }
  let lastFocus = null;
  function open(targetTitle) {
    if (locked()) { flash(T.locked); return; }
    if (!panel) build();
    lastFocus = document.activeElement;
    panel.classList.add('ns-open');
    document.documentElement.classList.add('ns-noscroll');
    load().then(tabs => {
      if (targetTitle) {
        const t = targetTitle.toLowerCase();
        tabs.forEach((tab, i) => { if (tab.entries.some(e => e.title.toLowerCase() === t)) state.tab = i; });
        state.q = t; panel.querySelector('.ns-search').value = targetTitle;
      }
      render();
    }).catch(() => { panel.querySelector('.ns-content').innerHTML = `<p class="ns-muted">${T.error}</p>`; });
    setTimeout(() => panel.querySelector('.ns-search').focus(), 50);
  }
  function close() {
    if (!panel) return;
    panel.classList.remove('ns-open');
    document.documentElement.classList.remove('ns-noscroll');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function render() {
    load().then(tabs => {
      const nav = panel.querySelector('.ns-tabs');
      const visible = e => (state.all || e.ab == null || e.ab <= level) && (!state.q || e.text.includes(state.q));
      nav.innerHTML = tabs.map((t, i) => {
        const n = t.entries.filter(visible).length;
        return `<button type="button" role="tab" aria-selected="${i === state.tab}" data-i="${i}">${t.title}${state.q ? ` <span class="ns-count">${n}</span>` : ''}</button>`;
      }).join('');
      nav.querySelectorAll('button').forEach(b => b.addEventListener('click', () => { state.tab = +b.dataset.i; render(); }));
      const tab = tabs[state.tab] || tabs[0];
      const box = panel.querySelector('.ns-content');
      if (!tab) { box.innerHTML = `<p class="ns-muted">${T.error}</p>`; return; }
      const list = tab.entries.filter(visible);
      box.innerHTML = (state.q ? '' : tab.intro) + (list.length ? list.map(e => `
        <details class="ns-entry"${state.q || e.short || list.length <= 3 ? ' open' : ''}>
          <summary><span>${e.title}</span>${e.ab != null ? `<span class="ns-ab">${T.from(e.ab)}</span>` : ''}</summary>
          <div class="ns-body">${e.body}</div>
        </details>`).join('') : `<p class="ns-muted">${T.none}</p>`);
      fixUrls(box);
      typeset(box);
    });
  }
  function flash(msg) {
    let n = document.querySelector('.ns-flash');
    if (!n) { n = document.createElement('div'); n.className = 'ns-flash'; n.setAttribute('role', 'status'); document.body.append(n); }
    n.textContent = `🔒 ${msg}`;
    n.classList.add('show');
    clearTimeout(n.t);
    n.t = setTimeout(() => n.classList.remove('show'), 3200);
  }

  // ── Begriffe im Text: [Hypotenuse]{.begriff} ─────────────────────────
  const terms = [...document.querySelectorAll('span.begriff')];
  if (terms.length) {
    let pop = null;
    const hide = () => { if (pop) { pop.remove(); pop = null; } };
    document.addEventListener('click', e => { if (pop && !pop.contains(e.target) && !e.target.closest('span.begriff')) hide(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') hide(); });
    for (const span of terms) {
      span.tabIndex = 0;
      span.setAttribute('role', 'button');
      const show = () => {
        hide();
        if (locked()) { flash(T.locked); return; }
        const want = (span.dataset.ziel || span.textContent).trim();
        pop = document.createElement('div');
        pop.className = 'ns-pop';
        pop.setAttribute('role', 'tooltip');
        pop.innerHTML = `<p class="ns-muted">${T.loading}</p>`;
        document.body.append(pop);
        const place = () => {
          const r = span.getBoundingClientRect();
          const w = Math.min(340, window.innerWidth - 16);
          pop.style.width = w + 'px';
          pop.style.left = Math.max(8, Math.min(r.left + scrollX, scrollX + window.innerWidth - w - 8)) + 'px';
          pop.style.top = (r.bottom + scrollY + 6) + 'px';
        };
        place();
        load().then(tabs => {
          if (!pop) return;
          let found = null;
          for (const t of tabs) for (const e of t.entries) if (!found && e.title.toLowerCase() === want.toLowerCase()) found = e;
          pop.innerHTML = found
            ? `<strong class="ns-pop-title">${found.title}</strong><div class="ns-body">${found.body}</div>
               <button type="button" class="ns-pop-more">${T.more} →</button>`
            : `<p class="ns-muted">${T.notFound}</p>`;
          fixUrls(pop);
          pop.querySelector('.ns-pop-more')?.addEventListener('click', () => { const t = found.title; hide(); open(t); });
          typeset(pop).then(place);
        }).catch(() => { if (pop) pop.innerHTML = `<p class="ns-muted">${T.error}</p>`; });
      };
      span.addEventListener('click', e => { e.preventDefault(); show(); });
      span.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(); } });
    }
  }
})();
