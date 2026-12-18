# Befunde k7-wahr (Stichprobe: 01, 03, 04-test; 02 nur Toleranzen)

Natives Prüfen: 48 Aufgaben, 371 Varianten, 0 Fehler. Eingaben mit dem Checker getestet (exact: 0.5 fuer 1/2 -> not_exact, 50% -> error; equivalent/numeric: Bruch und Dezimalzahl gleichwertig, Prozentzeichen im Feld immer "error").

## A (irrefuehrend)
- 03-laplace:k7-wkt-laplace-3 (Ass, 1/8), k7-wkt-laplace-2 (3/10), k7-wkt-laplace-4 (3/5), k7-wkt-laplace-5 (1/2), k7-wahr-lap-8 (35/36), k7-wahr-mix-1 (1/3), k7-wahr-mix-3 (1/2, 1/2) sowie 04-test:k7-wahr-test-6 (2/5, 3/5, 3/5) – `mode: exact`, aber die Aufgabe verlangt weder "als Bruch" noch "gekuerzt". Richtige Antworten 0.5, 0.125 oder 12,5 % werden nicht akzeptiert (0.5 -> not_exact), ungekuerzt (4/32) ebenfalls. Genau die Gleichwertigkeit Bruch/Dezimal/Prozent soll in Kl. 7 aber gelten. Vorschlag: `mode: equivalent` (nimmt 1/8, 0.125, 4/32), oder bei Pflicht-Bruch den Text ergaenzen ("als gekuerzten Bruch"). Prozent-Eingabe im Feld ("12,5%") liefert immer "error": entweder Prozentzeichen-Support im Checker oder in Feldern ein "(Bruch oder Dezimalzahl)" nennen.
- 03-laplace:k7-wahr-lap-5 (Gegenereignis, pool) – exact, aber "gekuerzt" fehlt; bei z. B. 2/10 -> 8/10 muss 4/5 getippt werden, ohne Hinweis. Text um "(vollstaendig gekuerzt)" ergaenzen (wie lap-1, lap-7) oder mode equivalent.
- 04-test:k7-wahr-test-6 – Test ohne Hinweis zur Form: 0.4 fuer P(rot) wird als falsch gewertet (siehe oben). Im Test besonders kritisch, weil kein Hinweis/keine Wiederholung.

## B (wichtig)
- Abtipp-Falle fehlt/schwach: k7-wahr-zuf-1 (Antwort = n, steht im Text), k7-wahr-zuf-9 zweites Feld "moegliche Ergebnisse" = t (Angabe), k7-wahr-lap-1 bei ggT 1 (n=8,k=3 -> 3/8, wird nur aus Angaben abgetippt), k7-wahr-lap-4 (g/n direkt), k7-wahr-test-3 Feld 1 (12/40 = Angabe). Bei zuf-1 und zuf-9 b) ist das als Einstieg vertretbar; besser: zuf-1 mit Zusatz (z. B. "Felder 1 bis n, aber das Feld 0 gibt es auch") oder Felder entfernen. Test-3 a): "gekuerzt angeben" (3/10) verlangen und `mode: exact`.
- 03-laplace:k7-wahr-mix-3 – P(blau) = P(nicht blau) = 1/2: Felder austauschbar, Gegenereignis nicht erkennbar. Z. B. 5 blaue, 4 weisse, 3 schwarze Socken -> 5/12 und 7/12.
- 03-laplace:k7-wahr-mix-5 – Titel "Entscheide: Laplace oder nicht?", aber Würfel ist ausdruecklich fair; nichts zu entscheiden. Vorschlag: unfairer Fall ergaenzen (z. B. Reissnagel) oder Titel aendern. Toleranz 5 % fuer P=0.5 zu grosszuegig (0.52 ok); fuer Laplace-Werte `mode: exact`/equivalent ohne Toleranz, Feld 2 nur 300.
- 03-laplace:k7-wahr-mix-4 – `tolerance: 0.1` absolut ist ok; aber mode numeric: "1/5" bei P in % -> falsch (ok); Feld "Anzahl Zahlen" 10.1 wird akzeptiert – eher `tolerance: 0` setzen.
- 04-test:k7-wahr-test-8 – 5 % Toleranz auch bei b) (95-105 gilt als 100): b) ist ein exakter Laplace-Wert; Toleranz nur fuer a) (0.41-0.45 ok).
- 04-test:k7-wahr-test-5 – field-labels "gerade, Zahl ueber 4, 7" passen nicht zu den vier Feldern (gerade / groesser als 6 / durch 3 / 9). Korrigieren: "gerade, groesser als 6, durch 3 teilbar, die Zahl 9".
- 01-zufallsexperimente:k7-wahr-zuf-5 (Ziehen ohne Zuruecklegen, n(n-1)): greift Kombinatorik vor (KLP Kl. 7 nur Ergebnismengen/Baumdiagramm einfach), ist aber mit Hinweis loesbar. Als ★★★ vertretbar; Wert zuf-5 gerne behalten, aber im Hinweis "Baum: n Aeste, jeder mit n-1" und kein Vorgriff auf Formeln.
- 03-laplace (18 Aufgaben, 3 Teilbereiche): Spanne ok, nicht zu viel; aber lap-2 (Prozent) und lap-4 (Los/Prozent) sind fast identisch -> eine durch Aufgabe mit Dezimalzahl-Eingabe ersetzen (z. B. "als Dezimalzahl").
- 03-laplace:k7-wahr-lap-3 (Umkehraufgabe) – mit Hinweis "Anteil mal Gesamtzahl" kaum ★★★; Stern auf ★★ oder Hinweis neutraler.
- 04-test: Punkte 25, Zeit 30 min plausibel; Gegenereignis nur als Teil von Aufgabe 6 (ok).

## C
- 01:k7-wahr-zuf-8 b) gibt dieselbe Zahl wie a) – gewollt, aber im Text erwaehnen "nicht grün = rot oder blau" erst in der Loesung; ok.
- 02:rel-7 Toleranz 5 % passt zu "ungefaehr"; rel-8 1 % bei 10000 – knapp, aber Lösungsweg rechnerisch exakt: ok.
- 04:test-7 "erwartete Nieten ... 8": "ungefaehr" und genau 8 verlangt; Toleranz 0 ok, nur Wortlaut "ungefähr" streichen.
- Hinweise im Test fehlen (Konvention), Loesungen knapp, in test-6 "ebenso 9/15" fuer "gelb oder gruen" nicht ausgeschrieben.

## Gesamturteil
Inhaltlich sauber (alle Musterantworten und Loesungen stimmen, Zahlenbereiche und Bedingungen der Pools passen). Hauptproblem ist die Eingabeform: viele `exact`-Felder ohne Formvorgabe weisen Dezimal-/Prozentantworten und ungekuerzte Brueche ab. Die Abtipp-Falle ist in einigen Zufallsaufgaben (zuf-1, lap-1, test-3) offen. Mit mode-Wechsel und kleinen Textkorrekturen ist das Themenfeld schnell abgeschlossen.

## Offen (nicht bearbeitet)
C-Befunde; mix-5 ohne unfairen Fall; test-5/zuf-5/lap-3 (Sterne, Hinweis); lap-2/lap-4 aehnlich; Prozent-Eingabe im Checker; test-7 Wortlaut ungefaehr.
