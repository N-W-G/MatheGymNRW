# Befunde K9 02 Wurzeln und reelle Zahlen (Stichprobe: 02, 03, 04, 05-test)

## A (falsch / irreführend)

- 04-heron-verfahren.qmd:k9-wurzel-her-13 – Antwort ist **immer 0**: für alle a des Pools unterscheiden sich x1 und x2 auf Hundertstel (z. B. a=5: 2,25 / 2,24; a=10: 3,17 / 3,16). Die Aufgabe ist ein Ratespiel ohne Rechnen. – Vergleiche x2 und x3 (dort stimmen z. B. a=5, 10, 11 überein, a=2, 3 nicht) oder wähle Startwerte/Stelle (Tausendstel), sodass 0 und 1 vorkommen; per Regel prüfen, dass beide Fälle auftreten. Zusätzlich 1/0 durch ein Zahlenfeld ersetzen (z. B. „Wie viele Nachkommastellen stimmen überein?“ oder Wert von x3 eintragen).
- 02-irrationale-zahlen.qmd:k9-wurzel-ir-9 – Lösungstext sagt immer „periodische Dezimalzahl“, aber l=3, n=6 gibt 0,5 und l=9, n=6 gibt 1,5 (abbrechend). – Bedingung ergänzen (nur l/n, die wirklich periodisch sind: `bedingung: (l % 3) != 0` bei n=6, bei n=3/9 passt es) oder Satz neutral („Dezimalzahl, evtl. gerundet“).

## B (didaktisch / Lehrplan / Sterne / Realismus)

- 02:Aufgaben 1, 2, 3 (Code 1–4), 5 und 11 (1/0) – Nutzerfrage. Zumutbar, aber nur mit Legende **direkt an jeder Aufgabe**: Die Legende steht nur einmal vor Aufgabe 1, Aufgabe 2 und 3 haben keine, und die Wiederholung „4 = ℝ (irrational)“ ist missverständlich (ℝ enthält alles). – Legende in jeden Aufgabenkopf („1 = ℕ, 2 = ℤ, 3 = ℚ, 4 = ℝ“), bei Wahr/Falsch und irrational „1 = ja, 0 = nein“ direkt vor dem Feld. Besser auf Dauer: Auswahlfeld analog `setupVergleich` auch für feste Wortlisten (ℕ/ℤ/ℚ/ℝ, wahr/falsch, rational/irrational) als Erweiterung der Seite; als Zwischenlösung ist 1/0 für Wahr/Falsch ok, der 1–4-Code für Zahlenmengen eher die schlechtere Variante (Zahl 4 für ℝ ist unnatürlich, Fehler durch Vertippen am Code, nicht am Wissen).
- 02:k9-wurzel-ir-4 – Lösung erklärt „Reihe der Prüfungen 1/0“, Code kommt in der Aufgabe gar nicht vor, also unverständlich; zudem ★★★, aber leichter als Aufgabe 2, und das Kriterium „keine Quadratzahl ⇒ irrational“ wird erst in §3 eingeführt (§1 benutzt es schon). – Lösung: je Wurzel „√30: 30 keine Quadratzahl, irrational“ schreiben (`{{n1}}` mit Aussage), Sterne auf ★★, Kriterium kurz in §1 vorziehen.
- 02:k9-wurzel-ir-14 – Einleitung „Summe zweier irrationaler Zahlen kann rational sein“, aber b) ist ein Produkt. – b) ändern (z. B. √b + (−√b)) oder Überschrift „Rechnen mit irrationalen Zahlen mit rationalem Ergebnis“.
- 03-wurzelgesetze.qmd:§5 Päckchen – nur 2 Aufgaben (21, 22), Muster verlangt mind. 5; Aufgabe 22 (Nenner rational machen) wird nirgends erklärt (nur Hint) und liegt etwas jenseits des Kerncurriculums. – Entweder kurze „Vorgemacht“-Erklärung mit allgemeinem Fall a/√n = a√n/n ergänzen und als Knobel kennzeichnen oder in einen eigenen Abschnitt auslagern; Päckchen um 1–2 kleinere Päckchen (z. B. Wurzeln mit Dezimalzahlen, Vergleich) auf 4–5 Aufgaben ergänzen.
- 04-heron-verfahren.qmd:k9-wurzel-her-14 – „Quadratische Platte“ mit 12–35 m² ist für einen Tischler unrealistisch; n ist nur 1 oder 2 (a=15, 35: 1 Schritt, übrige 2), also ★★★ zu leicht. – Kontext Terrasse/Fliesenfläche, kleinere Toleranz (0,0005) oder a-Werte so wählen, dass 1, 2 und 3 vorkommen.
- 05-test.qmd:Aufgabe 8 – Überschrift „4 P.“, aber nur 2 Felder (Regel: Punkte = Felder). Gesamt laut Überschriften 26 P., tatsächlich 24 Felder. – auf „2 P.“ ändern oder 2 Felder ergänzen (z. B. Startwert und „andere Seite“).

Lehrplan: keine n-ten Wurzeln im Themenfeld gefunden (gehören zu 9.7, ok). Eine Rechenart je Teilbereich eingehalten; Päckchen 03/21 bewusst gemischt (ok). Beweisidee √2 (02:15) fachlich korrekt (p²=2q², p=2m, q²=2m², Widerspruch zur Kürzung). Heron-Rechnungen (a=2: 17/12, 577/408; 577²−2·408²=1) richtig.

## C (Kleinigkeiten)

- 04:k9-wurzel-her-3 – Text „auf 4 Nachkommastellen“, tolerance 0.001 – Text auf „3 Nachkommastellen“ ändern oder tolerance 0.0005.
- 04:k9-wurzel-her-11 – Lösung sagt „schon recht klein“, aber Abweichung bei a=7 ist 0,56, bei a=13 0,44. – „Je kleiner die Abweichung, desto besser“ neutral formulieren.
- 02:k9-wurzel-ir-10 – ★★★, aber die Felder geben den Rechenweg vor (10x−x=9, x=1). – ★★.
- 02:k9-wurzel-ir-15 – Feldlabels „p zum Quadrat, (2m) zum Quadrat, q zum Quadrat“ passen nicht zu den Werten 2 / 4 / 2. – Labels „Faktor bei q²“, „Faktor bei m²“, „Faktor bei m²“.
- 03:k9-wurzel-ges-5 – Hint nennt $r$, in der Aufgabe kommt kein r vor; k=8 im Pool (nicht vereinfacht). – Hint „Rechne rückwärts: das Quadrat des Ergebnisses“; 8 durch 10 ersetzen.
- 03:k9-wurzel-ges-13 – a=2,b=2 gibt 8 m² Skatefläche (Seite 2,8 m). – a ab 4.

## Gesamturteil

Inhaltlich sauber und lehrplankonform; Rechnungen und Pools stimmen bis auf die zwei A-Befunde (Heron-13 ist immer 0, ir-9 hat eine falsche Lösungsaussage). Die 1/0- und 1–4-Codes sind zumutbar, wenn die Legende an jeder Aufgabe steht; langfristig lohnt ein Auswahlfeld wie beim Vergleichszeichen. Teilbereich „Päckchen“ in 03 ist zu dünn, der Test hat eine falsche Punktangabe (Aufgabe 8).
