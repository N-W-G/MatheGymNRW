# Befunde k10-grund (Stichprobe: Test, Ähnlichkeit, Potenzen, Teile von 01)

## A
- 03-aehnlichkeit.qmd:k10-grund-misch-4 – Bei a=0.05, w=15 wird e = 11,25 auf 11,3 gerundet. Dann gilt x² = 226 statt w²=225: Musterlösung falsch, Spannweite 30 nicht exakt (2 Varianten im Pool, Pfosten 9,5 / 8,1 ebenfalls gerundet). Vorschlag: `e = round(a*w*w, 2)` (Pfosten bleibt round(...,2)) oder `bedingung: a*w*w*10 == floor(a*w*w*10)`.

## B
- 00-eingangstest.qmd:k10-grund-eingang-1 – thema zeigt auf 02-laengen (Figuren: Rechteck, gleichschenklig, Raute); die reine Hypotenuse/Kathete wird in 01-satz geübt. Vorschlag: `thema: klasse-9/01-pythagoras/01-satz` (alle 8 Pfade existieren, die übrigen passen).
- 00-eingangstest.qmd:k10-grund-eingang-7 – drei Rechenarten in einer Aufgabe; c) (wissenschaftliche Schreibweise) gehört zu 07-potenzen/01-zehnerpotenzen, nicht zu 03. Vorschlag: c) als eigene Aufgabe mit diesem thema.
- 03-aehnlichkeit.qmd:k10-grund-misch-5 – unrealistisch: A'B' liegt laut Aufbau am anderen Ufer (durch den Baum A') und wäre nicht messbar. Vorschlag: S = Baum am anderen Ufer, A und A' am eigenen Ufer; SA ist die Flussbreite, gegeben AA', AB, A'B'.
- 02-potenzen.qmd:k10-grund-pot-5 b) – r*s − t wird bis −2 negativ, negative Exponenten kommen erst in Abschnitt 2. Vorschlag: `bedingung: r*s > t`.

## C
- 01-quadratisch-pythagoras.qmd:k10-grund-pyt-4 – nicht gesagt, dass <, > oder = einzutippen ist; wegen d1≠d2≠d3 ist immer genau eines von jedem dabei (ratbar).
- 02-potenzen.qmd:k10-grund-zp-2 a) – große Zahlen ohne Zifferngruppierung (z. B. 99000000), schlecht lesbar.

## Urteil
Strahlensatz-SVG stimmt geometrisch (AB ∥ A'B', k = 2, Punkte auf den Strahlen, Beschriftung frei). Die übrigen geprüften Zufallsregeln zu Ähnlichkeit und Potenzen sind im Grenzfall sauber. native-pruefen: 1067 Varianten, 0 Fehler (erkennt die Rundungsinkonsistenz nicht). Nach Korrektur des A-Befunds ist das Themenfeld gut.

## Stand Nachbesserung
A und B erledigt. eingang-7: c) durch Kubikwurzel ersetzt statt neuer Aufgabe (Aufgabenzahl bleibt).
Offen: C (pyt-4, zp-2 a); Zehnerpotenzen kommen im Eingangstest nicht mehr vor.
