# Befunde k11-vek (Stichprobe: 04-kollinear, 01-punkte-vektoren, 05-test; native Prüfung 0 Fehler)

## A
keine

## B
- 04-kollinear.qmd:k11-vek-ko-2 – Muster verrät die Antwort: Zeile 1 und 2 passen immer, nur Zeile 3 kann abweichen; a, b, c immer positiv. – Störzeile würfeln (`z = {2,3}`, Fehler `d` in Zeile 2 oder 3; prüfen, dass w/v nicht 0 wird) und a, b, c auch negativ (`-6..6`, `bedingung: != 0`). Lösungstext nennt dann die abweichende Zeile.
- 04-kollinear.qmd:k11-vek-ko-7 – Gleiches Muster: nur die y-Zeile wird je gestört. – Störzeile würfeln (2 oder 3; bei Zeile 3 darf w = 0 bleiben, ist dann ein guter Nullfall).
- 04-kollinear.qmd:k11-vek-ko-7 (loesung) – Bei „nein“ fehlt die Begründung („prüfe die übrigen Zeilen“). – Abweichende Zeile mit r·AB-Wert und tatsächlichem Wert ausgeben.
- 04-kollinear.qmd, Abschnitt 1 Merke/Vorgemacht – Nullkomponenten werden nirgends erklärt, erst ★★★ ko-5 verlangt sie. – Merksatz ergänzen: „Steht in einer Zeile von a eine 0, muss dort auch in b eine 0 stehen (r·0 = 0); r aus einer Zeile ohne 0 bestimmen.“
- 04-kollinear.qmd:k11-vek-ko-16 – Knobelaufgabe ist praktisch ko-14 bzw. Test 7 (fehlende Koordinate auf Gerade), nur um „BC = 2·AB“ erweitert. – Anderer Typ, z. B. für welche s, t sind (2|s|t) und (s|8|12) kollinear (beide Vorzeichen als Falle).
- 04-kollinear.qmd:k11-vek-ko-12 – Hubschrauber fliegt durchgehend in Höhe z = 0. – z z. B. 1 (konstant) setzen (H(2|1|1), U(14|17|1)) oder Boot statt Hubschrauber; Emoji 🛰️ passt nicht (🚁 bzw. ⛵).

## C
- ko-15: „Parallelogramm“ ist ein Rechteck (AB·BC = 0), Typ wiederholt pv-5; C z. B. (5|12|0) und Umfang anpassen.
- ko-3: `p` und `bedingung: p == b` überflüssig (b direkt verwenden); ko-11: Toleranz 0.05 statt 0.1.
- 01-punkte-vektoren, Quader-SVG (pv-9): Achsen ohne Pfeilspitzen (erstes SVG hat welche). Beide 3D-SVGs sonst geometrisch korrekt.

## Gesamturteil
Rechnerisch ist die Stichprobe sauber: statische Lösungen und Test nachgerechnet, SVGs stimmen mit den Koordinaten überein, Zufallsregeln ohne kritische Grenzfälle, Pools vollständig. Der Test deckt alle vier Lektionen ab, 22 Punkte in 40 Minuten sind eher großzügig. Nachbessern sollte man vor allem die vorhersagbaren ja/nein-Regeln (ko-2, ko-7) und die fehlende Erklärung zu Nullkomponenten.

## Stand Nachbesserung
Alle B und C erledigt (Knobel ko-16 ersetzt durch ko-17). Nur gerendert und nativ geprüft (0 Fehler), kein Browserlauf.
