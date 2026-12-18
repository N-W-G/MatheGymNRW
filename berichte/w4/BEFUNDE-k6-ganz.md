# Befunde K6 · 02 Ganze Zahlen

## A – falsch / unlösbar / irreführend

1. 01-negative-zahlen.qmd:k6-ganz-vgl-4 (a) – Musterantwort und Lösungstext falsch. „kleinste ganze Zahl, die größer ist als −k,5“ ist −k (z. B. −2,5 → −2), die Vorlage liefert −k+1 (−1) und der Lösungstext sagt „−k,5 liegt zwischen −k und −k+1“. b) stimmt (−m−1). – Antwort `{{-k}}`, Lösung: „−k,5 liegt zwischen −k−1 und −k. Rechts davon liegt als erste ganze Zahl −k.“

## B – didaktisch / Lehrplan / Sterne / Rechenart / Realismus

1. 03-paeckchen-sachaufgaben.qmd:k6-ganz-sach-3 – Auftauchen ohne Grenze: t = 8..25, d = 4..15, also z. B. −8 m + 15 m = +7 m (Taucherin über Wasser, nicht mehr „im See“). – `bedingung: s == -1 or d <= t` (besser `d < t`).
2. 04-koordinatensystem.qmd:k6-ganz-sp-4 – Länge kann kleiner als Breite sein (a = 10 → 20 m, b = 12 → 24 m), „Länge“ ist dann die kürzere Seite. – `bedingung: a > b` (oder b = 6..9) oder Felder „Breite in x-Richtung“ neutral benennen.
3. 04-koordinatensystem.qmd:k6-ganz-ko-5 – ★★★ ist nur „zwei Wege addieren“ (gleicher Aufgabentyp wie zust-11/-13, nur im Koordinatensystem); Sterne nicht ehrlich. – auf ★★ setzen, oder echtes ★★★ (Strecke zwischen P und Q mit beliebiger Lage, auch beide links der y-Achse; oder Punkt mit gegebener Strecke gesucht).
4. 02-zustaende-aenderungen.qmd:k6-ganz-zust-12 – Gefrierschrank erwärmt sich „nach einer Stunde“ von bis zu −30 °C auf −2 °C (bis 28 Grad): unrealistisch. – Kontext ändern (Außenthermometer „über Nacht“, „in drei Tagen“) oder a = 6..25, a − b ≤ 8 und „Gefrierschrank“ durch Wetter ersetzen.
5. 01-negative-zahlen.qmd:k6-ganz-bet-1 – eine Aufgabe mischt Plus, Minus und Mal (a, b, c); AUSBAU-MUSTER §3 verlangt eine Rechenart je Teilbereich. – Teil c) streichen und durch einen weiteren Plus/Minus-Fall ersetzen (Mal wird im Betragsthema nicht gebraucht).

## C – Ton, Formulierung, Abwechslung, Kleinigkeiten

1. 02-zustaende-aenderungen.qmd:k6-ganz-zust-5 – Temperatur steigt „über Nacht“ um bis zu 15 Grad (d = 4..15): ungewöhnlich. – d = 3..9 oder „bis zum Nachmittag“.
2. 02-zustaende-aenderungen.qmd:k6-ganz-zust-9 und 01:k6-ganz-bet-2 – Parkhaus-Kontext zweimal; Ebene bis −6 (e = 1, f = 7) kaum realistisch. – f ≤ e + 3 oder e − f ≥ −4; Kontext eines der beiden ändern (Keller/Aufzug im Kaufhaus).
3. 02-zustaende-aenderungen.qmd:k6-ganz-zust-13 – Besucherbergwerk mit tiefster Sohle bis −800 m ist unrealistisch. – t = 80..400.
4. 03-paeckchen-sachaufgaben.qmd:k6-ganz-sach-2 – „Auf Noahs Konto stehen −25 €“ klingt schief. – „Der Kontostand ist −25 €.“
5. 03-paeckchen-sachaufgaben.qmd:k6-ganz-sach-5 – Kinokarten bis 95 €, Handyguthaben bis 60 € für ein Kind: zu hoch. – a = 20..45, b = 10..30 (Bedingungen anpassen).
6. 03-paeckchen-sachaufgaben.qmd:k6-ganz-neg-5 (Knobel) – nur eine weitere Zwei-Schritt-Aufgabe wie sach-4, kein eigener Knobeltyp. – z. B. „Wie viele Meter muss er auftauchen, um bei −5 m zu sein?“ oder Rückwärts-/Fehlersuche.
7. 03-paeckchen-sachaufgaben.qmd:Vorgemacht Päckchen – Aufgabe selbst ist gut; Lösungs-Warum („Ob du Schritte addierst oder abziehst …“) etwas sperrig. – kürzen: „Über die 0: zwei Wegstücke; sonst Beträge abziehen oder addieren, je nach Richtung.“
8. 03-paeckchen-sachaufgaben.qmd:k6-ganz-pk-2 – Lösungsschluss „Bei Beträgen über der 0 teilst du den Weg“ unklar. – „Wenn du über die 0 gehst, teilst du den Weg.“
9. 04-koordinatensystem.qmd:k6-ganz-quad-4 – vier Orte zufällig aus denselben Mengen: gleiche Koordinaten für zwei Orte möglich (Apfelbaum und Teich am selben Punkt). – `bedingung`, dass die Paare paarweise verschieden sind, oder je Ort feste, getrennte Bereiche.
10. 04-koordinatensystem.qmd:k6-ganz-ko-4 – „ein Kästchen steht für 100 m“ wird nie gebraucht. – streichen oder Zusatzfrage „Wie weit (in m) vom Marktplatz?“ nicht, sonst Rechenart ergänzt; besser streichen.
11. 04-koordinatensystem.qmd Abschnitt 3 (Spiegeln, sp-4/-6) – sp-4 (Hallenfeld) und sp-6 (Gitterpunkte) sind keine Spiegelaufgaben. – Abschnittstitel „Spiegeln und Rechtecke im Koordinatensystem“ oder die zwei Aufgaben in Abschnitt 1/2 verschieben; Spiegeln an den Achsen greift 6.6 (Achsensymmetrie) vor, kurz als „Vorschau“ kennzeichnen.
12. 01-negative-zahlen.qmd:k6-ganz-vgl-1 – a) und d) liefern immer „<“, Muster erkennbar. – a) ebenfalls zufällige Seiten (a1 = −9..9, b1 = −9..9) oder d) mit positiver Zahl und 0 variieren.
13. 01-negative-zahlen.qmd:k6-ganz-vgl-2 – nur drei Anordnungen (o = 1..3), Vorgemacht/Hinweis „größere Ziffer ganz links“ ist bei Mischung mit 0 etwas irreführend. – o = 1..6 mit mehr Permutationen; Hinweis: „bei den negativen steht die mit dem größeren Betrag ganz links“.
14. 01-negative-zahlen.qmd (Merke, Bildunterschriften) und 05-test.qmd:k6-ganz-test-2 – `<` roh in `$…$` statt `\lt` (AUSBAU-MUSTER §5). Auf der gebauten Seite prüfen. – durchgehend `\lt`.
15. 05-test.qmd:k6-ganz-test-6 – Text fragt nur nach Endtiefe und Abstand, drittes Feld „Nach dem Auftauchen“ wird nicht erfragt. – Frage ergänzen: „Auf welcher Tiefe ist sie nach dem Auftauchen? …“.

## Gesamturteil

Das Themenfeld ist inhaltlich solide und sauber aufgebaut: Schema Zahlengerade, Vergleichen, Gegenzahl/Betrag, Zustände, Päckchen, gemischte Sachaufgaben, Koordinatensystem ist sinnvoll; Stufung der Sterne gut. Die SVGs habe ich im Code nachgerechnet (Thermometer, Zahlengeraden, Koordinatensystem mit Punkten A–L, Test-Punkte P/Q/R und Vorgemacht C(−5|−2)): alle Lagen stimmen mit Aufgaben und Musterlösungen überein. Ein echter Fehler: vgl-4 a). Die Aussage „Addieren/Subtrahieren negativer Zahlen nicht enthalten“ stimmt in dem Sinn, dass nie eine negative Zahl als zweiter Summand/Subtrahend (a + (−b)) vorkommt; geübt wird nur „Zustand ± positive Änderung“ (K6-gerecht, passt zu PLANUNG §3 „Zustände und Änderungen“, K7 macht Rationale Zahlen formal). Test: 45 min, 8 Aufgaben, 37 Felder und genau 36 Punkte (4+5+6+6+2+3+6+4) sind plausibel; Label-Umzug neg-2..5 ist unkritisch (alle Labels eindeutig, in course.json vorhanden, Test-`thema`-Verweise passen).
