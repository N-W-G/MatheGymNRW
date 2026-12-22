# Befunde k12-wahr (klasse-12/08-wahrscheinlichkeit)

Ohne Browser; `native-pruefen.py`: 51 Aufgaben, 660 Varianten, 0 Fehler. py-aufgaben nicht ausgeführt.

## A
- `02:k12-wahr-vf-4` – Anzahlen nicht immer ganzzahlig, `//` rundet still: n=300, e=25, k=50 ergibt 112,5 Räder (diese Variante steht im Pool, erwartet 128, richtig gerechnet 127,5); n=300, e=25, h=70 ergäbe 52,5 E-Bikes mit Helm. Vorschlag: `e = {20, 30, 40}` (dann alles ganzzahlig).

## B
- `01:k12-wahr-sim-2` – t = 12..19 bei wahren 16 % und 2000–5000 Durchläufen: Abweichungen bis fast 8 Standardabweichungen (12 % bei 5000), die Lösung nennt das "klein und normal". Vorschlag: `t = 15..17`.
- `02:k12-wahr-bed-4` – `tolerance: 0.001` gilt auch für P(defekt) (z. B. 0,039): 0,038 und 0,040 zählen als richtig. Vorschlag: `tolerance: 0.0001` (y ist auf 4 Stellen gerundet, passt weiterhin; Aufgabentext dann "4 Nachkommastellen" oder P(defekt) als eigene Aufgabe).
- `03:k12-wkt-1-lk` – verlangt Varianz/σ, die erst in Lektion 4 eingeführt wird; die Formel steht nur im Hint. Vorschlag: Formel im Aufgabentext nennen oder den LK-Block nach 04 verschieben.
- `01:Abschnitt 3, weg-tr` – "erzeuge zwei Zufallszahlen" ohne Befehl; am CAS so nicht umsetzbar. Vorschlag: Kürzel `randint` in `taschenrechner.yml` ergänzen und per `{{< tr … >}}` nennen.

## C
- `03` – Reihenfolge "Aufgabe 2" vor "Aufgabe 1"; `k12-wkt-5` mit ⭐ ist zu leicht (★★).
- `03:k12-wahr-py-ew/py-frei` – Test-Text "Würfel: 3,5" und Simulation verraten die Antwort von `k12-wkt-2` direkt darunter (Würfel-Aufgabe vor den Python-Block oder anderes Testbeispiel).
- `02:k12-wahr-unab-4`, `05:k12-wahr-test-4` – Unabhängigkeit wird angesprochen, das Urteil aber nicht abgefragt (ja/nein-Feld ergänzen).
- `02:k12-wahr-unab-3` – Server mit 40–60 % Ausfall pro Tag ist unrealistisch (anderer Kontext oder kleinere Werte).

## Urteil
Rechnungen, Musterlösungen und Test (19 P., 40 min) stimmen. Die Zufallsregeln sind bis auf `vf-4` an den Grenzen sauber. `.py-frei` enthält keine vollständige Lösung einer `.py-aufgabe`. Nach Behebung von A und den ersten beiden B ist das Themenfeld in Ordnung.

## Nachbesserung
A und alle B erledigt (B4: Kürzel `randint` in taschenrechner.yml, Menüweg am Gerät prüfen). Gerendert, native-pruefen 0 Fehler, keine Browserläufe.
Offen: alle C.
