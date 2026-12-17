/*
 * strichliste.js – Strichliste zum Anklicken.
 *
 *   ::: {.strichliste zeilen="Apfel, Banane, Erdbeere, Kiwi"}
 *   :::
 *
 * Je Zeile: Name, gezeichnete Striche (jeder fünfte quer), Knöpfe „+ Strich“ und „− weg“.
 * Die Anzahl wird bewusst NICHT angezeigt – die Lernenden zählen die Striche selbst.
 * Striche bleiben im Browser gespeichert (je Seite und Liste); „Neu anfangen“ leert die Liste.
 */
(function () {
  'use strict';
  const listen = document.querySelectorAll('.strichliste[data-zeilen]');
  if (!listen.length) return;

  const NS = 'http://www.w3.org/2000/svg';
  const STRICH = 6, BUENDEL = 4 * STRICH + 10, HOEHE = 26;   // Abstände in px

  // Striche als SVG: Fünferbündel = vier senkrechte + ein Querstrich
  function zeichne(svg, n) {
    svg.innerHTML = '';
    const buendel = Math.ceil(n / 5);
    const breite = Math.max(1, buendel) * BUENDEL;
    svg.setAttribute('width', breite);
    svg.setAttribute('viewBox', `0 0 ${breite} ${HOEHE}`);
    const linie = (x1, y1, x2, y2) => {
      const l = document.createElementNS(NS, 'line');
      l.setAttribute('x1', x1); l.setAttribute('y1', y1); l.setAttribute('x2', x2); l.setAttribute('y2', y2);
      svg.appendChild(l);
    };
    for (let i = 0; i < n; i++) {
      const b = Math.floor(i / 5), k = i % 5, x0 = b * BUENDEL + 4;
      if (k < 4) linie(x0 + k * STRICH, 3, x0 + k * STRICH, HOEHE - 3);
      else linie(x0 - 4, HOEHE - 7, x0 + 3 * STRICH + 4, 7);
    }
  }

  listen.forEach((box, nr) => {
    const zeilen = box.dataset.zeilen.split(',').map(s => s.trim()).filter(Boolean);
    const key = `lb:strichliste:${location.pathname}:${nr}`;
    let werte = {};
    try { werte = JSON.parse(localStorage.getItem(key)) || {}; } catch (e) { /* leer */ }
    const speichern = () => { try { localStorage.setItem(key, JSON.stringify(werte)); } catch (e) { /* egal */ } };

    const tab = document.createElement('table');
    tab.className = 'table strichliste-tabelle';
    tab.innerHTML = '<thead><tr><th>Wert</th><th>Strichliste</th><th><span class="visually-hidden">Striche ändern</span></th></tr></thead><tbody></tbody>';
    const body = tab.querySelector('tbody');
    const svgs = {};
    zeilen.forEach((name) => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<th scope="row"></th><td class="strichliste-striche"></td>
        <td class="strichliste-knoepfe"><button type="button" class="strichliste-plus">+<span class="strichliste-wort"> Strich</span></button>
        <button type="button" class="strichliste-minus" title="Letzten Strich wegnehmen">−</button></td>`;
      tr.querySelector('th').textContent = name;
      const svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('height', HOEHE);
      svg.setAttribute('aria-hidden', 'true');
      tr.querySelector('.strichliste-striche').appendChild(svg);
      svgs[name] = svg;
      const plus = tr.querySelector('.strichliste-plus'), minus = tr.querySelector('.strichliste-minus');
      plus.setAttribute('aria-label', `Strich bei ${name}`);
      minus.setAttribute('aria-label', `Strich bei ${name} wegnehmen`);
      const setze = (n) => { werte[name] = Math.max(0, n); zeichne(svg, werte[name]); speichern(); };
      plus.addEventListener('click', () => setze((werte[name] || 0) + 1));
      minus.addEventListener('click', () => setze((werte[name] || 0) - 1));
      zeichne(svg, werte[name] || 0);
      body.appendChild(tr);
    });
    const reset = document.createElement('button');
    reset.type = 'button';
    reset.className = 'strichliste-reset';
    reset.textContent = '↺ Neu anfangen';
    reset.addEventListener('click', () => { werte = {}; speichern(); zeilen.forEach(n => zeichne(svgs[n], 0)); });
    box.append(tab, reset);
  });
})();
