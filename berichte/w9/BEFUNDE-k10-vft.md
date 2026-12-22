# Befunde k10-vft (Prüfer)

Geprüft: 01–03 alle Lösungswege, alle SVG-Zahlen, Test komplett, 04 Stichprobe. native-pruefen: 80 Aufgaben, 0 Fehler (findet die folgenden Regelfehler nicht). Keine Browserläufe.

## A – falsch / unmöglich

- `02-baum-und-tafel.qmd:k10-vft-30` – Unmögliche Gruppen (100 Personen, z. B. |A|=80, |B|=70, beide 30 → Vereinigung 120); 8 der 30 Pool-Varianten betroffen. → `#|   bedingung: sa + sb - k <= 100` ergänzen.
- `03-formel-unabhaengigkeit.qmd:k10-vft-38` – Unmögliche Werte, weil R ohne F größer als „ohne F“ sein kann (F=80 %, davon 50 % Roller, Roller gesamt 80 % → 40 % ohne F mit Roller, nur 20 % ohne F). Im Pool z. B. (60,50,80), (80,60,80). → `#|   bedingung: pr - k <= 100 - pf` ergänzen (k vorher definiert).
- `01-vierfeldertafel.qmd:k10-vft-14` – Musterlösung behauptet bei „unmöglich“-Varianten Falsches: „P(A∪B) = p+q−r ≤ 100 %“ auch bei 150 % (oder negativem Wert, z. B. 30/30/80), ebenso „0 ≤ 80 ≤ 30“ als gültige Kette. → Neutral formulieren: „Möglich nur, wenn untere Grenze ≤ P(A∩B) ≤ obere Grenze. Untere Grenze: max(0, p+q−100) = …, obere: min(p,q) = …; gegeben ist r. Also Code …“ und den Vereinigungs-Halbsatz streichen.

## B – Didaktik

- `01-vierfeldertafel.qmd:k10-vft-19` – „Wie klein kann P_A(B) höchstens werden …“ ist widersprüchlich. → „Wie groß ist P_A(B) mindestens? (kleinstmöglicher Wert, 3 Stellen)“.
- `03-formel-unabhaengigkeit.qmd:k10-vft-41, -42, -44` – Musterlösung endet mit „Gleich? … Code x“ und sagt nicht, ob gleich oder verschieden. → Vergleich ausschreiben („gleich → unabhängig“ / „≠ → abhängig“, z. B. über eine Text-Variable in der Zufallsregel).
- `01:k10-vft-2, -3`, `02:k10-vft-5, -35` – Hinweis liefert den fertigen Ansatz mit allen Zahlen. → Nur auf Grundgesamtheit/Idee verweisen (bei -35: „Vergleiche die Anzahl der Positiven mit und ohne X“).
- `02:k10-vft-34` – Lösung spricht von „0,95 von 100 Personen“. → mit 10 000 Personen rechnen (b·z bzw. (100−b)(100−z) Positive).

## C – Kleinigkeiten

- `01:k10-vft-1, -2, -3, -17` – viermal derselbe Rad/Helm-Kontext (dazu `02:k10-vft-20`); „(z. B. beim Skaten)“ verwirrt. → -3 anderen Kontext, Klammer streichen.
- `03:k10-vft-39` – Lösung nutzt „A“ für Auto, ohne es einzuführen.
- `05-test.qmd:k10-vft-test-1` a) – Ergebnis 96 = gegebene Zahl 96 (E gesamt), lädt zum Abschreiben ein. → z. B. 100 E-Räder (dann b 46, c 44, d 140).
- `_svg/bus_leer.html` – wird nirgends eingebunden.

## Gesamturteil

Die Rechnungen, Musterlösungen der festen Aufgaben, alle SVG-Baumzahlen und der Test stimmen; Aufbau und Lernschema sind schlüssig. Es gibt drei echte Fehler in Zufallsregeln bzw. -lösungen, die der automatische Prüfer nicht sehen kann und die schnell zu beheben sind. Danach ist das Themenfeld aus meiner Sicht freigabefähig.

## Nachbesserung

Erledigt: alle A- und B-Befunde. Offen (C, nicht bearbeitet): gleicher Rad/Helm-Kontext (01:-1,-2,-3,-17), 03:-39 „A“ nicht eingeführt, test-1 a) Ergebnis = gegebene Zahl, `_svg/bus_leer.html` ungenutzt. Keine Browserläufe.
