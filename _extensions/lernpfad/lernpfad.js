/*
 * lernpfad.js – Fortschritt, XP, Erfolge, Streak und Hinweise für Lern-Webseiten.
 *
 * Datenquellen:
 *   - course.json (vom pre-render-Skript erzeugt): Module, Seiten, Aufgaben-IDs, Erfolge
 *   - Event `ctm:result` (py-exercise, latex-exercise, …): {component, id, status, score}
 *   - <meta name="lernpfad"> aus _quarto.yml (`lernpfad: {key, name, ranks}`), siehe lernpfad.lua
 * Gespeichert wird alles in localStorage unter einem projektweiten Schlüssel,
 * also seitenübergreifend für die ganze Website.
 */
// Mathe NRW: kein sichtbares Neuladen beim ersten Besuch. Die ctm-Laufzeit lädt die Seite sonst einmal
// neu, sobald der coi-Service-Worker bereit ist (nötig nur für Python-input() und sanftes Stoppen – beides
// gibt es hier nicht). Der Service Worker registriert sich trotzdem; ab dem nächsten Seitenaufruf ist die
// Seite ohnehin isoliert. Muss vor dem Ereignis „coi-sw-ready“ gesetzt sein (lernpfad.js lädt im <head>).
if (typeof window !== 'undefined' && !window.qpyodideCoiSettled) window.qpyodideCoiSettled = Promise.resolve(true);

(function () {
  'use strict';

  // Projekt-Einstellungen (von lernpfad.lua als <meta name="lernpfad"> eingebettet)
  let CONF = {};
  try { CONF = JSON.parse((document.querySelector('meta[name="lernpfad"]') || {}).content || '{}'); } catch (e) { /* Standardwerte */ }
  const KEY = `lernpfad:${CONF.key || 'python-path'}:v1`;
  // Quarto schreibt .html-Pfade in Metadaten relativ um ("../fortschritt.html") – nur der Dateiname zählt
  const PROGRESS_PAGE = (CONF.progress || 'progress.html').replace(/^(\.\.?\/)+/, '');
  // Bereiche (z. B. Klassen): gewählter Bereich und Kurs (gk/lk), eigener Schlüssel
  const SEL_KEY = `lernpfad:${CONF.key || 'python-path'}:auswahl`;
  let selection = {};
  try { selection = JSON.parse(localStorage.getItem(SEL_KEY)) || {}; } catch (e) { /* leer */ }
  function saveSelection() { try { localStorage.setItem(SEL_KEY, JSON.stringify(selection)); } catch (e) { /* egal */ } }
  // für loesungsweg/weg.js: dieselbe Auswahl benutzen (sonst überschreibt ein späteres Speichern die Wahl)
  window.LpAuswahl = { get: () => selection, set: (k, v) => { selection[k] = v; saveSelection(); } };
  const SOLUTION_AFTER = 3;      // Lösung wird nach so vielen Fehlversuchen freigeschaltet
  const NO_HELP_BONUS = 1.5;     // XP-Faktor, wenn ohne Hinweis/Lösung gelöst

  const offset = (document.querySelector('meta[name="quarto:offset"]') || {}).content || './';
  const rootUrl = new URL(offset, location.href);
  const lang = (document.documentElement.lang || 'en').slice(0, 2);
  const reduceMotion = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------------------------------------------------------------- Texte (i18n)
  const TEXTS = {
    en: {
      exercise: 'Exercise', solved: 'Solved', notSolved: 'Not solved yet',
      hint: 'Hint', solution: 'Solution', solutionLocked: n => `Solution unlocks after ${n} more attempt${n === 1 ? '' : 's'} or all hints`,
      hintLocked: 'Open the previous hint first',
      xpGain: xp => `+${xp} XP`, bonus: 'no-help bonus',
      achievement: 'Achievement unlocked', lessonDone: 'Lesson complete!', lessonDoneSub: 'All exercises on this page are solved.',
      moduleDone: 'Module complete!', start: 'Start learning', cont: 'Continue', allDone: 'Everything solved – amazing!',
      overall: 'Course progress', xp: 'XP', streak: 'Day streak', achievements: 'Achievements', exercisesSolved: 'Exercises solved',
      rankNext: (n, r) => `${n} XP to ${r}`, rankMax: 'Highest rank reached',
      lessons: 'lessons', ofLessons: (a, b) => `${a} / ${b} exercises`, new: 'New', inProgress: 'In progress', done: 'Completed',
      secret: 'Secret achievement', secretDesc: 'Keep learning to find out.',
      lessonOf: (i, n) => `Lesson ${i} of ${n}`,
      export: 'Export progress', import: 'Import progress', reset: 'Reset progress',
      resetConfirm: 'Really delete all progress, XP and achievements in this browser? This cannot be undone.',
      importOk: 'Progress imported.', importFail: 'This file is not a valid progress export.',
      firstTry: 'First try', attempts: n => `${n} attempt${n === 1 ? '' : 's'}`,
      less: 'less', more: 'more', activity: 'Activity',
      ranks: ['Newcomer', 'Explorer', 'Scripter', 'Coder', 'Pythonista', 'Guru'],
      similar: 'New exercise:', similarDir: { easier: 'Easier', same: 'Similar', harder: 'Harder' },
      similarTitle: { easier: 'Let the AI create an easier exercise like this one', same: 'Let the AI create a similar exercise', harder: 'Let the AI create a harder exercise' },
      genAsking: 'The AI is writing a new exercise…', genChecking: 'Checking the AI’s solution against its tests…', genFixing: 'The solution failed its tests – the AI is fixing it…', genShowing: 'Preparing the editor…', genVerifyTimeout: 'Checking the generated solution took too long.', genCancel: 'Cancel', genRemove: 'Remove', genTag: 'Generated',
      fbNeedsCode: 'Write some code of your own first – then the AI can give you feedback on it.',
      genSettings: 'AI settings', genNeedsApi: 'Choose "Direct API" in the AI settings and enter your API key.',
      genUnavailable: 'AI exercises are not available on this page.', genFailed: 'The AI could not create a working exercise. Please try again.',
      showNav: 'Show navigation', hideNav: 'Hide navigation', showToc: 'Show table of contents', hideToc: 'Hide table of contents',
      numOnly: 'Please enter the result as a number, not a calculation.',
      numDigits: 'Write the number with digits, for example 12.',
      achOf: (a, b) => `${a} of ${b}`,
      testTitle: 'Test – like a class exam',
      testIntro: 'No hints, no solutions, no checking in between. Answer everything and submit at the end – after that nothing can be changed and you get your grade.',
      entryTitle: 'Entry test',
      entryIntro: 'Find out what you already know from previous years. After submitting you see which topics to review.',
      testSubmit: 'Submit test', testNo: 'Keep working', testYes1: 'Submit', testYes2: 'Yes, submit for good',
      testSure: 'Are you sure?',
      testConfirm1: 'After submitting you cannot change your answers.',
      testConfirm2: 'Last question: the test is now graded and locked.',
      testEmpty: n => `You left ${n} field${n === 1 ? '' : 's'} empty.`,
      testFilled: (a, b) => `${a} of ${b} fields filled`,
      testGrading: 'Grading …',
      testPoints: (a, b) => `${Math.round(a * 10) / 10} / ${b} pts`,
      testScore: (p, m, pct) => `${p} of ${m} points (${pct} %)`,
      testBest: (g, pct) => `best result: grade ${g} (${pct} %)`,
      gradeName: g => `Grade ${g}`,
      gradeShort: g => `Grade ${g}`,
      entryDone: 'Entry test graded',
      testRepeat: 'You should review:',
      testAllGood: 'Everything is in place!',
      testRetry: 'Take the test again',
      testRetryInfo: 'Your answers will be deleted. Your best result is kept.',
      timeInfo: m => `Time limit: ${m} minutes. Start the clock when you begin – just like in the real exam.`,
      timeStart: 'Start clock', timeLeft: 'left', timeUpTitle: 'Time is up',
      timeUpText: 'In the real exam you would have to hand in now.',
      timeSubmitNow: 'Submit now', timeGoOn: 'Keep working without limit',
      timeUsed: (u, m) => `Time: ${u} of ${m} min`, timeOver: n => ` (${n} min over)`,
      testCol: 'Test', testBestCol: 'Best result', testLastCol: 'Last', testTries: 'Attempts',
      testOpen: 'not taken yet', testNone: 'There are no tests for your grades yet.',
      keysTitle: 'Keyboard shortcuts',
      viewTitle: 'View and start page', viewEx: 'Exercises',
      viewOptions: [['compact', 'Compact: answer field with ✓, everything else behind ⋯ (opens by itself after a wrong answer)'], ['full', 'Detailed: all buttons always visible']],
      compareLabel: 'Comparison sign', quickCheck: 'Check', quickMore: 'More: hints, solution, feedback',
      pinOn: 'Always show these buttons (for all exercises)', pinOff: 'Unpin: hide these buttons behind ⋯ again', pinLabel: 'Pin', pinnedLabel: 'Pinned',
      startTitle: 'Start page', startIntro: 'Where should the site open when you come back?',
      startOptions: [['overview', 'Overview (choose your level)'], ['track', 'My last level'], ['last', 'The page I visited last']],
      startNote: 'The logo at the top left always leads to the overview.', startSaved: 'Saved.',
      keyNext: 'Next', keyPrev: 'Back',
      keys: [['Enter', 'in an answer field: check · elsewhere: next page'],
        ['Alt+Shift+→', 'next page'], ['Alt+Shift+←', 'previous page'], ['Esc', 'close window']],
      soon: 'Coming soon', basics: 'Basics', topics: 'Topics', course: 'Course', gk: 'Basic course', lk: 'Advanced course',
      lkTag: 'LK', lkPeek: 'See how this looks in the advanced course', lkPeekTitle: 'In the advanced course (LK)', lkInline: 'Advanced course (LK)',
      lkClose: 'Close', lkNotCounted: 'Advanced-course exercise – it does not count in the basic course.',
      lkPage: 'This lesson belongs to the advanced course (LK). In the basic course it does not count, but feel free to try it.',
      yourTrack: 'Your choice', chooseTrack: 'Choose', noTracks: '',
    },
    de: {
      exercise: 'Aufgabe', solved: 'Gelöst', notSolved: 'Noch nicht gelöst',
      hint: 'Hinweis', solution: 'Lösung', solutionLocked: n => `Lösung nach ${n} weiteren Versuch${n === 1 ? '' : 'en'} oder allen Hinweisen`,
      hintLocked: 'Öffne zuerst den vorherigen Hinweis',
      xpGain: xp => `+${xp} XP`, bonus: 'Bonus ohne Hilfe',
      achievement: 'Erfolg freigeschaltet', lessonDone: 'Lektion geschafft!', lessonDoneSub: 'Alle Aufgaben dieser Seite sind gelöst.',
      moduleDone: 'Modul abgeschlossen!', start: 'Jetzt starten', cont: 'Weitermachen', allDone: 'Alles gelöst – stark!',
      overall: 'Kursfortschritt', xp: 'XP', streak: 'Tage in Folge', achievements: 'Erfolge', exercisesSolved: 'Aufgaben gelöst',
      rankNext: (n, r) => `noch ${n} XP bis ${r}`, rankMax: 'Höchster Rang erreicht',
      lessons: 'Lektionen', ofLessons: (a, b) => `${a} / ${b} Aufgaben`, new: 'Neu', inProgress: 'Angefangen', done: 'Abgeschlossen',
      secret: 'Geheimer Erfolg', secretDesc: 'Lern weiter, um ihn zu entdecken.',
      lessonOf: (i, n) => `Lektion ${i} von ${n}`,
      export: 'Fortschritt exportieren', import: 'Fortschritt importieren', reset: 'Fortschritt zurücksetzen',
      resetConfirm: 'Wirklich den gesamten Fortschritt, alle XP und Erfolge in diesem Browser löschen? Das kann nicht rückgängig gemacht werden.',
      importOk: 'Fortschritt importiert.', importFail: 'Diese Datei ist kein gültiger Fortschritts-Export.',
      firstTry: 'Erster Versuch', attempts: n => `${n} Versuch${n === 1 ? '' : 'e'}`,
      less: 'weniger', more: 'mehr', activity: 'Aktivität',
      ranks: ['Neuling', 'Entdecker', 'Skripter', 'Coder', 'Pythonista', 'Guru'],
      similar: 'Neue Aufgabe:', similarDir: { easier: 'Leichter', same: 'Ähnlich', harder: 'Schwerer' },
      similarTitle: { easier: 'Die KI erstellt eine leichtere Aufgabe dieser Art', same: 'Die KI erstellt eine ähnliche Aufgabe', harder: 'Die KI erstellt eine schwerere Aufgabe' },
      genAsking: 'Die KI schreibt eine neue Aufgabe …', genChecking: 'Die Lösung der KI wird gegen ihre Tests geprüft …', genFixing: 'Die Lösung bestand ihre Tests nicht – die KI bessert nach …', genShowing: 'Editor wird vorbereitet …', genVerifyTimeout: 'Die Prüfung der erzeugten Lösung hat zu lange gedauert.', genCancel: 'Abbrechen', genRemove: 'Entfernen', genTag: 'Erzeugt',
      fbNeedsCode: 'Schreib zuerst eigenen Code – dann kann die KI dir Feedback dazu geben.',
      genSettings: 'KI-Einstellungen', genNeedsApi: 'Wähle in den KI-Einstellungen „Direct API“ und trage deinen API-Schlüssel ein.',
      genUnavailable: 'KI-Aufgaben sind auf dieser Seite nicht verfügbar.', genFailed: 'Die KI konnte keine funktionierende Aufgabe erstellen. Bitte noch einmal versuchen.',
      showNav: 'Navigation einblenden', hideNav: 'Navigation ausblenden', showToc: 'Inhaltsverzeichnis einblenden', hideToc: 'Inhaltsverzeichnis ausblenden',
      numOnly: 'Gib das Ergebnis als Zahl ein, nicht als Rechnung.',
      numDigits: 'Schreib die Zahl mit Ziffern, zum Beispiel 12.',
      achOf: (a, b) => `${a} von ${b}`,
      testTitle: 'Test – wie eine Klassenarbeit',
      testIntro: 'Keine Hinweise, keine Lösungen, kein Prüfen zwischendurch. Beantworte alles und gib den Test am Ende ab – danach kannst du nichts mehr ändern und bekommst deine Note.',
      entryTitle: 'Eingangstest',
      entryIntro: 'Finde heraus, was du aus den Vorjahren schon sicher kannst. Keine Hilfen, kein Prüfen zwischendurch. Nach der Abgabe siehst du, welche Themen du wiederholen solltest.',
      testSubmit: 'Test abgeben', testNo: 'Weiter bearbeiten', testYes1: 'Abgeben', testYes2: 'Ja, endgültig abgeben',
      testSure: 'Ganz sicher?',
      testConfirm1: 'Nach der Abgabe kannst du deine Antworten nicht mehr ändern.',
      testConfirm2: 'Letzte Rückfrage: Der Test wird jetzt ausgewertet und gesperrt.',
      testEmpty: n => `Du hast noch ${n} Feld${n === 1 ? '' : 'er'} leer gelassen.`,
      testFilled: (a, b) => `${a} von ${b} Feldern ausgefüllt`,
      testGrading: 'Wird ausgewertet …',
      testPoints: (a, b) => `${String(Math.round(a * 10) / 10).replace('.', ',')} / ${b} P.`,
      testScore: (p, m, pct) => `${p} von ${m} Punkten (${pct} %)`,
      testBest: (g, pct) => `bestes Ergebnis: Note ${g} (${pct} %)`,
      gradeName: g => `Note ${g} – ${['', 'sehr gut', 'gut', 'befriedigend', 'ausreichend', 'mangelhaft', 'ungenügend'][g]}`,
      gradeShort: g => `Note ${g}`,
      entryDone: 'Eingangstest ausgewertet',
      testRepeat: 'Das solltest du wiederholen:',
      testAllGood: 'Alles sitzt – du bist bereit für das neue Schuljahr!',
      testRetry: 'Test noch einmal schreiben',
      testRetryInfo: 'Deine Antworten werden gelöscht. Dein bestes Ergebnis bleibt gespeichert.',
      timeInfo: m => `Zeitvorgabe: ${m} Minuten. Starte die Uhr, wenn du anfängst – wie in der echten Prüfung.`,
      timeStart: 'Uhr starten', timeLeft: 'übrig', timeUpTitle: 'Die Zeit ist um',
      timeUpText: 'In der echten Prüfung müsstest du jetzt abgeben.',
      timeSubmitNow: 'Jetzt abgeben', timeGoOn: 'Ohne Zeitlimit weiterschreiben',
      timeUsed: (u, m) => `Bearbeitungszeit: ${u} von ${m} min`, timeOver: n => ` (${n} min überzogen)`,
      testCol: 'Test', testBestCol: 'Bestes Ergebnis', testLastCol: 'Zuletzt', testTries: 'Versuche',
      testOpen: 'noch nicht geschrieben', testNone: 'Für deine Klassen gibt es noch keine Tests.',
      keysTitle: 'Tastenkürzel',
      viewTitle: 'Ansicht und Startseite', viewEx: 'Aufgaben',
      viewOptions: [['compact', 'Kompakt: Antwortfeld mit ✓, alles andere hinter ⋯ (klappt nach einer falschen Antwort von selbst auf)'], ['full', 'Ausführlich: alle Knöpfe immer sichtbar']],
      compareLabel: 'Vergleichszeichen', quickCheck: 'Überprüfen', quickMore: 'Mehr: Hinweise, Lösung, Feedback',
      pinOn: 'Diese Knöpfe immer zeigen (bei allen Aufgaben)', pinOff: 'Lösen: Knöpfe wieder hinter ⋯ verstecken', pinLabel: 'Anpinnen', pinnedLabel: 'Angepinnt',
      startTitle: 'Startseite', startIntro: 'Wo soll die Seite starten, wenn du wiederkommst?',
      startOptions: [['overview', 'Übersicht (Klassenwahl)'], ['track', 'Zuletzt bearbeitete Klasse'], ['last', 'Zuletzt bearbeitete Seite']],
      startNote: 'Das Logo oben links führt immer zur Übersicht.', startSaved: 'Gespeichert.',
      keyNext: 'Weiter', keyPrev: 'Zurück',
      keys: [['Enter', 'im Eingabefeld: Antwort prüfen · sonst: weiter zur nächsten Seite'],
        ['Alt+Shift+→', 'nächste Seite'], ['Alt+Shift+←', 'vorige Seite'], ['Esc', 'Fenster schließen']],
      soon: 'Bald verfügbar', basics: 'Grundlagen', topics: 'Themenfelder', course: 'Kurs', gk: 'Grundkurs', lk: 'Leistungskurs',
      lkTag: 'LK', lkPeek: 'So sähe das im LK aus', lkPeekTitle: 'So sähe das im Leistungskurs aus', lkInline: 'LK-Vertiefung',
      lkClose: 'Schließen', lkNotCounted: 'LK-Aufgabe – sie zählt im Grundkurs nicht.',
      lkPage: 'Diese Lektion gehört zum Leistungskurs. Im Grundkurs zählt sie nicht – du kannst sie aber gern ausprobieren.',
      yourTrack: 'Deine Auswahl', chooseTrack: 'Auswählen', noTracks: '',
    },
  };
  const T = TEXTS[lang] || TEXTS.en;
  if (Array.isArray(CONF.ranks) && CONF.ranks.length === 6) T.ranks = CONF.ranks;
  const RANK_XP = [0, 100, 300, 700, 1200, 2000];

  // ---------------------------------------------------------------- Speicher
  function emptyState() {
    return { v: 1, ex: {}, days: {}, achievements: {}, visits: {}, tests: {} };
  }
  function load() {
    try {
      const s = JSON.parse(localStorage.getItem(KEY));
      if (s && s.v === 1) return Object.assign(emptyState(), s);
    } catch (e) { /* defekter Eintrag -> neu anfangen */ }
    return emptyState();
  }
  let state = load();
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { console.warn('[lernpfad] Speichern fehlgeschlagen', e); }
  }
  function rec(id) {
    return state.ex[id] || (state.ex[id] = { attempts: 0, hints: 0, revealed: false, solved: null });
  }
  const today = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;

  // ---------------------------------------------------------------- Kursdaten
  let course = null;
  const exIndex = {};   // id -> {xp, page, group, area}
  const pageIndex = {}; // pfad -> {page, group, area, i}

  function indexCourse() {
    for (const area of ['modules', 'practice']) {
      for (const group of (area === 'modules' && course.allModules) || course[area]) {
        group.area = area;
        group.pages.forEach((page, i) => {
          pageIndex[page.path] = { page, group, area, i };
          for (const ex of page.exercises) exIndex[ex.id] = { xp: ex.xp, lk: !!ex.lk, page, group, area };
        });
      }
    }
  }

  // ---------------------------------------------------------------- Bereiche (Klassen) und Kurs
  // course.json mit `tracks`: jeder Bereich hat eigene Module. Fortschritt, „Weitermachen“ und
  // Übersicht gelten für den aktuellen Bereich (aus dem Seitenpfad, sonst aus der Auswahl);
  // XP, Rang, Serie und Erfolge gelten seitenweit. Im Grundkurs zählen LK-Aufgaben (lk: true) nicht.
  let track = null;
  let lkMode = selection.kurs === 'lk';
  const counts = e => lkMode || !e.lk;
  const trackOf = path => (course && course.tracks || []).find(t => path && path.split('/')[0] === t.id) || null;
  function setupTracks() {
    if (!course.tracks) return;
    course.allModules = [];
    for (const t of course.tracks) for (const m of t.modules) { m.track = t; course.allModules.push(m); }
    course.practice = course.practice || [];
    track = trackOf(here);
    if (track) {
      // Bereich und zuletzt besuchte Seite merken (für die einstellbare Startseite, siehe index.qmd)
      if (selection.track !== track.id || selection.last !== here) { selection.track = track.id; selection.last = here; saveSelection(); }
    } else {
      track = course.tracks.find(t => t.id === selection.track) || null;
    }
    lkMode = !!(track && track.courses && selection.kurs === 'lk');
    course.modules = track ? track.modules : [];
    document.body.classList.toggle('lp-kurs-lk', lkMode);
    document.body.classList.toggle('lp-kurs-gk', !!(track && track.courses && !lkMode));
  }
  const trackPages = t => [].concat(...t.modules.map(m => m.pages));
  function setKurs(kurs) {
    selection.kurs = kurs;
    saveSelection();
    location.reload();
  }

  // Pfad relativ zur Website-Wurzel, z. B. "learn/01-first-steps/01-hello.html"
  function sitePath(href) {
    const u = new URL(href, location.href);
    if (u.origin !== rootUrl.origin || !u.pathname.startsWith(rootUrl.pathname)) return null;
    let p = decodeURIComponent(u.pathname.slice(rootUrl.pathname.length));
    if (p === '' || p.endsWith('/')) p += 'index.html';
    return p;
  }
  const here = sitePath(location.href);
  const url = path => new URL(path, rootUrl).href;

  // ---------------------------------------------------------------- Auswertung
  const isSolved = id => !!(state.ex[id] && state.ex[id].solved);
  function count(pages) {
    let total = 0, done = 0;
    for (const p of pages) for (const e of p.exercises) { if (!counts(e)) continue; total++; if (isSolved(e.id)) done++; }
    return { total, done, pct: total ? done / total : 0 };
  }
  function stats() {
    const ids = Object.keys(state.ex).filter(isSolved);
    const tests = Object.values(state.tests || {}).filter(t => t.best);
    const exams = tests.filter(t => t.kind !== 'eingang');
    const xp = ids.reduce((s, id) => s + (state.ex[id].xp || 0), 0) + tests.reduce((s, t) => s + (t.best.xp || 0), 0);
    let rank = 0;
    RANK_XP.forEach((min, i) => { if (xp >= min) rank = i; });
    return {
      solved: ids.length,
      xp,
      rank,
      firstTry: ids.filter(id => state.ex[id].firstTry).length,
      noHelp: ids.filter(id => state.ex[id].noHelp).length,
      maxComeback: Math.max(0, ...ids.map(id => state.ex[id].attempts - 1)),
      streak: streak(),
      tests: exams.length,
      grades: exams.map(t => t.best.grade),
      entryTests: tests.length - exams.length,
      allPages: course ? [].concat(...course.modules.map(m => m.pages)) : [],
    };
  }
  function streak() {
    let n = 0;
    const d = new Date();
    if (!state.days[today(d)]) d.setDate(d.getDate() - 1);   // heute noch nichts gemacht: Streak läuft noch
    while (state.days[today(d)]) { n++; d.setDate(d.getDate() - 1); }
    return n;
  }

  function ruleMet(rule, s) {
    const [type, arg] = Object.entries(rule || {})[0] || [];
    const group = (area, id) => (((area === 'modules' && course.allModules) || course[area]).find(g => g.id === id) || { pages: [] }).pages;
    switch (type) {
      case 'solved': return s.solved >= arg;
      case 'first-try': return s.firstTry >= arg;
      case 'no-help': return s.noHelp >= arg;
      case 'comeback': return s.maxComeback >= arg;
      case 'streak': return s.streak >= arg;
      case 'xp': return s.xp >= arg;
      case 'quiz-serie': return ((state.quiz || {}).beste || 0) >= arg;
      case 'quiz-stufe': return ((state.quiz || {}).geschafft || []).length >= arg;
      case 'module': { const c = count(group('modules', arg)); return c.total > 0 && c.done === c.total; }
      case 'practice': { const c = count(group('practice', arg)); return c.total > 0 && c.done === c.total; }
      case 'all-modules': { const c = count(s.allPages); return c.total > 0 && c.done === c.total; }
      case 'track': {
        const t = (course.tracks || []).find(x => x.id === arg);
        const c = count(t ? trackPages(t) : []);
        return c.total > 0 && c.done === c.total;
      }
      case 'module-start': return count(group('modules', arg)).done > 0;
      case 'tests': return s.tests >= arg;
      case 'grade': return s.grades.some(g => g <= arg);
      case 'grades': return s.grades.filter(g => g <= arg[0]).length >= arg[1];
      case 'entry-test': return s.entryTests >= arg;
      case 'field': {
        const mods = (course.allModules || course.modules).filter(m => m.field === arg[0] && (lkMode || !m.lk));
        return mods.filter(m => { const c = count(m.pages); return c.total > 0 && c.done === c.total; }).length >= arg[1];
      }
      case 'hour': return Object.values(state.ex).some(r => r.solved && new Date(r.solved).getHours() >= arg[0] && new Date(r.solved).getHours() < arg[1]);
      default: return false;
    }
  }
  // Quiz auf der Startseite: Stand im Lernstand, zählt nur für eigene Erfolge (keine XP)
  window.LpQuiz = {
    get: () => state.quiz,
    set: (q) => { state.quiz = Object.assign({}, q); save(); checkAchievements(true); }
  };
  function checkAchievements(announce) {
    if (!course) return;
    const s = stats();
    for (const a of course.achievements) {
      if (state.achievements[a.id] || (a.lk && !lkMode) || !ruleMet(a.rule, s)) continue;
      state.achievements[a.id] = new Date().toISOString();
      if (announce) { toast(`${a.icon} ${a.title}`, T.achievement, 'achievement'); confetti(); }
    }
    save();
  }

  // ---------------------------------------------------------------- Ergebnis-Events
  document.addEventListener('ctm:result', (event) => {
    const d = event.detail || {};
    if (!d.id || d.status === 'invalid' || String(d.id).startsWith('gen:')) return;   // erzeugte Aufgaben zählen nicht
    if (document.querySelector(`.weg .py-exercise-cell[data-ctm-id="${CSS.escape(String(d.id))}"]`)) return;   // Lösungsweg: zählt nicht
    if (TEST_IDS.has(d.id)) { testResults[d.id] = d; return; }                        // Test: wird gesammelt ausgewertet
    const lkInfo = exIndex[d.id];
    if (lkInfo && lkInfo.lk && !lkMode) {   // LK-Aufgabe im Grundkurs: lösbar, zählt aber nicht
      if (d.status === 'correct') toast('🎓', T.lkNotCounted, 'xp');
      return;
    }
    const r = rec(d.id);
    if (r.solved) { refreshAll(); return; }   // schon gelöst: nichts mehr zu vergeben
    r.attempts++;
    if (d.status === 'correct') {
      const info = exIndex[d.id];
      const base = info ? info.xp : 10;
      r.solved = new Date().toISOString();
      r.firstTry = r.attempts === 1;
      r.noHelp = r.hints === 0 && !r.revealed;
      r.xp = Math.round(base * (r.noHelp ? NO_HELP_BONUS : 1));
      state.days[today()] = (state.days[today()] || 0) + 1;
      save();
      toast(T.xpGain(r.xp), r.noHelp ? T.bonus : '', 'xp');
      const before = info && count(info.group.pages);
      checkAchievements(true);
      if (info && before.done === before.total) {
        if (info.area === 'modules') { toast(`${info.group.icon} ${info.group.short}`, T.moduleDone, 'achievement'); confetti(); }
      }
    } else {
      save();
    }
    refreshAll();
  });

  // ---------------------------------------------------------------- Gestaltung: Inhaltsfeld, Altersstufe, Figur
  const DE = lang === 'de';
  const FELDER = [[/arithmetik|algebra/i, 'arithmetik'], [/geometrie/i, 'geometrie'], [/funktion/i, 'funktionen'],
    [/stochastik/i, 'stochastik'], [/analysis/i, 'analysis'], [/prüfung/i, 'pruefung']];
  const feldVon = g => (g && g.field && (FELDER.find(([re]) => re.test(g.field)) || [])[1]) || '';
  const feldAttr = g => { const x = feldVon(g); return x ? ` data-feld="${x}"` : ''; };
  const stufeVon = id => { const n = +((/^klasse-(\d+)/.exec(id || '') || [])[1] || 0); return !n ? '' : n <= 6 ? 'unten' : n <= 10 ? 'mitte' : 'oben'; };
  // Figur „Geo“: ein freundliches Geodreieck
  const FIGUR = `<svg class="lp-figur" viewBox="0 0 120 84" aria-hidden="true"><path d="M8 74 60 10l52 64Z" fill="#ffd166" stroke="#8a5a00" stroke-width="4" stroke-linejoin="round"/>
    <path d="M22 74v-6m12 6v-9m12 9v-6m14 6v-9m14 9v-6m12 6v-9m12 9v-6" stroke="#8a5a00" stroke-width="2.5" stroke-linecap="round"/>
    <circle cx="51" cy="42" r="4" fill="#2b3648"/><circle cx="69" cy="42" r="4" fill="#2b3648"/><path d="M51 52q9 9 18 0" fill="none" stroke="#2b3648" stroke-width="3" stroke-linecap="round"/></svg>`;

  // ---------------------------------------------------------------- Aufgaben auf der Seite
  // Ordnet .lp-help-Blöcke der vorherigen Aufgabe zu und baut Kopfzeile + Hilfeleiste.
  const cells = [];
  function setupExercises() {
    let current = null;
    // Aufgaben-Container: py-exercise (.py-exercise-cell) oder eigene Komponenten (.lp-exercise), jeweils mit data-ctm-id
    for (const el of document.querySelectorAll('.py-exercise-cell, .math-exercise-cell, .lp-exercise, .lp-help')) {
      if (el.closest('.lp-test')) continue;   // Tests haben eigene Regeln (setupTests)
      if (el.classList.contains('py-exercise-cell') && el.closest('.weg')) continue;   // Python-Lösungsweg: freiwillig
      if (!el.classList.contains('lp-help')) {
        current = { id: el.dataset.ctmId, el, hints: [], solution: null };
        cells.push(current);
      } else if (current) {
        if (el.dataset.lpKind === 'hint') current.hints.push(el); else current.solution = el;
      }
    }
    cells.forEach((c) => {
      // Leiste unter der Aufgabe: links Hinweise/Lösung, rechts XP + Status.
      // (Nicht in die Zelle selbst – py-exercise baut deren Inhalt asynchron neu auf.)
      const bar = document.createElement('div');
      bar.className = 'lp-helpbar';
      const panels = document.createElement('div');
      panels.className = 'lp-help-panels';
      const items = c.hints.map((el, k) => ({ el, kind: 'hint', n: k + 1 }));
      if (c.solution) items.push({ el: c.solution, kind: 'solution' });
      for (const item of items) {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = `lp-help-btn lp-help-btn-${item.kind}`;
        btn.innerHTML = item.kind === 'hint' ? `💡 ${T.hint} ${item.n}` : `🔑 ${T.solution}`;
        btn.addEventListener('click', () => openHelp(c, item));
        bar.appendChild(btn);
        item.btn = btn;
        const label = document.createElement('div');
        label.className = 'lp-help-label';
        label.textContent = btn.textContent;
        item.el.prepend(label);
        panels.appendChild(item.el);
      }
      similarButtons(c, bar);
      const meta = document.createElement('span');
      meta.className = 'lp-ex-meta';
      bar.appendChild(meta);
      c.meta = meta;
      c.items = items;
      c.el.after(bar);
      bar.after(panels);
      if (c.genBox) panels.after(c.genBox);
    });
  }
  // ---------------------------------------------------------------- Ähnliche Aufgabe (KI)
  // Für py-exercise und latex-exercise. Die KI (Anbieter/Schlüssel aus dem Feedback-Zahnrad von
  // ctm-libs) schreibt eine neue Aufgabe samt Prüfungen und Musterlösung. Die Seite prüft vorher
  // unsichtbar, dass die Musterlösung alle Prüfungen besteht und der Startcode nicht; sonst ein
  // Korrekturversuch. Erzeugte Aufgaben zählen nicht für Fortschritt/XP (IDs beginnen mit "gen:").
  let genCount = 0;
  const genStarters = {};   // Element-ID der erzeugten Aufgabe -> Startcode (für die Feedback-Sperre)
  function withTimeout(promise, ms) {
    return Promise.race([promise, new Promise((_, reject) => setTimeout(() => reject(Object.assign(new Error(T.genVerifyTimeout), { code: 'VERIFY_TIMEOUT' })), ms))]);
  }
  const GEN_COMMON = [
    'Reply with one JSON object only (no prose, no code fences).',
    'The new exercise must practise the same idea as the original but must not copy it or any example from the lesson.',
    'Use only what the course has taught up to this lesson (see the lesson text and the original exercise).',
    'Write the title, task and hint in the language of the lesson text.',
  ];
  const KINDS = {
    python: {
      match: el => el.classList.contains('py-exercise-cell'),
      available: () => !!window.PyExerciseLocal,
      comment: /()#.*$/,
      checksKey: 'tests',
      data(c) {
        const d = (window.__pyExercises || []).find(e => (e.storeId || e.label) === c.id);
        return d && { task: d.task, starter: d.starter, checks: d.tests, raw: d };
      },
      system: [
        'You write short Python practice exercises for a step-by-step beginner course.',
        'The JSON object has exactly these string keys:',
        '"title" (at most 6 words), "task" (Markdown, 1-4 sentences; say exactly what to print or which function to write, with example values),',
        '"starter" (starter code: comments and maybe given variables; it must NOT solve the task), "solution" (a complete, clean reference solution),',
        '"tests" (Python assert statements, each with a helpful message: assert condition, "message"), "hint" (one sentence that helps without giving the solution).',
        'Rules: the tests run after the learner\'s code in the same namespace; everything the code printed is available as the string _output.',
        'Test functions by calling them. Use 2-5 tests. Everything must be deterministic: no input(), no files, no network, no randomness.',
        ...GEN_COMMON,
      ].join('\n'),
      async verify(o) {
        const PX = window.PyExerciseLocal;
        const sol = await withTimeout(PX.run(o.solution, o.tests), 30000);
        const failed = (sol.tests || []).filter(t => !t.passed);
        if (sol.student_error) return `The reference solution raised an error:\n${String(sol.student_error).slice(-800)}`;
        if (!(sol.tests || []).length) return 'The tests contain no assert statements.';
        if (failed.length) return `The reference solution fails ${failed.length} test(s): ${failed.map(t => t.message).join(' | ').slice(0, 800)}`;
        const st = await withTimeout(PX.run(o.starter, o.tests), 30000);
        if (!st.student_error && (st.tests || []).length && (st.tests || []).every(t => t.passed)) return 'The starter code already passes all tests; it must not solve the task.';
        return '';
      },
      async render(c, holder, gen, n) {
        holder.className = 'py-exercise-cell lp-gen-cell';
        holder.id = `py-exercise-gen-${n}`;
        genStarters[holder.id] = gen.starter;
        const d = c.data.raw;
        await window.PyExerciseLocal.ready;
        await window.PyExerciseLocal.setup({
          id: `gen-${n}`, label: `gen-${c.id}-${n}`, storeId: `gen:${c.id}:${n}`, save: false, source: '',
          starter: gen.starter, tests: gen.tests, task: gen.task, showTestHints: true,
          forbiddenImports: d.forbiddenImports || [], forbiddenKeywords: d.forbiddenKeywords || [],
          feedbackLanguage: d.feedbackLanguage, learnerLevel: d.learnerLevel || '',
          feedbackContext: { mode: 'auto', refs: 'auto', text: gen.task },
          policySelection: { exercise: '', name: '' },
        });
      },
    },
    latex: {
      match: el => el.classList.contains('latex-exercise'),
      available: () => !!window.lpLatexExercise,
      comment: /(^|[^\\])%.*$/,
      checksKey: 'checks',
      data(c) {
        try {
          const d = JSON.parse(c.el.querySelector('.lx-data').textContent);
          return { task: d.task || '', starter: d.starter, checks: (d.checks || []).join('\n'), raw: d, mode: c.el.dataset.mode, preview: c.el.dataset.preview };
        } catch (e) { return null; }
      },
      system: [
        'You write short LaTeX practice exercises for a step-by-step beginner course.',
        'The JSON object has exactly these string keys:',
        '"title" (at most 6 words), "task" (Markdown, 1-4 sentences; say exactly what the learner should write and what the result should look like),',
        '"starter" (LaTeX code to start from; it must NOT solve the task), "solution" (a complete, clean reference solution),',
        '"checks" (one check per line, see below), "hint" (one sentence that helps without giving the solution).',
        'Starter and solution use the same mode as the original exercise: in body mode they contain only what goes between \\begin{document} and \\end{document}; in document mode they are complete documents.',
        'Checks, one per line, optionally followed by " || custom failure message":',
        '  has: TEXT            the code contains TEXT',
        '  not: TEXT            the code does not contain TEXT',
        '  count: TEXT >= N     TEXT appears at least N times in the code (also <= or ==)',
        '  regex: PATTERN       a JavaScript regular expression matches the code',
        '  output: TEXT         the rendered text output contains TEXT',
        '  no-output: TEXT      the rendered text output does not contain TEXT',
        'LaTeX comments (%) are ignored by has/not/count/regex. Use 2-5 checks and prefer has, count and regex.',
        'Use output/no-output only for plain paragraphs, lists and simple formatting; never for tables, equations, align, figures, footnotes or verbatim.',
        ...GEN_COMMON,
      ].join('\n'),
      async verify(o, c) {
        const L = window.lpLatexExercise;
        const lines = o.checks.split('\n').map(s => s.trim()).filter(Boolean);
        if (!lines.length) return 'There are no checks.';
        const bad = lines.filter(l => !/^(has|not|count|regex|output|no-output)\s*:/.test(l));
        if (bad.length) return `Unsupported check lines: ${bad.join(' | ')}. Use only has, not, count, regex, output, no-output.`;
        const sol = await withTimeout(L.runChecks(lines, o.solution, c.data.mode), 30000);
        const failed = sol.filter(r => !r.ok);
        if (failed.length) return `The reference solution fails ${failed.length} check(s): ${failed.map(r => r.msg).join(' | ').slice(0, 800)}`;
        const st = await withTimeout(L.runChecks(lines, o.starter, c.data.mode), 30000);
        if (st.every(r => r.ok)) return 'The starter code already passes all checks; it must not solve the task.';
        return '';
      },
      async render(c, holder, gen, n) {
        holder.className = 'latex-exercise lp-gen-cell';
        holder.id = `latex-exercise-gen-${n}`;
        holder.dataset.ctmId = `gen:${c.id}:${n}`;
        holder.dataset.mode = c.data.mode || 'body';
        holder.dataset.preview = c.data.preview || 'live';
        holder.dataset.height = '220';
        const json = JSON.stringify({ starter: gen.starter, checks: gen.checks.split('\n').map(s => s.trim()).filter(Boolean), task: gen.task }).replace(/</g, '\\u003c');
        holder.innerHTML = `<script type="application/json" class="lx-data">${json}</script>`;
        genStarters[holder.id] = gen.starter;
        await window.lpLatexExercise.setup(holder, { save: false });
      },
    },
  };
  function kindOf(el) { return Object.values(KINDS).find(k => k.match(el)); }

  function similarButtons(c, bar) {
    const kind = kindOf(c.el);
    if (!kind) return;
    const data = kind.data(c);
    if (!data) return;
    c.kind = kind;
    c.data = data;
    c.lastGen = null;
    const wrap = document.createElement('span');
    wrap.className = 'lp-similar';
    wrap.innerHTML = `<span class="lp-similar-label">✨ ${T.similar}</span>`;
    c.genBtns = [];
    for (const dir of ['easier', 'same', 'harder']) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'lp-help-btn lp-similar-btn';
      b.textContent = T.similarDir[dir];
      b.title = T.similarTitle[dir];
      b.addEventListener('click', () => generateSimilar(c, dir));
      wrap.appendChild(b);
      c.genBtns.push(b);
    }
    bar.appendChild(wrap);
    c.genBox = document.createElement('div');
    c.genBox.className = 'lp-gen-box';
  }

  const GEN_DIR = {
    easier: 'Make it EASIER than the reference exercise: fewer steps, simpler content or more guidance in the starter code.',
    same: 'Keep the SAME difficulty and concept as the reference exercise, with a fresh context and different content.',
    harder: 'Make it HARDER than the reference exercise by one natural step (one more requirement, step or detail), still within what the course has taught.',
  };
  function parseGen(text, kind) {
    const m = String(text).match(/\{[\s\S]*\}/);
    if (!m) return null;
    try {
      const o = JSON.parse(m[0]);
      if (Array.isArray(o[kind.checksKey])) o[kind.checksKey] = o[kind.checksKey].join('\n');
      for (const k of ['title', 'task', 'starter', 'solution', kind.checksKey]) if (typeof o[k] !== 'string' || !o[k].trim()) return null;
      if (typeof o.hint !== 'string') o.hint = '';
      return o;
    } catch (e) { return null; }
  }
  async function generateSimilar(c, dir) {
    const AI = window.AIFeedback, kind = c.kind;
    const card = document.createElement('div');
    card.className = 'lp-gen-card';
    c.genBox.prepend(card);
    const status = (html, cls = '') => { card.innerHTML = `<div class="lp-gen-status ${cls}">${html}</div>`; };
    const fail = (msg, settings) => {
      status(`<span>⚠️ ${esc(msg)}</span>`, 'lp-gen-error');
      const row = card.querySelector('.lp-gen-status');
      if (settings && AI && AI.openSettings) {
        const b = document.createElement('button');
        b.type = 'button'; b.className = 'lp-help-btn'; b.textContent = `⚙ ${T.genSettings}`;
        b.onclick = () => AI.openSettings();
        row.appendChild(b);
      }
      const x = document.createElement('button');
      x.type = 'button'; x.className = 'lp-gen-close'; x.textContent = '✕'; x.title = T.genRemove;
      x.onclick = () => card.remove();
      row.appendChild(x);
    };
    if (!AI || !AI.getClient || !kind.available()) { fail(T.genUnavailable); return; }
    const controller = new AbortController();
    let userCancelled = false;
    const started = Date.now();
    const step = (text) => {
      status(`<span class="lp-gen-spinner"></span><span>${esc(text)}</span><span class="lp-gen-time"></span>`);
      const cancel = document.createElement('button');
      cancel.type = 'button'; cancel.className = 'lp-help-btn'; cancel.textContent = T.genCancel;
      cancel.onclick = () => { userCancelled = true; controller.abort(); };
      card.querySelector('.lp-gen-status').appendChild(cancel);
    };
    const clock = setInterval(() => {
      const t = card.querySelector('.lp-gen-time');
      if (t) t.textContent = `${Math.round((Date.now() - started) / 1000)} s`;
    }, 1000);
    step(T.genAsking);
    c.genBtns.forEach(b => { b.disabled = true; });
    try {
      let client;
      try {
        const cfg = AI.loadConfig();
        if (cfg.mode !== 'api') throw Object.assign(new Error(T.genNeedsApi), { code: 'CONFIGURATION' });
        client = AI.getClient();
      } catch (e) { throw Object.assign(e, { code: e.code || 'CONFIGURATION' }); }
      const main = document.querySelector('main.content') || document.body;
      const lesson = (document.title + '\n' + main.innerText).replace(/\n{3,}/g, '\n\n').slice(0, 6000);
      const key = kind.checksKey;
      const user = [
        '## Lesson text (what the learner has seen)', lesson,
        '## Original exercise of this lesson', `Task: ${c.data.task}`, c.data.mode ? `Mode: ${c.data.mode}` : '',
        `Starter:\n${c.data.starter}`, `${key}:\n${c.data.checks}`,
        c.lastGen ? `## Reference exercise (the learner's previously generated one)\nTask: ${c.lastGen.task}\n${key}:\n${c.lastGen[key]}` : '',
        '## What to do', GEN_DIR[dir] + (c.lastGen ? ' Compare with the reference exercise above.' : ' The reference exercise is the original exercise.'),
      ].filter(Boolean).join('\n\n');
      const messages = [{ role: 'system', content: kind.system }, { role: 'user', content: user }];
      const validate = (text) => parseGen(text, kind) ? '' : `Reply with exactly one valid JSON object with the keys title, task, starter, solution, ${key}, hint (all strings).`;
      let gen = null, problem = '';
      for (let attempt = 0; attempt < 2 && !gen; attempt++) {
        if (attempt) step(T.genFixing);
        const reply = await client.complete(messages, { validate, signal: controller.signal, timeoutMs: 120000 });
        const o = parseGen(reply.text, kind);
        if (o) step(T.genChecking);
        problem = o ? await kind.verify(o, c) : 'Invalid JSON.';
        if (problem) console.warn('[lernpfad] generated exercise rejected:', problem, o);
        if (o && !problem) gen = o;
        else {
          messages.push({ role: 'assistant', content: reply.text });
          messages.push({ role: 'user', content: `${problem}\nFix this and reply with the complete corrected JSON object.` });
        }
      }
      if (!gen) throw Object.assign(new Error(T.genFailed), { code: 'VERIFY' });
      c.lastGen = gen;
      step(T.genShowing);
      await renderGen(c, card, gen, dir);
    } catch (e) {
      if (userCancelled) { card.remove(); return; }
      console.error('[lernpfad] creating a new exercise failed:', e);
      const cfgErr = e.code === 'CONFIGURATION' || /api key|base url|model/i.test(e.message || '');
      fail(e.code === 'VERIFY' ? T.genFailed : `${e.message || String(e)}${e.code ? ` (${e.code})` : ''}`, cfgErr);
    } finally {
      clearInterval(clock);
      c.genBtns.forEach(b => { b.disabled = false; });
    }
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch])); }
  async function renderGen(c, card, gen, dir) {
    const n = ++genCount;
    const md = window.AIFeedback && window.AIFeedback.renderMarkdown;
    card.innerHTML = `
      <div class="lp-gen-head"><span class="lp-gen-tag">✨ ${T.genTag} · ${T.similarDir[dir]}</span>
        <strong class="lp-gen-title">${esc(gen.title)}</strong>
        <button type="button" class="lp-gen-close" title="${T.genRemove}">✕</button></div>
      <div class="lp-gen-task">${md ? md(gen.task) : esc(gen.task)}</div>
      <div class="lp-gen-holder"></div>
      <div class="lp-gen-extra">
        ${gen.hint ? `<details><summary>💡 ${T.hint}</summary><p>${esc(gen.hint)}</p></details>` : ''}
        <details><summary>🔑 ${T.solution}</summary><pre><code>${esc(gen.solution)}</code></pre></details>
      </div>`;
    card.querySelector('.lp-gen-close').onclick = () => card.remove();
    await c.kind.render(c, card.querySelector('.lp-gen-holder'), gen, n);
  }

  // ---------------------------------------------------------------- Feedback erst mit eigenem Code
  // Fängt Klicks auf den Feedback-Knopf ab (Capture-Phase, vor ctm-libs), solange im Editor nur der
  // Startcode steht (Kommentare zählen nicht): keine KI-Anfrage, nur ein kurzer Hinweis.
  function meaningful(code, comment) {
    return String(code || '').split('\n').map(l => l.replace(comment, '$1').trim()).filter(Boolean).join('\n');
  }
  function starterOf(cell) {
    if (genStarters[cell.id] != null) return genStarters[cell.id];
    if (cell.classList.contains('py-exercise-cell')) {
      const d = (window.__pyExercises || []).find(e => `py-exercise-${e.id}` === cell.id);
      return d ? d.starter : null;
    }
    try { return JSON.parse(cell.querySelector('.lx-data').textContent).starter; } catch (e) { return null; }
  }
  document.addEventListener('click', (event) => {
    const btn = event.target.closest && event.target.closest('.py-exercise-feedback, .lx-feedback');
    if (!btn) return;
    const cell = btn.closest('.py-exercise-cell, .latex-exercise');
    if (!cell || !window.monaco) return;
    const editor = monaco.editor.getEditors().find(e => cell.contains(e.getDomNode()));
    const starter = starterOf(cell);
    if (!editor || starter == null) return;
    const comment = (kindOf(cell) || KINDS.python).comment;
    if (meaningful(editor.getValue(), comment) !== meaningful(starter, comment)) {
      cell.querySelector('.lp-fb-note')?.remove();
      return;
    }
    event.preventDefault();
    event.stopImmediatePropagation();
    let note = cell.querySelector('.lp-fb-note');
    if (!note) {
      note = document.createElement('div');
      note.className = 'lp-fb-note';
      note.setAttribute('role', 'status');
      btn.closest('.py-exercise-buttons, .lx-buttons').after(note);
    }
    note.textContent = `✏️ ${T.fbNeedsCode}`;
    clearTimeout(note.timer);
    note.timer = setTimeout(() => note.remove(), 6000);
  }, true);

  // math-exercise erwartet Dezimalpunkte. Auf deutschen Seiten wird „2,5“ vor dem Prüfen zu „2.5“ und
  // „2 400 060“ zu „2400060“ (nicht bei mode: set, dort trennt das Komma die Elemente).
  const VORSATZ = /^[a-zA-Z](_?\d|[₁₂₃])?['′]*(\(\s*[a-z0-9-]*\s*\))?\s*=\s*(?=\S)/;
  function decimalComma(cell) {
    if (lang !== 'de' || !cell || cell.dataset.mode === 'set') return;
    for (const inp of cell.querySelectorAll('input, textarea')) {
      let v = inp.value.trim();
      // Tausendertrennung „2 400 060“ / „2.400.060“ entfernen (nur bei ganzen Zahlen in Dreiergruppen)
      if (/^-?\d{1,3}([ .  ]\d{3})+$/.test(v)) v = v.replace(/[ .  ]/g, '');
      v = v.replace(/(\d),(?=\d)/g, '$1.');
      // „x = 5“, „x1=5“, „f'(x)=2x“: So steht es im Heft, geprüft wird nur die rechte Seite
      if (inp.dataset.answer && !inp.dataset.answer.includes('=')) v = v.replace(VORSATZ, '');
      if (v !== inp.value) { inp.value = v; inp.dispatchEvent(new Event('input', { bubbles: true })); }
    }
  }
  // Ist die hinterlegte Antwort eine reine Zahl, muss auch eine Zahl eingegeben werden –
  // sonst ließe sich z. B. „17+56+83“ statt des Ergebnisses eintragen.
  const NUM = /^-?\d+(\.\d+)?$/;
  function onlyNumbers(cell) {
    if (!cell || cell.dataset.mode === 'set') return true;
    const bad = [...cell.querySelectorAll('input[data-answer]')].filter(inp =>
      NUM.test(inp.dataset.answer.trim()) && inp.value.trim() !== '' && !NUM.test(inp.value.trim()));
    let note = cell.querySelector('.lp-num-note');
    if (!bad.length) { if (note) note.remove(); return true; }
    if (!note) {
      note = document.createElement('div');
      note.className = 'lp-fb-note lp-num-note';
      note.setAttribute('role', 'status');
      cell.querySelector('.math-exercise-controls').after(note);
    }
    const wort = /^[a-zäöüß ]{3,}$/i.test(bad[0].value.trim());
    note.textContent = `✏️ ${wort ? T.numDigits : T.numOnly}`;
    bad[0].focus();
    return false;
  }
  function beforeCheck(e, cell) {
    decimalComma(cell);
    if (grading) return;
    if (!onlyNumbers(cell)) { e.preventDefault(); e.stopImmediatePropagation(); }
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest && e.target.closest('.math-check-btn');
    if (b) beforeCheck(e, b.closest('.math-exercise-cell'));
  }, true);
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && e.target.closest && e.target.closest('.math-exercise-cell')) beforeCheck(e, e.target.closest('.math-exercise-cell'));
  }, true);

  function openHelp(c, item) {
    const r = rec(c.id);
    if (item.kind === 'hint') {
      if (item.n > r.hints + 1) return;
      r.hints = Math.max(r.hints, item.n);
    } else {
      if (!solutionAvailable(c, r)) return;
      if (!r.solved) r.revealed = true;
      r.solutionOpen = true;
    }
    save();
    refreshExercises();
    item.el.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'nearest' });
  }
  function solutionAvailable(c, r) {
    return r.solved || r.attempts >= SOLUTION_AFTER || r.hints >= c.hints.length && c.hints.length > 0 && r.hints > 0;
  }
  // Überschrift „**Aufgabe 3** ★★ …“ + Aufgabentext + Zelle + Hilfen zu einer Karte zusammenfassen
  function setupKarten() {
    for (const c of cells) {
      if (!c.el.classList.contains('math-exercise-cell') || c.el.closest('.lp-aufgabe')) continue;
      let kopf = null;
      for (let el = c.el.previousElementSibling, k = 0; el && k < 10; el = el.previousElementSibling, k++) {
        if (/^H[1-6]$/.test(el.tagName) || el.matches('.lp-helpbar, .lp-help-panels, .lp-aufgabe, .math-exercise-cell')) break;
        const b = el.tagName === 'P' && el.firstElementChild;
        if (b && b.tagName === 'STRONG' && el.firstChild === b && /^Aufgabe\b/.test(b.textContent)) { kopf = el; break; }
      }
      if (!kopf) continue;
      const karte = document.createElement('div');
      karte.className = 'lp-aufgabe';
      kopf.before(karte);
      const ende = c.genBox || c.el.nextElementSibling.nextElementSibling;   // Hilfeleiste, dann Hilfetexte
      let el = kopf;
      while (el) { const weiter = el === ende ? null : el.nextSibling; karte.appendChild(el); el = weiter; }
      kopf.classList.add('lp-aufgabe-kopf');
      for (const t of [...kopf.childNodes]) {
        const m = t.nodeType === 3 && /★+|⭐/.exec(t.data);
        if (!m) continue;
        const span = document.createElement('span');
        span.className = 'lp-sterne';
        span.textContent = m[0];
        if (DE) span.title = m[0] === '⭐' ? 'Knobelaufgabe' : ['leicht', 'mittel', 'schwer'][m[0].length - 1] || '';
        const rest = t.splitText(m.index);
        rest.data = rest.data.slice(m[0].length);
        rest.before(span);
        break;
      }
    }
  }
  // Schmale Felder am Handy, wo mehrere kurze Antworten in einer Zeile stehen (Koordinaten, Reihenfolgen)
  function setupKurzeFelder() {
    for (const q of document.querySelectorAll('.math-exercise-question')) {
      for (const inp of q.querySelectorAll('input.math-input:not(.lp-kurz)')) {
        const block = inp.closest('p, li, td, div');
        if (block && block.querySelectorAll('input.math-input').length > 1 && (inp.dataset.answer || '').length <= 5) inp.classList.add('lp-kurz');
      }
    }
  }

  // Teilbereiche (##) mit Aufgaben sind Etappen: auf- und zuklappbar, mit Zwischenstand. Offen ist zuerst
  // nur die erste unfertige; ☰ → Ansicht: selection.etappen = 'offen' zeigt immer alles.
  // Zugeklappt wird per content-visibility: Plotter und Formeln behalten so ihre echten Maße.
  const etappen = [];
  let alleKnopf = null;
  const istZu = e => e.sec.classList.contains('lp-zu');
  function etappeSetzen(e, offen) {
    e.sec.classList.toggle('lp-zu', !offen);
    e.knopf.setAttribute('aria-expanded', String(offen));
    if (offen) setTimeout(() => window.dispatchEvent(new Event('resize')), 50);
    if (alleKnopf) alleKnopf.textContent = etappen.some(istZu) ? 'Alle Etappen aufklappen' : 'Alle Etappen zuklappen';
  }
  function setupEtappen() {
    if (!DE || testBox) return;
    const secs = [...document.querySelectorAll('main section.level2')].filter(x => x.querySelector('.math-exercise-cell') && x.querySelector(':scope > h2'));
    if (secs.length < 2) return;
    for (const sec of secs) {
      const h = sec.querySelector(':scope > h2');
      const inhalt = document.createElement('div');
      inhalt.className = 'lp-etappe-inhalt';
      while (h.nextSibling) inhalt.appendChild(h.nextSibling);
      sec.appendChild(inhalt);
      sec.classList.add('lp-etappe');
      const knopf = document.createElement('button');
      knopf.type = 'button';
      knopf.className = 'lp-etappe-knopf';
      knopf.textContent = '▸';
      knopf.setAttribute('aria-label', `${h.textContent.trim()} auf- oder zuklappen`);
      const stand = document.createElement('span');
      stand.className = 'lp-etappe-stand';
      const titel = document.createElement('span');   // sonst zerlegt Flexbox Text und Formel in Spalten
      titel.className = 'lp-etappe-titel';
      titel.append(...h.childNodes);
      h.append(knopf, titel, stand);
      const e = { sec, knopf, stand, cells: cells.filter(c => inhalt.contains(c.el)) };
      etappen.push(e);
      h.addEventListener('click', (ev) => { if (!ev.target.closest('a')) etappeSetzen(e, istZu(e)); });
    }
    const leiste = document.createElement('div');
    leiste.className = 'lp-etappen-leiste';
    alleKnopf = document.createElement('button');
    alleKnopf.type = 'button';
    leiste.appendChild(alleKnopf);
    etappen[0].sec.before(leiste);
    alleKnopf.addEventListener('click', () => { const auf = etappen.some(istZu); etappen.forEach(e => etappeSetzen(e, auf)); });
    const erste = etappen.find(e => e.cells.some(c => !isSolved(c.id))) || etappen[0];
    etappen.forEach(e => etappeSetzen(e, selection.etappen === 'offen' || e === erste));
    // Sprungziele (Inhaltsverzeichnis, Links mit #) in zugeklappten Etappen öffnen
    const zeige = (hash) => {
      let ziel = null;
      try { ziel = hash && document.getElementById(decodeURIComponent(hash.replace(/^#/, ''))); } catch (x) { /* kaputter Anker */ }
      const e = ziel && etappen.find(x => x.sec.contains(ziel));
      if (!e || !istZu(e)) return null;
      etappeSetzen(e, true);
      return ziel;
    };
    document.addEventListener('click', (ev) => {
      const a = ev.target.closest && ev.target.closest('a[href*="#"]');
      if (a && a.pathname === location.pathname) zeige(a.hash);
    }, true);
    window.addEventListener('hashchange', () => { const z = zeige(location.hash); if (z) z.scrollIntoView(); });
    const z = zeige(location.hash);
    if (z) setTimeout(() => z.scrollIntoView(), 50);
  }
  window.lpEtappenAuf = () => etappen.forEach(e => etappeSetzen(e, true));   // auch für die Prüfskripte in tools/
  function refreshEtappen() {
    for (const e of etappen) {
      const n = e.cells.length, fertig = e.cells.filter(c => isSolved(c.id)).length;
      e.stand.textContent = n && fertig === n ? '✓ geschafft' : `${fertig} / ${n}`;
      e.stand.classList.toggle('lp-fertig', !!n && fertig === n);
    }
  }
  function refreshExercises() {
    refreshEtappen();
    for (const c of cells) {
      const r = state.ex[c.id] || { attempts: 0, hints: 0 };
      const info = exIndex[c.id];
      c.el.classList.toggle('lp-solved', !!r.solved);
      const xp = r.solved ? r.xp : info ? info.xp : null;
      c.meta.innerHTML = (r.solved ? `<span class="lp-badge lp-badge-ok">✓ ${T.solved}</span>`
        : r.attempts ? `<span class="lp-badge">${T.attempts(r.attempts)}</span>` : '') +
        (xp != null ? `<span class="lp-ex-xp">⭐ ${xp} XP</span>` : '');
      for (const item of c.items) {
        let open, enabled, title = '';
        if (item.kind === 'hint') {
          open = r.hints >= item.n;
          enabled = item.n <= r.hints + 1;
          if (!enabled) title = T.hintLocked;
        } else {
          open = !!r.solutionOpen;
          enabled = solutionAvailable(c, r);
          if (!enabled) title = T.solutionLocked(Math.max(1, SOLUTION_AFTER - r.attempts));
        }
        item.el.classList.toggle('lp-open', open);
        item.btn.classList.toggle('lp-used', open);
        item.btn.disabled = !enabled || open;
        item.btn.title = title;
      }
    }
    // Lektion komplett?
    const info = pageIndex[here];
    if (info && info.page.exercises.length) {
      const c = count([info.page]);
      let banner = document.querySelector('.lp-lesson-done');
      if (c.done === c.total && !banner) {
        banner = document.createElement('div');
        banner.className = 'lp-lesson-done';
        banner.innerHTML = `${stufeVon(here) === 'unten' ? FIGUR : '<div class="lp-lesson-done-icon">🎉</div>'}<div><strong>${T.lessonDone}</strong><br><span>${T.lessonDoneSub}</span></div>`;
        const main = document.querySelector('main.content');
        const nav = main && main.querySelector('.page-navigation');
        (nav ? nav.parentNode : main || document.body).insertBefore(banner, nav || null);
      }
    }
  }

  // ---------------------------------------------------------------- Kopfbereich einer Lektion
  function lessonHeader() {
    const info = pageIndex[here];
    const header = document.querySelector('#title-block-header');
    if (!info || !header || !info.page.exercises.length) return;
    const strip = document.createElement('div');
    strip.className = 'lp-lesson-strip';
    header.appendChild(strip);
    lessonHeader.el = strip;
    lessonHeader.info = info;
  }
  function refreshLessonHeader() {
    const strip = lessonHeader.el, info = lessonHeader.info;
    if (!strip) return;
    const dots = info.page.exercises.map(e => `<span class="lp-dot${isSolved(e.id) ? ' lp-dot-ok' : ''}"></span>`).join('');
    const prefix = info.area === 'modules' ? `${info.group.icon} ${info.group.short} · ${T.lessonOf(info.i + 1, info.group.pages.length)}` : `${info.group.icon} ${info.group.short}`;
    if (feldVon(info.group)) strip.dataset.feld = feldVon(info.group);
    strip.innerHTML = `<span class="lp-strip-where">${prefix}</span><span class="lp-dots" title="${T.ofLessons(count([info.page]).done, info.page.exercises.length)}">${dots}</span>`;
  }

  // ---------------------------------------------------------------- Navbar & Sidebar
  function refreshNavbar() {
    // Navbar-Eintrag „Meine Klasse“ (zeigt auf index.html ohne #wahl): Name des Bereichs + Kurs
    if (course.tracks) {
      for (const link of document.querySelectorAll('.navbar-nav:not(.ms-auto) a.nav-link')) {
        if (link.hash || link.classList.contains('dropdown-toggle') || sitePath(link.href) !== 'index.html') continue;
        const span = link.querySelector('.menu-text') || link;
        if (track) span.textContent = track.title + (track.courses ? ` · ${lkMode ? T.lkTag : 'GK'}` : '');
        // direkt zur Klassen-Übersicht (index.html leitet nicht mehr selbst weiter)
        if (track && track.path) link.href = url(track.path);
        if (track && here && here.split('/')[0] === track.id) link.classList.add('active');
      }
    }
    // rechter Navbar-Eintrag, der auf die Fortschrittsseite zeigt (Quarto übernimmt keine ids für Navbar-Einträge)
    const a = document.querySelector(`.navbar-nav.ms-auto a.nav-link[href$="${PROGRESS_PAGE}"]`);
    if (!a) return;
    const s = stats();
    const pct = course ? Math.round(count(s.allPages).pct * 100) : 0;
    a.classList.add('lp-navstats');
    a.innerHTML = `<span class="lp-nav-item" title="${T.streak}">🔥 ${s.streak}</span>` +
      `<span class="lp-nav-item" title="${T.xp}">⭐ ${s.xp}</span>` +
      `<span class="lp-nav-progress" title="${T.overall}: ${pct}%"><span style="width:${pct}%"></span></span>`;
  }
  function refreshSidebar() {
    if (!course) return;
    for (const a of document.querySelectorAll('#quarto-sidebar a[href]')) {
      const p = sitePath(a.getAttribute('href'));
      const info = p && pageIndex[p];
      let mark = a.querySelector('.lp-side-mark');
      if (!info || !info.page.exercises.length) {
        // Modul-Übersichtsseite: kleiner Balken
        const group = p && [...(course.allModules || course.modules), ...course.practice].find(g => g.path === p);
        if (!group) continue;
        if (feldVon(group)) a.dataset.feld = feldVon(group);
        // Lange Wörter in der schmalen Leiste an der richtigen Stelle trennen (weiches Trennzeichen)
        const wort = a.querySelector('.menu-text');
        if (wort && !wort.dataset.lpTrenn) {
          wort.dataset.lpTrenn = '1';
          wort.textContent = wort.textContent.trim().replace(/(lichkeits|erungs|Konfidenz|Umkehr|ential)(?=rechnung|problem|intervall|funktion)/g, '$1\u00AD').replace('Wahrschein', 'Wahr\u00ADschein');
        }
        if (group.lk && !lkMode) a.classList.add('lp-side-lk');
        if (!group.pages.length) continue;
        const c = count(group.pages);
        if (!mark) { mark = document.createElement('span'); mark.className = 'lp-side-mark lp-side-bar'; a.appendChild(mark); }
        mark.innerHTML = `<span style="width:${Math.round(c.pct * 100)}%"></span>`;
        mark.title = T.ofLessons(c.done, c.total);
        continue;
      }
      if ((info.page.lk || info.group.lk) && !lkMode) a.classList.add('lp-side-lk');
      const c = count([info.page]);
      if (!c.total) continue;
      if (!mark) { mark = document.createElement('span'); mark.className = 'lp-side-mark'; a.appendChild(mark); }
      mark.className = 'lp-side-mark' + (c.done === c.total ? ' lp-side-done' : c.done ? ' lp-side-partial' : '');
      mark.textContent = c.done === c.total ? '✓' : c.done ? `${c.done}/${c.total}` : '';
    }
  }

  // ---------------------------------------------------------------- Übersichten (Startseite, Lernen, Üben)
  const thema = () => track && (course.modules || []).find(m => m.id === (selection.thema || {})[track.id]);
  function nextPage() {
    const t = thema();
    for (const m of t ? [t, ...course.modules] : course.modules) for (const p of m.pages) if (p.exercises.some(e => counts(e) && !isSolved(e.id))) return p;
    return null;
  }
  function ring(pct, size = 120) {
    const r = size / 2 - 8, c = 2 * Math.PI * r;
    return `<svg class="lp-ring" viewBox="0 0 ${size} ${size}" width="${size}" height="${size}" aria-hidden="true">
      <circle cx="${size / 2}" cy="${size / 2}" r="${r}" class="lp-ring-bg"/>
      <circle cx="${size / 2}" cy="${size / 2}" r="${r}" class="lp-ring-fg" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - pct)}" transform="rotate(-90 ${size / 2} ${size / 2})"/>
      <text x="50%" y="50%" dominant-baseline="central" text-anchor="middle">${Math.round(pct * 100)}%</text></svg>`;
  }
  function rankLine(s) {
    const next = RANK_XP[s.rank + 1];
    const lo = RANK_XP[s.rank];
    const pct = next ? (s.xp - lo) / (next - lo) : 1;
    return `<div class="lp-rank"><div class="lp-rank-name">${T.ranks[s.rank]}</div>
      <div class="lp-bar"><span style="width:${Math.round(pct * 100)}%"></span></div>
      <div class="lp-muted">${next ? T.rankNext(next - s.xp, T.ranks[s.rank + 1]) : T.rankMax}</div></div>`;
  }
  function groupCard(g, open, ohneKopf) {
    const c = count(g.pages);
    const status = !g.pages.length ? 'soon' : c.total && c.done === c.total ? 'done' : c.done ? 'progress' : 'new';
    const label = { done: T.done, progress: T.inProgress, new: T.new, soon: T.soon }[status];
    const lkTag = `<span class="lp-lk-tag" title="${T.lk}">${T.lkTag}</span>`;
    const lessons = open && g.pages.length ? `<ol class="lp-card-lessons">${g.pages.map(p => {
      const pc = count([p]);
      const cls = (pc.total && pc.done === pc.total ? 'lp-l-done' : pc.done ? 'lp-l-partial' : '') + (p.lk && !lkMode ? ' lp-l-lk' : '');
      return `<li class="${cls}"><a href="${url(p.path)}">${p.title}</a>${p.lk ? lkTag : ''}<span>${pc.total ? `${pc.done}/${pc.total}` : ''}</span></li>`;
    }).join('')}</ol>` : '';
    return `<div class="lp-card lp-card-${status}${g.lk && !lkMode ? ' lp-card-lk' : ''}${g.basics ? ' lp-card-basics' : ''}"${feldAttr(g)}>
      ${ohneKopf ? '' : `<a class="lp-card-main" href="${g.path ? url(g.path) : '#'}">
        <div class="lp-card-icon">${g.icon}</div>
        <div class="lp-card-body"><div class="lp-card-title">${g.title}${g.lk ? ' ' + lkTag : ''}</div>${g.field ? `<div class="lp-card-field">${g.field}</div>` : ''}<div class="lp-muted">${g.description || ''}</div></div>
        <div class="lp-card-state"><span class="lp-badge lp-badge-${status}">${label}</span></div>
      </a>`}
      <div class="lp-bar"><span style="width:${Math.round(c.pct * 100)}%"></span></div>
      <div class="lp-card-foot lp-muted">${g.pages.length} ${T.lessons} · ${T.ofLessons(c.done, c.total)}</div>
      ${lessons}</div>`;
  }
  function renderDashboard() {
    const el = document.getElementById('lp-dashboard');
    if (!el) return;
    const s = stats();
    const c = count(s.allPages);
    const next = nextPage();
    const achieved = Object.keys(state.achievements).length;
    const gruss = DE && track && stufeVon(track.id) === 'unten'
      ? `<div class="lp-gruss">${FIGUR}<span>${c.done ? `Schon <strong>${c.done}</strong> Aufgaben geschafft. Weiter geht’s!` : 'Hallo, ich bin <strong>Geo</strong>! Such dir ein Thema aus und leg los.'}</span></div>` : '';
    el.innerHTML = `${gruss}<div class="lp-hero">
        ${ring(c.pct)}
        <div class="lp-hero-main">
          ${rankLine(s)}
          <div class="lp-hero-tiles">
            <div class="lp-tile"><b>⭐ ${s.xp}</b><span>${T.xp}</span></div>
            <div class="lp-tile"><b>🔥 ${s.streak}</b><span>${T.streak}</span></div>
            <div class="lp-tile"><b>🏆 ${achieved}</b><span>${T.achievements}</span></div>
          </div>
          ${next ? `<a class="btn btn-primary lp-continue" href="${url(next.path)}">${c.done ? T.cont : T.start} → <span>${next.title}</span></a>`
                 : c.total ? `<div class="lp-alldone">🎓 ${T.allDone}</div>` : ''}
        </div></div>
      ${kursSwitch()}
      ${lernplan()}
      ${moduleList(course.modules)}`;
    bindeLernplan(el);
    el.querySelectorAll('[data-kurs]').forEach(b => b.addEventListener('click', () => setKurs(b.dataset.kurs)));
  }
  // ---------------------------------------------------------------- Lernplan: aktuelles Thema, Arbeit, Fehler
  const UEBUNG_KEY = 'lernpfad:mathe-nrw:uebung';
  const UEBUNG_ANZAHL = 12;
  const planOffen = { thema: false, arbeit: false, fehler: false };
  const arbeitThemen = new Set();
  const istPruefung = path => /(test|zp10|abitur)[^/]*\//i.test(path) || /(test|zp10|abitur)[^/]*$/i.test(path);
  const aufgabenVon = m => m.pages.filter(p => !istPruefung(p.path))
    .flatMap(p => p.exercises.filter(counts).map(e => ({ id: e.id, path: p.path })));
  const warFalsch = a => { const r = state.ex[a.id]; return !!(r && r.attempts && !r.solved); };
  const mischen = l => { for (let i = l.length - 1; i > 0; i--) { const k = Math.floor(Math.random() * (i + 1)); [l[i], l[k]] = [l[k], l[i]]; } return l; };

  function lernplan() {
    if (!DE || !course.tracks || !track) return '';
    const fehler = course.modules.flatMap(aufgabenVon).filter(warFalsch);
    const aktuell = thema();
    const teil = (name, titel, inhalt) => `<details class="lp-plan" data-plan="${name}"${planOffen[name] ? ' open' : ''}><summary>${titel}</summary><div>${inhalt}</div></details>`;
    return teil('thema', `📍 Wir sind gerade bei: <strong>${aktuell ? aktuell.short : 'noch nichts ausgewählt'}</strong>`,
        `<label>Thema im Unterricht <select class="form-select" data-thema><option value="">– der Reihe nach –</option>${
          course.modules.map(m => `<option value="${m.id}"${aktuell === m ? ' selected' : ''}>${m.short}</option>`).join('')}</select></label>
         <p class="lp-muted">Der große Knopf oben führt dich dann direkt zu diesem Thema.</p>`)
      + teil('arbeit', '📝 Arbeit vorbereiten',
        `<p>Kreuze an, was drankommt. Du bekommst bis zu ${UEBUNG_ANZAHL} gemischte Aufgaben, zuerst die noch offenen.</p>
         <div class="lp-plan-themen">${course.modules.map(m => `<label><input type="checkbox" value="${m.id}"${arbeitThemen.has(m.id) ? ' checked' : ''}> ${m.short}</label>`).join('')}</div>
         <button type="button" class="btn btn-primary btn-sm" data-arbeit${arbeitThemen.size ? '' : ' disabled'}>Übung starten</button>`)
      + teil('fehler', `🔁 Meine Fehler noch einmal (${fehler.length})`,
        fehler.length ? `<p>Aufgaben, die du versucht, aber noch nicht gelöst hast.</p><button type="button" class="btn btn-primary btn-sm" data-fehler>Jetzt üben</button>`
          : '<p>Zurzeit ist nichts offen. Aufgaben mit falscher Antwort sammeln sich hier.</p>');
  }
  function bindeLernplan(el) {
    el.querySelectorAll('.lp-plan').forEach(d => d.addEventListener('toggle', () => { planOffen[d.dataset.plan] = d.open; }));
    const sel = el.querySelector('[data-thema]');
    if (sel) sel.addEventListener('change', () => {
      selection.thema = Object.assign({}, selection.thema, { [track.id]: sel.value });
      saveSelection();
      renderDashboard();
    });
    el.querySelectorAll('.lp-plan-themen input').forEach(box => box.addEventListener('change', () => {
      box.checked ? arbeitThemen.add(box.value) : arbeitThemen.delete(box.value);
      el.querySelector('[data-arbeit]').disabled = !arbeitThemen.size;
    }));
    const arbeit = el.querySelector('[data-arbeit]');
    if (arbeit) arbeit.addEventListener('click', () => {
      // reihum aus jedem Thema; je Thema erst früher Falsches, dann Offenes, dann Gelöstes
      const rang = a => warFalsch(a) ? 0 : isSolved(a.id) ? 2 : 1;
      const stapel = course.modules.filter(m => arbeitThemen.has(m.id)).map(m => mischen(aufgabenVon(m)).sort((a, b) => rang(a) - rang(b)));
      const liste = [];
      while (liste.length < UEBUNG_ANZAHL && stapel.some(s => s.length)) for (const s of stapel) if (s.length && liste.length < UEBUNG_ANZAHL) liste.push(s.shift());
      starteUebung(liste, 'Arbeit vorbereiten');
    });
    const fehler = el.querySelector('[data-fehler]');
    if (fehler) fehler.addEventListener('click', () => starteUebung(course.modules.flatMap(aufgabenVon).filter(warFalsch).slice(0, 30), 'Meine Fehler'));
  }

  const leseUebung = () => { try { return JSON.parse(sessionStorage.getItem(UEBUNG_KEY)); } catch (e) { return null; } };
  const merkeUebung = u => { try { u ? sessionStorage.setItem(UEBUNG_KEY, JSON.stringify(u)) : sessionStorage.removeItem(UEBUNG_KEY); } catch (e) { /* egal */ } };
  function starteUebung(liste, name) {
    if (!liste.length) return;
    merkeUebung({ name, liste, i: 0, zurueck: here });
    location.href = url(liste[0].path);
  }
  // Leiste unten auf der Lektionsseite, solange eine Übung läuft
  function zeigeUebung() {
    const u = leseUebung();
    document.querySelectorAll('.lp-uebung').forEach(x => x.remove());
    const a = u && u.liste[u.i];
    if (!a || a.path !== here) return;
    const bar = document.createElement('div');
    bar.className = 'lp-uebung';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', u.name);
    const letzte = u.i === u.liste.length - 1;
    bar.innerHTML = `<span><strong>${u.name}</strong> · Aufgabe ${u.i + 1} von ${u.liste.length}</span>
      <button type="button" class="btn btn-sm btn-outline-primary" data-zu="-1"${u.i ? '' : ' disabled'}>Zurück</button>
      <button type="button" class="btn btn-sm btn-primary" data-zu="1">${letzte ? 'Fertig' : 'Nächste →'}</button>
      <button type="button" class="btn-close" aria-label="Übung beenden"></button>`;
    document.body.appendChild(bar);
    bar.querySelector('.btn-close').addEventListener('click', () => { merkeUebung(null); bar.remove(); });
    bar.querySelectorAll('[data-zu]').forEach(b => b.addEventListener('click', () => {
      u.i += +b.dataset.zu;
      if (u.i >= u.liste.length) { merkeUebung(null); location.href = url(u.zurueck); return; }
      merkeUebung(u);
      if (u.liste[u.i].path === here) zeigeUebung(); else location.href = url(u.liste[u.i].path);
    }));
    const zelle = cells.find(c => c.id === a.id);
    if (!zelle) return;
    const etappe = etappen.find(e => e.cells.includes(zelle));
    if (etappe) etappeSetzen(etappe, true);
    const karte = zelle.el.closest('.lp-aufgabe') || zelle.el;
    document.querySelectorAll('.lp-uebung-ziel').forEach(x => x.classList.remove('lp-uebung-ziel'));
    karte.classList.add('lp-uebung-ziel');
    setTimeout(() => karte.scrollIntoView({ block: 'center' }), 600);   // erst wenn Formeln gesetzt sind
  }

  // Module eines Bereichs: Grundlagen zuerst, dann Themenfelder mit Überschrift
  function moduleList(modules) {
    const basics = modules.filter(m => m.basics), rest = modules.filter(m => !m.basics);
    if (!basics.length || !course.tracks) return `<div class="lp-path">${modules.map(m => groupCard(m, false)).join('')}</div>`;
    return `<h2 class="lp-section-title">${T.basics}</h2><div class="lp-path">${basics.map(m => groupCard(m, false)).join('')}</div>
      <h2 class="lp-section-title">${T.topics}</h2><div class="lp-path">${rest.map(m => groupCard(m, false)).join('')}</div>`;
  }
  function kursSwitch() {
    if (!track || !track.courses) return '';
    return `<div class="lp-kurswahl" role="group" aria-label="${T.course}"><span>${T.course}:</span>
      <button type="button" class="btn btn-sm ${lkMode ? 'btn-outline-primary' : 'btn-primary'}" data-kurs="gk" aria-pressed="${!lkMode}">${T.gk}</button>
      <button type="button" class="btn btn-sm ${lkMode ? 'btn-primary' : 'btn-outline-primary'}" data-kurs="lk" aria-pressed="${lkMode}">${T.lk}</button></div>`;
  }

  // Startseite mit Bereichswahl: <div id="lp-tracks"> – gruppiert nach `stage`, jede Gruppe aufklappbar
  function renderTrackChooser() {
    const el = document.getElementById('lp-tracks');
    if (!el || !course.tracks || el.dataset.ready) return;
    el.dataset.ready = '1';
    const stages = [];
    for (const t of course.tracks) {
      let s = stages.find(x => x.name === t.stage);
      if (!s) stages.push(s = { name: t.stage, tracks: [] });
      s.tracks.push(t);
    }
    const card = (t) => {
      const mods = t.modules.filter(m => !m.basics);
      const c = count(trackPages(t));
      const mine = selection.track === t.id;
      const kursBtns = t.courses ? `<div class="lp-track-kurs">
          <a class="btn btn-sm btn-primary" href="${url(t.path)}" data-track="${t.id}" data-kurs="gk">${T.gk}</a>
          <a class="btn btn-sm btn-primary" href="${url(t.path)}" data-track="${t.id}" data-kurs="lk">${T.lk}</a></div>` : '';
      return `<div class="lp-track${mine ? ' lp-track-mine' : ''}" data-stufe="${stufeVon(t.id)}">
        <a class="lp-track-main" href="${url(t.path)}" data-track="${t.id}">
          <div class="lp-track-head"><span class="lp-track-zahl" aria-hidden="true">${t.title.replace(/\D+/, "")}</span><span class="lp-track-name"><span class="lp-track-title">${t.title}</span><span class="lp-muted">${t.phase}</span></span>
            ${mine ? `<span class="lp-badge lp-badge-progress">${T.yourTrack}</span>` : ''}</div>
          <ul class="lp-track-topics">${mods.map(m => `<li>${m.icon}&nbsp;${m.short}${m.lk ? ` <span class="lp-lk-tag">${T.lkTag}</span>` : ''}</li>`).join('')}</ul>
          ${c.total ? `<div class="lp-bar"><span style="width:${Math.round(c.pct * 100)}%"></span></div>` : ''}
        </a>${kursBtns}</div>`;
    };
    el.innerHTML = stages.map(s => `<section><h2 class="lp-stufe-titel">${s.name}</h2>
        <div class="lp-track-grid">${s.tracks.map(card).join('')}</div></section>`).join('');
    // Wiederkehrer: direkt zur nächsten offenen Lektion der gewählten Klasse
    const weiter = document.getElementById('lp-weiter');
    const naechste = track && count(trackPages(track)).done ? nextPage() : null;
    if (weiter && naechste) weiter.innerHTML = `<a class="btn btn-primary lp-continue" href="${url(naechste.path)}">${T.cont} → <span>${track.title}: ${naechste.title}</span></a>`;
    const figur = document.getElementById('lp-figur');
    if (figur) figur.innerHTML = FIGUR;
    el.addEventListener('click', (e) => {
      const a = e.target.closest('[data-track]');
      if (!a) return;
      selection.track = a.dataset.track;
      if (a.dataset.kurs) selection.kurs = a.dataset.kurs;
      saveSelection();
    });
  }

  // GK/LK: Blöcke ::: {.lk-blick} (LK-Fassung einer Aufgabe). Im Grundkurs ein Knopf mit Pop-up,
  // im Leistungskurs normal sichtbar. Muss nach setupExercises laufen (Hilfeleisten wandern mit).
  function setupLkBlocks() {
    for (const b of document.querySelectorAll('.lk-blick')) {
      if (lkMode) {
        const h = document.createElement('div');
        h.className = 'lp-lk-head';
        h.textContent = `🎓 ${T.lkInline}`;
        b.prepend(h);
        b.classList.add('lp-lk-inline');
        continue;
      }
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'btn btn-sm btn-outline-primary lp-lk-peek';
      btn.textContent = `🎓 ${T.lkPeek}`;
      const dlg = document.createElement('dialog');
      dlg.className = 'lp-lk-dialog';
      dlg.innerHTML = `<div class="lp-lk-dialog-head"><strong>🎓 ${T.lkPeekTitle}</strong>
        <button type="button" class="btn-close" aria-label="${T.lkClose}"></button></div>`;
      b.before(btn);
      dlg.appendChild(b);
      document.querySelector('main.content, main') ? document.querySelector('main.content, main').appendChild(dlg) : document.body.appendChild(dlg);
      dlg.querySelector('.btn-close').addEventListener('click', () => dlg.close());
      dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
      btn.addEventListener('click', () => dlg.showModal());
    }
  }
  function lkPageNote() {
    const info = pageIndex[here];
    if (!info || lkMode || !(info.page.lk || info.group.lk) || document.querySelector('.lp-lk-pagenote')) return;
    if (!(info.group.track && info.group.track.courses)) return;
    const note = document.createElement('div');
    note.className = 'callout callout-style-simple callout-note lp-lk-pagenote';
    note.innerHTML = `<div class="callout-body-container callout-body p-2">🎓 ${T.lkPage}</div>`;
    const header = document.querySelector('#title-block-header');
    if (header) header.after(note);
  }
  function renderGroupList(id, area) {
    const el = document.getElementById(id);
    if (el) el.innerHTML = `<div class="lp-path">${course[area].map(g => groupCard(g, true)).join('')}</div>`;
  }
  // Übersichtsseite eines einzelnen Moduls / einer Übungsstufe
  function renderThisGroup() {
    const el = document.getElementById('lp-this-module');
    const g = el && [...(course.allModules || course.modules), ...course.practice].find(x => x.path === here);
    if (g) el.innerHTML = `<div class="lp-path">${groupCard(g, true, true)}</div>`;
  }

  // ---------------------------------------------------------------- Fortschrittsseite
  function renderProgressPage() {
    const tiles = document.getElementById('lp-stats');
    if (tiles) {
      const s = stats();
      const c = count(s.allPages);
      tiles.innerHTML = `<div class="lp-hero">${ring(c.pct)}<div class="lp-hero-main">${rankLine(s)}
        <div class="lp-hero-tiles">
          <div class="lp-tile"><b>${s.solved}</b><span>${T.exercisesSolved}</span></div>
          <div class="lp-tile"><b>⭐ ${s.xp}</b><span>${T.xp}</span></div>
          <div class="lp-tile"><b>🔥 ${s.streak}</b><span>${T.streak}</span></div>
          <div class="lp-tile"><b>🎯 ${s.firstTry}</b><span>${T.firstTry}</span></div>
        </div></div></div>`;
    }
    const heat = document.getElementById('lp-heatmap');
    if (heat) {
      const weeks = 20;
      const start = new Date(); start.setDate(start.getDate() - ((start.getDay() + 6) % 7) - (weeks - 1) * 7);
      let cells = '';
      for (let w = 0; w < weeks; w++) {
        cells += '<div class="lp-heat-col">';
        for (let k = 0; k < 7; k++) {
          const day = new Date(start); day.setDate(start.getDate() + w * 7 + k);
          const n = state.days[today(day)] || 0;
          const lvl = day > new Date() ? 'x' : n === 0 ? 0 : n < 3 ? 1 : n < 6 ? 2 : 3;
          cells += `<span class="lp-heat lp-heat-${lvl}" title="${today(day)}: ${n}"></span>`;
        }
        cells += '</div>';
      }
      heat.innerHTML = `<div class="lp-heat-grid">${cells}</div>
        <div class="lp-heat-legend lp-muted">${T.less} <span class="lp-heat lp-heat-0"></span><span class="lp-heat lp-heat-1"></span><span class="lp-heat lp-heat-2"></span><span class="lp-heat lp-heat-3"></span> ${T.more}</div>`;
    }
    const ach = document.getElementById('lp-achievements');
    if (ach) {
      const card = (a) => {
        const got = state.achievements[a.id];
        const hidden = a.secret && !got;
        return `<div class="lp-ach ${got ? 'lp-ach-got' : ''}">
          <div class="lp-ach-icon">${hidden ? '❔' : a.icon}</div>
          <div><div class="lp-ach-title">${hidden ? T.secret : a.title}</div>
          <div class="lp-muted">${hidden ? T.secretDesc : a.description}</div>
          ${got ? `<div class="lp-ach-date">${new Date(got).toLocaleDateString(lang)}</div>` : ''}</div></div>`;
      };
      const visible = course.achievements.filter(a => !a.lk || lkMode);
      const meins = visible.filter(a => !a.group || (track && a.group === track.id));
      const got = visible.filter(a => state.achievements[a.id]);
      const naechste = meins.filter(a => !state.achievements[a.id] && !a.secret).slice(0, 3);
      const grid = list => `<div class="lp-ach-grid">${list.map(card).join('')}</div>`;
      let html = '';
      if (naechste.length) html += `<h3>${DE ? 'Als Nächstes' : 'Up next'}</h3>${grid(naechste).replaceAll('class="lp-ach ', 'class="lp-ach lp-ach-naechst ')}`;
      if (got.length) html += `<h3>${DE ? 'Geschafft' : 'Unlocked'} (${got.length})</h3>${grid(got)}`;
      let rest = grid(visible.filter(a => !a.group));
      for (const t of course.tracks || []) {
        const list = visible.filter(a => a.group === t.id);
        if (!list.some(a => a.id.startsWith('start:'))) continue;   // Klasse ohne Inhalte
        rest += `<details class="lp-ach-group"><summary><strong>${t.title}</strong> <span class="lp-muted">${T.achOf(list.filter(a => state.achievements[a.id]).length, list.length)}</span></summary>${grid(list)}</details>`;
      }
      html += `<details class="lp-ach-rest"><summary>${DE ? 'Alle Erfolge ansehen' : 'All achievements'}</summary>${rest}</details>`;
      ach.innerHTML = html;
    }
    const data = document.getElementById('lp-data');
    if (data && !data.dataset.ready) {
      data.dataset.ready = '1';
      data.innerHTML = `<button type="button" class="btn btn-outline-primary" data-a="export">⬇ ${T.export}</button>
        <label class="btn btn-outline-primary mb-0">⬆ ${T.import}<input type="file" accept="application/json" hidden></label>
        <button type="button" class="btn btn-outline-danger" data-a="reset">${T.reset}</button>`;
      data.querySelector('[data-a=export]').onclick = () => {
        const blob = new Blob([JSON.stringify(state, null, 1)], { type: 'application/json' });
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = `${CONF.key || 'python-path'}-progress-${today()}.json`;
        a.click();
        setTimeout(() => URL.revokeObjectURL(a.href), 1000);
      };
      data.querySelector('input[type=file]').onchange = async (e) => {
        try {
          const other = JSON.parse(await e.target.files[0].text());
          if (!other || other.v !== 1 || typeof other.ex !== 'object') throw new Error();
          merge(other);
          toast('✓', T.importOk, 'xp');
        } catch (err) { toast('⚠', T.importFail, 'error'); }
        e.target.value = '';
      };
      data.querySelector('[data-a=reset]').onclick = () => {
        if (!confirm(T.resetConfirm)) return;
        state = emptyState(); save(); refreshAll();
      };
    }
  }
  // Import: zusammenführen statt überschreiben (gelöst bleibt gelöst, ältestes Datum gewinnt)
  function merge(o) {
    for (const [id, r] of Object.entries(o.ex || {})) {
      const m = rec(id);
      if (r.solved && (!m.solved || r.solved < m.solved)) Object.assign(m, r);
      else if (!m.solved) { m.attempts = Math.max(m.attempts, r.attempts || 0); m.hints = Math.max(m.hints, r.hints || 0); m.revealed = m.revealed || !!r.revealed; }
    }
    for (const [d, n] of Object.entries(o.days || {})) state.days[d] = Math.max(state.days[d] || 0, n);
    for (const [id, t] of Object.entries(o.tests || {})) {
      const m = state.tests[id];
      if (!m || !m.best || (t.best && t.best.pct > m.best.pct)) state.tests[id] = Object.assign({}, m, t, { n: Math.max(t.n || 0, m && m.n || 0) });
    }
    if (o.quiz) {
      const q = state.quiz || {};
      state.quiz = Object.assign({}, o.quiz, q, { beste: Math.max(q.beste || 0, o.quiz.beste || 0), geschafft: [...new Set([...(q.geschafft || []), ...(o.quiz.geschafft || [])])] });
    }
    for (const [id, t] of Object.entries(o.achievements || {})) if (!state.achievements[id] || t < state.achievements[id]) state.achievements[id] = t;
    save(); checkAchievements(false); refreshAll();
  }

  // ---------------------------------------------------------------- Toasts & Konfetti
  function toast(title, sub, kind) {
    let box = document.querySelector('.lp-toasts');
    if (!box) { box = document.createElement('div'); box.className = 'lp-toasts'; box.setAttribute('aria-live', 'polite'); document.body.appendChild(box); }
    const t = document.createElement('div');
    t.className = `lp-toast lp-toast-${kind || 'info'}`;
    t.innerHTML = `<strong>${title}</strong>${sub ? `<span>${sub}</span>` : ''}`;
    box.appendChild(t);
    setTimeout(() => t.classList.add('lp-toast-out'), 3800);
    setTimeout(() => t.remove(), 4300);
  }
  function confetti() {
    if (reduceMotion) return;
    const cv = document.createElement('canvas');
    cv.className = 'lp-confetti';
    cv.width = innerWidth; cv.height = innerHeight;
    document.body.appendChild(cv);
    const ctx = cv.getContext('2d');
    const colors = ['#3776ab', '#ffd43b', '#4caf50', '#ff7043', '#ab47bc'];
    const parts = Array.from({ length: 120 }, () => ({
      x: innerWidth / 2 + (Math.random() - 0.5) * 200, y: innerHeight * 0.35,
      vx: (Math.random() - 0.5) * 12, vy: -Math.random() * 12 - 4,
      s: 4 + Math.random() * 5, c: colors[Math.floor(Math.random() * colors.length)], r: Math.random() * 6,
    }));
    let frame = 0;
    (function step() {
      ctx.clearRect(0, 0, cv.width, cv.height);
      for (const p of parts) {
        p.vy += 0.35; p.x += p.vx; p.y += p.vy; p.r += 0.1;
        ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c;
        ctx.fillRect(-p.s / 2, -p.s / 2, p.s, p.s * 0.6); ctx.restore();
      }
      if (++frame < 110) requestAnimationFrame(step); else cv.remove();
    })();
  }

  // ---------------------------------------------------------------- Start
  function refreshAll() {
    refreshExercises();
    if (!course) return;
    refreshLessonHeader();
    refreshNavbar();
    refreshSidebar();
    renderDashboard();
    renderGroupList('lp-modules', 'modules');
    renderGroupList('lp-practice', 'practice');
    renderThisGroup();
    renderProgressPage();
    renderTrackChooser();
    lkPageNote();
    renderTestResult();
    renderTestOverview();
  }

  // Andere Tabs derselben Website: Fortschritt live übernehmen
  window.addEventListener('storage', (e) => { if (e.key === KEY) { state = load(); refreshAll(); } });

  // ---------------------------------------------------------------- Seitenleisten ein-/ausklappen
  // Zustand gilt seitenübergreifend (eigener Schlüssel, nicht Teil des Lernfortschritts).
  function setupLayoutToggles() {
    const LKEY = 'lernpfad:layout';
    let layout = {};
    try { layout = JSON.parse(localStorage.getItem(LKEY)) || {}; } catch (e) { /* egal */ }
    const hasSidebar = !!document.querySelector('#quarto-sidebar .sidebar-menu-container');
    const hasToc = !!document.querySelector('#quarto-margin-sidebar nav#TOC');
    const apply = () => {
      document.body.classList.toggle('lp-hide-sidebar', !!layout.sidebar);
      document.body.classList.toggle('lp-hide-toc', !!layout.toc);
      if (left) { left.textContent = layout.sidebar ? '›' : '‹'; left.title = layout.sidebar ? T.showNav : T.hideNav; }
      if (right) { right.textContent = layout.toc ? '‹' : '›'; right.title = layout.toc ? T.showToc : T.hideToc; }
    };
    const make = (side, key) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = `lp-toggle lp-toggle-${side}`;
      b.addEventListener('click', () => {
        layout[key] = !layout[key];
        try { localStorage.setItem(LKEY, JSON.stringify(layout)); } catch (e) { /* egal */ }
        apply();
        // Monaco-Editoren an die neue Breite anpassen, sobald die Animation fertig ist
        setTimeout(() => window.dispatchEvent(new Event('resize')), 300);
      });
      document.body.appendChild(b);
      return b;
    };
    const left = hasSidebar ? make('left', 'sidebar') : null;
    const right = hasToc ? make('right', 'toc') : null;
    if (!hasToc) document.body.classList.add('lp-no-toc');
    apply();
  }

  // ---------------------------------------------------------------- Tests (Klassenarbeit / Eingangstest)
  // Seite mit `::: {.lp-test}`: keine Prüfen-Knöpfe, kein Feedback, keine Hilfen. Am Ende „Test abgeben“
  // (zwei Rückfragen, Knopf-Reihenfolge zufällig), dann werden alle Aufgaben auf einmal geprüft,
  // gesperrt und benotet. Ergebnis + Antworten liegen in state.tests[<seitenpfad>].
  const GRADE_MIN = CONF.grades || [87, 73, 59, 45, 18];   // Mindest-% für die Noten 1–5, darunter 6
  const GRADE_XP = [0, 60, 50, 40, 30, 15, 5];
  const gradeOf = pct => { const i = GRADE_MIN.findIndex(m => pct >= m); return i < 0 ? 6 : i + 1; };
  const testBox = document.querySelector('.lp-test');
  const testCells = testBox ? [...testBox.querySelectorAll('.math-exercise-cell')] : [];
  const TEST_IDS = new Set(testCells.map(c => c.dataset.label));
  const testResults = {};
  let grading = false;
  const fieldsOf = cell => [...cell.querySelectorAll('input[data-answer], textarea[data-answer]')];

  function setupTests() {
    if (!testBox) return;
    document.body.classList.add('lp-test-page');
    // Prüfen/Feedback/Enter sind bis zur Abgabe gesperrt
    document.addEventListener('click', (e) => {
      const b = e.target.closest && e.target.closest('.lp-test .math-check-btn, .lp-test .ai-feedback-button');
      if (b && !grading) { e.preventDefault(); e.stopImmediatePropagation(); }
    }, true);
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' && !grading && e.target.closest && e.target.closest('.lp-test .math-exercise-cell')) {
        e.preventDefault(); e.stopImmediatePropagation();
        // Enter springt zum nächsten Eingabefeld (Test ohne Maus bedienbar)
        const felder = [...testBox.querySelectorAll('input[data-answer], textarea[data-answer]')].filter(f => !f.disabled && f.offsetParent !== null);
        const nr = felder.indexOf(e.target);
        if (nr >= 0 && felder[nr + 1] && e.target.tagName !== 'TEXTAREA') felder[nr + 1].focus();
      }
    }, true);
    const intro = document.createElement('div');
    intro.className = 'lp-test-intro';
    testBox.before(intro);
    const foot = document.createElement('div');
    foot.className = 'lp-test-footer';
    foot.innerHTML = `<span class="lp-test-filled"></span>
      <button type="button" class="btn btn-primary lp-test-submit">📝 ${T.testSubmit}</button>`;
    testBox.after(foot);
    foot.querySelector('.lp-test-submit').addEventListener('click', () => submitTest(false));
    testBox.addEventListener('input', updateFilled);
    const saved = state.tests && state.tests[here];
    if (saved && saved.last) restoreTest(saved.last); else updateFilled();
    renderTestIntro();
    if (!(saved && saved.last) && saved && saved.timer) runTimer();
  }
  // ── Zeitlimit (Front-Matter „zeit: <Minuten>“) ────────────────────────────
  let timerTick = null;
  function timeLimit() {
    const info = pageIndex[here];
    return info && info.page.test && info.page.test.time ? info.page.test.time : 0;
  }
  function startTimer() {
    const t = state.tests[here] = Object.assign({ kind: testKind(), n: 0 }, state.tests[here]);
    t.timer = { start: Date.now() };
    save();
    renderTestIntro();
    runTimer();
  }
  function runTimer() {
    const limit = timeLimit();
    const t = state.tests[here];
    if (!limit || !t || !t.timer) return;
    let pill = document.querySelector('.lp-timer');
    if (!pill) { pill = document.createElement('div'); pill.className = 'lp-timer'; pill.setAttribute('role', 'timer'); document.body.append(pill); }
    const mmss = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    const tick = () => {
      const left = Math.round(limit * 60 - (Date.now() - t.timer.start) / 1000);
      pill.classList.toggle('lp-timer-low', left > 0 && left <= 300);
      pill.classList.toggle('lp-timer-over', left <= 0);
      pill.textContent = left > 0 ? `⏱ ${mmss(left)} ${T.timeLeft}` : `⏱ +${mmss(-left)}`;
      if (left <= 0 && !t.timer.upSeen) {
        t.timer.upSeen = true;
        save();
        const dlg = dialog('lp-test-confirm', `⏰ ${T.timeUpTitle}`, `<p>${T.timeUpText}</p><div class="lp-test-confirm-btns">
          <button type="button" class="btn btn-outline-secondary lp-test-no">${T.timeGoOn}</button>
          <button type="button" class="btn btn-primary lp-test-yes">${T.timeSubmitNow}</button></div>`);
        dlg.querySelector('.lp-test-no').addEventListener('click', () => dlg.close());
        dlg.querySelector('.lp-test-yes').addEventListener('click', () => { dlg.close(); submitTest(true); });
      }
    };
    clearInterval(timerTick);
    tick();
    timerTick = setInterval(tick, 1000);
  }
  function stopTimer() {
    clearInterval(timerTick);
    document.querySelector('.lp-timer')?.remove();
  }
  function renderTestIntro() {
    const intro = document.querySelector('.lp-test-intro');
    if (!intro) return;
    const kind = testKind();
    const graded = testBox.classList.contains('lp-test-graded');
    intro.innerHTML = graded ? '' :
      `<strong>📝 ${kind === 'eingang' ? T.entryTitle : T.testTitle}</strong><br>${kind === 'eingang' ? T.entryIntro : T.testIntro}`;
    const limit = timeLimit();
    const t = state.tests && state.tests[here];
    if (!graded && limit && !(t && t.timer)) {
      const row = document.createElement('div');
      row.className = 'lp-timer-start';
      row.innerHTML = `<span>⏱ ${T.timeInfo(limit)}</span> <button type="button" class="btn btn-sm btn-primary">${T.timeStart}</button>`;
      row.querySelector('button').addEventListener('click', startTimer);
      intro.append(row);
    }
  }
  function testKind() {
    const info = pageIndex[here];
    return info && info.page.test ? info.page.test.kind : 'klassenarbeit';
  }
  function updateFilled() {
    const all = testCells.flatMap(fieldsOf);
    const filled = all.filter(f => f.value.trim()).length;
    const el = document.querySelector('.lp-test-filled');
    if (el) el.textContent = T.testFilled(filled, all.length);
  }
  async function confirmSubmit() {
    const empty = testCells.flatMap(fieldsOf).filter(f => !f.value.trim()).length;
    const yesFirst = Math.random() < 0.5;
    const ask = (title, body, yesText, yesLeft) => new Promise((resolve) => {
      const yes = `<button type="button" class="btn btn-outline-danger lp-test-yes" disabled>${yesText}</button>`;
      const no = `<button type="button" class="btn btn-primary lp-test-no">${T.testNo}</button>`;
      const dlg = dialog('lp-test-confirm', title, `${body}<div class="lp-test-confirm-btns">${yesLeft ? yes + no : no + yes}</div>`);
      let ok = false;
      const yb = dlg.querySelector('.lp-test-yes');
      setTimeout(() => { yb.disabled = false; }, 1500);       // kein Durchklicken
      yb.addEventListener('click', () => { ok = true; dlg.close(); });
      dlg.querySelector('.lp-test-no').addEventListener('click', () => dlg.close());
      dlg.addEventListener('close', () => resolve(ok));
      dlg.querySelector('.lp-test-no').focus();
    });
    const first = await ask(`📝 ${T.testSubmit}?`,
      `<p>${T.testConfirm1}</p>${empty ? `<p class="lp-test-warn">⚠️ ${T.testEmpty(empty)}</p>` : ''}`, T.testYes1, yesFirst);
    if (!first) return false;
    return ask(`⚠️ ${T.testSure}`, `<p>${T.testConfirm2}</p>`, T.testYes2, !yesFirst);
  }
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  async function gradeCell(cell) {
    const id = cell.dataset.label;
    delete testResults[id];
    const inputs = fieldsOf(cell);
    if (inputs.length && inputs.every(f => !f.value.trim())) return inputs.map(() => 0);   // leer: nicht erst prüfen lassen
    const fb = cell.querySelector('.math-feedback-area');
    if (fb) fb.innerHTML = '';
    const btn = cell.querySelector('.math-check-btn');
    if (btn) btn.click();
    for (let t = 0; t < 75 && !testResults[id]; t++) await sleep(200);   // höchstens 15 s je Aufgabe
    const fields = fieldsOf(cell);
    const marks = fields.map(f => f.classList.contains('math-input-ok') ? 1 : f.classList.contains('math-input-partial') ? 0.5 : 0);
    if (!fields.length) {   // Aufgabe ohne einzelne Felder: Ergebnis-Ereignis zählt
      const r = testResults[id] || {};
      marks.push(r.status === 'correct' ? 1 : Math.max(0, Math.min(1, Number(r.score) || 0)));
    }
    return marks;
  }
  async function submitTest(timeUp) {
    if (!timeUp && !(await confirmSubmit())) return;
    const handedIn = Date.now();
    const btn = document.querySelector('.lp-test-submit');
    btn.disabled = true;
    btn.textContent = `⏳ ${T.testGrading}`;
    grading = true;
    const attempt = { date: new Date().toISOString(), answers: {}, marks: {} };
    try {
      for (const cell of testCells) {
        attempt.answers[cell.dataset.label] = fieldsOf(cell).map(f => f.value);
        attempt.marks[cell.dataset.label] = await gradeCell(cell);
      }
    } finally { grading = false; }
    const all = Object.values(attempt.marks).flat();
    attempt.points = all.reduce((a, b) => a + b, 0);
    attempt.max = all.length;
    attempt.pct = attempt.max ? Math.round(1000 * attempt.points / attempt.max) / 10 : 0;
    const kind = testKind();
    attempt.grade = gradeOf(attempt.pct);
    attempt.xp = kind === 'eingang' ? 20 : GRADE_XP[attempt.grade];
    const t = state.tests[here] = Object.assign({ kind, n: 0 }, state.tests[here]);
    t.kind = kind;
    t.n++;
    if (t.timer && timeLimit()) attempt.time = { limit: timeLimit(), used: Math.ceil((handedIn - t.timer.start) / 60000) };
    delete t.timer;
    stopTimer();
    t.last = attempt;
    if (!t.best || attempt.pct > t.best.pct) t.best = { pct: attempt.pct, grade: attempt.grade, xp: attempt.xp, date: attempt.date };
    state.days[today()] = (state.days[today()] || 0) + 1;
    save();
    lockTest(attempt, true);
    checkAchievements(true);
    refreshAll();
    if (attempt.grade <= 2) confetti();
    document.querySelector('.lp-test-result')?.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
  }
  function restoreTest(attempt) {
    for (const cell of testCells) {
      const vals = attempt.answers[cell.dataset.label] || [];
      fieldsOf(cell).forEach((f, i) => { f.value = vals[i] || ''; });
    }
    lockTest(attempt, false);
  }
  function lockTest(attempt, fresh) {
    testBox.classList.add('lp-test-graded');
    if (!fresh) testBox.classList.add('lp-test-restored');   // Feedback-Texte gibt es nur direkt nach der Abgabe
    // „… versuche es noch einmal“ passt nach der Abgabe nicht mehr
    for (const n of testBox.querySelectorAll('.math-feedback-area div')) n.innerHTML = n.innerHTML.replace(/\s*[–-]\s*(versuche es noch einmal|try again)\.?/gi, '.');
    for (const cell of testCells) {
      const marks = attempt.marks[cell.dataset.label] || [];
      fieldsOf(cell).forEach((f, i) => {
        f.readOnly = true;
        f.classList.remove('math-input-ok', 'math-input-partial', 'math-input-wrong', 'math-input-err');
        f.classList.add(marks[i] === 1 ? 'math-input-ok' : marks[i] > 0 ? 'math-input-partial' : 'math-input-wrong');
      });
      const got = marks.reduce((a, b) => a + b, 0);
      let badge = cell.querySelector('.lp-test-points');
      if (!badge) { badge = document.createElement('div'); badge.className = 'lp-test-points'; cell.prepend(badge); }
      badge.textContent = T.testPoints(got, marks.length);
      badge.classList.toggle('lp-test-points-full', got === marks.length);
      cell.inert = true;
    }
    const foot = document.querySelector('.lp-test-footer');
    if (foot) {
      foot.innerHTML = `<button type="button" class="btn btn-outline-secondary lp-test-retry">↻ ${T.testRetry}</button>`;
      foot.querySelector('.lp-test-retry').addEventListener('click', retryTest);
    }
    renderTestIntro();
    renderTestResult();
  }
  function retryTest() {
    const dlg = dialog('lp-test-confirm', `↻ ${T.testRetry}?`, `<p>${T.testRetryInfo}</p><div class="lp-test-confirm-btns">
      <button type="button" class="btn btn-outline-secondary lp-test-no">${T.lkClose}</button>
      <button type="button" class="btn btn-primary lp-test-yes">${T.testRetry}</button></div>`);
    dlg.querySelector('.lp-test-no').addEventListener('click', () => dlg.close());
    dlg.querySelector('.lp-test-yes').addEventListener('click', () => {
      dlg.close();
      delete state.tests[here].last;
      delete state.tests[here].timer;
      save();
      location.reload();
    });
  }
  function topicLink(topic) {
    if (!course) return null;
    const mod = (course.allModules || course.modules).find(m => m.id === topic);
    if (mod) return { title: mod.title, href: url(mod.path) };
    const info = pageIndex[topic + '.html'];
    return info ? { title: info.page.title, href: url(info.page.path) } : null;
  }
  function renderTestResult() {
    if (!testBox || !testBox.classList.contains('lp-test-graded')) return;
    const t = state.tests[here];
    if (!t || !t.last) return;
    const a = t.last;
    let box = document.querySelector('.lp-test-result');
    if (!box) { box = document.createElement('div'); box.className = 'lp-test-result'; testBox.before(box); }
    const kind = testKind();
    const fmt = n => String(Math.round(n * 10) / 10).replace('.', ',');
    let html = `<div class="lp-test-grade lp-grade-${a.grade}">${kind === 'eingang' ? `${Math.round(a.pct)}%` : a.grade}</div>
      <div><div class="lp-test-result-title">${kind === 'eingang' ? T.entryDone : T.gradeName(a.grade)}</div>
      <div>${T.testScore(fmt(a.points), a.max, fmt(a.pct))}</div>
      ${a.time ? `<div>⏱ ${T.timeUsed(a.time.used, a.time.limit)}${a.time.used > a.time.limit ? T.timeOver(a.time.used - a.time.limit) : ''}</div>` : ''}
      <div class="lp-muted">${new Date(a.date).toLocaleString(lang)}${t.n > 1 ? ` · ${T.testBest(t.best.grade, fmt(t.best.pct))}` : ''}</div>`;
    // Themen-Auswertung (Eingangstest: Pflicht; Klassenarbeit: wenn Themen angegeben)
    const items = (pageIndex[here] && pageIndex[here].page.test.items) || [];
    const per = {};
    for (const it of items) {
      if (!it.topic) continue;
      const m = a.marks[it.id] || [];
      const p = per[it.topic] = per[it.topic] || { got: 0, max: 0 };
      p.got += m.reduce((x, y) => x + y, 0); p.max += m.length;
    }
    const weak = Object.entries(per).filter(([, p]) => p.max && p.got / p.max < 0.75).sort((x, y) => x[1].got / x[1].max - y[1].got / y[1].max);
    if (Object.keys(per).length) {
      html += weak.length
        ? `<div class="lp-test-tips"><strong>💡 ${T.testRepeat}</strong><ul>${weak.map(([topic, p]) => {
            const l = topicLink(topic);
            return `<li>${l ? `<a href="${l.href}">${l.title}</a>` : topic} <span class="lp-muted">(${T.testPoints(p.got, p.max)})</span></li>`;
          }).join('')}</ul></div>`
        : `<div class="lp-test-tips">✅ ${T.testAllGood}</div>`;
    }
    box.innerHTML = html + '</div>';
  }
  function renderTestOverview() {
    const el = document.getElementById('lp-testresults');
    if (!el || !course) return;
    const fmt = n => String(Math.round(n * 10) / 10).replace('.', ',');
    let html = '';
    for (const t of course.tracks || []) {
      const tests = t.modules.flatMap(m => m.pages.filter(pg => pg.test).map(pg => ({ pg, m })));
      if (!tests.length) continue;
      html += `<h2>${t.title}</h2><table class="table lp-test-table"><thead><tr><th>${T.testCol}</th><th>${T.testBestCol}</th><th>${T.testLastCol}</th><th>${T.testTries}</th></tr></thead><tbody>` +
        tests.map(({ pg, m }) => {
          const r = state.tests[pg.path];
          const kind = pg.test.kind === 'eingang' ? `🧭 ${T.entryTitle}` : `📝 ${m.short}`;
          return `<tr><td><a href="${url(pg.path)}">${pg.title}</a><div class="lp-muted">${kind}</div></td>` +
            (r && r.best ? `<td><span class="lp-grade-pill lp-grade-${r.best.grade}">${pg.test.kind === 'eingang' ? fmt(r.best.pct) + '%' : T.gradeShort(r.best.grade)}</span> <span class="lp-muted">${fmt(r.best.pct)}%</span></td>
              <td>${r.last ? new Date(r.last.date).toLocaleDateString(lang) : '–'}</td><td>${r.n || 0}</td>`
              : `<td colspan="3" class="lp-muted">${T.testOpen}</td>`) + '</tr>';
        }).join('') + '</tbody></table>';
    }
    el.innerHTML = html || `<p class="lp-muted">${T.testNone}</p>`;
  }

  // ---------------------------------------------------------------- ☰-Menü, Einstellungen, Tastatur
  // Ein Navbar-Menü mit dem Symbol „list“ wandert rechts neben die Suche. Einträge mit
  // href „#einstellungen“ / „#tastenkuerzel“ öffnen Dialoge statt zu navigieren.
  function setupMenu() {
    const icon = document.querySelector('.navbar .dropdown-toggle .bi-list');
    const li = icon && icon.closest('li.dropdown');
    const search = document.querySelector('.navbar #quarto-search');
    if (!li) return;
    document.body.classList.add('lp-has-menu');
    if (search) {
      const ul = document.createElement('ul');
      ul.className = 'navbar-nav lp-menu';
      ul.appendChild(li);
      search.after(ul);
    }
    document.addEventListener('click', (e) => {
      const a = e.target.closest && e.target.closest('a[href$="#einstellungen"], a[href$="#tastenkuerzel"], a[href$="#startseite"], a[href$="#ansicht"], a[href$="#hell-dunkel"]');
      if (!a) return;
      e.preventDefault();
      const h = a.getAttribute('href');
      if (h.endsWith('#hell-dunkel')) { if (window.quartoToggleColorScheme) window.quartoToggleColorScheme(); }
      else if (h.endsWith('#einstellungen')) openSettings(); else if (h.endsWith('#startseite') || h.endsWith('#ansicht')) openView(); else openKeys();
    });
    // Beim Betreten der Website (neuer Tab, Lesezeichen) entscheidet index.html über die Startseite;
    // innerhalb einer Sitzung zeigt sie immer die Übersicht.
    try { sessionStorage.setItem(`lernpfad:${CONF.key || 'python-path'}:sitzung`, '1'); } catch (e) { /* egal */ }
    if (location.hash === '#einstellungen') setTimeout(openSettings, 600);
  }
  // Die KI-Einstellungen gibt es nur auf Seiten mit Aufgaben; sonst zur nächsten solchen Seite springen.
  function openSettings() {
    if (window.CTMSettings && document.querySelector('.ai-feedback-gear')) { window.CTMSettings.open(); return; }
    const pages = course ? (track ? track.modules : course.allModules || course.modules).flatMap(g => g.pages) : [];
    const target = pages.find(pg => pg.exercises.length);
    if (target) location.href = url(target.path) + '#einstellungen';
  }
  function dialog(cls, title, body) {
    const dlg = document.createElement('dialog');
    dlg.className = `lp-dialog ${cls}`;
    dlg.innerHTML = `<div class="lp-dialog-head"><strong>${title}</strong>` +
      `<button type="button" class="lp-dialog-x" aria-label="${T.lkClose}">✕</button></div><div class="lp-dialog-body">${body}</div>`;
    dlg.querySelector('.lp-dialog-x').addEventListener('click', () => dlg.close());
    dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', () => dlg.remove());
    document.body.appendChild(dlg);
    dlg.showModal();
    return dlg;
  }
  // Ansicht (selection.ansicht = compact | full) und Startseite (selection.start = overview | track | last,
  // ausgewertet im Kopf von index.html) in einem Dialog
  function openView() {
    const radios = (name, opts, cur) => opts.map(([v, label]) =>
      `<label class="form-check"><input class="form-check-input" type="radio" name="${name}" value="${v}"${v === cur ? ' checked' : ''}> <span class="form-check-label">${label}</span></label>`).join('');
    const dlg = dialog('lp-start', `⚙️ ${T.viewTitle}`,
      `<fieldset><legend>${T.viewEx}</legend><div class="lp-start-options">${radios('lp-view', T.viewOptions, viewMode())}</div></fieldset>` +
      (DE ? `<fieldset><legend>Etappen einer Lektion</legend><div class="lp-start-options">${radios('lp-etappen',
        [['auto', 'Nur die aktuelle Etappe aufgeklappt'], ['offen', 'Immer alles aufgeklappt']], selection.etappen || 'auto')}</div></fieldset>` : '') +
      `<fieldset><legend>${T.startTitle}</legend><p>${T.startIntro}</p><div class="lp-start-options">${radios('lp-start', T.startOptions, selection.start || 'overview')}</div>` +
      `<p class="lp-start-note">${T.startNote}</p></fieldset>` +
      (CONF.weg ? `<fieldset><legend>Lösungsweg (Oberstufe)</legend><div class="lp-start-options">${radios('lp-weg',
        [['hand', 'Von Hand'], ['tr', 'Taschenrechner'], ['python', 'Python (freiwillig)']], selection.weg || 'hand')}</div></fieldset>` +
        `<fieldset><legend>Python-Stil</legend><div class="lp-start-options">${radios('lp-pystil',
        [['test', 'Aufgaben mit Tests'], ['frei', 'Interaktiv ausprobieren']], selection.pystil || 'test')}</div></fieldset>` : '') +
      `<p class="lp-start-saved" role="status"></p>`);
    const first = dlg.querySelector('input:checked') || dlg.querySelector('input');
    if (first) first.focus();
    dlg.addEventListener('change', (e) => {
      if (e.target.name === 'lp-start') selection.start = e.target.value;
      else if (e.target.name === 'lp-view') { selection.ansicht = e.target.value; applyView(); }
      else if (e.target.name === 'lp-etappen') { selection.etappen = e.target.value; if (e.target.value === 'offen') window.lpEtappenAuf(); }
      else if (e.target.name === 'lp-weg') { selection.weg = e.target.value; delete selection.wegKapitel; }
      else if (e.target.name === 'lp-pystil') selection.pystil = e.target.value;
      else return;
      saveSelection();
      document.dispatchEvent(new Event('lp:weg'));
      dlg.querySelector('.lp-start-saved').textContent = T.startSaved;
    });
  }

  // ---------------------------------------------------------------- Vergleichszeichen als Auswahl
  // Ein Antwortfeld mit der Musterantwort <, > oder = (Aufgabe mit `#| mode: string`) wird als
  // Auswahlmenü angezeigt. Das Textfeld bleibt versteckt im DOM: Prüfen, Speichern und
  // „Neue Zahlen“ laufen unverändert darüber.
  const VERGLEICH = ['<', '>', '='];
  function vergleichsFeld(inp) {
    const soll = (inp.dataset.answer || '').trim().toLowerCase();
    const wahl = VERGLEICH.includes(soll) ? VERGLEICH : ['ja', 'nein'].includes(soll) ? ['ja', 'nein'] : null;
    if (inp.dataset.lpSelect || !wahl) return;
    inp.dataset.lpSelect = '1';
    const sel = document.createElement('select');
    sel.className = 'lp-vergleich form-select';
    sel.setAttribute('aria-label', inp.getAttribute('aria-label') || T.compareLabel);
    sel.innerHTML = `<option value="">?</option>` + wahl.map(z => `<option value="${z}">${z}</option>`).join('');
    const holen = () => { const v = inp.value.trim().toLowerCase(); if (wahl.includes(v) || v === '') sel.value = v; };
    sel.addEventListener('change', () => {
      inp.value = sel.value;
      inp.dispatchEvent(new Event('input', { bubbles: true }));
      inp.dispatchEvent(new Event('change', { bubbles: true }));
    });
    sel.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter') return;
      const btn = inp.closest('.math-exercise-cell')?.querySelector('.math-check-btn');
      if (btn) { e.preventDefault(); btn.click(); }
    });
    // Ergebnisfarben (richtig/falsch) und gespeicherte Antworten vom Textfeld übernehmen
    const farben = () => {
      for (const k of ['math-input-ok', 'math-input-wrong', 'math-input-partial', 'math-input-err']) sel.classList.toggle(k, inp.classList.contains(k));
      holen();
    };
    new MutationObserver(farben).observe(inp, { attributes: true, attributeFilter: ['class', 'value'] });
    inp.classList.add('lp-vergleich-text');
    inp.after(sel);
    farben();
    [300, 1500, 4000].forEach(ms => setTimeout(holen, ms));   // math-exercise stellt Antworten verzögert wieder her
  }
  // math-exercise baut den Aufgabentext beim Start (Variantenwahl) und bei „Neue Zahlen“ neu auf:
  // danach Auswahlfelder und ✓/⋯ erneut einsetzen. Gebündelt per requestAnimationFrame; beide
  // Funktionen ändern nichts, wenn schon alles da ist, also schaukelt sich nichts auf.
  function setupVergleich() {
    document.querySelectorAll('.math-exercise-cell input[data-answer]').forEach(vergleichsFeld);
    for (const cell of document.querySelectorAll('.math-exercise-cell')) {
      let geplant = false;
      new MutationObserver(() => {
        if (geplant) return;
        geplant = true;
        requestAnimationFrame(() => {
          geplant = false;
          cell.querySelectorAll('input[data-answer]').forEach(vergleichsFeld);
          if (cell.dataset.lpCompact) quickKnoepfe(cell);
        });
      }).observe(cell, { childList: true, subtree: true });
    }
  }

  // ---------------------------------------------------------------- Kompakte Aufgaben-Ansicht
  // Kompakt (Standard): je Aufgabe nur Antwortfeld + ✓ (Enter prüft ohnehin); Prüfen-Leiste und
  // Hinweis/Lösung hinter ⋯. Nach einer falschen Antwort klappt die Hilfeleiste von selbst auf.
  // Tests (.lp-test) bleiben unverändert.
  const viewMode = () => selection.ansicht === 'full' ? 'full' : 'compact';
  function applyView() {
    const compact = viewMode() === 'compact';
    document.body.classList.toggle('lp-kompakt', compact);
    for (const b of document.querySelectorAll('.lp-pin')) {
      b.setAttribute('aria-pressed', String(!compact));
      b.title = compact ? T.pinOn : T.pinOff;
      b.querySelector('.lp-pin-text').textContent = ` ${compact ? T.pinLabel : T.pinnedLabel}`;
    }
  }
  // 📌 in der Prüfleiste: wie „Anpinnen“ in Word – hält die Leiste bei allen Aufgaben offen (= Ansicht „ausführlich“)
  function togglePin(btn) {
    selection.ansicht = viewMode() === 'compact' ? 'full' : 'compact';
    saveSelection();
    applyView();
    if (btn && btn.isConnected) btn.focus();
  }
  const compactCells = {};
  // ✓ und ⋯ hinter das letzte Feld setzen. Wird nach „Neue Zahlen“ erneut aufgerufen, weil math-exercise
  // dabei den Aufgabentext neu aufbaut (und die Knöpfe mit entfernt).
  function quickKnoepfe(cell) {
    const q = cell.querySelector('.math-exercise-question');
    const check = cell.querySelector('.math-check-btn');
    if (!q || !check || q.querySelector('.lp-quick')) return;
    const box = document.createElement('span');
    box.className = 'lp-quick';
    const offen = cell.classList.contains('lp-open');
    box.innerHTML = `<button type="button" class="lp-quick-check" title="${T.quickCheck} (Enter)" aria-label="${T.quickCheck}">✓</button>` +
      `<button type="button" class="lp-quick-more" aria-expanded="${offen}" title="${T.quickMore}" aria-label="${T.quickMore}">⋯</button>`;
    const inputs = q.querySelectorAll('input:not(.lp-vergleich-text), textarea, math-field, select.lp-vergleich');
    // ans Ende der Zeile mit dem letzten Feld (nicht mitten in „3/8 [<] 1/2“): bis zum nächsten <br>
    // bzw. Blockende weiterlaufen
    let ziel = inputs[inputs.length - 1];
    while (ziel && ziel.nextSibling && ziel.nextSibling.nodeName !== 'BR' &&
           !(ziel.nextSibling.nodeType === 1 && /^(DIV|P|UL|OL|TABLE)$/.test(ziel.nextSibling.nodeName))) ziel = ziel.nextSibling;
    if (ziel) ziel.after(box); else q.appendChild(box);
    const more = box.querySelector('.lp-quick-more');
    box.querySelector('.lp-quick-check').addEventListener('click', () => check.click());
    more.addEventListener('click', () => {
      const open = cell.classList.toggle('lp-open');
      more.setAttribute('aria-expanded', String(open));
    });
  }
  // Python im Hintergrund vorladen, damit die erste Prüfung nicht lange dauert: wenn die Seite fertig und
  // ruhig ist, nur auf Seiten mit Aufgaben, nicht bei Datensparmodus/sehr langsamer Verbindung.
  function vorladen() {
    if (!document.querySelector('.math-exercise-cell') || /[?&]nowarm\b/.test(location.search)) return;   // ?nowarm: zum Messen
    const c = navigator.connection;
    if (c && (c.saveData || /(^|-)2g$/.test(c.effectiveType || ''))) return;
    // Erst wenn Python fertig hochgefahren ist (die Laufzeit setzt dann window.mainPyodide): ein früherer
    // Aufruf mischt sich in den Start ein und die erste Prüfung hängt (gemessen 17.12.).
    const los = (versuch = 0) => {
      window.__lpVorladen = window.__lpVorladen || 'wartet';
      const me = window.MathExercise;
      if (!me || typeof me.warmup !== 'function') return;
      if (!window.mainPyodide) { if (versuch < 180) setTimeout(() => los(versuch + 1), 500); return; }
      window.__lpVorladen = 'läuft';
      me.warmup().then(() => { window.__lpVorladen = 'fertig'; }, () => { window.__lpVorladen = 'fehler'; });
    };
    const spaeter = () => (window.requestIdleCallback ? requestIdleCallback(() => los(), { timeout: 4000 }) : setTimeout(() => los(), 1500));
    if (document.readyState === 'complete') setTimeout(spaeter, 800);
    else window.addEventListener('load', () => setTimeout(spaeter, 800), { once: true });
  }

  function setupCompact() {
    for (const cell of document.querySelectorAll('.math-exercise-cell')) {
      if (cell.closest('.lp-test') || cell.dataset.lpCompact) continue;
      const q = cell.querySelector('.math-exercise-question');
      if (!q || !cell.querySelector('.math-check-btn')) continue;
      cell.dataset.lpCompact = '1';
      quickKnoepfe(cell);
      const controls = cell.querySelector('.math-exercise-controls');
      if (controls) {
        const pin = document.createElement('button');
        pin.type = 'button';
        pin.className = 'lp-pin';
        pin.innerHTML = `📌<span class="lp-pin-text"> ${T.pinLabel}</span>`;
        pin.addEventListener('click', () => togglePin(pin));
        controls.appendChild(pin);
      }
      const id = q.id && q.id.replace(/-question$/, '');
      if (!id) continue;
      compactCells[id] = cell;
      const r = state.ex && state.ex[id];
      if (r && r.attempts && !r.solved) cell.classList.add('lp-falsch');   // früher schon falsch versucht
    }
  }
  document.addEventListener('ctm:result', (event) => {
    const d = event.detail || {};
    const cell = d.id && compactCells[d.id];
    if (!cell || d.status === 'invalid') return;
    cell.classList.toggle('lp-falsch', d.status !== 'correct');
  });
  const K = (k) => k.split('+').map(x => `<kbd>${x}</kbd>`).join(' + ');
  function openKeys() {
    dialog('lp-keys', `⌨️ ${T.keysTitle}`, `<table class="table lp-keys-table"><tbody>` +
      T.keys.map(([k, what]) => `<tr><td>${k.split(' / ').map(K).join(' / ')}</td><td>${what}</td></tr>`).join('') +
      `</tbody></table>`);
  }
  function setupKeys() {
    const link = (dir) => document.querySelector(`.page-navigation .nav-page-${dir} a`);
    const next = link('next'), prev = link('previous');
    if (next) next.title = `${T.keyNext}: Enter · Alt + Shift + →`;
    if (prev) prev.title = `${T.keyPrev}: Alt + Shift + ←`;
    document.addEventListener('keydown', (e) => {
      if (e.defaultPrevented || e.isComposing) return;
      if (e.altKey && e.shiftKey && !e.ctrlKey && (e.key === 'ArrowRight' || e.key === 'ArrowLeft')) {
        const a = e.key === 'ArrowRight' ? next : prev;
        if (a) { e.preventDefault(); location.href = a.href; }
        return;
      }
      if (e.key !== 'Enter' || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || !next) return;
      const t = e.target;
      // Enter gehört Eingaben, Knöpfen, Links, Editoren und offenen Dialogen
      if (t && t.closest && t.closest('input, textarea, select, button, a, summary, [contenteditable], [role="textbox"], .monaco-editor, dialog, .math-exercise-cell, .lp-test')) return;
      if (document.querySelector('dialog[open]') || document.body.classList.contains('quarto-search-open')) return;
      e.preventDefault();
      location.href = next.href;
    });
  }

  // Schließende Klammer eines Punkts „(1 | ▢)“ nie allein in die nächste Zeile
  function setupKlammern() {
    for (const inp of document.querySelectorAll('.math-exercise-question input.math-input')) {
      const n = inp.nextSibling;
      if (!n || inp.parentElement.classList.contains('lp-klammer')) continue;   // schon eingepackt
      const mo = n.querySelector && n.querySelector('math');
      const zeichen = (mo ? mo.textContent.split('\n')[0] : n.textContent).trim();
      if (!zeichen.startsWith(')') || zeichen.length > 3) continue;
      const huelle = document.createElement('span');
      huelle.className = 'lp-klammer';
      huelle.style.whiteSpace = 'nowrap';
      inp.before(huelle);
      huelle.append(inp, n);
    }
  }
  // Varianten und Formeln werden erst nachträglich eingesetzt, deshalb beobachten
  function beobachteKlammern() {
    setupKlammern();
    for (const q of document.querySelectorAll('.math-exercise-question')) {
      new MutationObserver(() => setupKlammern()).observe(q, { childList: true, subtree: true });
    }
  }

  // ---------------------------------------------------------------- Fehlerdiagnose
  // Nach einer falschen Antwort: passt die Eingabe zu einem typischen Fehler, sagen wir welchem.
  const alsZahl = (t) => {
    const s = String(t || '').trim().replace(',', '.').replace('−', '-').replace(/\s*%$/, '');
    const b = s.match(/^(-?\d+(\.\d+)?)\s*\/\s*(-?\d+(\.\d+)?)$/);
    if (b) return +b[3] ? b[1] / b[3] : NaN;
    return NUM.test(s) ? +s : NaN;
  };
  const gleich = (a, b) => Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a), Math.abs(b));
  function fehlerArt(v, a) {
    if (gleich(v, a)) return null;
    if (a && gleich(v, -a)) return 'Die Zahl passt, aber das Vorzeichen nicht. Achte auf Plus und Minus.';
    if (a && [10, 100, 1000].some(f => gleich(v, a * f) || gleich(v, a / f))) return 'Die Ziffern passen, aber das Komma oder die Anzahl der Nullen nicht.';
    if (a && Math.abs(a) !== 1 && gleich(v * a, 1)) return 'Das ist genau der Kehrwert. Sind Zähler und Nenner vertauscht, oder wurde andersherum geteilt?';
    if (a && (gleich(v, 2 * a) || gleich(v, a / 2))) return 'Das ist genau doppelt oder halb so viel. Fehlt irgendwo ein Faktor 2, oder ist einer zu viel?';
    if (!Number.isInteger(a) && Math.abs(v - a) <= 0.02 * Math.max(1, Math.abs(a))) return 'Ganz knapp daneben. Vielleicht zu früh oder falsch gerundet?';
    if (Number.isInteger(a) && Math.abs(v - a) === 1) return 'Nur um 1 daneben. Rechne den letzten Schritt noch einmal.';
    return null;
  }
  function diagnose(id) {
    const q = document.getElementById(`${id}-question`) || document.querySelector(`[data-ctm-id="${CSS.escape(id)}"]`);
    const cell = q && q.closest('.math-exercise-cell');
    if (!cell) return;
    let note = cell.querySelector('.lp-diagnose');
    const felder = [...cell.querySelectorAll('input[data-answer]')];
    const falsch = felder.filter(i => i.classList.contains('math-input-wrong'));
    const werte = felder.map(i => [alsZahl(i.value), alsZahl(i.dataset.answer)]);
    let text = '';
    const vertauscht = falsch.length > 1 && falsch.every(i => { const [v] = werte[felder.indexOf(i)];
      return falsch.some(j => j !== i && gleich(v, werte[felder.indexOf(j)][1])); });
    if (vertauscht) text = 'Die Zahlen stimmen, stehen aber in den falschen Feldern.';
    for (const i of falsch) {
      if (text) break;
      const [v, a] = werte[felder.indexOf(i)];
      if (Number.isNaN(v) || Number.isNaN(a)) continue;
      const art = fehlerArt(v, a);
      if (art) text = art;
    }
    // Gleichungen: Die Probe findet den Fehler selbst
    if (!text && falsch.length === 1 && felder.length === 1 && /(^|\s)L(ö|oe)se\b/.test(q.textContent) && q.textContent.includes('='))
      text = 'Mach die Probe: Setz deine Zahl in die Gleichung ein und vergleiche linke und rechte Seite.';
    if (!text) { if (note) note.remove(); return; }
    if (!note) {
      note = document.createElement('div');
      note.className = 'lp-fb-note lp-diagnose';
      note.setAttribute('role', 'status');
      (cell.querySelector('.math-exercise-controls') || cell.lastElementChild).after(note);
    }
    note.textContent = `🔎 ${text}`;
  }
  document.addEventListener('ctm:result', (event) => {
    const d = event.detail || {};
    if (!DE || !d.id || grading || TEST_IDS.has(d.id)) return;
    setTimeout(() => diagnose(String(d.id)), 150);
  });

  // ---------------------------------------------------------------- Eingabe-Hilfe nach Klassenstufe
  // Ab welcher Klasse eine Schreibweise vorkommt; alles Spätere wird ausgeblendet
  const AB_KLASSE = [['diff(', 11], ['integrate(', 12], ['inf', 11], ['log(x', 10], ['ln(', 13], ['sin(', 10], ['cos(', 10], ['tan(', 10],
    ['Abs(', 7], ['root(', 9], ['sqrt(', 9], ['pi', 9], ['E', 10]];
  function kuerzeHilfe(tafel) {
    const klasse = +(String(here || '').match(/(\d+)/) || [])[1];
    if (!klasse) return;
    for (const zeile of tafel.querySelectorAll('tbody tr')) {
      const code = (zeile.querySelector('.math-legend-code') || {}).textContent || '';
      const regel = AB_KLASSE.find(([k]) => k === 'E' || k === 'pi' ? code.trim() === k : code.trim().startsWith(k));
      if (regel && klasse < regel[1]) zeile.remove();
    }
    const kopf = tafel.closest('.math-legend-inner');
    if (kopf && !kopf.querySelector('.lp-hilfe-bsp')) {
      const p = document.createElement('p');
      p.className = 'lp-hilfe-bsp';
      p.innerHTML = 'Beispiele: Kommazahl <code>2,5</code> · Bruch <code>3/4</code> · negative Zahl <code>-7</code>';
      kopf.prepend(p);
    }
  }
  new MutationObserver((ms) => {
    for (const m of ms) for (const n of m.addedNodes) {
      if (n.nodeType !== 1) continue;
      const tafel = n.matches('.math-legend-table') ? n : n.querySelector('.math-legend-table');
      if (tafel) kuerzeHilfe(tafel);
    }
  }).observe(document.body, { childList: true, subtree: true });

  setupMenu();
  applyView();
  setupKeys();
  setupLayoutToggles();
  setupExercises();
  setupTests();
  setupLkBlocks();
  setupVergleich();
  vorladen();
  setupCompact();
  setupKarten();
  setupEtappen();
  setupKurzeFelder();
  beobachteKlammern();
  if (stufeVon(here)) document.body.classList.add(`lp-stufe-${stufeVon(here)}`);
  applyView();
  refreshExercises();
  fetch(url('course.json'))
    .then(r => r.json())
    .then(data => {
      course = data;
      setupTracks();
      indexCourse();
      if (here && pageIndex[here]) { state.visits[here] = new Date().toISOString(); save(); }
      lessonHeader();
      if (testBox) {   // Zeitvorgabe steht erst in course.json
        renderTestIntro();
        const s = state.tests && state.tests[here];
        if (s && s.timer && !s.last) runTimer();
      }
      checkAchievements(false);
      refreshAll();
      zeigeUebung();
    })
    .catch(err => console.warn('[lernpfad] course.json konnte nicht geladen werden', err));

  // Tastaturbedienung: Formeln (MathJax) in Aufgabentexten sind keine Tab-Stopps.
  // Sonst landet Tab erst auf der Formel vor dem nächsten Eingabefeld statt direkt im Feld.
  function formelnAusTabfolge(wurzel) {
    (wurzel || document).querySelectorAll('.math-exercise-question mjx-container[tabindex]:not([tabindex="-1"])')
      .forEach(m => m.setAttribute('tabindex', '-1'));
  }
  formelnAusTabfolge();
  new MutationObserver(() => { formelnAusTabfolge(); setupKurzeFelder(); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['tabindex'] });
})();
