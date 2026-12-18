# Befunde Klasse 8 Grundlagen (k8-grund), Stichprobe

Gebaut: `quarto render klasse-8/00-grundlagen` ok. `native-pruefen.py` ohne Argument: 5 Seiten, 60 Aufgaben, 1125 Varianten, 0 Fehler (Hinweis: `wk-9` hat nur 15 Varianten im Pool, 5 x 3 Kombinationen, also kein Fehler).
Geprüft: Eingangstest komplett (alle 9 Aufgaben nachgerechnet), 01-terme-gleichungen (alle Regeln), 03-prozente (alle Regeln, Pool-Stichproben), 04-wahrscheinlichkeit (wk-6 bis wk-10).

## A (falsch/unlösbar/irreführend)

Keine.

## B (didaktisch/Lehrplan/Sterne/Realismus)

- 01-terme-gleichungen.qmd:k8-grund-tg-12 – Umfang `2*(a x + b) + 2c` ist mit ★★★ zu hoch eingestuft: ein Schritt Sachkontext, zweimal Ausmultiplizieren, kein Vorzeichenwechsel; leichter als tg-11 und tg-1 (5x-3(x-2)). Vorschlag: ★★ setzen (oder ein Flächenterm `c*(ax+b)` ergänzen, wenn ★★★ bleiben soll).
- 01-terme-gleichungen.qmd:k8-grund-tg-11 – ★★★ ist grenzwertig: Es sind zwei einfache Klammern mit Plus davor und eine mit Minus (Teil b), kaum schwerer als tg-1/tg-10. Vorschlag: ★★ oder Teil b mit Minus vor der zweiten Klammer (`c x - k(x - a) + m`) schwerer machen. Die Bedingung `k*a > m*b` ist korrekt (Konstante bleibt positiv).
- 04-wahrscheinlichkeit.qmd:k8-grund-wk-10 (Knobel „Zwei Würfel“) – Greift nur leicht auf mehrstufige Zufallsexperimente vor, weil die 36 Paare vorgegeben sind und nur Laplace mit Abzählen nötig ist. Rechnerisch richtig (6/36 = 1/6, 1/36), Hinweis passt. Vorschlag: so lassen; den Satz „Es gibt 36 gleich wahrscheinliche Ergebnispaare“ unbedingt behalten, ohne ihn wäre es ein Vorgriff auf 8.1.
- 03-prozente.qmd:k8-grund-pr-2 und 04-wahrscheinlichkeit.qmd:k8-grund-wk-7 – Der Hinweis „mit oder ohne Prozentzeichen eingeben“ passt nicht zum Layout: Hinter dem Feld steht schon ein festes ` %`. Schüler wissen nicht, ob sie `25%` ins Feld tippen sollen (und ob dann „25%%“ entsteht). Vorschlag: Satz streichen oder ersetzen durch „Gib nur die Zahl ein, das Prozentzeichen steht schon da.“ Prüfen, dass das Feld `25%` tatsächlich akzeptiert, falls der Satz bleibt.

## C (Kleinigkeiten, höchstens 5)

- 03-prozente.qmd:Aufgabe 1 trägt das Label `k8-grund-tg-3` (Präfix `tg` statt `pr`, passt zur Datei nicht). Eindeutig, daher nur kosmetisch; besser `k8-grund-pr-0`.
- 01-terme-gleichungen.qmd:tg-16 und Eingangstest Aufgabe 4: gleicher Kontext (Handytarife, „bei wie vielen GB“). Vorschlag: einen der beiden auf Fitnessstudio/Streaming umstellen.
- 01-terme-gleichungen.qmd:tg-16 – „Stelle eine Gleichung auf“ wird nicht geprüft (nur das Ergebnis). Vorschlag: „Löse mit einer Gleichung“ oder Satz streichen.
- 01-terme-gleichungen.qmd:tg-16 – Mit p1 bis 5 € je GB und Grundgebühren bis 36 € nicht ganz realistisch. Vorschlag: p1 = 2..3 oder Preis je „GB“ durch „Minute/Stunde“ ersetzen.

## Geprüft ohne Befund

- Eingangstest: Alle 9 Aufgaben stimmen (x=5, 4, 11; Tarif 6 GB; 7,50 € / 6 h; 36 / 25 % / 250; 60 € / 20 %; 1/2, 4/5; 30). Die `thema:`-Pfade existieren alle und passen zur Aufgabe (Ordnerpfade für Aufgabe 5 `klasse-7/01-zuordnungen` verweisen auf das ganze Kapitel, passend, da proportional und antiproportional gemischt). Abdeckung der fünf Teilbereiche gut; für 9 Aufgaben sind die Punkte-/Zeitangaben nicht nötig, da „ohne Note“.
- tg-11/tg-12: Formeln und Lösungswege richtig, Eingabeformat über `form: simplified/expanded` und Beispiel in der Einleitung ausreichend. Abtipp-Fallen: Reihenfolge `3*x+6` vs. `6+3*x` wird laut `simplified` normalisiert; in tg-9c ergibt sich `d+e-x`, das Feld akzeptiert vermutlich auch `-x+...`, bitte einmal im Browser gegenprüfen.
- Prozente: Alle Zufallsregeln liefern ganze Zahlen (pr-1 bis pr-10, G*p stets durch 100 teilbar), Kommaschreibweise in Lösungen korrekt (`0{,}25`), `pr-5` (Akku: Anzeige = Restanteil) richtig und mit Hinweis abgesichert.
- wk-9: n - 2r immer positiv, Lösung stimmt (5+2 / 14 = 1/2 bei n=14, r=5 sogar 4 rote nötig, passt).

## Gesamturteil

Inhaltlich sauber: keine falschen oder unlösbaren Aufgaben, alle Pools rechnerisch korrekt, Lehrplan (Wiederholung Kl. 7) und Alter passen. Offen sind nur Sterne bei tg-11/tg-12, die Prozentzeichen-Hinweise bei pr-2/wk-7 und der Knobel „Zwei Würfel“, der mit vorgegebenen 36 Paaren vertretbar ist. Nach den B-Anpassungen freigabefähig.

## Nachbesserung

Erledigt: tg-11/tg-12 auf ★★, Prozentzeichen-Hinweise pr-2/wk-7 ersetzt, tg-9c akzeptiert -x+12 (geprüft). Offen: wk-10 bleibt, C-Befunde nicht bearbeitet.
