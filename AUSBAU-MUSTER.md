# Ausbau-Muster – so wird ein Themenfeld ausgebaut

Verbindliche Anleitung für jeden, der Lektionen schreibt oder prüft (Mensch oder Agent).
Ergänzt `CLAUDE.md` (Technik der Bausteine) und `PLANUNG.md` §3 (Inhaltsplan), §6f (Umfang).
Entscheidungen von Noah stehen in `NAECHSTE-SCHRITTE.md` („Entscheidungen 17.12.2026 abends“).

## 1. Gliederung eines Themenfelds

- Das Thema nach dem **fachdidaktischen Lernschema** in Teilbereiche zerlegen, vom Leichten zum Schweren.
  Beispiel Bruchaddition: gleichnamig → ungleichnamig (ein Nenner ist Vielfaches des anderen) →
  beliebig ungleichnamig → gemischte Zahlen → Sachaufgaben → Päckchen (gemischt).
- **Eine Lektion (`NN-name.qmd`) je 1–3 Teilbereiche**, höchstens ~35 Aufgaben pro Seite.
  Teilbereich = `## N · Titel`-Abschnitt.
- Letzte Seite des Themenfelds: **Test** (`NN-test.qmd`, siehe `CLAUDE.md` „Tests“).
- Die Gliederung steht vorne in der `index.qmd` des Themenfelds nicht – die Seitenleiste
  (`scripts/sidebar.py`) und `#lp-this-module` erledigen das.

## 2. Aufbau eines Teilbereichs

```
## 2 · Ungleichnamige Brüche addieren

Kurze Erklärung (2–5 Sätze, Alltagsbezug, Ton nach Alter, s. §4).

::: {.merke}
Regel knapp (schmal halten – erscheint auch in der Nachschlage-Leiste).
:::

### Vorgemacht

::: {.schrittweise titel="…"}
Aufgabe …
::: {.schritt frage="Denkfrage?"}
Schritt …
:::
:::

### Deine Aufgaben

**Aufgabe 1** ★            ← 2 × ★, 2 × ★★, 1–2 × ★★★ (mindestens 5 Aufgaben je Teilbereich)
```{math-exercise}
#| label: k6-add-ungl-1
#| zufall: |
#|   …
…
#| loesung
…
```

::: {.hint}
Hinweis ohne konkrete Zahlen (gilt für alle Varianten).
:::

**Aufgabe 6** ★★ 📱 Sachaufgabe      ← mindestens eine Sachaufgabe je Teilbereich
**Aufgabe 7** ⭐ Knobelaufgabe        ← am Ende der Lektion (nicht in jedem Teilbereich nötig)
```

- **Musterlösung (`.schrittweise`) zeigt genau den Typ, der danach geübt wird.**
- Sterne steigen innerhalb des Teilbereichs: ★ = Regel direkt anwenden, kleine Zahlen;
  ★★ = größere Zahlen / ein Zwischenschritt mehr; ★★★ = Umkehraufgabe, Lücke, Fehler finden, Begründen.

## 3. Eine Rechenart je Teilbereich – gemischt nur im Päckchen

- Ein Teilbereich übt **eine** Rechenart bzw. **einen** Aufgabentyp. Vergleich (z. B. Plus vs. Minus) darf
  im Erklär- oder Merkkasten stehen, aber **nicht** Aufgabe 1 plus, Aufgabe 2 minus, Aufgabe 3 plus.
- Gemischt geübt wird nur im **Päckchen**: eine Aufgabe mit 8–20 Teilaufgaben, **nach Art gruppiert**
  (erst alle Plus, dann alle Minus …), wie im Heft. Technik: ein `{math-exercise}` mit vielen Feldern und
  `#| field-labels: a, b, c, …`; jede Zeile `a) $…=$ _[…]`. Gern mit `#| zufall:`.

## 4. Ton und Kontexte nach Alter

| Klassen | Alter | Ton | Kontexte (Beispiele) |
|---|---|---|---|
| 5–6 | 10–12 | bunt, verspielt, kleine Geschichten, wiederkehrende Figuren, kurze Sätze, gern ein Emoji im Aufgabentitel | Sammelkarten, Haustiere, Klassenfahrt, Kiosk, Baukasten-Spiel, Fußball-AG, Geburtstag, Pizza teilen |
| 7–8 | 12–14 | locker, etwas Humor, nicht kindlich | Handy-Akku, Datenvolumen, Gaming (Level, XP, In-Game-Währung), Taschengeld, Skatepark, Video-Aufrufe |
| 9–10 | 14–16 | sachlich-locker, echte Alltagsentscheidungen | Handyvertrag, Ferienjob, Roller-Führerschein, Abos, Social-Media-Statistik, Konzerttickets |
| 11–13 | 16–19 | klar, direkt, Abitur-Operatoren (berechne, bestimme, begründe, interpretiere) | Ausbildung/Finanzen, Auto, echte Datensätze, medizinische Tests, Wachstumsmodelle, Physik |

- **In höheren Klassen 1–2 Aufgaben je Lektion im Stil der jüngeren Stufe einstreuen, nie umgekehrt.**
- Wiederkehrende Figuren Kl. 5–6: **Mia, Ben, Lea, Emil, Noah, Aylin** (gern auch andere Namen, divers).
- **Keine echten Marken/Produkte/Spiele** („ein Handyspiel“, „ein Streamingdienst“). Realistische
  Zahlen für 2026 (Preise, mAh, GB, Löhne). Kein aufgesetzter Jugendton, keine Anbiederung.
- Sachaufgaben müssen **eindeutig lösbar** sein: alle Angaben im Text, Einheit im Feldlabel oder Text,
  Rundungsvorgabe nennen („auf ganze Euro runden“).

## 5. Technik-Regeln (häufige Fehlerquellen)

- `engine: markdown` im Front-Matter jeder Lektion.
- Labels kursweit eindeutig: `k<Klasse>-<modulkürzel>-<lektionskürzel>-<n>`; vorher mit
  `grep -r "label: k6-add" klasse-*` prüfen.
- **Formeln ohne Leerzeichen innen:** `${{a}} : {{b}}$`, nie `$ {{a}} $`.
- **Brüche in Zufallsaufgaben:** `$\frac{ {{a}} }{ {{b}} }$` – mit Leerzeichen in den Klammern.
- `quarto render` bricht bei Fehlern in Zufallsregeln **nicht** ab: Ausgabe auf `ERROR` prüfen
  (die native Prüfung findet die Fehlertexte zusätzlich im Aufgabentext).
- **Brüche als Antwort:** `_[3/4]`. „Vollständig gekürzt“ verlangt → `#| mode: exact` (dann gilt 6/8 als
  „nicht exakt“). Sonst Standard (`equivalent`, 6/8 = 3/4 = 0,75 richtig).
  **`exact` nur, wenn die Musterantwort vollständig gekürzt ist.** Soll ein bestimmter ungekürzter Bruch
  herauskommen (Erweitern, „als Hundertstel schreiben“), Zähler und Nenner getrennt abfragen oder den
  Nenner vorgeben und nur den Zähler fragen (`$\frac{\square}{100}$`, Feld „Zähler“).
- **Vergleichen (<, >, =): Auswahlfeld.** Ist die Musterantwort eines Felds `<`, `>` oder `=`, zeigt die
  Seite ein Auswahlmenü statt eines Textfelds. Die ganze Aufgabe braucht dann `#| mode: string`
  (also keine Zahlenfelder in derselben Aufgabe). Beispiel: `$\frac{3}{4}$ _[>] $\frac{1}{2}$`;
  mit Zufall: `z = a < b and "<" or (a > b and ">" or "=")` und `_[{{z}}]`. Vergleichs-Päckchen:
  viele solche Felder mit `#| field-labels: a, b, c, …`. `>`/`<` im Fließtext/Formeln als `\gt`/`\lt`.
- **Gemischte Zahlen nie in ein Feld** („1 3/4“ liest der Checker als 1·3/4!): drei Felder
  `_[1] $\frac{\text{}}{}$`-artig ist unhandlich → Muster: `Ganze: _[1] Zähler: _[3] Nenner: _[4]` mit
  `#| field-labels: Ganze, Zähler, Nenner`, oder als unechter Bruch `_[7/4]` fragen.
- Dezimalzahlen: Antwort mit Punkt `_[2.5]` (Schüler tippen 2,5 – wird umgewandelt).
  Gerundete Ergebnisse: `#| mode: numeric` + `#| tolerance: 0.01` (Toleranz wirkt **nur** bei numeric).
- Mehrere Felder: `#| field-labels:` setzen (Feedback „Apfel: Richtig“ statt „Feld 2“).
- `#| zufall:`: so viele Aufgaben wie sinnvoll; `bedingung:` für schöne Zahlen (ganzzahlig, gekürzt,
  Nenner ≤ 20 in Kl. 6 …); `#| loesung` mit Rechenweg je Variante; dann **keine** `.solution`.
  `.hint` ohne konkrete Zahlen.
- Funktionen in Regeln: `floor ceil abs min max sqrt round(x,n) ggT kgV` (Schreibweise wie im Unterricht; `ggt`/`kgv` gehen auch); `//` ganzzahlig, `%` Rest.
  Bereiche `a = 1..9` nur mit **festen Zahlen**; Abhängigkeiten über `bedingung:` (zu viele
  Fehlwürfe → Regel umbauen: erst Ergebnis würfeln, Aufgabe daraus berechnen).
- Aufgaben, die man im Kopf nicht lösen kann (Strichliste, Zeichnen): ein Hilfsmittel auf der Seite
  anbieten (`.strichliste`, `{plotter}`) – nie etwas verlangen, das die Seite nicht kann.

## 5b. Häufige Prüfer-Befunde aus dem Pilot (K6 Brüche) – gleich vermeiden

- **Musterlösungen mit Zwischenschritten, die noch nicht dran sind** (z. B. negative Bruchteile bei
  gemischten Zahlen, die `//`/`%` stillschweigend korrigieren): Lösungsweg so wie im Vorgemacht.
- **Periodische/gerundete Zahlen:** in Lösungstexten nie `round(…)` mit „…“ – abschneiden
  (`floor(x*10000)/10000` + „…“) oder `\approx` schreiben. „=“ nur bei exakten Werten.
- **Gegebene Brüche gekürzt** angeben (`bedingung: ggT(z, n) == 1`), Endnullen vermeiden („0,250“).
- **Realistische Größen:** Zeiten in Halben/Dritteln/Vierteln/Sechsteln/Zwölfteln, Liter in Halben/Vierteln/
  Achteln/Zehnteln; keine 8-Stunden-Wanderung, keine AG mit 50 Kindern, Preise 2026.
- **Kein Muster, das die Antwort verrät** (z. B. „die zuerst genannte Person gewinnt immer“) – Reihenfolge
  zufällig machen. Hinweise verraten die Lösung nicht.
- **Sterne ehrlich:** ★★★ ist ein anderer Aufgabentyp (Umkehrung, Fehler finden, Begründen), nicht
  dieselbe Aufgabe mit anderer Lücke. Knobelaufgabe ≠ Variante einer Aufgabe davor.
- **Jeder Teilbereich hat `### Vorgemacht`** – auch Sachaufgaben- und Päckchen-Abschnitte.
- **Tests:** Plus/Minus (bzw. Typen) nicht abwechselnd, sondern blockweise; Eingabeformat für Brüche > 1
  und gemischte Zahlen ausdrücklich ankündigen; keine Aufgabe wortgleich aus der Lektion; 1–2 Sachaufgaben.
- **Emoji im Aufgabentitel passend zum Kontext** (🍕 ⚽ 🎂), nicht pauschal 📱.
- **Wiederholte Kontexte vermeiden** (nicht dreimal Sammelkarten); Sachaufgaben gern als kleine Geschichte.
- **Gemischte Sachaufgaben – entscheide selbst** (Kind wählt Rechenart/Vorgehen) sind erwünscht:
  eigener, angekündigter Abschnitt am Lektionsende, ≥ 5 Aufgaben, 1–2 mit zwei Schritten.

## 6. Zufallsregeln – Rezepte

```
# Bruch mit gleichem Nenner addieren, Ergebnis echter Bruch, gekürzt angeben
#|   n = {5, 6, 8, 9, 10, 12}
#|   a = 1..11
#|   b = 1..11
#|   bedingung: a + b < n
#|   g = ggT(a + b, n)
→ ${{a}}/{{n}}$ …  Antwort _[{{(a+b)//g}}/{{n//g}}]

# Ungleichnamig, ein Nenner Vielfaches des anderen (Bereiche sind feste Zahlen – Abhängigkeiten per bedingung)
#|   n = {2, 3, 4, 5}
#|   k = {2, 3}
#|   m = n*k
#|   a = 1..4
#|   b = 1..14
#|   bedingung: a < n
#|   bedingung: b < m
#|   bedingung: a*k + b < m
#|   g = ggT(a*k + b, m)
→ $\frac{ {{a}} }{ {{n}} } + \frac{ {{b}} }{ {{m}} } =$ _[{{(a*k+b)//g}}/{{m//g}}]
  (in \frac **Leerzeichen um {{…}}** – `\frac{{{a}}}` bricht, getestet 17.12.)

# Geld (2 Nachkommastellen): p = 0.5..9.5 schritt 0.5 → Anzeige {{p|2}} → „3,50“
# Uhrzeit: h = 7..17, m = {0, 15, 30, 45} → {{h}}:{{m < 10 and "0" or ""}}{{m}} (Ausdrücke sind Lua)
# Rückwärts-Aufgabe: Ergebnis würfeln, Aufgabe daraus bauen (z. B. x = 3..12, b = 2..9, a = x*b → „a : b“)
# Texte: name = {"Mia", "Ben", "Lea"} → {{name}}
```

## 7. Prüfen (Reihenfolge)

1. Rendern: `quarto render klasse-6/05-addieren/02-ungleichnamig.qmd` (einzeln; jede Seite).
2. **Native Prüfung – alle Varianten, Sekunden:** `python tools/native-pruefen.py _site/klasse-6/05-addieren`
   (Musterantwort wird angenommen, Gegenprobe 10 % daneben, exact-Brüche, Zufallsreste, Lösung je Variante).
3. **Browser-Stichprobe – Darstellung/Bedienung** (Browserläufe **nacheinander**: `headless-check.mjs` hält eine
   rechnerweite Sperre und wartet von selbst, bis der vorige Lauf fertig ist – zwei Chrome gleichzeitig hängen): Server `python -m http.server <port> -d _site`, dann
   `STICHPROBE=3 WAIT=7000 node tools/headless-check.mjs <url> tools/zufall-pruefen.js` je Seite;
   Seiten ohne Zufall: `tools/loesungen-pruefen.js`; Tests: `tools/test-pruefen.js` (100 % erwartet).
4. Inhaltliche Prüfung (Checkliste §8) – durch einen zweiten Prüfer mit frischem Blick.

## 8. Checkliste für den Prüfer

Für **jede** Aufgabe (bei Zufall: Regel + 3 konkrete Varianten aus dem Pool):

1. **Richtig?** Lösung selbst nachrechnen (nicht der Musterlösung glauben). Hinweis und Lösungsweg stimmen?
2. **Lösbar?** Alle Angaben da, eindeutig, mit dem Wissen bis hierher lösbar, Eingabeformat klar
   (Einheit, Rundung, gekürzt?). Verlangt die Aufgabe nichts, was die Seite nicht kann?
3. **Lehrplan/Alter:** passt zur Klasse (KLP NRW G9), keine Vorgriffe, Zahlen altersgerecht.
4. **Sterne:** steigen sauber, ★ wirklich leicht, ★★★ wirklich anspruchsvoller (nicht nur größere Zahlen).
5. **Eine Rechenart je Teilbereich**, gemischt nur im Päckchen (§3).
6. **Ton nach Alter** (§4), Sachkontext realistisch, keine Marken, nicht peinlich.
7. **Abwechslung:** keine Dopplungen/fast gleichen Aufgaben, Sachkontexte verschieden.
8. **Didaktik:** Musterlösung zeigt genau den geübten Typ; Erklärung knapp und verständlich.

Befunde als Liste: `Datei:Label – Problem – Vorschlag`, sortiert nach Schwere (falsch/unlösbar zuerst).

## 9. Oberstufe (Klasse 12/13) – Muster aus dem Pilot `klasse-11/05-kurvendiskussion`

Vorgabe Noah (22.12.2026): Grundlagen sitzen; es geht um algorithmisches Denken – wissen, was ein Verfahren tut und
warum, und es mit CAS-Taschenrechner oder Python umsetzen, statt stupide zu rechnen.

- Vorbild: die Pilot-Lektionen (eine davon überfliegen reicht); Syntax in `CLAUDE.md` (Lösungsweg-Umschalter).
- Jedes Vorgemacht hat `.weg-hand`, `.weg-tr` (Befehle **nur** per `{{< tr … >}}`, nie fest im Text; `tr` wirkt nicht in
  `#| loesung`) und `.weg-python` (`.py-frei` + `.py-aufgabe` mit Tests; freiwillig). Sätze, die sich auf Code oder
  Ausgabe beziehen, gehören **in** den jeweiligen Block. `.py-frei`-Startcode muss ohne Änderung eine sinnvolle Ausgabe liefern.
- Praktische Erklärungen direkt am Thema; wo es passt, ein angewandtes Verfahren (Suche, Näherung, Simulation).
- Neben Rechenaufgaben: Schritte ordnen, Fehler finden, begründen, Ausgabe deuten, Werkzeug-Aufgaben (CAS, z. B.
  kumulierte Binomialverteilung – immer vorhanden, egal welcher Weg).
- Eindeutigkeit: Parameter eines Verfahrens nennen (Startwert, Schrittweite, Abbruch, Rundung); akzeptierte Schreibweise
  nennen (HP/TP); Auswahl-/Ordnen-Aufgaben nicht erratbar. Abtippen der Angabe darf nie als richtig zählen.
- GK/LK beachten (`CLAUDE.md`: `niveau: lk`, `.lk-blick`), Inhalte laut `PLANUNG.md` §3.
- Umfang: höchstens ~55 Aufgaben je Themenfeld, mit Test-Seite.
- Prüfen: rendern, nativ 0 Fehler; jede `.py-aufgabe` mit Musterlösung nachweisen (einmal Browser je Seite mit Python).
- `.py-frei` darf die Lösung der `.py-aufgabe` daneben **nicht** enthalten (anderes Beispiel oder nur Teilschritt). Näherungsverfahren an den Intervallrändern absichern.
