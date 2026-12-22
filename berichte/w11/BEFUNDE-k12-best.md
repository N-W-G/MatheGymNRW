# Befunde Klasse 12 · Von der Änderungsrate zum Bestand (Stichprobe)

## A – falsch / unlösbar / irreführend
- `02-aufsummieren.qmd:k12-best-sum-5` – Reihenfolge nicht eindeutig: D (Summe 0, x = a) braucht h nicht, D-B-E-A-C ist genauso richtig, wird aber als falsch gewertet. – D von h abhängig machen geht kaum sinnvoll; besser im Aufgabentext „Die Streifenbreite wird als Erstes berechnet.“
- `01-rekonstruktion.qmd:k12-best-rek-3` – Der Wert -60 ist im Graphen nicht ablesbar (Gitterlinien in 50er-Schritten, Wert steht nirgends sichtbar), damit auch der Endbestand nicht. – Auf -50 ändern (Punkte `309,168 396,168`, aria-label anpassen, Endbestand 200, Lösung „50 + 100 = 150“).

## B – Didaktik
- `01-rekonstruktion.qmd:k12-bestand-5` – identisch mit dem Vorgemacht „Orientierte Flächen“ (4 - t auf [0; 6], Ergebnis 6 steht darüber). – Andere Gerade/Grenze, z. B. r(t) = 6 - 2t auf [0; 5] ist im Test belegt, also etwa 3 - t auf [0; 8] (Ergebnis -8).
- `.py-frei` zu `k12-best-py-bestand`, `-bilanz`, `-ifunk` – die Schleife enthält wörtlich die fehlende Zeile der `.py-aufgabe` (`b + rate*dauer`; `orientiert += a; inhalt += abs(a)`; Mittelpunktssumme); beim Stilwechsel nur abzuschreiben. – `.py-frei` anders rechnen lassen (z. B. `sum(...)` mit Ausgabe zum Deuten) oder bewusst akzeptieren. `-trapez` zeigt den Weg nur indirekt (Mittelwert links/rechts), unkritisch.

## C – Kleinigkeiten
- `03-integralfunktion.qmd:k12-best-int-5` – „ist bei t = 0 leer genug zum Laden“ holprig → „hat bei t = 0 genug freien Platz“.
- `k12-best-int-5` – bis 30 kWh ist für einen Heimspeicher groß → p = 2..3.
- `04-test.qmd` – 40 min für 13 P. sehr großzügig → ca. 25–30 min.

## Gesamturteil
Rechnerisch stimmen die geprüften Musterlösungen, Testwerte, Vorzeichen/orientierten Flächen, Summenwerte, die Rundung in sum-7 und die Einheiten. Der Test deckt alle drei Teilbereiche ab. Zu beheben sind vor allem die mehrdeutige Ordnen-Aufgabe und der nicht ablesbare Graphwert. Nicht geprüft: Browser, native Prüfung.

## Stand Nachbesserung
Erledigt: beide A, B `k12-bestand-5` (jetzt 3 - t auf [0; 8]).
Offen: B `.py-frei` zu py-bestand/-bilanz/-ifunk (kein Einzeiler), alle C.
