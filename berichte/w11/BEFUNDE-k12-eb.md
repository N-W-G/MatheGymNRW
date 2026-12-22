# Befunde k12-eb (klasse-12/06-ebenen)

## A
keine

## B
1. 03-schnitt.qmd:k12-eb-winkel-5 – Feld 1 ("Die 60° sind ... richtig sind das _[60]°") wird nur abgetippt (§9). Vorschlag: Satz streichen; Fehler wählen lassen (cos statt sin) oder andere Zahlen ohne vorgegebenen Winkel erfragen, nur sin α und α.
2. 02-koordinatenform.qmd:k12-eb-normal-3 (Feld n1), k12-eb-koord-1 (Feld d), 05-test.qmd:k12-eb-test-3 (Feld c) – vorgegebene Werte sind Antwortfelder, Abtippen zählt als richtig (§9). Vorschlag: Werte fest in die Formel schreiben, Feld entfernen (auch field-labels).
3. 02-koordinatenform.qmd:k12-eb-normal-1 – n·v = 2c+2d ist nie 0, "Ist n Normalenvektor?" ist immer nein und wird gar nicht abgefragt. Vorschlag: in etwa der Hälfte der Varianten beide Produkte 0 und ein Feld ja/nein (1/0) ergänzen.
4. 01-ebenengleichungen.qmd:k12-eb-param-5 – AB liegt nur in x-Richtung, D = (x von B, y/z von C) lässt sich ablesen; Variable k ist unbenutzt. Vorschlag: B mit eigener z- oder y-Verschiebung (schiefes Parallelogramm).

## C
- 04-ebenen-lk.qmd:k12-eb-lage-2 – Anzeige "1z" bei Koeffizient ±1 ("x - y + 1z = 1"); Betrag 1 weglassen.
- 03-schnitt.qmd:k12-eb-schnitt-3 – Fall A hat immer t = 0 (Stützpunkt liegt in E); d im Fall A um z. B. 2 verschieben.
- 01-ebenengleichungen.qmd:k12-eb-probe-3 – richtiger Punkt oft an der Lage der drei z-Werte erkennbar (mittlerer/kleinster); Abweichungen zufällig wählen.
- 03-schnitt.qmd:k12-eb-winkel-4 – Steigwinkel bis ca. 25° ist für ein Flugzeug steil; h kleiner wählen oder "Sportflugzeug/Drohne".

## Geprüft ohne Befund
Eindeutigkeit: Normalenvektor/Koordinatenform überall durch feste Komponente, d oder rechte Seite festgelegt; Parameterform durch Vorgabe der Vektoren. asin-Ersatz (dreimal Winkelhalbierung + atan-Reihe bis t^7): Winkel in den Pools höchstens ca. 77°, Fehler weit unter 0,001°, Toleranz 0,1 reicht. Test nachgerechnet (Aufg. 7: 38,247° -> 38,2). GK/LK passt zu PLANUNG (Normalenform und Ebenen-Lagen in LK-Lektion). Native Prüfung: 55 Aufgaben, 812 Varianten, 0 Fehler.

## Urteil
Fachlich sauber, keine falschen Lösungen gefunden. Nachzubessern sind vor allem die Abtipp-Felder und zwei Aufgaben, bei denen die Antwort ohne das geübte Verfahren ablesbar oder immer gleich ist. Test deckt die GK-Teile ab, Punkte und Zeit plausibel. Browser-/Python-Läufe wurden auftragsgemäß nicht geprüft.

## Nachbesserung
B 1–4 erledigt (rendern + nativ 0 Fehler, ohne Browser). Offen: alle C.
