# Mathe NRW – Lern-Webseite (Repo MatheGymNRW)

Quarto-**Website** (GitHub Pages) zum Mathe-Üben für das Gymnasium NRW (G9), Klasse 5–13, auf Deutsch.
**Planung, Inhaltsplan und Stand: `PLANUNG.md` – vor jeder Arbeitssitzung lesen und den Stand dort pflegen.**
**Nächste Schritte / Übergabe: `NAECHSTE-SCHRITTE.md` – zuerst lesen** (dort steht, womit die nächste Sitzung beginnt).

## Aufbau

| Pfad | Inhalt |
|---|---|
| `index.qmd` | Startseite = Klassenwahl (`#lp-tracks`). Logo/Klicks innerhalb der Seite landen immer hier; nur beim Betreten der Website (neue Sitzung, kein interner Referrer) Sprung zur Startseite aus ☰ → „Startseite“ (`auswahl.start` = `overview`/`track`/`last`, `auswahl.last` = zuletzt besuchte Seite) |
| `klasse-N/index.qmd` | Klassen-Übersicht (`#lp-dashboard`); Front-Matter `stufe`, `phase`, `order`, `kurse: true` (Q1/Q2) |
| `klasse-N/NN-modul/index.qmd` | Themenfeld: `title`, `short-title`, `icon`, `description`, `inhaltsfeld`, `grundlagen: true` (Modul 00), `niveau: lk` |
| `klasse-N/NN-modul/NN-lektion.qmd` | Lektion mit `{math-exercise}`-Aufgaben, braucht `engine: markdown` |
| `scripts/build_course.py` | pre-render: `course.json` mit `tracks` (Klassen → Module → Lektionen → Aufgaben, LK-Merker) |
| `scripts/sidebar.py` | schreibt die Seitenleisten in `_quarto.yml` neu – **nach jedem neuen Modul/jeder neuen Lektion ausführen** |
| `_extensions/lernpfad/` | Fortschritt/XP/Erfolge. **Abweichend** von `python/`/`latex/`: Bereiche (`tracks`), Klassenwahl, GK/LK, `.lk-blick`, `.math-exercise-cell`, Option `progress:`. Dateien hier mit LF. Änderungen sind abwärtskompatibel und können zurückportiert werden. |
| `_extensions/ctm-*`, `math-exercise`, … | CTM-Assessment-Paket, kopiert aus `../python/_extensions` (inkl. dortiger lokaler Patches) |
| `feedback.yml` | KI-Policy `mathe-schule` (deutsch, du, kein Chat, Klassenstufe beachten) |

## Wichtige Fakten

- **Aufgaben-Ansicht** (☰ → „Ansicht und Startseite“, `auswahl.ansicht` = `compact` (Standard) / `full`):
  Kompakt = je Aufgabe nur Feld + ✓ + ⋯ (`body.lp-kompakt`, `setupCompact` in `lernpfad.js`); Prüfleiste und
  Hinweis/Lösung hinter ⋯, die Hilfeleiste klappt nach einer falschen Antwort von selbst auf. Tests unverändert.
  Knopf „📌 Anpinnen“ in der ausgeklappten Leiste schaltet direkt auf `full` (und zurück).
- Favicon: `favicon.svg` (π).
- **Vergleichszeichen:** Feld mit Musterantwort `<`, `>` oder `=` wird zum Auswahlmenü (`setupVergleich` in
  `lernpfad.js`, Aufgabe mit `#| mode: string`); das Textfeld bleibt versteckt und wird gefüllt.
- Aufgaben-`label` kursweit eindeutig, Schema `k<Klasse>-<modul>-<lektion>-<n>`, z. B. `k5-daten-strich-1`.
- Auswahl: `localStorage['lernpfad:mathe-nrw:auswahl'] = {track, kurs}`; Fortschritt: `lernpfad:mathe-nrw:v1`.
  XP/Rang/Erfolge seitenweit, Fortschrittsring und „Weitermachen“ je Klasse.
- GK/LK: `niveau: lk` an Modul oder Lektion, oder einzelne Aufgaben in `::: {.lk-blick}` direkt nach der GK-Aufgabe.
  Im GK: Knopf „So sähe das im LK aus“ → Pop-up, lösbar, zählt nicht. Im LK: normal sichtbar, zählt.
- Bausteine in Lektionen: `::: {.merke}`, `::: {.beispiel}`, `::: {.hint}`, `::: {.solution}` (nach der Aufgabe).
- Keine API-Schlüssel ins Projekt; Lernende tragen ihren eigenen im Zahnrad ein.
- Headless-Test: `python -m http.server 8771 -d _site`, dann
  `WAIT=7000 node tools/headless-check.mjs <url> <skript.js> [bild.png] [breite]` (der coi-Service-Worker lädt die Seite einmal neu).

## Bedienhilfen für Lernende (Schülersicht-Runde, 23.12.2026)

- `lernpfad.js`: „x=…“ wird vor dem Prüfen abgeschnitten; **Fehlerdiagnose** (`fehlerArt`) nach falscher Antwort;
  Eingabe-Hilfe nach Klassenstufe (`AB_KLASSE`); ja/nein-Antworten als Auswahlfeld.
- Klassenübersicht: **Lernplan** (`lernplan()`): aktuelles Thema (`auswahl.thema[klasse]`), „Arbeit vorbereiten“,
  „Meine Fehler“. Die laufende Übung liegt in `sessionStorage['lernpfad:mathe-nrw:uebung']` (steht in `datenschutz.qmd`).
- `zufall.lua` lässt Vorfaktor 1/−1 vor Variablen weg. Bruch-Vorfaktoren mit `bedingung: ggT(p, q) == 1` kürzen.
- Hinweise nicht mit Buchstaben als Platzhalter für Zahlen der Aufgabe schreiben, sondern in Worten.
- `ctm-libs/locales/*.js` sind lokal auf „du“ umgestellt (bei Paket-Updates erneut machen).
- Offene Liste dazu: `berichte/schuelersicht-23-12.md`.
- **Startseiten-Quiz** (`index.qmd`): sieben Stufen (`STUFEN`, je Art `[Thema, Pfad, Erzeuger]`), Niveau 0–7 passt sich an (richtig beim ersten
  Versuch +⅓, ab 5er-Serie +½, falsch −½), Aufgaben zufällig um das Niveau (spätestens jede fünfte 1–2 Stufen
  leichter, zählt halb; Vektoren/Potenzen per MathJax, lazy); keine XP. Stand in `state.quiz` über `window.LpQuiz`, Erfolge `quiz-serie`/`quiz-stufe`.

## Gestaltung (Stand 23.12.2026)

- **Hell = Bootswatch „Morph“, ausdrücklicher Wunsch von Noah: nicht ersetzen.** `theme/hell.scss` (Morph-Farben),
  `theme/dunkel.scss` (eigenes Nachtblau), Gemeinsames in `theme/custom.scss`. Farben immer als `--lp-*`-Variable in
  **beiden** Dateien. Erweiterungs-CSS lädt nach dem Theme: Überschreibungen brauchen `body` davor.
- Schriften Inter und JetBrains Mono liegen in `theme/schrift/` (wie bei Python/LaTeX). **Keine Google Fonts** (`$web-font-path: false`), sonst stimmt `datenschutz.qmd`
  nicht mehr. Neue externe Dienste oder Speicher-Einträge immer dort nachtragen.
- Farbe je Inhaltsfeld: `data-feld` aus `inhaltsfeld:` (`feldVon` in `lernpfad.js`), Farben `--f-<feld>`/`--f-<feld>-bg`.
- Aufgabenkarte `.lp-aufgabe`: `setupKarten` fasst `**Aufgabe N** ★`, Text, Zelle und Hilfen zusammen. Der Absatz muss mit
  dem fetten „Aufgabe“ beginnen, sonst bleibt die Zelle eine einfache Karte.
- Etappen: `##`-Abschnitte mit Aufgaben sind zuklappbar (`setupEtappen`), offen ist die erste unfertige. Prüfskripte rufen
  vorher `window.lpEtappenAuf()` auf.
- Optik nach Alter: `body.lp-stufe-unten` (5–6, Figur „Geo“), `-mitte` (7–10), `-oben` (11–13).
- Bilder: `::: {.lp-bild}` mit SVG (`role="img"`, `aria-label`) und einem Satz darunter. Vorbild `scripts/k12_integral_svgs.py`;
  Generatoren `scripts/geo_svgs.py`, `geo2_svgs.py`, `welle_*.py`
  (Einsetzen über `scripts/bilder.py`, dort auch `plot()` für Plotter statt fester Zeichnung). Ein Bild darf kein Ergebnis aus „Vorgemacht“ vorwegnehmen.
- Muss ein Bild **abgelesen** werden, steht es in der Aufgabenkarte selbst (nicht weiter oben, kein „oben“ im Text);
  Folgeaufgaben zum selben Bild bekommen den Aufklapper „Bild noch einmal zeigen“ (`scripts/bild_zur_aufgabe.py`).
- „Vorgemacht“: Das Ergebnis darf nie vor dem ersten Schritt stehen; Rechnungen wachsen mit den Schritten.
- Impressum ohne Namen (wie bei Sophia), Kontakt `lernwebseiten@gmx.de`.

## LK-Blick (`::: {.lk-blick}`)

Der Block steht im GK in einem Pop-up, also **ohne** den umgebenden Text: Er muss die **vollständige**
Aufgabenstellung enthalten (Kontext, alle Angaben, Frage), danach optional ein Satz „Unterschied zum GK: …“.

## Tests (Klassenarbeit / Eingangstest)

- Eigene Lektion, z. B. `klasse-5/04-rechnen/06-test.qmd` (letzte Seite des Themenfelds) bzw.
  `klasse-N/00-grundlagen/00-eingangstest.qmd` (erste Seite der Grundlagen).
- Front-Matter `test: klassenarbeit` oder `test: eingang`, dazu `engine: markdown`.
- Alle Aufgaben in `::: {.lp-test}`; große Blöcke mit mehreren Feldern, Punkte = Anzahl Felder.
  Nur `.solution` (erscheint nach der Abgabe), keine `.hint`.
- `#| thema: <klasse/modul>` oder `<klasse/modul/lektion>` je Aufgabe – im Eingangstest Pflicht
  (daraus entstehen die Wiederholungs-Tipps; Themen unter 75 % werden empfohlen).
- Optional `zeit: <Minuten>` im Front-Matter: Knopf „Uhr starten“, Restzeit unten rechts, bei Ablauf
  Abgeben ohne Rückfrage oder ohne Limit weiter; die Bearbeitungszeit steht im Ergebnis.
- Noten nach Prozent: 1 ≥ 87, 2 ≥ 73, 3 ≥ 59, 4 ≥ 45, 5 ≥ 18, sonst 6 (änderbar über `lernpfad: grades:`).

## Lernbausteine (`_extensions/lernbausteine`)

Fachunabhängig (soll auch auf die Python-/LaTeX-Seiten), Filter steht in `_quarto.yml` nach `lernpfad`.
Lädt seine Skripte nur auf Seiten, die einen Baustein benutzen.

**Schritt für Schritt** – Lösungsbeispiel zum Aufdecken (Abschnitt „## Vorgemacht“ vor „## Deine Aufgaben“):

````
::: {.schrittweise titel="pq-Formel"}
Löse $x^2 - 4x - 5 = 0$.            ← außerhalb von .schritt: immer sichtbar

::: {.schritt frage="Wie groß sind p und q?"}   ← frage optional: Denkfrage vor dem Aufdecken
$p = -4,\; q = -5$

::: {.warum}                         ← optional: aufklappbare Begründung
…
:::
:::
:::
````

- Ohne `.schritt`-Blöcke wird jeder Absatz nach dem ersten ein Schritt.
- `.schritt`-Blöcke gehen auch direkt in `::: {.solution}` → die Lösung wird schrittweise aufgedeckt.
- Lange Formeln in Schritten auf mehrere Zeilen verteilen (Handy, 400 px).

**Bisher in dieser Klasse** – erster Reiter der Nachschlage-Leiste: sammelt `.merke`/`.beispiel` aus allen
früheren Lektionen der Klasse (Reihenfolge der Seitenleiste, neueste zuerst). Einstellungen `kapitel-inhalt`,
`kapitel-ebenen: 2`, `kapitel-titel` unter `lernbausteine: nachschlagen:`. Merke-Kästen deshalb schmal halten.

**Im Bild** – Abschnitt `## Im Bild` mit Reitern (`panel-tabset`), je Reiter `.bild-erklaerung` mit
`.ib-beispiele > .ib-bsp` (SVG + `.bsp-cap`, immer 3 Beispiele) und `.be-text`. Blättern ‹ › und
„✨ Neues Beispiel (KI)“ (nur wenn `window.AIFeedback` da ist) aus `imbild.js`. SVGs erzeugen die Skripte
`scripts/im_bild_a.py`/`im_bild_b.py` mit `scripts/svgkit.py` (`PYTHONPATH=scripts python scripts/im_bild_a.py .`).
Projekt-Einstellungen `lernbausteine: fach:` (für den KI-Auftrag) und `stufe: klasse-` (Pfad-Präfix).

**Strichliste** – `::: {.strichliste zeilen="Apfel, Banane, Kiwi"}` + `:::` → Tabelle zum Anklicken
(+ / − je Zeile, jeder fünfte Strich quer, „Neu anfangen“, im Browser gespeichert). Zeigt die Anzahl bewusst
nicht an. Immer verwenden, wenn eine Aufgabe „Zähle mit einer Strichliste“ verlangt.

**Nachschlagen** – Knopf „📖 Nachschlagen“ unten links auf jeder Seite, Inhalt aus `nachschlagen.qmd`:
`##` = Reiter (Formelsammlung, Glossar), `###` = Eintrag, `{ab="9"}` = ab Klasse 9 (Filter „Bis Klasse N“
nach Pfad `klasse-N/`). Einträge schmal halten (Leiste ist 460 px breit): eine Formel pro Zeile, keine
breiten Tabellen, keine `\quad`-Ketten im Fließtext. Im Text: `[Hypotenuse]{.begriff}` → Erklärung beim
Antippen (Titel muss exakt einem `###` entsprechen, sonst `ziel="…"`). `hilfsmittel: keine` im Front-Matter
sperrt die Leiste bis zur Abgabe (gesetzt in ZP10 Teil 1 und Abi Teil A).

## Lösungswege (`_extensions/loesungsweg`, Oberstufe)

Aufgabe und Antwortfelder bleiben gleich, nur Erklärung/Musterlösung/Hilfsmittel wechseln:

````
::: {.weg-hand}
$f'(x)=2x$ …
:::
::: {.weg-tr}
{{< tr ableitung "x^2" x >}}
:::
::::: {.weg-python}
:::: {.py-aufgabe}      ← Stil „Aufgaben mit Tests“: {py-exercise}, Tests nach der Zeile ## TESTS ##
::::
:::: {.py-frei}         ← Stil „interaktiv“: {pyodide-python}
::::
:::::
````

- Direkt aufeinanderfolgende Blöcke = eine Gruppe; fehlt der gewählte Weg, wird „Hand“ gezeigt. Geht auch in
  `.solution`, `.hint`, `.schritt`. Nicht innerhalb von `#| loesung` mit `{{< tr >}}` (Shortcode wirkt dort nicht).
- **Taschenrechner:** Modell und Befehle NUR in `taschenrechner.yml`, in Lektionen ausschließlich
  `{{< tr kürzel arg1 … [menue=true] >}}` bzw. `{{< tr modell >}}`. Unbekanntes Kürzel bricht das Rendern ab.
- Python ist freiwillig (kein XP/Ring/Test/course.json). Wahl oben auf der Seite (je Kapitel), dauerhaft unter
  ☰ → „Ansicht und Startseite“, je Aufgabe hinter ⋯. Gesperrt in Tests und bei `hilfsmittel: keine` bis zur Abgabe.
- Python-Editoren laden erst bei gewähltem Python (`window.lpPyGate`; lokale Patches in `py-exercise.js` und
  `qpyodide-document-engine-initialization.js`/`-cell-initialization.js`, bei Updates erhalten).

## Zufallsaufgaben (`_extensions/zufall`, `#| zufall:`)

Eigener Lua-Filter (läuft vor `lernpfad`): würfelt beim Rendern aus einer Regel N Varianten aus
(deterministisch je Label, Millisekunden) und gibt sie als Pool (`#| pool: true`) an math-exercise.
Lernende sehen eine Variante und den Knopf „Neue Zahlen“. Die eingebaute Engine (`#| variables:`)
wird **nicht** benutzt – unter Windows ~2 min Renderzeit pro Aufgabe.

````
```{math-exercise}
#| label: k5-rechnen-div-3
#| field-labels: Ergebnis, Rest
#| varianten: 30                       ← optional (Standard 30)
#| zufall: |
#|   b = 3..9                          ← ganze Zahlen; Dezimal: 0.5..4.5 schritt 0.5
#|   q = 102..199
#|   r = 1..8
#|   n = {12, 15, 20}                  ← Auswahl (auch Texte: {"Lena", "Tom"})
#|   a = b*q + r                       ← abgeleitet (Lua: // ganzzahlig, % Rest, != erlaubt)
#|   bedingung: r < b                  ← sonst neu würfeln; mehrere erlaubt
Berechne ${{a}} : {{b}}$.

Ergebnis: _[{{q}}] Rest _[{{r}}]
#| loesung
${{a}} : {{b}} = {{q}}$ Rest ${{r}}$, denn ${{q}} \cdot {{b}} + {{r}} = {{a}}$.
```
````

- `{{ausdruck}}` formatiert je nach Stelle: in `$…$` Tausender mit `\,`, Komma `{,}`; im Text schmales
  Leerzeichen + Komma; in Antwortfeldern roh. `{{x|2}}` = genau 2 Nachkommastellen (Geld).
  Funktionen: `floor ceil abs min max sqrt round(x,n) ggT kgV`.
- Formeln **ohne Leerzeichen innen**: `${{a}} : {{b}}$`, nicht `$ {{a}} $` (Pandoc erkennt das sonst nicht).
- `#| loesung` → eigene Musterlösung je Variante (wird als `.solution` hinter eventuelle `.hint`-Blöcke
  gesetzt; `zufall.js` blendet die zur gezeigten Variante passende ein). Dann **keine** eigene `.solution`.
- `.hint` gilt für alle Varianten → ohne konkrete Zahlen formulieren.
- Prüfen: `WAIT=7000 node tools/headless-check.mjs <url> tools/zufall-pruefen.js` – geht **alle**
  Varianten jeder Aufgabe durch und prüft, ob die eingeblendete Lösung die Antwortzahlen enthält.

## Aufbau einer Lektion (Vorgabe Noah, 17.12.2026)

Thema nach dem fachdidaktischen Lernschema in **Teilbereiche** gliedern (je ein `##`-Abschnitt). Jeder
Teilbereich: kurze Erklärung/Merke → **Musterlösung mit Erklärung** (`.schrittweise`) → **mindestens
5 Aufgaben** steigender Schwierigkeit (★ leicht, ★★ mittel, ★★★ schwer), so viele wie sinnvoll als
Zufallsaufgabe; dazu Sachaufgaben und eine ⭐-Knobelaufgabe.

## Funktionsplotter (`_extensions/funktionsplotter`)

Eigener Baustein (JSXGraph 1.14.2 liegt in `lib/`). Seite braucht `engine: markdown`.

````
```{plotter}
#| bereich: -5, 5, -3, 7      # xmin, xmax, ymin, ymax
#| hoehe: 420
#| parameter: f               # Parameter-Bereich von f gleich offen
#| werte: f                   # „Werte durchgehen“ von f gleich offen
#| skizze: an                 # an = startet im Skizzen-Modus; false = kein Skizzen-Knopf
#| bearbeiten: false          # Funktionen nicht änderbar (nur Regler/Werte)
f(x) = 2x + 1
g(x) = 0,5(x - 2)^2 - 3       # Scheitelpunktform bleibt erhalten
h(x) = m*x + b | m = 0.5, b = -1
```
````

JSXGraph überall nutzen, wo es verdeutlicht (Funktionen, Geometrie, Zahlenstrahl …).

## Antwortformen und Prozentzeichen (Checker, geändert 18.12.2026)

Der Checker (`_extensions/ctm-checkers/`, Wheel + eingebettete Kopie in `ctm-checkers.js`) wurde für diese Seite angepasst:
- `#| form: expanded` und `#| form: simplified` prüfen **auch den eingetippten Text** (SymPy rechnet `4*(x+7)` oder `3x+2x` sonst
  beim Parsen sofort aus): Klammer mit Variable, mehr Summanden als im ausmultiplizierten Term, zwei Zahlenfaktoren oder
  dieselbe Variable zweimal als Faktor in einem Summanden → „nicht in … Form“. Damit reicht Abtippen der Angabe nicht.
  Für „vereinfache“/„löse die Klammern auf“ immer eine dieser Formen setzen (freies Termfeld statt Zahlenfeldern).
- Ein **Prozentzeichen** in der Antwort geht: „25 %“ gilt als 25 **oder** als 1/4 (die erste richtige Deutung zählt), „12,5 %“ = 1/8.
  Wo die Aufgabe „in Prozent“ fragt, weiter die Zahl als Musterantwort nehmen; bei Wahrscheinlichkeiten Bruch/Dezimalzahl.
- **Abtipp-Schutz (Checker, 23.12.2026):** Ist die Lösung eine reine Zahl (auch Bruch), wird ein richtiger, aber nicht
  ausgerechneter Term (`3^4` für 81, `2^(-3)` für 1/8) zurückgewiesen. Für Umwandel-Aufgaben: `#| form: dezimal`
  (kein Bruch, wo die Lösung eine Kommazahl ist), `unecht` (keine gemischte Zahl), `erweitert` (genau dieser Zähler/Nenner).
  `#| loesung` geht auch in Aufgaben ohne `#| zufall:`. `native-pruefen.py` tippt die Angaben als Antwort ein.
- Wheel ändern: `ctm_checkers-*.whl` neu packen, dann **`checkers.json` (sha256, dependency) und die Base64-Kopie `data:` in
  `ctm-checkers.js`** neu schreiben (`python tools/checker-patch/bauen.py`) (sonst lädt der Browser den Checker nicht: „Eingabe konnte nicht verarbeitet werden“).
  Original-Wheel, geänderte `checks.py` und Test: `tools/checker-patch/`.

## Prüfen

- **Zuerst nativ (alle Varianten, Sekunden):** `python tools/native-pruefen.py [_site/klasse-6/…]` – derselbe
  Checker wie im Browser (ctm-checkers-Wheel), Gegenprobe 10 % daneben, exact-Brüche, Zufallsreste/Renderfehler,
  Lösung je Variante. Ganze Seite: ~2 s.
- **Browser nur als Stichprobe:** `STICHPROBE=3 WAIT=7000 node tools/headless-check.mjs <url> tools/zufall-pruefen.js`
  (Darstellung/Bedienung). Ausbau-Anleitung für neue Lektionen: `AUSBAU-MUSTER.md`.
  `headless-check.mjs` lässt rechnerweit nur **einen** Browser zur Zeit laufen (Sperrdatei
  `%TEMP%/mathe-headless-0.lock` mit PID, verwaiste Sperren werden übernommen; `HEADLESS_MAX` ändert das).

- `WAIT=7000 node tools/headless-check.mjs <url> tools/loesungen-pruefen.js` – trägt alle Musterlösungen einer Lektion ein, erwartet „Richtig“.
- `… tools/test-pruefen.js` – füllt einen Test (`.lp-test`) mit den Lösungen, gibt ab (beide Rückfragen), erwartet 100 %.
- `… tools/bedienung-pruefen.js` (auf `klasse-5/04-rechnen/02-schriftlich-multiplizieren.html`): Etappen, Sprungziele, „Neue Zahlen“, Hell/Dunkel.
- Vor dem Test prüfen, ob der Port frei ist (andere Sitzungen nutzen 8771 auch), und `git add -A` nie während `quarto render`.
- Gerundete Ergebnisse brauchen `#| tolerance:` (absolut oder „1%“), sonst wird nur exakt akzeptiert.
