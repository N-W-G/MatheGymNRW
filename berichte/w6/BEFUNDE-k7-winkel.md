# Befunde k7-winkel (klasse-7/03-winkel-dreiecke), Stichprobe

Geprüft: 01-winkelsumme (alle Aufgaben + alle SVGs im Code), 03-thales (alle Aufgaben, thales/thales_m), 04-test. Kein Browserlauf, nativ nicht neu gelaufen.
SVG-Check: Winkelnamen/Lage (kreuz, par_a/b/c, zickzack, thales, thales_m, Im-Bild-Reiter, Winkelsumme-Parallele) stimmen mit den Aufgaben überein; Stufen-/Wechselwinkel-Beispiele und Beschriftungen ("rechts oberhalb" usw.) korrekt.

## A (falsch/unlösbar/irreführend)
keine.

## B
- 03-thales.qmd:k7-winkel-thales-3 – Gleichheit tritt fast nie auf: je Zeile P(α+β=90) = 31/961 ≈ 3 %, bei 4 Zeilen nur ca. 12 % der Varianten haben überhaupt ein „=“. Lernende merken: „=“ ist nie richtig; der Kernsatz („nur bei genau 90° …“) wird nicht geübt (im Test dagegen kommt „=“ vor). Vorschlag: In jeder Variante eine zufällige Zeile erzwingen, z. B. `e = {1,2,3,4}` und `b1 = (e==1) and (90-a1) or b1_0` usw. (Würfel b1_0..b4_0, Zeile e bekommt b = 90 - a); a so wählen, dass b in 30..60 bleibt (a = 30..60 geht). Alternativ nur 3 Zeilen mit genau einem „=“.
- 03-thales.qmd:k7-winkel-misch-5 (Parallelogramm ★★★) – Musterlösung benutzt die Regel „Winkel zwischen Parallelen auf gleicher Seite ergänzen sich zu 180°“ (Nachbarwinkel), die in 01 nirgends eingeführt ist; der Hinweis nennt dagegen „Verlängere AB, Stufen- und Nebenwinkel“ (anderer Weg). Dazu ist die Begründung für γ zirkulär (rechnet die Summe 360° nur nach, setzt γ = α voraus) und „Parallelogramm“ wird nirgends erklärt/skizziert. Vorschlag: kurze Skizze (Parallelogramm ABCD mit α), Lösung über Verlängerung von AB (Stufenwinkel → Nebenwinkel), γ = 360° − α − 2·(180° − α) = α bzw. Scheitelwinkel-Argument; oder Parallelogramm-Merke („gegenüberliegende Winkel gleich, benachbarte ergänzen sich zu 180°“) mit Mini-Vorgemacht in den Abschnitt 2 setzen.
- 03-thales.qmd:k7-winkel-misch-2/-3 (Außenwinkel) – der Außenwinkelsatz (δ = α + β) wird nirgends benannt, nur über Nebenwinkel berechnet. Das ist machbar (Hinweise führen dorthin), aber ein Satz im Merke oder in der Lösung „Das ist der Außenwinkel: δ = α + β“ würde den Zusammenhang sichern; im Test fehlt der Typ (nur Wimpel-Außenwinkel über Basiswinkel, passt).
- 03-thales.qmd:misch-4/-5 und Abschnitt 2 allgemein – nur ein Vorgemacht (gleichschenklig + Nebenwinkel); Thales+gleichschenklig (misch-4) und Parallelogramm (misch-5) haben keine Skizze. Für ★★★ ohne Bild fehlt Orientierung: misch-4 kann `_svg/thales_m.html` einbinden (∠ACM = ε), misch-5 braucht ein neues Parallelogramm-SVG mit α, β, γ, δ.

## C
- 01-winkelsumme.qmd: Label-Namen unlogisch (`k7-winkel-summe-2` steht in Abschnitt 1 „Neben-/Scheitelwinkel“, `summe-1` in Abschnitt 3); kursweit eindeutig, daher nur kosmetisch.
- 01-winkelsumme.qmd:summe-6 – Skizze tri_abc zeigt ein spitzes Dreieck (α≈42°, β≈65°), die Aufgabe erlaubt α bis 90°; durch den Hinweis „nicht maßstabsgetreu“ okay.
- 01-winkelsumme.qmd:par-7 (Knobel) – „α … zwischen der Geraden und dem Strahl nach P“ ist knapp; Skizze (mit A, B) klärt es, aber im Text A und B nennen („α = ∠ zwischen g und AP bei A, β bei B“).
- 03-thales.qmd:thales-2 – Feldbeschriftung nennt „Winkel bei C“, Text ohne Gradzeichen im Feld (Länge in m / Grad): in Ordnung, nur uneinheitlich zu den übrigen Aufgaben, die „°“ hinter dem Feld haben.
- 01-winkelsumme.qmd:par-5 – Gleise/Straße: Antwort ist praktisch Abschreiben der Eingabe (spitz = a, stumpf = 180 − a); wirkt als Sachaufgabe schwach, ★ wäre passender als ★★.

## Test (04-test.qmd)
Rechnerisch alles korrekt (T1–T8 nachgerechnet), 20 Felder = 20 Punkte, 40 min passend. Deckt Neben-/Scheitelwinkel nicht direkt, Außenwinkel nur im Wimpel, Parallelogramm nicht ab (konsistent mit der B-Anmerkung: kein Test-Thema, das nicht geübt wurde). T6 hat je einmal <, =, > – gut; in der Übung (thales-3) kommt „=“ dagegen kaum vor (siehe B).

## Gesamturteil
Inhaltlich sauber, Zahlen und Skizzen stimmen; Lernschema und Test sind stimmig. Die beiden vom Autor gemeldeten Unsicherheiten sind berechtigt: thales-3 übt die Gleichheit praktisch nicht (Zufallsregel anpassen), und das Parallelogramm in misch-5 braucht Skizze und eine zur Lektion passende Lösung; der Außenwinkel ist ohne Erklärung noch vertretbar, ein Merkesatz wäre besser. Keine A-Befunde.
