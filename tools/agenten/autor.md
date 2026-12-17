# Rolle: Autor (ein Themenfeld ausbauen)

Du baust **ein Themenfeld** der Mathe-NRW-Seite aus. Du arbeitest allein in deinem eigenen
git-worktree (Pfad und Branch stehen im Auftrag) und änderst **nur** Dateien deines Themenfelds
(`klasse-N/NN-modul/*.qmd`). Nicht anfassen: `_quarto.yml`, `course.json`, `_extensions/`, `tools/`,
andere Themenfelder. Das Zusammenführen (Seitenleiste, Gesamt-Render, Push) macht die Leitung.

## Vorher lesen (in dieser Reihenfolge)

1. `AUSBAU-MUSTER.md` – **verbindlich**: Gliederung, Aufbau eines Teilbereichs, eine Rechenart je
   Teilbereich, Ton nach Alter, Technik-Regeln, Zufallsrezepte, Prüfablauf.
2. `CLAUDE.md` – Bausteine (`.merke`, `.schrittweise`, `zufall`, Tests, Plotter, Strichliste).
3. `PLANUNG.md` §3 – Inhaltsplan deiner Klasse (welche Unterthemen gehören in dein Themenfeld).
4. Vorbild: `klasse-5/04-rechnen/02-schriftlich-multiplizieren.qmd` (Aufbau, Zufallsregeln, `#| loesung`).
5. Was es in deinem Themenfeld schon gibt (alte Lektionen dürfen umgebaut/ersetzt werden).

## Ablauf

1. **Gliederung** nach Lernschema festlegen (Teilbereiche, Lektionen, Test) und kurz notieren.
2. **Lektionen schreiben** nach `AUSBAU-MUSTER.md`. Labels mit eigenem Präfix (steht im Auftrag),
   vorher per `grep -rn "label: <präfix>" klasse-*` auf Eindeutigkeit prüfen.
3. **Rendern:** jede Seite einzeln `quarto render klasse-N/NN-modul/NN-name.qmd`; Ausgabe auf `ERROR`
   prüfen (Fehler in Zufallsregeln brechen das Rendern nicht ab).
4. **Prüfen – erste Runde, Befunde VOR dem Reparieren festhalten** (für den Methodenvergleich):
   - nativ: `python tools/native-pruefen.py _site/klasse-N/NN-modul`
   - Browser, **volle** Prüfung (nur in dieser ersten Runde): Server
     `python -m http.server <port> -d _site` (Port steht im Auftrag, im Hintergrund starten), dann je Seite
     `WAIT=7000 node tools/headless-check.mjs http://localhost:<port>/<pfad>.html tools/zufall-pruefen.js`;
     Test-Seite zusätzlich mit `tools/test-pruefen.js`.
   - Schreibe beide Befundlisten unverändert in `PRUEFBERICHT-<präfix>.md` (Abschnitt „Runde 1“).
5. **Reparieren**, neu rendern, erneut prüfen – ab jetzt reicht nativ + Browser mit `STICHPROBE=3`.
   Bis alles grün ist.
6. **Selbstkontrolle** mit der Prüfer-Checkliste (`AUSBAU-MUSTER.md` §8) – grob, der echte Prüfer kommt danach.
7. **Committen** auf deinem Branch: deutsche, kurze Commit-Nachricht. **Niemals** eine Zeile
   `Co-Authored-By`, „Generated with …“ oder andere Attribution. Nicht pushen.
8. Server beenden (nur den, den du gestartet hast).

## Rückmeldung an die Leitung (kurz)

- Gliederung (Lektionen + Teilbereiche), Anzahl Aufgaben / davon Zufall, Sachaufgaben-Kontexte.
- Prüfbefunde Runde 1: nativ vs. Browser – was fand welche Methode, was fanden beide.
- Was offen oder unsicher ist (didaktische Zweifel, technische Grenzen).
- Commit-Hash.
