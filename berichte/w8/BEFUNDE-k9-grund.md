# Befunde K9 „00 Grundlagen“ (Stichprobe: Eingangstest, 01, 02, 04; 03 nur Aufgabe 6/Wurzel)

Technik: `native-pruefen.py` auf dem Themenfeld: 0 Fehler (1411 Varianten). Die Befunde unten sind also inhaltlich/didaktisch.

## A – falsch/unlösbar/irreführend

1. 02-gleichungen-lgs.qmd:k9-grund-gl-10 – `a = {3,4,5}`, `c = {2,3}` erlaubt a = c = 3. Dann fällt x weg:
   `3(x+5) = 3(x-5) + 30` ist für jedes x wahr (steht so im Pool, Musterantwort „x = 1“), die Musterlösung teilt durch `a-c = 0`.
   Vorschlag: `bedingung: a != c` (oder `a = {4, 5, 6}`).

## B – didaktisch / Realismus / Sterne / Abdeckung

2. 02:k9-grund-lgs-5 (Knobel Mutter/Tochter) – bei f = 3 und t = 6..8 ist die Mutter bei Mias Geburt 12–16 Jahre alt (Pool: Mia 6, Mutter 18).
   Vorschlag: `bedingung: (f-1)*t >= 18` (f = 3 ⇒ t ≥ 9) und `t*f <= 48`.
2b. Nullkoeffizient-Grenzfälle, die in der Angabe/Lösung „+ 0“ ergeben (im gebauten Pool nachgewiesen):
   gl-7 (`8x + 6 = 2x + 0`, wenn d = 0), gl-10 (`… + 0`), gl-12 (`y = 2x + 0`), lin-15 (`g(x) = -2x + 0`).
   Vorschlag: je Regel `bedingung: d != 0` bzw. `q != 0`, `b1 != 0`, `b2 != 0`. bin-3: `b*c - a*d` kann 0 werden (a=2,b=2,c=1,d=1);
   dann Lösung „… + (0)x“ – `bedingung: b*c != a*d` (oder Hinweis, dass der Mittelterm entfällt).
3. „1x“ / „-1x“ in Angaben und Lösungen (lin-9 `K(x) = 1x + 6`, lin-15 `-1x`, lin-18 `-1x + 6`, gl-3 `(1x - 2)`, lgs-2 `1x + 2y`, bin-3 `(1x - 5)`).
   Das schreibt niemand. Vorschlag: m-Mengen ohne 1 (lin-9 `m = {2,3,4}`, lin-18 `m = {2,3,4,5}`, lin-15 ohne `-1`, lgs-2/lgs-4 `a = {2,3,4}`, `d` ohne 1, gl-3 `c = 2..3`, bin-3 `c = 2..3`),
   oder eine Lua-Hilfe für den Koeffizienten.
4. 02:k9-grund-gl-5 – ★★★ ist nicht gerechtfertigt: △ = k kann man direkt aus der Angabe ablesen, □ ist eine einfache Division. Vorschlag: ★★ (oder △ zum Ausmultiplizieren-Rückwärts mit zwei Summanden: `△(x − c) = kx − kc` ist ohnehin schon so, dann ★★).
5. 01:k9-grund-lin-13 (Parallele) – ★★★, aber leichter als lin-12 (Steigung ist gegeben, nur b ausrechnen). Vorschlag: ★★ und lin-12/-13 tauschen oder lin-13 zum ★★★ machen (z. B. Parallele durch zwei Punktangaben, oder „senkrecht“ ist Klasse 9/10 → lieber nicht).
6. 04:k9-grund-bin-12 – ★★★, ist aber reines Ergänzen von Zahlen (leichter als bin-9). Vorschlag: ★★.
   04:k9-grund-bin-10 – ★★ ⇒ ★, weil die Zerlegung in der Angabe steht (gut so: kein Faktorisieren). Der Hinweis „Zerlege die Zahlen so …“ ist dann überflüssig: ersetzen durch „Setze in die passende Formel ein: erstes Quadrat, doppeltes Produkt, zweites Quadrat“.
7. 03:k9-grund-lin-4 (Aufgabe 6) – mischt zwei Rechenarten (1,5² und √49) in einer Aufgabe und trägt ein Label `lin-4` in der Lektion „flaechen“. Der Vorgriff auf √ ist durch den Merke-Satz („Kapitel 2“) vertretbar, weil Wurzel im Eingangstest nur als „Seite aus Fläche“ (8b) ohne Zeichen verlangt wird. Besser: √ wirklich nur als Seitenlänge aus Quadratfläche stellen (`√49` ganz weglassen oder in eine eigene ★-Aufgabe) und „Kapitel 2“ in „in Klasse 9, Kapitel Wurzeln“ umbenennen (Kapitelnummer ändert sich, wenn Reihenfolge wechselt).
8. Eingangstest – Abdeckung: Stimmt mit den vier Lektionen überein (thema-Zuordnung 01: A1–3, 02: A4–6, 03: A7–8, 04: A9; Punkte 8/8/7/5 = 28, 40 min plausibel).
   Aber für Klasse 9 fehlen Voraussetzungen, die die späteren Kapitel brauchen und die die Grundlagen-Lektionen ebenfalls nicht auffrischen (vgl. K8 Grundlagen mit Zuordnungen/Prozenten):
   Bruch- und Dezimalrechnen mit Vorzeichen sowie Quadrieren negativer Zahlen `(-3)^2` (pq-Formel, Scheitelpunktform), Verhältnisse/Proportionalität/Dreisatz (Ähnlichkeit, Strahlensätze, Kreis), Prozent (Statistik 9.9).
   Pythagoras wird in K10 Grundlagen wiederholt, ist in K9 neu: kein Mangel. Vorschlag: im Test eine Aufgabe „Rechnen mit negativen Zahlen und Brüchen“ (z. B. `(-3)^2`, `-2·(-4)`, `1/2 + 3/4`) mit `thema: klasse-8/00-grundlagen/01-terme-gleichungen` aufnehmen (4 Punkte, 5 min); die Wiederholungs-Tipps verlinken dann auf K8. Optional: kurze Aufgabe Dreisatz/Verhältnis (thema `…/02-zuordnungen`).
9. Eingangstest A9e – `form: expanded` auf einem reinen Zahlenfeld: wer `900+60+1` eintippt (genau das, was die Aufgabe nahelegt), wird als „nicht in ausmultiplizierter Form“ abgelehnt, nur `961` gilt. Vorschlag: eigenes Feld ohne `form` (Aufgabe 9 teilen: a–d expanded, e numerisch) oder Text „Gib das Ergebnis als eine Zahl an“.

## C – Kleinigkeiten (max. 5)

- Label-Schema uneinheitlich (`k9-grund-lin-3` in 02, `lin-4` in 03, `lgs-*`, `fl-*` in verschiedenen Lektionen); eindeutig sind sie, aber Schema `k9-grund-<lektion>-n` würde sich lohnen.
- 04:bin-4 (Bastelplatte) und bin-11 (Sandkasten) klingen für Klasse 9 kindlich; bin-4 nennt nicht, dass x > b gelten muss. Vorschlag: „Platte aus Sperrholz“, Zusatz „x ist größer als b“.
- 04:bin-1/2/6/7/8 haben `bedingung: a != b`, wo gar keine Bedingung nötig ist (a und b sind unabhängig); schadet nicht, aber bin-2b `(x - c)(x - d)` kann c = d sein (dann ist es die 2. Formel, die erst später kommt).
- 02:lgs-3 (Kinotickets) – Lösung sagt nur „Das System liefert …“; ein Rechenschritt (z. B. I mal 2 …) würde zur Musterlösung der anderen Aufgaben passen.
- 02:gl-9 gibt die Gleichung schon vor (nur Lösen) – für ★★ okay, die Aufgabe „Stelle die Gleichung selbst auf“ fehlt als Modellieren-Aufgabe im Teilbereich.

## Geprüft ohne Befund (kurz)

- Eingangstest: alle 28 Antworten selbst nachgerechnet (A1 f(4) = −5, x = 5; A2 m = −2, b = 7; A3 x = 6, 24 €; A4 3x+10 / 3x+12; A5 x = 5 / x = 9; A6 (4|3), (3|5); A7 50 / 8 / 310; A8 169 / 12, 48 / 9; A9 a–e inkl. 961), Abtipp-Falle durch `form: simplified/expanded` abgedeckt.
- Zufallsregeln 01 (lin-5 bis lin-18), 02 (gl-1 bis lgs-4), 04 (bin-1 bis bin-13): Lösung und Musterantwort stimmen, Pools ohne unlösbare Fälle (Ausnahme gl-10), Kino/Fitness/Pool/Handytarif realistisch.
- Wurzel-Vorgriff: nicht problematisch, solange √ nur als Umkehrung der Quadratzahl auftaucht.

## Gesamturteil

Solides, sauber gebautes Themenfeld; der Eingangstest passt zu den vier Lektionen (Zuordnung, Punkte, Zeit stimmen). Ein echter Fehler (gl-10 mit a = c) muss vor der Freigabe behoben werden, außerdem die „+ 0“- und „1x“-Darstellungen und das unrealistische Mutter-Tochter-Alter. Inhaltlich sollte der Test (und eine Lektion) noch Rechnen mit negativen Zahlen/Brüchen und Verhältnisse abdecken, weil pq-Formel, Scheitelpunktform und Ähnlichkeit darauf aufbauen. Sterne bei bin-12, lin-13, gl-5 und bin-10 leicht anpassen.
