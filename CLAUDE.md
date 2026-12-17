# Mathe NRW – Lern-Webseite (Repo MatheGymNRW)

Quarto-**Website** (GitHub Pages) zum Mathe-Üben für das Gymnasium NRW (G9), Klasse 5–13, auf Deutsch.
**Planung, Inhaltsplan und Stand: `PLANUNG.md` – vor jeder Arbeitssitzung lesen und den Stand dort pflegen.**

## Aufbau

| Pfad | Inhalt |
|---|---|
| `index.qmd` | Startseite = Klassenwahl (`#lp-tracks`); leitet zur gespeicherten Klasse weiter, außer mit `#wahl` |
| `klasse-N/index.qmd` | Klassen-Übersicht (`#lp-dashboard`); Front-Matter `stufe`, `phase`, `order`, `kurse: true` (Q1/Q2) |
| `klasse-N/NN-modul/index.qmd` | Themenfeld: `title`, `short-title`, `icon`, `description`, `inhaltsfeld`, `grundlagen: true` (Modul 00), `niveau: lk` |
| `klasse-N/NN-modul/NN-lektion.qmd` | Lektion mit `{math-exercise}`-Aufgaben, braucht `engine: markdown` |
| `scripts/build_course.py` | pre-render: `course.json` mit `tracks` (Klassen → Module → Lektionen → Aufgaben, LK-Merker) |
| `scripts/sidebar.py` | schreibt die Seitenleisten in `_quarto.yml` neu – **nach jedem neuen Modul/jeder neuen Lektion ausführen** |
| `_extensions/lernpfad/` | Fortschritt/XP/Erfolge. **Abweichend** von `python/`/`latex/`: Bereiche (`tracks`), Klassenwahl, GK/LK, `.lk-blick`, `.math-exercise-cell`, Option `progress:`. Dateien hier mit LF. Änderungen sind abwärtskompatibel und können zurückportiert werden. |
| `_extensions/ctm-*`, `math-exercise`, … | CTM-Assessment-Paket, kopiert aus `../python/_extensions` (inkl. dortiger lokaler Patches) |
| `feedback.yml` | KI-Policy `mathe-schule` (deutsch, du, kein Chat, Klassenstufe beachten) |

## Wichtige Fakten

- Aufgaben-`label` kursweit eindeutig, Schema `k<Klasse>-<modul>-<lektion>-<n>`, z. B. `k5-daten-strich-1`.
- Auswahl: `localStorage['lernpfad:mathe-nrw:auswahl'] = {track, kurs}`; Fortschritt: `lernpfad:mathe-nrw:v1`.
  XP/Rang/Erfolge seitenweit, Fortschrittsring und „Weitermachen“ je Klasse.
- GK/LK: `niveau: lk` an Modul oder Lektion, oder einzelne Aufgaben in `::: {.lk-blick}` direkt nach der GK-Aufgabe.
  Im GK: Knopf „So sähe das im LK aus“ → Pop-up, lösbar, zählt nicht. Im LK: normal sichtbar, zählt.
- Bausteine in Lektionen: `::: {.merke}`, `::: {.beispiel}`, `::: {.hint}`, `::: {.solution}` (nach der Aufgabe).
- Keine API-Schlüssel ins Projekt; Lernende tragen ihren eigenen im Zahnrad ein.
- Headless-Test: `python -m http.server 8771 -d _site`, dann
  `WAIT=7000 node tools/headless-check.mjs <url> <skript.js> [bild.png] [breite]` (der coi-Service-Worker lädt die Seite einmal neu).

## LK-Blick (`::: {.lk-blick}`)

Der Block steht im GK in einem Pop-up, also **ohne** den umgebenden Text: Er muss die **vollständige**
Aufgabenstellung enthalten (Kontext, alle Angaben, Frage), danach optional ein Satz „Unterschied zum GK: …“.

## Tests (Klassenarbeit / Eingangstest)

- Eigene Lektion, z. B. `klasse-5/04-rechnen/05-test.qmd` (letzte Seite des Themenfelds) bzw.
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

**Nachschlagen** – Knopf „📖 Nachschlagen“ unten links auf jeder Seite, Inhalt aus `nachschlagen.qmd`:
`##` = Reiter (Formelsammlung, Glossar), `###` = Eintrag, `{ab="9"}` = ab Klasse 9 (Filter „Bis Klasse N“
nach Pfad `klasse-N/`). Einträge schmal halten (Leiste ist 460 px breit): eine Formel pro Zeile, keine
breiten Tabellen, keine `\quad`-Ketten im Fließtext. Im Text: `[Hypotenuse]{.begriff}` → Erklärung beim
Antippen (Titel muss exakt einem `###` entsprechen, sonst `ziel="…"`). `hilfsmittel: keine` im Front-Matter
sperrt die Leiste bis zur Abgabe (gesetzt in ZP10 Teil 1 und Abi Teil A).

## Zufallsaufgaben (`#| variables:`)

````
```{math-exercise}
#| label: k5-rechnen-div-1
#| field-labels: Ergebnis              ← Pflicht bei variables (eindeutig je Feld)
#| variables: |
#|   k = rand(686)                     ← EIN Index, daraus alle Werte ableiten (s. u.)
#|   q = 102 + floor(k/7)
#|   b = 3 + k - 7*floor(k/7)          ← „k mod 7“ (% und // gibt es nicht)
#|   a = b*q
#|   require(floor(q/10)*10 != q)      ← Bedingung: lösbar, altersgerecht, „schön“
Berechne ${@a@} : {@b@} =$ _[{#q#}]
#| solution
${@a@} : {@b@} = {@q@}$, Probe: …
```
````

- `{@x@}` = LaTeX-Wert (in `$…$` direkt nach dem `$`, ohne Leerzeichen), `{#x#}` = roher Wert (Antwortfeld).
- Zufall: `rand(n)` (0…n−1), `rand_range(a, b)`, `pick([…])`, `sample`, `shuffle`; Funktionen u. a. `floor`, `gcd`, `lcm`, `Rational`.
- **Nur eine Zufallsvariable je Aufgabe** (Index `k`, Rest abgeleitet): Die Engine erzeugt 25 Varianten,
  indem sie die Werte der Reihe nach durchgeht – bei zwei `rand_range` bliebe die erste in allen 25 gleich.
- Freigabe `approval: optional` in `_quarto.yml`: alles, was die automatische Prüfung besteht, geht online;
  Freigabe-Hinweis und Variantennummer sind per CSS ausgeblendet, Knopf „Neue Zahlen“ (`theme/custom.scss`).
- `.hint`/`.solution` außerhalb des Blocks sind für alle Varianten gleich → **ohne konkrete Zahlen**
  formulieren; zahlenbezogene Lösung mit `#| solution` im Block.
- Lokale Windows-Patches in `_extensions/math-exercise/native-variants.lua` (Python direkt mit `-I`
  starten, Variablen als Argumente) – bei einem Update der Extension erneut einspielen.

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

## Prüfen

- `WAIT=7000 node tools/headless-check.mjs <url> tools/loesungen-pruefen.js` – trägt alle Musterlösungen einer Lektion ein, erwartet „Richtig“.
- `… tools/test-pruefen.js` – füllt einen Test (`.lp-test`) mit den Lösungen, gibt ab (beide Rückfragen), erwartet 100 %.
- Gerundete Ergebnisse brauchen `#| tolerance:` (absolut oder „1%“), sonst wird nur exakt akzeptiert.
