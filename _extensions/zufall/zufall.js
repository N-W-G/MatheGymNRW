// zufall.js – zeigt zu jeder Zufallsaufgabe die Musterlösung der gerade gewählten Variante.
// math-exercise wählt Pool-Varianten über CTMVariants (ctm-libs); wir merken uns die
// Auswahl-Objekte je Label und lesen daraus die Nummer der aktuellen Variante.
(function () {
  'use strict';
  var auswahl = {};

  function haenge(api) {
    if (!api || api.__zufall) return api;
    var create = api.create;
    api.create = function (options) {
      var chooser = create.apply(this, arguments);
      if (options && options.label) auswahl[options.label] = chooser;
      return chooser;
    };
    api.__zufall = true;
    return api;
  }
  if (globalThis.CTMVariants) haenge(globalThis.CTMVariants);
  else {
    var gemerkt;
    Object.defineProperty(globalThis, 'CTMVariants', {
      configurable: true,
      get: function () { return gemerkt; },
      set: function (wert) { gemerkt = haenge(wert); },
    });
  }

  function nummer(label) {
    var c = auswahl[label];
    if (c && c.current() && Number.isInteger(c.current().n)) return c.current().n;
    try {   // ohne gemeinsamen Speicher: math-exercise merkt den Index in sessionStorage
      var i = sessionStorage.getItem('math-pool|' + location.pathname + '|' + label);
      if (i !== null && /^\d+$/.test(i)) return Number(i) + 1;
    } catch (e) {}
    return 1;
  }

  function aktualisiere(huelle) {
    var n = String(nummer(huelle.dataset.fuer));
    var gefunden = false;
    huelle.querySelectorAll(':scope > .zufall-loesung').forEach(function (l) {
      var an = l.dataset.n === n;
      l.classList.toggle('aktiv', an);
      if (an) gefunden = true;
    });
    if (!gefunden) { var erste = huelle.querySelector(':scope > .zufall-loesung'); if (erste) erste.classList.add('aktiv'); }
  }

  function start() {
    document.querySelectorAll('.zufall-loesungen[data-fuer]').forEach(function (huelle) {
      var label = huelle.dataset.fuer;
      var zelle = document.querySelector('.math-exercise-cell[data-label="' + CSS.escape(label) + '"]');
      aktualisiere(huelle);
      if (!zelle) return;
      var geplant = false;
      new MutationObserver(function () {
        if (geplant) return;
        geplant = true;
        requestAnimationFrame(function () { geplant = false; aktualisiere(huelle); });
      }).observe(zelle, { childList: true, subtree: true });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(start, 0); });
  else setTimeout(start, 0);
})();
