# Nächste Schritte (Übergabe an die nächste Claude-Instanz)

Stand: 17.12.2026. **Zuerst lesen, bevor etwas gebaut wird.** Noah hat ausdrücklich gesagt:
**noch nicht mit dem Ausbau von „Daten“ (K5) anfangen.** Erst die zwei Schritte unten.

## Entscheidungen Noah, 17.12.2026 (abends) – verbindlich für das Ausbau-Muster

- **Ablauf mit Agenten:** Autor-Agent je Themenfeld (eigener git worktree, schreibt nur seine `.qmd`) →
  technische Prüfung (Schnellcheck HTML + Checker nativ in Python + Browser-Stichprobe) → Prüfer-Agent mit
  frischem Kontext (rechnet jede Lösung nach, Lehrplan, Alter, Sterne, Sachkontext, Dopplungen, Lösbarkeit)
  → höchstens zwei Nachbesserungsrunden → Zusammenführen zentral (sidebar.py, Render, Commit, Push).
  Autor = Sonnet, Prüfer = Opus, als feste Rollen in `.claude/agents/`. 4–6 Themenfelder parallel.
- **Ton nach Alter:** Kl. 5–6 bunt/verspielt, Geschichten, Figuren; Kl. 7–8 locker mit Humor (Handy, Gaming,
  Taschengeld); Kl. 9–10 sachlich-locker (Handyvertrag, Ferienjob, Abos); Kl. 11–13 klar, direkt,
  Abitur-Operatoren. Keine echten Marken, realistische Zahlen (2026), kein aufgesetzter Jugendton.
  **In höheren Klassen ein paar Aufgaben im Stil der jüngeren Stufe einstreuen, nie umgekehrt.**
- **Rechenarten nicht abwechseln:** Ein Teilbereich übt **eine** Rechenart (bzw. einen Aufgabentyp).
  Gegenüberstellung (z. B. Plus/Minus) gern im Erklär-/Merkkasten, aber **nicht** Aufgabe 1 mal, Aufgabe 2
  geteilt, Aufgabe 3 wieder mal. Gemischtes Üben nur als **„Päckchen“**: eine Aufgabe mit vielen Teilaufgaben
  (10–20 Felder, nach Art gruppiert), wie früher im Heft. **Klasse 5 entsprechend umbauen** (z. B.
  `00-grundlagen/01-kopfrechnen.qmd`: Aufg. 1 mal, 2 geteilt, 4 beides).
- **Pilot:** Klasse 6 „Brüche“ über den ganzen Ablauf, dann Ergebnis an Noah, dann in Wellen skalieren.

## Pilot-Stand (laufend aktualisiert – bei Abbruch hier weitermachen)

Stand 17.12.2026 spät. Werkzeuge fertig: `tools/native-pruefen.py`, schnellere Browser-Skripte mit
`STICHPROBE`, `AUSBAU-MUSTER.md`, Rollen `tools/agenten/autor.md` / `pruefer.md`.

| Themenfeld | Branch (lokal, nicht gepusht) | Autor (Sonnet) | Prüfer (Opus) | Nachbesserung | Zusammengeführt |
|---|---|---|---|---|---|
| K6 04 Brüche/Dezimal/Prozente | `pilot-k6-darstellungen` (2754e35) | ✓ 90 Aufg., ~19 min | ✓ 0 Rechenfehler, 3×A, 8×B | ✓ Runde 1, ~7 min (inkl. Auswahlfeld <,>,=) | ✓ main |
| K6 05 Addieren/Subtrahieren | `pilot-k6-addieren` (f28c4dd) | ✓ 87 Aufg., ~20 min | ✓ 0 Rechenfehler, 2×A, 6×B | ✓ Runde 1 | ✓ main 47d4f2b |

Worktrees liegen unter `%TEMP%/claude/s/<sitzung>/scratchpad/wt/` (gehen beim Neustart ggf. verloren –
die Branches bleiben im Repo; neu anlegen mit `git worktree add <pfad> <branch>`).

Methodenvergleich Runde 1: nativ fand alles, was der Browser fand, plus einen Mehrfeld-Fehler, den das
alte Browser-Skript übersah (behoben: jedes Feld muss `math-input-ok` sein); nur der Browser sah eine
Konsolenwarnung (überzählige field-labels). Native Prüfung lies `>` in Attributen falsch (behoben).
Nächste Schritte: Prüfer-Befunde → Autor bessert nach (max. 2 Runden) → zusammenführen
(`scripts/sidebar.py`, Render, native Prüfung gesamt, Push) → Ergebnis an Noah → große Aktion in Wellen.

## Schritt 1 – Muster für effizienten Ausbau aller Kapitel erstellen

Ziel: ein festes, möglichst effizientes Vorgehen (Vorlage/Checkliste), mit dem **alle** Lektionen
nach §6f in `PLANUNG.md` und „Aufbau einer Lektion“ in `CLAUDE.md` ausgebaut werden, ohne dass
jede Sitzung das Vorgehen neu erfindet. Zu klären und festzuhalten:

- **Lektionsvorlage** (`.qmd`-Gerüst): Teilbereich = `##`, darin `### Vorgemacht` (`.schrittweise`)
  und `### Deine Aufgaben` mit ≥ 5 Aufgaben ★/★★/★★★; letzter Abschnitt Sachaufgaben + ⭐-Knobelaufgabe.
  Vorbilder: `klasse-5/04-rechnen/02-schriftlich-multiplizieren.qmd`, `…/00-grundlagen/*.qmd`.
- **Rezepte für Zufallsregeln** (Beispiele zum Kopieren): Zahlen mit/ohne Übertrag, Uhrzeiten,
  Geld, Umrechnen, „Rückwärts“-Aufgaben, Texte mit `n = {…}`.
- **Arbeitsablauf pro Themenfeld**: Gliederung nennen → Lektionen schreiben → alle rendern →
  Varianten prüfen (parallel, siehe unten) → Eingangstest/Test prüfen → committen → PLANUNG §7 abhaken.
- **Prüfzeit senken**: `tools/zufall-pruefen.js` geht jede Variante im Browser durch (~1 s je Variante,
  ~8–12 min je Seite, weil Pyodide die Antwort prüft). Vorschlag: Stichprobe (z. B. 8 Varianten je
  Aufgabe) als Standard, volle Prüfung nur bei riskanten Regeln (Bedingungen, Rundung, Uhrzeiten);
  per Umgebungsvariable im Skript einstellbar machen. Sympy-Vorabprüfung bringt wenig, weil die
  Antwortformeln im Text stehen und nur die Browserprüfung Feld/Format/Lösungstext/Rendering abdeckt.
- **Schreibaufwand senken**: prüfen, ob ein kleines Hilfsskript (Gerüst erzeugen, Labels fortlaufend
  nummerieren, Aufgaben nummerieren) sich lohnt.
- Ergebnis als kurze Anleitung in `CLAUDE.md` bzw. neue Datei `AUSBAU-MUSTER.md` festhalten.

## Schritt 2 – Klasse 5 gründlich kontrollieren und das System bewerten

Klasse 5 ist das Pilotjahr. Bevor Klasse 6–13 folgen, **die ganze Klasse 5 einmal vernünftig prüfen**
(Inhalt, nicht nur „läuft“) und beurteilen, ob das System taugt:

- Fachlich: stimmen Erklärungen, Aufgaben, Lösungen und Hinweise? Altersgerecht? Schwierigkeitsstufen
  ★/★★/★★★ sauber abgestuft? Gibt es doppelte oder zu ähnliche Aufgaben?
- Technisch: alle Seiten rendern, alle Varianten geprüft (`zufall-pruefen.js`), alle Tests
  (`test-pruefen.js`, Eingangstest), Seitenleiste (`scripts/sidebar.py`), `thema:`-Verweise, Handy-Layout.
- Didaktik/System: Ist das Schema (Teilbereiche, Vorgemacht, ≥ 5 Aufgaben, Zufallsaufgaben, Sach-/Knobelaufgabe)
  für Lernende gut? Zu lang? Zu viele Aufgaben je Seite? Passt der Umfang zur Renderzeit
  (Seitengröße, `varianten:`-Anzahl)?
- **Übertragbarkeit** auf andere Klassenstufen bewerten: Wo trägt das Schema (Rechnen, Brüche,
  Terme …), wo nicht (Beweise, Funktionen/Graphen, Geometrie/Konstruktion, Stochastik, Analysis,
  LK-Blick in Kl. 12/13)? Welche Aufgabentypen lassen sich in höheren Klassen schlecht zufällig
  erzeugen oder automatisch prüfen (Plotter-Aufgaben, Beweise, Skizzen)? Anpassungen vorschlagen.
- **Tastaturbedienung** (Noah, 17.12.): Seite soll gut ohne Maus steuerbar sein, vor allem große Tests mit
  vielen Feldern. Erledigt: Formeln in Aufgaben sind keine Tab-Stopps mehr, Enter springt im Test zum
  nächsten Feld (`lernpfad.js`, Commit `92fb1de`). **Noch zu prüfen/bauen:** Abgabe samt beiden Rückfragen,
  Hinweis-/Lösungs-Knöpfe, „Neue Zahlen“, Nachschlagen-Leiste, Zeitgeber, Seitenleiste, sichtbarer
  Fokus-Rahmen, Zurückspringen (Shift+Tab), Mehrfeld-Aufgaben in den Lektionen (dort ist Enter = Prüfen).
- **Sprung zur nächsten Seite per Tastatur** (Noah, 17.12.): In Lektionen liegen nach dem letzten Eingabefeld
  fünf Knöpfe (Überprüfen, Eingabe-Hilfe, Feedback, Antwort kopieren, Hinweis), bevor Tab den Link „nächste
  Seite“ erreicht. Im Test passt es (Test abgeben → Seitenlinks). Vorschlag: Tastenkürzel (z. B. Alt+→/Alt+←)
  oder Sprunglink am Seitenende; Nebenknöpfe **nicht** aus der Tab-Folge nehmen. Mit Noah entscheiden.
- **Seitenleiste bei Zoom** erledigt (Commit `a08c016`): Ein-/Ausblenden-Knopf jetzt ab 992 px (vorher 1200).
  Bei echtem Browser-Zoom von Noah noch gegenprüfen lassen.
- Ergebnis: kurzer Bericht an Noah (was gut ist, was angepasst werden sollte, Empfehlung für
  Klasse 6–13). **Noah entscheidet**, ob Klasse 6–13 komplett oder nur in Auswahl ausgebaut werden.

## Bereits erledigt (Stand 17.12.2026)

- K5 Rechnen: schriftlich multiplizieren/dividieren (alt, Vorbild).
- K5 Grundlagen: Kopfrechnen (20), Schriftlich rechnen (25), Formen und Körper (20),
  Größen und Daten im Alltag (25). 2 043 Varianten geprüft, Eingangstest 100 %. Commit `2ffa7f2`, gepusht.
- Noch offen in K5: Daten, Natürliche Zahlen, Größen, Rechengesetze/Terme/Variablen, Geometrie,
  Flächen, Dreisatz, Brüche, Körper (ca. 28 Lektionen). **Nicht anfangen vor Schritt 1 und 2.**

## Praktische Hinweise (schon erlebt)

- **Node.js** liegt unter `C:\Program Files\nodejs`, ist aber nicht im PATH der Shell:
  `$env:Path += ";C:\Program Files\nodejs"` (PowerShell) vor `node …`.
- **Internet nötig**: Pyodide lädt beim ersten Mal aus dem Netz. Ohne Verbindung scheitern alle
  Prüfungen (Tests zeigen z. B. 70 %, Zufallsprüfung 0 Aufgaben) – das ist kein Inhaltsfehler.
- Prüfen: `quarto render <datei.qmd>` (ca. 15 s), dann `python -m http.server 8771 -d _site` und
  `WAIT=7000 node tools/headless-check.mjs <url> tools/zufall-pruefen.js` (bei langsamer Seite `WAIT=12000`).
  **Mehrere Seiten dürfen parallel geprüft werden** (Noah hat das 17.12. erlaubt).
- **Zufallsregeln**: Bereiche nur mit Zahlen (`3..9`), **nicht** mit Ausdrücken als Grenze (`3..(a-1)` geht
  nicht → abgeleitete Größe oder `bedingung:` nehmen). Uhrzeiten mit Minuten < 10 werden als „8:5“ gezeigt →
  Minuten ab 10 würfeln oder per `bedingung:` absichern. Nicht benutzte Variablen vermeiden.
  Wenige Varianten (z. B. „nur 6 von 30“) sind eine Warnung, kein Fehler.
- **`git push` blockiert ein globaler Hook** (`~/.claude/settings.json`): Noah pusht selbst
  (`! git push`). Committen dürfen wir lokal. Keine Co-Authored-By-Zeile in Commit-Nachrichten
  (Regel in `Lernwebseiten/CLAUDE.md`).
- Gleichzeitig laufende Prüfung und neues Rendern derselben Seite können eine halb geschriebene
  Seite liefern (0 Aufgaben) – erst rendern, dann prüfen.

### Pilot-Auswertung (17.12.2026) – Grundlage für die große Aktion

- Je Themenfeld: Autor (Sonnet) ~20 min / ~170–180k Tokens, Prüfer (Opus) ~5 min / ~150k, Nachbesserung
  (Sonnet) 7–35 min / ~230–250k. Summe ≈ 0,55–0,6 Mio Tokens je Themenfeld.
- Prüfer fanden **0 Rechenfehler** (das erledigt `native-pruefen.py`), aber je 8–11 didaktische Pflichtpunkte
  (Lösungswege, Sterne, Muster, Rundung, Kontexte). Die häufigsten stehen jetzt in `AUSBAU-MUSTER.md` §5b –
  neue Autoren sollen sie gleich vermeiden, dann reicht meist eine Nachbesserungsrunde.
- Nativ schlägt Browser: findet alles, was der Browser fand, plus Renderfehler; Browser nur noch Stichprobe
  (Darstellung, Auswahlfelder, Test 100 %), und nur einer zur Zeit (Sperre in `headless-check.mjs`).
- Vorschlag Wellen: je Welle 3–4 Themenfelder parallel (Autoren), Prüfer sobald ein Autor fertig ist,
  Merge zentral. Reihenfolge: zuerst Klasse 5 überarbeiten (Regel „nicht abwechselnd“), dann Klasse 6 Rest, 7, 8 …

## Große Agenten-Aktion (gestartet 17.12.2026, Freigabe Noah: mehrere Wellen ohne Rückfrage)

Ablauf je Themenfeld: Autor (Sonnet, eigener worktree `scratchpad/wt/<name>`, Branch `wN-…`) → Prüfer (Opus,
nur Befundliste) → Nachbesserung durch denselben Autor → Merge in main, Seitenleiste, nativ + Stichprobe, Push.
Nach einer Pause: diese Tabelle lesen, offene Schritte fortsetzen (Branches/worktrees: `git worktree list`).

| Welle | Themenfeld | Branch | Autor | Prüfer | Nachbesserung | main |
|---|---|---|---|---|---|---|
| 1 | K5 01 Daten | `w1-k5-daten` | ✓ | ✓ | ✓ 81436e8 | lokal gemergt, NICHT gepusht |
| 1 | K5 02 Natürliche Zahlen | `w1-k5-zahlen` | ✓ | ✓ | ✓ 876a018 | lokal gemergt, NICHT gepusht |
| 1 | K5 03 Größen | `w1-k5-groessen` | ✓ a0571fe | ✓ | ✓ 06fde6c | gemergt + gepusht 18.12. |
| 1 | K5 05 Geometrie-Grundbegriffe | `w1-k5-geo` | ✓ e685b6a | ✓ | ✓ 18e4a89 | gemergt + gepusht 18.12. |
| 2 | K5 06 Umfang/Fläche, 07 Dreisatz, 08 Brüche, 09 Körper | `w2-k5-*` | ✓ | ✓ | ✓ | gemergt + gepusht 18.12. |
| 3 | K5 00 Grundlagen + 04 Rechnen (nur Regel „nicht abwechselnd“) | `w3-k5-*` | ✓ | – | – | gemergt + gepusht 18.12. |
| 4 | K6 01 Teiler, 02 Ganze Zahlen, 03 Quader, 06 Winkel/Symmetrie | `w4-k6-*` | ✓ | ✓ | ✓ | lokal gemergt, NICHT gepusht (18.12.) |
| 5 | K6 Rest: 00 Grundlagen, 07 Multiplizieren, 08 Daten, 09 Zahlenfolgen, 10 Abbildungen | `w5-k6-*` | ✓ | ✓ (Stichprobe ab Multiplizieren) | ✓ (A + wichtige B) | gemergt 18.12., nativ 0 Fehler (61 Seiten, 896 Aufgaben), 5 Tests 100 % |
| 6a | K7 01 Zuordnungen, 02 Prozente, 03 Winkel/Dreiecke | `w6-k7-*` | ✓ | ✓ (Stichprobe) | ✓ (A + wichtige B) | gemergt 18.12., nativ 0 Fehler (K7: 18 Seiten, 187 Aufgaben); Befunde `berichte/w6/` |
| 6b | K7 00 Grundlagen, 04 Rationale Zahlen, 05 Terme, 06 Gleichungen, 07 Wahrscheinlichkeit | `w6-k7-*` | ✓ | ✓ (Stichprobe) | ✓ (A + wichtige B) | gemergt 18.12., nativ 0 Fehler (K7 gesamt: 39 Seiten, 452 Aufgaben, 7328 Varianten); Befunde `berichte/w6/` |
| 7+ | Klasse 8, … | | | | | |

**Pause 17.12. (Noah):** Uncommittet in main: Feedback ohne Anthropic-Vorauswahl (`ai-feedback.js`, `_quarto.yml`),
kein coi-Neuladen + Python-Vorladen (`lernpfad.js`, `math-exercise.js` warmup) – Vorladen-Fix (requestIdleCallback-Argument)
noch nicht gemessen; ohne Vorladen erste Prüfung ~2 s, mit fertigem Vorladen ~70 ms. `_quarto.yml` enthält auch die neue
Seitenleiste (Daten/Zahlen). Danach: messen, committen, pushen; Größen/Geometrie fertigstellen und mergen; Welle 2.

## START HIER nach /clear (Agenten-Aktion fortsetzen)

**Token sparen (Entscheidung Noah 17.12.):** Leitung auf Sonnet, Berichte NICHT durch den Kontext der Leitung schleusen.
- Autor: Sonnet, Rolle `tools/agenten/autor.md`. Prüfer: **Sonnet** (Test; bei schwachen Befunden für kritische
  Themenfelder Opus), Rolle `pruefer.md` → schreibt `BEFUNDE-<präfix>.md` in den worktree, antwortet nur kurz.
  Nachbesserung: **frischer** Sonnet-Agent mit `nachbesserung.md` (nicht den alten Autor fortsetzen).
- Aufträge an Agenten kurz halten: Rolle + Themenfeld + worktree + Branch + Präfix + Port + 3–5 Zeilen Besonderheiten.
- Leitung liest keine langen Ausgaben (immer grep/tail), merged, `scripts/sidebar.py`, nativ prüfen, push.

**Nächste Schritte in dieser Reihenfolge:**
1. Uncommittete Änderungen in main (siehe „Pause 17.12.“ oben) prüfen: `quarto render klasse-5/04-rechnen/02-schriftlich-multiplizieren.qmd`,
   Server 8771, `WAIT=8000 node tools/headless-check.mjs <url> tools/erste-pruefung-messen.js` (Skript misst erste Prüfung;
   Ziel: ohne Hängen, deutlich < 2 s; `?nowarm` zum Vergleich; `window.__lpVorladen` sollte „fertig“ sein).
   Feedback-Meldung ohne Einrichtung kurz im Browser ansehen. Dann alles committen + pushen (Daten/Zahlen sind schon gemergt).
2. K5 Geometrie: worktree `scratchpad/wt/k5-geo` hat UNCOMMITTETE, laut Autor grüne Nachbesserung → nativ prüfen,
   committen, mergen. K5 Größen: worktree `wt/k5-groessen` – Nachbesserung kaum begonnen; Befunde des Prüfers stehen
   im Verlauf der alten Sitzung, nicht in einer Datei → **neuen Sonnet-Prüfer** laufen lassen (schreibt BEFUNDE-Datei),
   dann Nachbesserungs-Agent.
3. Welle 2: K5 06 Umfang/Fläche, 07 Dreisatz, 08 Brüche, 09 Körper (je ein worktree `wt/k5-<name>`, Branch `w2-k5-<name>`,
   Ports 8781–8784, Präfixe wie vorhanden: k5-flaeche, k5-dreisatz, k5-bruch, k5-koerper). Danach Welle 3 (K5 00 + 04
   „nicht abwechselnd“), dann Klasse 6 Rest, 7, 8 …


**Stand 18.12.:** Klasse 5 komplett ausgebaut, alles gepusht. Nächster Schritt: Welle 4 = Klasse 6 Rest (9 Themenfelder, je 4 parallel; Prüfer + Nachbesserung wie gehabt).

**Stand 18.12. (Welle 4):** 4 Themenfelder K6 gemergt (Seitenleiste neu, nativ 0 Fehler), NICHT gepusht. Offen: Browser-Sicht auf SVGs (Geodreieck K6 Winkel) nicht angesehen. Nächster Schritt: Welle 5 = K6 Rest (5 Themenfelder). Neue worktrees unter dem Scratchpad der aktuellen Sitzung anlegen.

**Stand 18.12. (Welle 5):** Klasse 6 komplett (alle 11 Themenfelder), gemergt. **Neue Regeln (Noah, 18.12., Tokens sparen):**
höchstens 60 Aufgaben je Themenfeld (ab Klasse 7), Prüfer nur Stichprobe (2–3 Lektionen + Test), Nachbesserung nur A + wichtige B
(kein C), höchstens 3 Agenten parallel, Browser-Stichprobe bleibt. Rollen: `tools/agenten/*.md` (Abschnitt „Umfang“).
Nächster Schritt: Welle 6 = Klasse 7 (Themenfelder laut PLANUNG §3, je ≤ 60 Aufgaben). Berichte: `berichte/w5/`.

## Offene Punkte aus Welle 5 (nicht erledigt, nur notiert)

- K6 Grundlagen: C `zahlen-5/6/7` zusammenfassen, `zahlen-16`, Eingangstest ohne `zeit:`; Seiten 01/02 nur nativ geprüft.
- K6 Daten: in 01 §2 und 03 §1 fehlt eine echte ★★★; B12 („Anteil gleich 1“); Browserlauf nach dem Streichen nicht wiederholt.
- K6 Abbildungen: keine Gitterbild-Ablese-Aufgabe zum Drehen (neues SVG nötig); Drehbogen-Label und ViewBox des Sechsecks.
- K6 Multiplizieren / Zahlenfolgen: nur Stichprobe geprüft (Multiplizieren: 01, 02 teils ungeprüft); C-Befunde in `berichte/w5/`.
- Aufgabenzahlen über 60 (Altbestand): Multiplizieren 94, Grundlagen 86, Zahlenfolgen 76, Abbildungen 63.
- Alle SVGs der Welle 5 nur im Code geprüft, nicht im Browser angesehen (auch 400 px).

## Offene Punkte zum späteren Überarbeiten (gesammelt 18.12., nach Welle 4)

Nach Abschluss aller Wellen (oder wenn Zeit ist) abarbeiten. Je Punkt: Ort – Problem.

**Technisch / Prüfung**
- K6 Winkel: SVGs (Geodreieck, Figuren mit Achsen, Koordinatengitter) wurden von keinem Agenten im Browser angesehen, nur Code gelesen → einmal im Browser (auch Handy 400 px) anschauen.
- K6 Winkel 01/02: Browser-Stichprobe der Autoren war unvollständig (Sperre); Nachbesserung lief grün, Darstellung trotzdem nur Stichprobe.
- K6 Teiler 01/02: Autor wertete Browser-Lauf nicht aus; Nachbesserung lief grün (Lektionen 0 Fehler).
- Grafiken sind überall feste SVGs, kein JSXGraph: Schrägbilder (K6 Quader) und Koordinatensystem „Punkte eintragen“ (K6 Ganze Zahlen) wären interaktiv besser (Plotter-Baustein?).
- SVG-Generatoren liegen nur im Scratchpad (`gen/`, `k6q/svgs.py`), nicht im Repo → bei Änderungen an den Bildern gehen sie verloren; ggf. nach `scripts/` übernehmen.

**Inhalt (von Nachbesserung bewusst nicht erledigt, nur C)**
- K6 Ganze Zahlen: `vgl-1` a) und d) liefern immer „<“; `vgl-2` nur 3 Anordnungen (o = 1..3); Parkhaus-Kontext in `zust-9` und `bet-2` doppelt.
- K6 Teiler: `gk-4`/`gk-13` fast gleichartig; die vier „wann wieder gleichzeitig“-Aufgaben nur teilweise variiert; Label-Reihenfolge in 01 (kosmetisch).
- K6 Winkel: Labels `art`/`berech`/`dreh` nicht umbenannt; Hinweis zu Modul 10 (Spiegeln an Koordinatenachsen) fehlt; Anmerkung zu `benennen-1/-2`. „Winkel zeichnen“ nur als Satz im Index (auf Papier mit Geodreieck), keine Aufgabe.
- K6 Quader: überschneidet sich teils mit K5 `09-koerper` (Netze, Oberfläche, Aquarium) – nach Nachbesserung nur teilweise vertieft; Test-Aufgabe 8 (Treppe als Ergänzung) optional nicht gemacht; Hinweis „Wiederholung aus Klasse 5“ im Index fehlt.
- Buchstaben-Aufgaben (Achsensymmetrie) sind schriftabhängig („Druckbuchstaben ohne Verzierung“).
- K6 Ganze Zahlen: Addieren/Subtrahieren negativer Zahlen bewusst weggelassen (laut Autor/Prüfer K7 „Rationale Zahlen“) – bei Bedarf als Vorgriff ergänzen.
- Potenzschreibweise `2^3` ist erst in K6 Teiler (Merke) eingeführt, K5 kennt sie nicht → ggf. in K5 ergänzen oder PLANUNG anpassen (Vermerk steht in PLANUNG.md Z. 78).

**Prozess**
- Browserläufe warten auf die rechnerweite Sperre (je ~30 min); 4 Agenten parallel ist zu viel Wartezeit → native Prüfung genügt, Browser nur 1× am Ende je Welle zentral.
- Befundlisten der Prüfer: `berichte/w4/BEFUNDE-*.md`.

**Stand 18.12. (Welle 6a):** K7 Zuordnungen/Prozente/Winkel-Dreiecke fertig und gemergt, Seitenleiste neu. Nächster Schritt: Welle 6b = restliche 5 K7-Themenfelder (Reihenfolge: 04 Rationale Zahlen, 05 Terme, 06 Gleichungen; dann 00 Grundlagen, 07 Wahrscheinlichkeit). Offen: Browser-Stichprobe nach Nachbesserung (Plotter-/SVG-Darstellung K7 Zuordnungen, Winkel) nicht gefahren; C-Befunde in `berichte/w6/`.

**Stand 18.12. (Welle 6 komplett):** Klasse 7 mit allen 8 Themenfeldern ausgebaut, gemergt, Seitenleiste neu, nativ 0 Fehler. Nächster Schritt: Welle 7 = Klasse 8 (Themenfelder laut PLANUNG §3, je ≤ 60 Aufgaben, ≤ 3 Agenten parallel). Berichte: `berichte/w6/`.
**Offene Punkte aus Welle 6 (nicht erledigt):**
- Checker kann das Abtippen der Angabe bei Termumformungen nicht verhindern (SymPy rechnet `4*(x+7)` beim Parsen zu `4*x+28` um); es fehlt eine Prüfung auf den Roh-Eingabetext (z. B. „keine Klammern“). Nicht behoben in K7 Terme `02-vereinfachen` ver-4/6/7/8; bei `field-labels` stimmen die Anzahlen dort teils nicht mehr.
- Prozentzeichen im Antwortfeld ergibt „error“ (Checker, K7 Wahrscheinlichkeit).
- Browser-Stichprobe nach den Nachbesserungen nicht gefahren (K7 Zuordnungen, Winkel, Rationale Zahlen, Terme, Gleichungen, Wahrscheinlichkeit, Grundlagen); SVGs/Plotter nicht im Browser/400 px angesehen; headless-check wartete einmal >10 min auf die Sperre.
- K7 Rationale Zahlen: Limit 60 erreicht, dünne Päckchen-/Sachaufgaben-Teile in 02/03, ungleichnamige/gemischte Brüche fehlen; `rechnen-1/-2` inhaltlich neu (Fortschritt dort zählt nicht mehr). K7 Gleichungen: `umf-3` → `kla-3` umbenannt.
- C-Befunde je Themenfeld in `berichte/w6/BEFUNDE-k7-*.md`.

**Stand 18.12. (nach Welle 6, Checker + Lücken):** Checker angepasst (`form: expanded|simplified` prüft den eingetippten Text, Prozentzeichen in Antworten gehen; siehe CLAUDE.md „Antwortformen und Prozentzeichen“, `tools/checker-patch/`). Aufgabenlimit gelockert (kein Stoff darf wegen 60 ausfallen). Ergänzt: K7 Rationale Zahlen (82 Aufgaben: Brüche/gemischte Zahlen, Potenzen, Test), K7 Terme (87: Abtipp-Falle geschlossen, negative Koeffizienten, 2 Variablen, 3. binomische Formel rückwärts), K6/K5-Lücken (Drehen-Gitterbild, Winkel zeichnen, Daten ★★★, Quader-Test 10, K5 Potenzen). Nativ gesamt: 216 Seiten, 2572 Aufgaben, 0 Fehler.
Noch offen: neue SVGs (K6 Winkel/Abbildungen, K7 Rationale Zahlen, Winkel) nicht im Browser/400 px angesehen; Browser-Stichprobe nach den Ergänzungen nur teilweise; test-5a/kla-6/bin-25c in K7 Terme halb vorgegeben (`factored` lehnt Zahlenfaktor ab); die Wirkung des Prozentzeichens im Browser nur per Python-Test geprüft; Checker-Änderung noch nicht in `python/_extensions` übernommen. Nächster Schritt: Welle 7 = Klasse 8.

**Stand 18.12. (Welle 7 komplett):** Klasse 8 mit allen 7 Themenfeldern ausgebaut (Autor, Prüfer, Nachbesserung, gemergt), Seitenleiste neu, nativ 245 Seiten / 3020 Aufgaben / 0 Fehler. Berichte: `berichte/w7/`. Browser-Stichprobe nach den Nachbesserungen nur teilweise (Mehrstufig, Zinsen, Bruchterme, Grundlagen, Geometrie, LGS ohne Browserlauf nach Nachbesserung). C-Befunde offen. Nächster Schritt: Welle 8 = Klasse 9 (PLANUNG §3).

**Stand 19.12. (Welle 8a):** Klasse 9 Pythagoras (73 Aufgaben), Wurzeln (81), Kreis (65) ausgebaut (Autor, Prüfer, Nachbesserung), gemergt, Seitenleiste neu, nativ K9: 20 Seiten / 253 Aufgaben / 0 Fehler. Berichte: `berichte/w8/`. Nächster Schritt: Welle 8b = K9 04 Quadratische Funktionen, 05 Quadratische Gleichungen, 06 Prisma/Zylinder; danach 07 Potenzen, 08 Ähnlichkeit, 09 Statistik, 00 Grundlagen (≤ 3 Agenten parallel; neue worktrees anlegen, die alten `k9-*` sind fertig).
Offen (nicht erledigt): Browser-Stichprobe nach Nachbesserung bei Pythagoras nicht gefahren; SVGs (Pythagoras, Kreis) nicht im Browser/400 px gesehen; Wurzeln §5 „Päckchen“ nur 2 Aufgaben (Erklärung statt Aufgaben), Auswahlfeld für feste Wortlisten (statt 1/0-Codes) als Idee; C-Befunde in `berichte/w8/`.

**Stand 19.12. (Welle 8b):** K9 04 Quadratische Funktionen (114 Aufgaben), 05 Quadratische Gleichungen (102), 06 Prisma/Zylinder/Pyramide (77) ausgebaut, geprüft, nachgebessert, gemergt, Seitenleiste neu; nativ K9 gesamt: 36 Seiten / 515 Aufgaben / 0 Fehler. Berichte: `berichte/w8/`. Auf Wunsch von Noah: Lösungswege ohne pq-/Mitternachtsformel (Wurzelziehen, Ausklammern/Nullprodukt, Vieta, binomische Formeln, quadratische Ergänzung, grafisch) sind ausführlich erklärt und geübt (04 Nullstellen, 05 komplett, „Welcher Weg?“).
Nächster Schritt: Welle 8c = K9 07 Potenzen, 08 Ähnlichkeit, 09 Statistik; danach 00 Grundlagen (+ Eingangstest). Neue worktrees anlegen (`git worktree add <Pfad> -b w8-k9-<name>`).
Offen: Browser-Sicht auf die K9-SVGs nur teilweise; grafisches Lösen steht in 05 nach der pq-Formel (Noah entscheiden lassen, ob davor); „kleinere Lösung zuerst“ statt „Reihenfolge egal“ (Checker kennt keine Menge-Antwort – evtl. Checker erweitern); Wegwahl-Mischaufgaben in 04 §5 statisch; Umbenennung in 05 (alte Pfade `01-pq-formel` weg → Fortschritt unter altem Pfad weg, Label-Fortschritt bleibt); C-Befunde in `berichte/w8/`.

**Stand 19.12. (Welle 8c):** K9 07 Potenzen (81 Aufgaben), 08 Ähnlichkeit (69), 09 Statistik kritisch lesen (78) ausgebaut, geprüft, nachgebessert, gemergt, Seitenleiste neu; nativ K9 gesamt: 46 Seiten / 728 Aufgaben / 0 Fehler. Berichte: `berichte/w8/`.
Nächster Schritt: **K9 00 Grundlagen** (Lineare Funktionen · Gleichungen & LGS · Flächen · Binomische Formeln; mit Eingangstest `00-eingangstest.qmd`, `thema:` Pflicht) – danach ist Klasse 9 komplett; dann Welle 9 = Klasse 10 (PLANUNG §3).
Offen: Browser-Stichproben nach Nachbesserung nur teilweise (SVGs K9 überwiegend nur bei 400 px im Screenshot); **Lehrplan-Entscheidung Noah:** negative Streckfaktoren (K9 08 Streckung) stehen als „Erweiterung, freiwillig“ – streichen, falls nicht im KLP Kl. 9; Statistik-Test ohne Zeitachse/Piktogramm/Simpson; Termfeld-Checker `form: simplified` lässt `x^7/x^3` durch (Division → Exponentenfeld); `scripts/im_bild_b.py` patcht noch den alten Pfad `01-strahlensatz.qmd` (jetzt 03); Hook-Umgehung eines Agenten (Python `os.remove` statt `rm`) einmalig vorgekommen, Regel steht jetzt in den Aufträgen; C-Befunde in `berichte/w8/`.

**Stand 19.12. (Welle 8 komplett):** Klasse 9 mit allen 10 Themenfeldern ausgebaut (Grundlagen inkl. Eingangstest: 68 Aufgaben), gemergt, Seitenleiste neu; nativ gesamt: 272 Seiten / 3692 Aufgaben / 0 Fehler. Berichte: `berichte/w8/`.
Nächster Schritt: **Welle 9 = Klasse 10** (PLANUNG §3: 00 Grundlagen, 01 Kegel/Kugel, 02 Exponentialfunktionen, 03 Trigonometrie, 04 Kosinussatz, 05 Bedingte Wahrscheinlichkeit, 06 Sinusfunktionen, 07 Modellieren). Je ≤ 3 Agenten parallel; Rollen `tools/agenten/*.md`; im Auftrag steht, dass Schutz-Hooks nicht umgangen werden dürfen.
Offen (K9): Browser-Stichprobe K9 03-flaechen-quadrate nicht gefahren; Eingangstest `thema:` für negative Zahlen/Brüche/Dreisatz zeigt auf K7 (K8 hat keine passende Seite); Lehrplan-Entscheidung negative Streckfaktoren (siehe oben); C-Befunde in `berichte/w8/`.

**Stand 22.12. (Welle 9 komplett + Welle 10 begonnen):** Klasse 10 vollständig ausgebaut (nativ gesamt 311 Seiten / 4343 Aufgaben / 0 Fehler, alle 8 Tests im Browser 100 %). Klasse 11: 01 Vektoren, 02 Funktionen, 03 Transformationen, 04 Ableitung, 06 Geraden fertig und gemergt. Offen: 00 Grundlagen, 05 Kurvendiskussion, dann Klasse 12/13. Browser-Stichprobe für K11 und die K10-Lektionsseiten (SVGs/Plotter, 400 px) noch nicht gefahren.
**Noah, 22.12.:** Bei etwa 80 % des 5-Stunden-Kontingents aufhören (Stand erfragen, Claude sieht ihn nicht).
**Idee Noah, 22.12. (vor 05 Kurvendiskussion und Klasse 12/13 klären):** Oberstufe soll Verfahren/algorithmisches Denken üben. Vorbild (nur Ideen): `H:\WHb Kallweit\Git-projekte\tutorials\Kurvendiskussion`. Vorschlag von Claude, noch NICHT bestätigt: Umschalter „Lösungsweg“ Hand/Taschenrechner/Python (Kapitelanfang, Einstellungen, ⋯ je Aufgabe); Aufgabentypen Schritte ordnen/Fehler finden/begründen/Ausgabe deuten; Werkzeug-Aufgaben (z. B. kumulierte Binomialverteilung) immer; „Verfahren programmieren“ als freiwilliger Abschnitt; Pilot = K11 Kurvendiskussion. Offene Fragen: Taschenrechnermodell? Python freiwillig oder Pflicht? Passt der Pilot?

**Stand 22.12. (Klasse 11 komplett, Pilot Lösungsweg):** Klasse 5–11 ausgebaut (nativ 325 Seiten / 4549 Aufgaben / 0 Fehler). Neu: Lösungsweg-Umschalter Hand/Taschenrechner/Python (siehe CLAUDE.md; alle Rechner-Befehle nur in `taschenrechner.yml`, vorläufig TI-Nspire CX II-T CAS, Menüwege „unsicher“). Pilot = `klasse-11/05-kurvendiskussion`.
**Entscheidungen Noah, 22.12.:** Python freiwillig, Stil py-exercise/pyodide-interaktiv wählbar, Vorladen nur wenn dauerhaft gewählt. Oberstufe: Verfahren verstehen statt stupide rechnen; praktische Erklärungen am Thema, Suchalgorithmen (Bisektion, Gradient Descent) wo passend; das Vorbild-Tutorial nicht komplett einbauen. Bei etwa 80 % Kontingent aufhören (zuletzt genannt: 30 %, Stand erfragen).
**Nächstes:** Noah probiert den Pilot aus → dann Klasse 12/13 nach dem Muster, fertige K11-Themen nachrüsten.
**Offen:** (1) Abtippen der Angabe zählt bei Potenzaufgaben teils als richtig (in K11 Grundlagen behoben; ältere Themen, v. a. K9/K10 Potenzen, prüfen – möglichst per Checker-Option statt je Aufgabe). (2) K11 ohne vollständigen Browser-/400-px-Sichtlauf. (3) C-Befunde in `berichte/w10/`.

**Stand 22.12. (Welle 11 läuft):** K12 gemergt: 00, 01, 02, 03, 04, 05. In Arbeit: 06 Ebenen, 07 Abstände, 08 Wahrscheinlichkeit (Branches `w11-k12-*`, worktrees: `git worktree list`; halbfertige dort weiterführen). Danach K13 (00–08 und Abitur-Seiten prüfen), nach AUSBAU-MUSTER §9. Noah (63 %): **durchziehen bis alles fertig ist**, die 80-%-Grenze gilt nicht mehr.
Ablauf je Thema: Autor → Prüfer (Sonnet, sparsam) → Nachbesserung → merge, `scripts/sidebar.py`; am Ende Gesamt-Render + `tools/native-pruefen.py` + Push.
Noch offen neben K13: K11 (außer 05) um Lösungswege nachrüsten (mit Noah klären); `nachschlagen.qmd` hat keine Einträge zu Stammfunktion/Integral; Abtipp-Falle in älteren Potenz-Themen; Browser-/400-px-Sichtlauf K11–K13; CAS-Befehle mit „unsicher“ am Gerät prüfen.

Stand 23.12.

- Klasse 5 bis 13 komplett, inklusive GK- und LK-Probeklausuren. K11 bis K13 haben die Lösungswege
  Hand/Taschenrechner/Python. Abtipp-Falle zentral im Checker behoben (`tools/checker-patch/bauen.py`,
  Prüfung in `tools/native-pruefen.py`). Alle Seiten im Browser bei 400 px geprüft.
- Offen (nur noch Kleinigkeiten): "unsicher"-Befehle am Taschenrechner am Gerät prüfen;
  bei 400 px ist der Seitenname oben links oft zu "📐 .." gekürzt.

## Gestaltungsrunde (23.12.2026, Freigabe Noah: alle Vorschläge)

Erledigt: Impressum/Datenschutz, Startseite mit Klassen-Kacheln und Kostprobe, Farbe je Inhaltsfeld, eine Karte je Aufgabe,
Etappen, Optik nach Alter, Erfolge entschlackt, dunkles Theme, Handy-Fehler, Rechenbeispiele K5 wachsen mit den Schritten.
Details: `CLAUDE.md`, Abschnitt „Gestaltung“.

**Offen: Bilder in Wellen.** Pilot `klasse-12/04-integral` (8 Bilder) fertig. Rund 195 weitere Lektionen haben laut Textsuche
weder Bild noch Plotter. Erst Noahs Urteil zum Pilot, dann zuerst Geometrie, Funktionen und Analysis.

### Übergabe (falls die Sitzung abbricht) – hier weitermachen

Alles liegt auf dem Branch **`gestaltung-2`** (lokal, **nicht** gemergt, **nicht** gepusht; live ist noch der alte Stand).
Den Branch `gestaltung` **nicht** mergen: Er enthält versehentlich Render-Zwischendateien (nie `git add -A`, während
`quarto render` läuft).
Vor dem Mergen fehlt noch:

1. `quarto render` (ganze Seite) ohne Fehler, danach `python tools/native-pruefen.py` = 0 Fehler.
2. Server: `python -m http.server 8771 -d _site`, dann `WAIT=7000 node tools/headless-check.mjs <url> <skript>`:
   - `tools/bedienung-pruefen.js` auf `klasse-5/04-rechnen/02-schriftlich-multiplizieren.html` (Etappen, Aufgabe, Dunkelschalter)
   - `tools/loesungen-pruefen.js` auf `klasse-12/04-integral/02-flaechen.html`, `tools/test-pruefen.js` auf einem Test (100 %)
3. Sichtprüfung nach dem Feinschliff: dunkles Theme (Kasten „Überleg zuerst selbst“, Test-Hinweis, Rechenblöcke lesbar?),
   Kopfzeile bei 390 px, Startseite, Fußzeile (Datenschutz/Impressum nicht vom Nachschlagen-Knopf verdeckt).
4. Mergen nach `main`, pushen, dann diesen Abschnitt löschen.
