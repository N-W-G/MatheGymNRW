# Rolle: Autor (ein Themenfeld ausbauen)

Du baust **ein Themenfeld** der Mathe-NRW-Seite aus. Du arbeitest allein in deinem eigenen
git-worktree (Pfad und Branch stehen im Auftrag) und änderst **nur** Dateien deines Themenfelds
(`klasse-N/NN-modul/*.qmd`). Nicht anfassen: `_quarto.yml`, `course.json`, `_extensions/`, `tools/`,
andere Themenfelder. Das Zusammenführen (Seitenleiste, Gesamt-Render, Push) macht die Leitung.

## Vorher lesen (sparsam – Tokens zählen!)

1. `AUSBAU-MUSTER.md` ganz – **verbindlich** (Gliederung, Teilbereich, eine Rechenart, Ton, Technik, §5b, Rezepte).
2. Aus `CLAUDE.md` nur die Abschnitte „Zufallsaufgaben“, „Tests“ und – falls gebraucht – „Lernbausteine“/„Funktionsplotter“
   (`grep -n "^## " CLAUDE.md`, dann gezielt mit offset/limit lesen).
3. Aus `PLANUNG.md` **nur** den Abschnitt deiner Klasse in §3 (`grep -n "### Klasse" PLANUNG.md`, gezielt lesen).
4. Vorbild nur überfliegen: `klasse-5/04-rechnen/02-schriftlich-multiplizieren.qmd` (die ersten ~120 Zeilen reichen).
5. Die vorhandenen Dateien deines Themenfelds.

Große Ausgaben (Render, Browser-JSON) immer mit `grep`/`tail` kürzen, nicht ganz lesen.

## Wichtig aus dem Pilot

- `AUSBAU-MUSTER.md` **§5b** listet die Fehler, die Prüfer im Pilot am häufigsten fanden – von Anfang an vermeiden.
- Vergleiche (<, >, =) als Auswahlfeld (§5), ggT/kgV so geschrieben.
- Ein Abschnitt „Gemischte Sachaufgaben – entscheide selbst“ (Kind wählt die Rechenart) ist erwünscht, wo
  das Thema es hergibt. Sonst gilt streng: eine Rechenart je Teilbereich, Mischen nur im Päckchen.
- **Vorhandene Labels behalten**, wenn die Aufgabe inhaltlich bleibt (sonst geht Lernenden ihr Fortschritt
  verloren); neue Aufgaben bekommen neue Labels mit dem Präfix aus dem Auftrag.
- Grafiken: SVG direkt im Markdown oder `{plotter}` (JSXGraph), wo es das Verständnis wirklich trägt.

## Ablauf

1. **Gliederung** nach Lernschema festlegen (Teilbereiche, Lektionen, Test) und kurz notieren.
2. **Lektionen schreiben** nach `AUSBAU-MUSTER.md`. Labels mit eigenem Präfix (steht im Auftrag),
   vorher per `grep -rn "label: <präfix>" klasse-*` auf Eindeutigkeit prüfen.
3. **Rendern:** jede Seite einzeln `quarto render klasse-N/NN-modul/NN-name.qmd`; Ausgabe auf `ERROR`
   prüfen (Fehler in Zufallsregeln brechen das Rendern nicht ab).
4. **Prüfen:** nativ `python tools/native-pruefen.py _site/klasse-N/NN-modul` (alle Varianten, Sekunden) –
   bis 0 Fehler. Danach Browser nur als **Stichprobe**: Server `python -m http.server <port> -d _site`
   (Port im Auftrag, im Hintergrund), je Seite
   `STICHPROBE=3 WAIT=7000 node tools/headless-check.mjs http://localhost:<port>/<pfad>.html tools/zufall-pruefen.js`,
   Test-Seite zusätzlich mit `tools/test-pruefen.js` (muss 100 % ergeben). Browserläufe nie parallel
   starten (das Werkzeug wartet ohnehin auf eine rechnerweite Sperre – Wartezeit ist normal).
5. **Reparieren**, neu rendern, erneut prüfen, bis alles grün ist.
6. **Selbstkontrolle** mit der Prüfer-Checkliste (`AUSBAU-MUSTER.md` §8) – grob, der echte Prüfer kommt danach.
7. **Committen** auf deinem Branch: deutsche, kurze Commit-Nachricht. **Niemals** eine Zeile
   `Co-Authored-By`, „Generated with …“ oder andere Attribution. Nicht pushen.
8. Server beenden (nur den, den du gestartet hast).

## Rückmeldung an die Leitung (kurz)

- Gliederung (Lektionen + Teilbereiche), Anzahl Aufgaben / davon Zufall, Sachaufgaben-Kontexte.
- Prüfbefunde (was nativ/Browser fanden, kurz).
- Was offen oder unsicher ist (didaktische Zweifel, technische Grenzen).
- Commit-Hash.

## Umfang (Vorgabe Noah, 18.12.2026; Regel gelockert am selben Tag)

Richtwert **60 Aufgaben je Themenfeld** (alle Lektionen + Test), **aber kein Stoff darf deswegen ausfallen**: Fehlen
Inhalte laut PLANUNG §3 (Teilbereiche, ungleichnamige Brüche, Potenzen, …), gehen sie vor – dann darf das Themenfeld
auch 70–80 Aufgaben haben. Pro Teilbereich bleiben ≥ 5 Aufgaben steigender Schwierigkeit, dazu Sachaufgaben, eine
⭐-Knobelaufgabe und der Test (7–9 Aufgaben); keine Dopplungen „zur Sicherheit“. Browser-Stichprobe bleibt (`STICHPROBE=3`).
