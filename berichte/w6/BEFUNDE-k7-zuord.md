# Befunde k7-zuord (Stichprobe: 00-darstellen, 03-dreisatz, 04-test)

Native Prüfung: 55 Aufgaben, 525 Varianten, 0 Fehler. Alle Musterlösungen und Zufallsregeln nachgerechnet, keine falsche Lösung gefunden.

## A (falsch/unlösbar/irreführend)
keine

## B
- 00-darstellen:k7-zuord-dar-9 und dar-6 – Der Plotter zeigt unter dem Graphen die Gleichung als Knopf (`.fp-eq`, auch bei `bearbeiten: false`, nur disabled). Bei „Term aus dem Graphen“ (f(x) = 1,5x + 3) steht die Lösung also direkt sichtbar da; bei dar-6 steht 2x + 10 dort. Das Ablesen ist dann nur noch Abschreiben. Vorschlag: Gleichung für diese Plots ausblenden (neue Option im Plotter, z. B. `#| gleichung: aus`), oder einen anderen Plot nehmen, bei dem der Term nicht gezeigt wird. Ohne das bleibt Aufgabe 9 trivial.
- 00-darstellen:dar-6/dar-9 (Ablesegenauigkeit) – Der Plotter hat `grid: false` und nur Achsen-Ticks. Werte wie y(15) = 40 (Achse bis x = 50, Hochwert bis 110) oder m = 1,5 aus Pixelablesen sind ungenau. Die Zahlen selbst gehen auf (ganzzahlige Gitterpunkte: dar-6 x = 0, 15, 45; dar-9 x = 0, 2, 4, 10), aber „Werte durchgehen“ liefert die Zahlen ohnehin exakt. Vorschlag: im Hint auf „Werte durchgehen“ bzw. die Punkte bei geraden x-Werten verweisen, und bei dar-6 statt x = 15 einen Wert nehmen, der klar auf einer Ticks-Marke liegt (z. B. 10 oder 20, Ergebnis 30 bzw. 50).
- 04-test:k7-zuord-test-1 – Zahlen (0|4), (1|7), (2|10), (3|13) sind identisch mit dem Vorgemacht-Beispiel „Skatepark“ in 00-darstellen (Term 3x + 4, y(10) = 34). Wer das Beispiel gemerkt hat, rechnet nichts. Vorschlag: andere Zahlen, z. B. (0|5), (1|7), (2|9), (3|11), y(10) = 25.
- 04-test: deckt „Graph ablesen“ (Teilbereich 2 von 00-darstellen) gar nicht ab; test-2 ist reines Einsetzen. Vorschlag: test-2 durch eine Graphenaufgabe (Plotter ohne Gleichung oder SVG) ersetzen, oder test-2 in „Punkt auf dem Graphen? / Wert aus Term“ umbauen.
- 03-dreisatz:k7-zuord-drei-15 (Taxi, „keins von beiden“) – Inhaltlich richtig (9/4 ≠ 15/8, also weder proportional noch antiproportional; Rechnung 6 € / 4 km, 12 € / 8 km, + 3 € = 15 € stimmt). Aber die Aufgabe nennt die Lösungsstrategie fast vollständig („Rest ist proportional“) und die Art „3“ wird in keinem anderen Dreisatz-Beispiel geübt (Vorgemacht Teil 3 kennt nur 1/2). Vorschlag: im Einleitungstext von Teil 3 einen Satz „Manchmal ist es keins von beiden, z. B. wenn ein fester Grundpreis dabei ist“ ergänzen, damit die Zuordnung 3 nicht aus dem Nichts kommt. Die Aufgabe selbst behalten, passt als ★★★.
- 03-dreisatz:k7-zuord-drei-4 (Moped) – Verbrauch 0,06–0,08 l/km = 6–8 l/100 km ist für ein Moped unrealistisch (real ca. 2–3 l/100 km). Vorschlag: r = {0.02, 0.025, 0.03} (v bei s = 100, 200, 300, 400 ganzzahlig prüfen) oder „Auto“ statt „Moped“ und Emoji 🚗.

## C
- 00-darstellen:dar-3b – „Geburtstag → Schülerinnen, die an dem Tag Geburtstag haben“ ist keine Zuordnung zu einem Einzelwert, die Begründung „oder niemand“ passt nicht zum Eindeutigkeitsbegriff. Vorschlag: „Geburtstag → Name einer Schülerin, die an dem Tag Geburtstag hat“.
- 03-dreisatz:Vorgemacht Teil 3 – Der Satz „(Bei mehr Zeit gibt es für eine Spielerin entsprechend mehr.)“ ist redundant; weglassen.
- 03-dreisatz:drei-8 – Ergebnisse bis 36 Rechner (a = 6, t = 12, t2 = 2) wirken unrealistisch; t2 auf {3, 4, 8, 9} beschränken.
- 03-dreisatz:drei-6 – m = 20 Personen in einer Hütte unrealistisch; m aus {2, 3, 10, 12, 15} reicht.

## Gesamturteil
Inhaltlich sauber: alle Lösungen, Bedingungen und Grenzfälle der Zufallsregeln stimmen, das Lernschema (Vorgemacht, dann 5 steigende Aufgaben, Knobel) ist gut und die Aufgaben mischen die Rechenarten sinnvoll. Der wichtigste Punkt ist, dass der Plotter die Gleichung selbst anzeigt und damit die Ablese-Aufgaben (v. a. dar-9) trivialisiert. Der Test hat eine kopierte Zahlenreihe und lässt das Graphenlesen aus. Taxi-Aufgabe (drei-15) ist korrekt, braucht nur eine kleine Hinführung auf „keins von beiden“.

## Offen (C nicht bearbeitet)
dar-3b, drei Vorgemacht Teil 3 Satz, drei-8, drei-6.
