# Befunde k11-kurv (klasse-11/05-kurvendiskussion)

Alle Iterationswerte, Rundungen und Testantworten in 04 und 05 nachgerechnet: korrekt.
native-pruefen: 56 Aufgaben, 489 Varianten, 0 Fehler. Keine Browserläufe.

## A – falsch / unlösbar / irreführend

1. `04-suchverfahren.qmd:k11-kurv-gd-7` – „kleine Schrittweite“ ist nicht festgelegt, das Ergebnis hängt davon ab.
   Mit η = 0,05 gilt von x0 = -3: x1 = -3 - 0,05·(-60) = 0, das Verfahren bleibt am Hochpunkt stehen (Antwort 0 statt -2);
   mit η = 0,1 springt es auf 3 und läuft nach +2.
   Vorschlag: „mit der Schrittweite η = 0,01“ in die Aufgabe schreiben (von -3: x1 = -2,4, weiter nach -2; 0,5 nach 2).

2. `03-untersuchung.qmd:k11-kurv-un-6` – Das Programm druckt „Hochpunkt“/„Tiefpunkt“, verlangt wird „HP“/„TP“ (string_ci):
   wer „Tiefpunkt“ tippt, bekommt „falsch“. Zudem ist die Antwort ohne Verstehen klar (einfach vertauschen).
   Vorschlag: andere Fehlersuche, z. B. „In welcher Zeile steht die falsche Bedingung / welchen Wert hat f''(0), welche Zeile
   führt das korrigierte Programm aus?“ mit Feldern Zeilennummer + Zahl; oder einen Fehler einbauen, der nicht durch Tauschen lösbar ist
   (z. B. `f1(s) > 0` statt `f2(s) > 0`, Frage nach Zeile und richtigem Funktionsnamen).

3. `04-suchverfahren.qmd:Vorgemacht §1 (weg-python)` – „Führe das Programm aus: Wie verändert sich die Breite … von Zeile zu Zeile?“
   Im Standardstil (py-aufgabe) gibt der Startcode wegen `break` nur EINE Zeile aus und keine Breite. Stimmt nur für py-frei.
   Dasselbe Muster: §2 „beobachte, wie schnell sich x nähert“ (Startcode druckt zehnmal 0), `01` §1 (Ausgabe „None“),
   `01` §2 „welche Zeile ist der Hochpunkt“ (nur Kandidaten), `03` („ordne jede Ausgabezeile zu“: nur ein dict mit leeren Listen).
   Vorschlag: Beobachtungssatz jeweils IN den `.py-frei`-Block ziehen; in `.py-aufgabe` nur den Arbeitsauftrag.

## B – Didaktik

4. `02-wendepunkte.qmd:k11-kurv-wp-6` – Nicht eindeutig: „B: Stelle in f einsetzen“ und „A: Vorzeichenwechsel prüfen“ sind in beiden
   Reihenfolgen korrekt (C, D, B, A rechnet richtig). Vorschlag: B zu „Nur für bestätigte Wendestellen den y-Wert berechnen“.
5. `03-untersuchung.qmd:k11-kurv-un-5` – Abtippen: alle fünf Antworten stehen in genau der Feldreihenfolge in der Ausgabe.
   Vorschlag: Zeilen tauschen (Tiefstelle zuerst, f''-Werte bleiben) und statt eines y-Werts etwas Gefolgertes fragen (Wendepunkt ist
   dann nicht ablesbar: Zeile 3 ohne f(0) lassen oder Monotonie-Intervall erfragen).
6. `04-suchverfahren.qmd:§1 weg-tr Punkt 3` – `solve` ist nicht „das eingebaute Suchverfahren“: das CAS löst x²-2=0 exakt und liefert ±√2.
   Vorschlag: „Kontrolle: solve liefert die exakten Lösungen ±√2 (ctrl+enter für den Dezimalwert); im Intervall [1;2] liegt √2.“
7. `04-suchverfahren.qmd:k11-kurv-bis-7` – Alle drei Schritte gehen nach links ([4; 4,125]), mit „immer links“ erratbar, a = 4 steht in der Aufgabe.
   Vorschlag: 120 Liter (f = x³+2x²-120): 4,5 → links, 4,25 → rechts, 4,375 → links, Ergebnis [4,25; 4,375]; Hinweis/Lösung anpassen.
8. `04-suchverfahren.qmd:§2 weg-tr (und §1 Punkt 2)` – `ans`-Befehl und `f1(m)` stehen fest im Lektionstext statt in `taschenrechner.yml`;
   beim Gerätewechsel nicht zentral reparierbar. Vorschlag: Kürzel (z. B. `ans`, `fwert`) in die yml aufnehmen.

## C – Kleinigkeiten

- `05-test:k11-kurv-test-6` (x²-7) ist als Variante von bis-3 wortgleich möglich; test-2 (x³-27x+4) fast dieselbe Funktion wie un-5.
- `04` Vorgemacht Gradient: „Die Schritte … nähern sich 4“ → „Die Schritte werden kleiner, die x-Werte nähern sich 4“.
- `04` Bisektion py-aufgabe: wer `break` entfernt, bevor a/b gesetzt werden, erzeugt eine Endlosschleife; Hinweis „break erst danach entfernen“.
- `04` Merkkasten Gradient: „findet nur ein Tal in der Nähe des Starts (lokales Minimum)“ ergänzen; Seite ist mit 15 Aufgaben lang, aber vertretbar.

## Gesamturteil

Fachlich solide: Iterationswerte, Konvergenzaussagen (bis auf gd-7), Python-Tests und CAS-Befehle tragen, als Oberstufen-Vorlage geeignet.
Vor dem Kopieren auf weitere Themen die drei A-Punkte beheben, vor allem die Regel „Beobachtungsauftrag gehört zum Programm, das ihn
wirklich zeigt“, außerdem Fehlersuche-Aufgaben nie als bloßen Tausch bauen.

## Stand Nachbesserung

A 1-3 und B 4-8 erledigt. Offen: alle C-Punkte.
