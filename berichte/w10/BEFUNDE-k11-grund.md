# Befunde k11-grund (Pfade unter klasse-11/00-grundlagen/)

Nachgeprüft mit dem Projekt-Checker; `native-pruefen.py`: 0 Fehler.

## A – Abtippen der Angabe zählt als richtig

`equivalent` rechnet jede Eingabe aus. Fix jeweils `#| mode: string` (alle Antworten sind ganze Zahlen bzw. gekürzte Brüche; geprüft: Ausdruck „wrong“, „3“, „-3“, „1/25“ „correct“). `form: simplified` reicht nicht (lässt `5^-2`, `81^(1/4)` durch). Bei string im Text ankündigen: „nur das ausgerechnete Ergebnis, Brüche gekürzt“ (`0,04` gilt dann nicht).

- `00-eingangstest.qmd:k11-grund-eingang-5` – `5^-2` und `81^(1/4)` gelten als richtig – mode: string, „a) als Bruch“.
- `00-eingangstest.qmd:k11-grund-eingang-4` – `6+3`, `4*2-3` gelten – mode: string.
- `00-eingangstest.qmd:k11-grund-eingang-6` – `200*2^4` gilt – mode: string.
- `02-potenzen-exponential.qmd:k11-grund-pot-7, -8, -9` – Angabe abtippen (`2^-3`, `8^(1/3)`, `25^(3/2)`) gilt – mode: string.
- `02-potenzen-exponential.qmd:k11-grund-pot-11` – `2^-3*2^5` (die Angabe selbst) gilt – mode: string.
- `02-potenzen-exponential.qmd:k11-grund-pot-1, -2, -3, -4, -6, -12` – `2+5`, `2^3*5^3`, `3*2^4` usw. gelten – mode: string.

## B

- `00-eingangstest.qmd:k11-grund-eingang-8` – thema `klasse-9/01-pythagoras/02-laengen` deckt nur den Abstand ab, „Mittelpunkt“ kommt dort nicht vor – thema auf `klasse-11/00-grundlagen/03-pythagoras-koordinaten` setzen (oder Mittelpunkt streichen).
- `01-funktionen-gleichungen.qmd:k11-grund-fg-13` – h(0) = e − 0,05·d² ist fast immer negativ (d=16, e=2,5: −10,3 m): der Ball startet unter dem Rasen – `d = {6, 8, 10}`, `e = round(0.05*d*d, 2)` (Start bei h=0; Höhen 1,8 / 3,2 / 5 m).

## C

- `02-potenzen-exponential.qmd:k11-grund-pot-15` – `24000*0.85^3` gilt (numeric); vertretbar, da Taschenrechner-Aufgabe.
- `01-funktionen-gleichungen.qmd:k11-grund-fg-11` – abgetippte Einsetzung gilt; ggf. ebenfalls mode: string.
- `03-pythagoras-koordinaten.qmd:k11-grund-kp-3` – Variante t=2,k=1 (2,3,6 → 7) ist wortgleich das Vorgemacht – t=2 ersetzen, z. B. (1,4,8,9).
- `01-funktionen-gleichungen.qmd` §1 – Sternfolge: ★★★ (fg-8) steht vor ★★ Taxi.

## Gesamturteil

Rechnungen, Musterlösungen und Zufallsregeln der Stichprobe stimmen, auch in den Grenzfällen. Das Hauptproblem ist das Abtippen bei Potenzaufgaben, in Test und Lektion 2. Die thema-Ziele passen bis auf Testaufgabe 8. Nach den A-Fixes und den zwei B-Punkten ist das Themenfeld gut.

## Stand Nachbesserung

Erledigt: alle A-Punkte (mode: string mit Ansage im Text), beide B-Punkte. Gerendert, `native-pruefen.py` 0 Fehler; keine Browserprüfung.

Offen (C, nicht bearbeitet): pot-15, fg-11 (abgetippte Einsetzung), kp-3 (Variante wie Vorgemacht), Sternfolge §1.
