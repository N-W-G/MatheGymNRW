# Befunde K6 · 06 Winkel und Symmetrie (Prüfer, nur Code gelesen, keine Browser-Stichprobe)

Alle SVGs wurden per Skript/Rechnung nachgeprüft (Winkel der Schenkel, Koordinaten, Gitter): Geodreieck-Bilder
(40, 75, 65, 140, 20, 35, 50, 55), Schätz-Bilder (70, 60, 45, 130, 250, 110, 65), Vier-Winkel-Bild a–d,
Rechteck/Figurenreihen, beide Koordinatenbilder, Parallelogramm mit Z – **alle stimmen**. Alle Zufallsregeln
(Grenzfälle) und festen Musterantworten nachgerechnet: **keine inhaltlichen Rechenfehler**.

## A – falsch / irreführend

- 05-test.qmd:Aufgabe 3 – Überschrift „(3 P.)“, der Block hat aber nur 2 Felder (a, b); Punkte = Felder, die Summe der Überschriften (32) stimmt nicht mit den 31 Feldern überein – „(2 P.)“ schreiben (Gesamt 31) oder ein drittes Feld ergänzen (z. B. „c) Wie groß ist der Winkel für die andere Skala?“ bzw. Winkelart des Winkels in a)) und bei 32 bleiben.

## B – didaktisch / Lehrplan / Sterne / Realismus

- 01-winkel.qmd / index.qmd – KLP 6 nennt Winkel „schätzen, messen und **zeichnen**“; Zeichnen fehlt ganz (Seite kann es nicht) – bewusst weglassen und in der Einleitung kurz sagen, oder eine Papier-Aufgabe „Zeichne mit dem Geodreieck…“ (ohne Eingabefeld) bzw. Plotter-Aufgabe ergänzen.
- 02-winkel-berechnen.qmd:k6-winkel-dreh-3 – „Gib den Bruch gekürzt an“, aber kein `#| mode: exact`; 144/360 würde als richtig gelten – `#| mode: exact` setzen (Musterantwort z/n ist gekürzt, ggT-Bedingung vorhanden).
- 01-winkel.qmd:k6-winkel-schaetzen-6 (★★★) – Hinweis verrät die Lösung („Eine der beiden Schätzungen ist sogar stumpf“), Aufgabe ist sonst nur „Bild ist spitz → 60 statt 100“, also nicht ★★★ – Hinweis ändern („Schätze den Winkel selbst, dann vergleiche“) und Sterne senken oder Aufgabe umbauen (zwei spitze Schätzungen, z. B. 50° und 75° bei Bild 65°, Abstand rechnen).
- 01-winkel.qmd:k6-winkel-benennen-4 (★★) – Aufgabentyp = Aufgabe 1 mit Kontext, Formulierung „Tür und geschlossene Tür“ unklar; 150°–180° Türöffnung unrealistisch für „öffnet die Klassentür um“ – Frage: „Welche Winkelart bildet die geöffnete Tür mit der geschlossenen Tür (Türrahmen)?“, Pool auf 30–120 und 90 begrenzen oder ★ vergeben.
- 03-achsensymmetrie.qmd:k6-sym-achs-1 (Buchstaben) – schriftabhängig: B und K sind in vielen Serifenlosen-Schriften nicht exakt symmetrisch (oberer Bogen kleiner, Arme versetzt); Seite sagt nur „Druckbuchstaben ohne Verzierung“ – B, K (ggf. auch G, J, R, M) aus dem Pool nehmen oder die Buchstaben als SVG in fester Schrift zeigen. Gleiches für k6-sym-achs-2 (B/K stehen dort nicht, aber D/E/C: unkritisch) und k6-sym-achs-7 (enthält B und D).
- 03-achsensymmetrie.qmd:k6-sym-achs-7 (★★★) – ist nur Aufgabe 1 mit festem Satz (Zählen), kein anderer Typ – ★★ vergeben oder ersetzen (z. B. „Welcher Buchstabe von … hat eine waagerechte statt senkrechte Achse? / nenne einen Buchstaben mit 2 Achsen“).
- 03-achsensymmetrie.qmd:k6-sym-achs-3 / -5 / -6 – Quadrat (4) und Parallelogramm (0) werden dreimal abgefragt (achs-3, achs-5, achs-6) – achs-5 durch etwas Neues ersetzen (z. B. Symmetrieachsen einer Zahl/Verkehrszeichen-Figur, DIN-A4-Blatt: 2 Faltarten).
- 03-achsensymmetrie.qmd:k6-sym-spieg-3 (★★) – gleicher Typ wie spieg-1 (nur größere Zahlen, a darf rechts liegen, negative Koordinaten); Titel verrät das („auch negative Ergebnisse“) – akzeptabel, aber Titel auf „Punkt rechts der Achse“ ändern und im Merke ein kurzes Beispiel mit negativem Ergebnis; sonst ★-Duplikat.
- 03-achsensymmetrie.qmd:k6-sym-spieg-5 – Realismus: Abstand der Flecken bis 18 cm (Schmetterling 18 cm breit) – Kästchen = 5 mm oder „ein Kästchen entspricht 0,5 cm“ und Antwort entsprechend ($2\cdot(c-a)\cdot 0{,}5$ → Dezimalzahl) oder Maßstab „1 mm“ weglassen; einfacher: „Bastel-Schmetterling aus Papier“ mit 1 cm.
- 03-achsensymmetrie.qmd:k6-sym-achse-1 / -4 / -5 – alle drei rechnen nur „Mitte zweier Zahlen“ (Aufg. 4 und 5 identisch zu 1 im Kern) – Aufg. 5 als Rückwärts-Aufgabe umbauen (Bach bei x = c, ein Zelt bei x = a, wo das andere?) oder Zahlen/Typ variieren.
- 03-achsensymmetrie.qmd:k6-sym-achse-3 – Zufall kann w = h liefern (Quadrat, 4 Achsen), obwohl „Rechteck … seine beiden Symmetrieachsen“ gefragt – `bedingung: w != h` ergänzen (Beispiele: w=4,h=4 / w=6,h=6 entstehen).
- 04-punktsymmetrie.qmd:k6-sym-pspieg-5 und k6-sym-zentrum-5 – zweimal Fußball (Training/Spielfeld, beide ⚽) in einer Lektion – eine auf anderen Kontext (z. B. Hütchen → Spielplatz/Sandkasten, Pizzablech, Schachbrett) ändern.
- 04-punktsymmetrie.qmd:k6-sym-zentrum-7 (Knobel) – nicht knifflig: Bild von A ist einfach C (steht im Text als gegenüberliegende Ecke) – echtes Knobeln z. B.: Quadrat nur mit A und dem Zentrum gegeben, wo liegt D? oder „P(2|3) hat am Zentrum das Bild P′, Z liegt auf der x-Achse – wo?“.
- 04-punktsymmetrie.qmd:k6-sym-misch-5 (★★★) – Rechteck-Fakten (2 Achsen, punktsymmetrisch) sind schon in Lektion 3/4 mehrfach geübt, leicht, und die Eingabe „1 für ja, 0 für nein“ ist ungewöhnlich – ★★ vergeben und zweites Feld als Textfeld `ja/nein` (mode string) oder in zwei Aufgaben trennen.
- 05-test.qmd:Aufgabe 5 – Drachen und rechtwinkliges Trapez kommen in Lektion 3 (Achsensymmetrie) nicht vor (nur in 04 in einer Wie-viele-Liste) – in 03 eine Aufgabe/Merke-Zeile zu Drachen ergänzen, sonst im Test durch Figuren aus der Lektion ersetzen.

## C – Ton, Formulierung, Abwechslung, Kleinigkeiten

- 03-achsensymmetrie.qmd:k6-sym-achs-2 – #| loesung „Symmetrieachse(n)“ – per Pluralregel: „{{n}} Symmetrieachse{{n == 1 and "" or "n"}}“ o. Ä.
- 03-achsensymmetrie.qmd:k6-sym-achs-3 – Hinweis nennt nur d) und verrät es – Hinweis allgemein halten („Probiere bei jeder Figur senkrechte, waagerechte und schräge Faltlinien“).
- 04-punktsymmetrie.qmd:k6-sym-pspieg-2 – Überschrift „Bildpunkt bleibt im positiven Bereich“ klingt wie Autorennotiz; Lösung „m−a nach links“ missverständlich (P liegt links von Z, P′ rechts) – „P liegt $m-a$ links von Z, also P′ $m-a$ rechts von Z“.
- 04-punktsymmetrie.qmd:k6-sym-punkt-5 – n = 8 Gondeln unrealistisch (Riesenrad hat mind. ~12), Pool auf {12, 16, 20, 24} (k ≤ 4 reicht).
- 04-punktsymmetrie.qmd:k6-sym-pspieg-4 (★★) – nur zwei mal Aufgabe 1; ok als ★, Sterne nicht „ehrlich“ – ★ oder um Zentrum Z(m|n) erweitern.
- 04-punktsymmetrie.qmd:k6-sym-zentrum-4 (★★) – reine Verdopplung, eher ★.
- 04-punktsymmetrie.qmd:k6-sym-misch-1 – Hinweis „Eine Linie zwischen zwei gespiegelten Punkten ist die Achse in der Mitte“ holprig – „Die Achse liegt in der Mitte zwischen A und B.“
- 05-test.qmd – kein `zeit:` im Front-Matter (Klassenarbeit, 31–32 Punkte, ca. 30–35 Min plausibel) – `zeit: 30` oder `35` ergänzen.
- 05-test.qmd:Aufgabe 1 – prüft nur 4 von 6 Winkelarten (gestreckt fehlt); mit c) 180° gestreckt statt 170° zusätzlich testen (oder e)-Feld).
- 02-winkel-berechnen.qmd – Labels `k6-winkel-art-N` statt `-berech-`/`-dreh-` gemischt; funktional egal, nur Konsistenz.
- 01-winkel.qmd:k6-winkel-benennen-1 und -benennen-2 (static „art-1“) – fast identisch (★ jeweils), Abwechslung nur durch Päckchen; ok.
- Überschneidung mit Modul 10 (Abbildungen · Spiegeln · Drehen): Punkte/Achsen-Spiegeln in Koordinaten steht hier und später wieder – in 10 auf Wiederholung/„Figuren spiegeln“ konzentrieren (Hinweis im PLANUNG).

## Gesamturteil

Inhaltlich sauber: alle SVGs, Musterantworten und Zufallsregeln stimmen (keine Rechenfehler, Winkelsummen bewusst nicht enthalten), Lernschema und Vorgemacht-Abschnitte vollständig, Ton passt zu Klasse 6. Offene Punkte sind überwiegend Didaktik (einige ★★★ sind ★★/trivial, Wiederholungen von Quadrat/Parallelogramm/Rechteck-Fakten, schriftabhängige Buchstaben) und eine falsche Punktangabe im Test (Aufgabe 3: 3 P. bei 2 Feldern). Winkel zeichnen fehlt laut KLP und sollte entweder ergänzt oder bewusst benannt werden. Nach Korrektur der A- und der wichtigen B-Befunde (mode exact in dreh-3, Lösungs-Hinweis in schaetzen-6, B/K-Buchstaben, Test-Aufgabe 5 Drachen) ist das Themenfeld freigabereif.
