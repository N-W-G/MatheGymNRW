# Befunde k12-steck (klasse-12/02-steckbrief)

Rechnungen, Lösungen und Zufallsregeln nachgeprüft: kein Rechenfehler. native-pruefen: 45 Aufgaben, 559 Varianten, 0 Fehler. Kein Browserlauf.

## A
- `05-test.qmd:k12-steck-test-7` – „Brüche oder Dezimalzahlen“: a = -1/36 ist als Dezimalzahl nicht exakt eingebbar, ein gerundeter Wert zählt voraussichtlich als falsch (Klausur, 4 P.). – „Gib a und b als gekürzte Brüche an.“

## B
- `02-gauss.qmd:k12-steck-py-gauss` – Der `.py-frei`-Block darunter enthält genau die zwei gesuchten Zeilen (k = M[z][s]/M[s][s], Zeilenupdate): Lösung zum Abschreiben. – py-frei ohne diesen Code (z. B. nur Matrizen nacheinander mit fest eingesetzten Faktoren ausgeben) oder `gauss` um eine andere Lücke (Rückwärtseinsetzen) stellen.
- `01-bedingungen.qmd` Merke „Eigenschaften übersetzen“ – Notwendig/hinreichend fehlt: f'(p)=0 und f''(p)=0 sehen wie gleichwertige Übersetzungen aus. – Ein Satz: „Bei Extrem- und Wendestellen sind die Gleichungen nur notwendig; nach dem Lösen Probe machen.“
- `03-steckbrief.qmd` Plan Punkt 4 – Probe nennt nur das Extremum. – Ergänzen: f''(p)<0 HP, >0 TP; Wendestelle: f'''(p) ≠ 0. Gleiches in `04:schar-5` (Lösung: f''' = 6 ≠ 0, also Sattelpunkt).
- `03-steckbrief.qmd:k12-steck-brief-2` – Ursprung, W(p|w) und Steigung m sind schon 4 Bedingungen; „a = …“ ist überzählig (widerspricht „so viele Gleichungen wie Unbekannte“), die Lösung nutzt w gar nicht. – „mit a = …“ streichen, a, b, c abfragen (d-Feld entfällt).
- `03-steckbrief.qmd:k12-steck-brief-3` – a ist in jeder Variante 2. – `a = {1,2,3}`, b, c, yu, yv mit a skalieren.
- `03-steckbrief.qmd:k12-steck-brief-4` – h=3, L=2 gibt eine Rutsche mit über 60° Gefälle. – `L = {4,5}`, h = {1,2} (oder L so groß, dass h/L ≤ 0,5).
- `01-bedingungen.qmd:k12-steck-5` (Brücke) – ⭐, aber eine einzige Einsetzung (★). – Als ★ einordnen oder a und Höhe an anderer Stelle mitfragen.
- `04-scharen.qmd:k12-steck-schar-4`, `ort-2` – lineare Gleichung bzw. nur t durch x ersetzen: ★ statt ★★.

## C
- `04-scharen.qmd` py-frei Schar: „Welche Spalte“ – es bleiben zwei gleich (x=0 und x=4): „Welche Spalten“.
- `01:k12-steck-3` fragt fast wörtlich das Vorgemacht ab (Grad 4 achsensymmetrisch); `k12-steck-2` ebenso (Extrempunkt = 2 Bedingungen).
- Matrix x=1,2,3 (a+b+c, 4a+2b+c, 9a+3b+c) kommt in Vorgemacht, Python, gauss-3 und Test 3 vor; `gauss-6` Antwort 3;1;2;3 ist ratbar.
- `02:k12-steck-gauss-7`: statt „in Ordnung“ besser „haben vorne keine Null“.
- `03:k12-steck-brief-5`: w=2 mit k=5 gibt eine sehr steile Flugbahn; w = {4,5}.

## Urteil
Fachlich sauber und die Schritte (Ansatz, Bedingungen, LGS, Probe) sind gut aufgebaut; alle Gauß-Schritte, Scharen, Ortskurven und der Test (20 P.) stimmen. Vor dem Merge sollten die Testangabe in Aufgabe 7, die verratene Python-Lösung und der Hinweis „notwendig, nicht hinreichend“ behoben werden.

## Nachbesserung
Erledigt: A (test-7), alle B (py-frei Gauß ohne Lösungscode, notwendig/hinreichend, Probe im Plan und schar-5,
brief-2/3/4, k12-steck-5 jetzt mit Umkehrfrage nach der Breite, Sterne schar-4/ort-2).
Offen: alle C-Befunde. Kein Browserlauf.
