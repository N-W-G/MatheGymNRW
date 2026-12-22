# Befunde K13 Binomialverteilung (Stichprobe: 02, 03, 04, Test; 01 nicht geprüft)

Pfade relativ zu klasse-13/01-binomialverteilung/.

## A
- 04-sigma-prognose.qmd:k13-binom-prog-1 – n=600, p=0,3: Grenzen 157,999 / 202,001. Wer σ auf 11,22 rundet, erhält 158 / 202 statt 157 / 203 und wird als falsch gewertet. Vorschlag: `bedingung: abs(n*p - 1.96*s - floor(n*p - 1.96*s + 0.5)) > 0.01`.
- 02-kumuliert.qmd:.py-frei neben k13-binom-py-bereich – Text nennt „20 Versuche“ und „Wert aus der Rechnung“, Code nutzt n=15, p=0,4, x>=8; dazu gibt es keinen Rechenwert. Vorschlag: n, p = 20, 0.3 und `x >= 9` (Vergleich mit 0,1133).

## B
- 04:k13-binom-prog-4 – wortgleich zu 02-konfidenzintervalle/01-sigma-regeln.qmd:k13-konf-5 (±0,02, p=0,5, 2401, gleiche Lösung). Vorschlag: hier p=0,2, ±0,02 → n=1537 (Lösung und Hinweis anpassen). Auch prog-5c doppelt k13-konf-4 (n vervierfacht) – Aussage c ersetzen oder dort ändern.
- 04:k13-binom-sig-4 – Toleranz 0.005: Eingabe 1,645 liegt durch Gleitkomma knapp außerhalb (|1.645-1.64| > 0.005). Vorschlag: 0.006.
- 04:k13-binom-prog-2 – Wer wie im Merkkasten „nach außen“ rundet (0,259 / 0,341), liegt an bzw. über der Toleranz 0.001. Vorschlag: Toleranz 0.0015.
- 04:.py-frei neben k13-binom-py-sigma (ebenso py-prog) – enthält die Lösung der .py-aufgabe (mu, s, mu ± z·s), §9. Vorschlag: bei py-sigma nur exakte Anteile mit vorgegebenen Zahlengrenzen oder anderes Verfahren (Simulation ohne mu/s-Formel).
- 05-test.qmd – LK-Teil (σ-Regeln/Prognoseintervall, Lektion 04) kommt nicht vor. Vorschlag: eine als LK/Zusatz gekennzeichnete Aufgabe oder bewusst so lassen (GK-tauglicher Test).

## C
- 04:k13-binom-prog-3 – „1 = ja, 0 = nein“ ist unschön und ratbar; besser zusätzlich die Abweichung abfragen oder j/n in eigener Aufgabe.
- 03:k13-binom-4 – Label passt nicht zum Schema (z. B. k13-binom-kg-0).

## Gesamturteil
Die nachgerechneten Ergebnisse in 02, 03, 04 und Test stimmen; die Grenzen bei mindestens/höchstens/mehr als/weniger als sind korrekt. Die σ-Regeln und die Rundung nach außen sind stimmig erklärt. Zu beheben sind vor allem eine rundungsempfindliche Zufallsvariante, ein widersprüchlicher Simulationsblock und die Doppelung mit den Konfidenzintervallen.

## Nachbesserung
- Erledigt: beide A, alle B an 02/04; Kuerzel `ncr` in taschenrechner.yml (Menueweg unsicher), in 01 genutzt.
- Bewusst so gelassen: Test ohne LK-Aufgabe (GK-tauglich, Note nicht verzerren).
- Offen (C): prog-3 (1/0-Feld), Label k13-binom-4.
