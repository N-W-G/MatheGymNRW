# Befunde k12-int (klasse-12/04-integral)

Nativ: 45 Aufgaben, 246 Varianten, 0 Fehler. Nachgerechnet (alle Seiten): keine falsche Lösung. Keine Browserläufe,
die `.py-aufgabe`-Tests sind nur gelesen und im Kopf nachvollzogen. `.py-frei` verrät nirgends die Lösung.

## A
keine

## B
- `01-stammfunktion.qmd:.weg-tr` (Abschnitt 1) – der Text kündigt „Integral ohne Grenzen“ an, gezeigt wird aber `derivative(…)`; der CAS-Befehl für eine Stammfunktion fehlt. – In `taschenrechner.yml` ein Kürzel `stammfunktion` (`∫({1},{2})`, als unsicher markiert) anlegen, dann: „Stammfunktion: {{< tr stammfunktion "6x^2-4x" x >}}, c selbst bestimmen. Probe: {{< tr ableitung … >}}“.
- `04-test.qmd:k12-int-test-5` – dieselbe Funktion x²−2x wie im Vorgemacht und in der py-aufgabe von 02 (Teilintegral −4/3 steht dort). – f(x)=x²−3x auf [0;4]: Integral −8/3, Fläche 19/3; Lösung: Teilintegrale −9/2 und 11/6.
- `02-flaechen.qmd:k12-int-3a` – bei a=1 steht „1x(3 − x)“. – `a = 2..5` (A = a·d³/6 bleibt endlich dezimal).
- `01-stammfunktion.qmd:k12-int-2b` – bei a=1 steht „v(t) = 6 − 1t“. – Anzeige `{{a == 1 and "" or a}}t`, auch in der Lösung (`\frac{a}{2}` kann bleiben).
- `03-lk…qmd:k12-int-lk-7` – bei m=1 steht „f(x) = 1x“. – `m = 2..5`.
- Themenfeld – §9: es gibt Fehler finden und Begründen, aber weder „Schritte ordnen“ noch „Ausgabe deuten“ noch eine echte CAS-Werkzeugaufgabe. – Je eine ergänzen, z. B. in 02 die Schritte der Flächenberechnung ordnen (Parsons) und eine Fläche mit nicht „schönen“ Nullstellen (x³−3x−1) per CAS auf 2 Nachkommastellen.

## C
- `03…:k12-int-lk-3` „1 e^{-2x}“ (c=1): `c = 2..8`.
- `01…:k12-int-1a` (k=1) und `k12-int-1b` (p=1, q=1): Lösungstext „1x³“: Bereiche ab 2 (bei 1b `q = 2..5`, `p = 2..4`). `k12-int-2a` (p=1): „1x²“ in der Lösung.
- `03…` Abschnitt 1: die Polstelle (Aufgabe 4 C/D) wird nur in einem Satz erklärt, kein Vorgemacht dazu: einen Schritt „Und bei 0?“ ergänzen.

## Gesamturteil
Fachlich sauber: Rechnungen, Lösungswege, Zufallsregeln und Test (18 P., 45 min) passen, und der Aufbau mit Vorzeichenwechsel,
Bisektion, Mittelpunktsumme und Grenzwertsuche trifft den §9-Gedanken gut. Offen sind nur kleine Anzeigefehler („1x“),
der fehlende Stammfunktions-Befehl, die Doppelung im Test und etwas mehr Vielfalt bei den Aufgabenformen.

## Nachbesserung

A/B erledigt (B-Ergaenzungen ersetzen k12-int-5, -3c, -4b; Aufgabenzahl gleich).
Offen: C (lk-3, 1a, 1b, 2a, Polstellen-Vorgemacht). Stammfunktions-Befehl am Gerät prüfen. Kein Browserlauf.
