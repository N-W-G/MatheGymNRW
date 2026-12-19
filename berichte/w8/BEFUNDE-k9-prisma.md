# Befunde Klasse 9 · 06 Prismen, Zylinder, Pyramiden (Stichprobe: 03, 04, 05-test, SVGs)

Nachgerechnet: alle Pythagoras-Tripel (3-4-5, 6-8-10, 5-12-13, 8-15-17, 9-12-15, 16-12-20, 5-12-13 im Turm/Wachturm/Zelt),
alle Formeln in 03/04 (Mantel, Rechteck-Pyramide, Halle, Sockel, Rohr, Tunnel, Treppe), alle Testwerte (Summe 19 P., Felderzahl = Punkte), π-Toleranzen.

## A – falsch / unlösbar / irreführend

- 04-zusammengesetzt.qmd:k9-prisma-z10 – Text sagt "vier Wände, das gewölbte Dach und die beiden Stirnseiten (jeweils Rechteck mit Halbkreis)". Die Stirnrechtecke sind dann doppelt genannt; die Musterlösung rechnet nur 2 lange Wände + Dach + 2 Stirnseiten. Wer dem Text folgt, kommt auf ein anderes Ergebnis – Vorschlag: "die beiden langen Wände, das gewölbte Dach und die beiden Stirnseiten (jeweils Rechteck mit aufgesetztem Halbkreis)".
- 03-pyramide.qmd:k9-prisma-p16 – keine Bedingung `hs > a/2`: Variante a = 10, hs = 5 ergibt Körperhöhe h = 0 (flache Pyramide, geometrisch unmöglich); a = 9, hs = 5 ist fast flach. Vorschlag: `bedingung: hs > a/2 + 1` (wie bei p12, dort nur `hs > a/2`, besser auch +1).

## B – didaktisch / Realismus / Skizzen

- 03-pyramide.qmd:k9-prisma-p15 – nur 6 Varianten (`h = 12`, x,y aus {5,9,16}); "Neue Zahlen" wiederholt sich nach wenigen Klicks. Vorschlag: zweites h mit passenden Tripeln (h = 15: x aus {8, 20}; h = 20: x aus {15, 21}) oder Werte mit Rundung auf 1 Stelle und `tolerance`. Außerdem fehlt vor dieser Aufgabe ein Vorgemacht/Merke für "Rechteck: zwei verschiedene Seitenhöhen" – Sprung von ★★ zu ★★★.
- 05-test.qmd:k9-prisma-t8 – Zahlen (a = 4 m, h = 1,5 m, Seitenhöhe 2,5 m, 8 m³, 20 m²) sind identisch mit Vorgemacht "Spielhaus" (Dach) und z12 Variante 3 → Auswendiglernen statt Können. Vorschlag: andere Maße, z. B. a = 6 m, h = 4 m (hs = 5, V = 48, M = 60, 12 € → 720 €).
- _svg/zylinder_netz.html – Rechteck (240 px lang) passt nicht zum Kreisumfang (r = 30 → 2πr ≈ 188 px); die grüne Längenmarke "Länge = Umfang 2πr" läuft nur über 130 von 240 px (x 150–280), nicht über die ganze Rechtecklänge → wirkt, als sei nur ein Teil der Umfang. Vorschlag: r auf ≈ 38 setzen (2πr ≈ 240) und die Marke über die volle Länge x 40–280 (z. B. innerhalb des Rechtecks bei y ≈ 105), Beschriftung "Länge = Umfang 2πr" bleibt.
- _svg/pyramide.html – Beschriftung "a/2" (x 136, y 182, Schrift 13) liegt direkt auf der Grundkante (y = 185) und wird von der Linie durchkreuzt. Vorschlag: Halo (`stroke="#fff" stroke-width="3" paint-order="stroke"`) oder Label nach unten rechts versetzt unter die Kante. Die Geometrie selbst stimmt (h auf Grundflächenmitte, a/2 von Kantenmitte zur Mitte).
- 03-pyramide.qmd:k9-prisma-p11 – Seitenkante über halbe Diagonale ist die einzige 3D-Pythagoras-Aufgabe, im Merke steht aber nur $s^2 = h_s^2 + (a/2)^2$; die halbe Diagonale ($e/2$, $(e/2)^2 = a^2/2$) steht nur im Tipp. Die fertige Skizze `_svg/pyramide_kante.html` (mit h, s, e/2) ist **nirgends eingebunden**. Vorschlag: Skizze vor p11 einbinden, ein Merke-Satz zur halben Diagonale. `tolerance: 0.1` ist zu großzügig für "eine Nachkommastelle" (5,7 bis 5,9 für 5,83 würden gelten) → `0.06`.
- 04-zusammengesetzt.qmd:k9-prisma-z2, z7 – Realismus: "Turm" mit a = 9 m und H = 4 m (bzw. a = 12 m, H = 4 m in z7) ist breiter als hoch. Vorschlag: H bei Turm-Aufgaben so wählen, dass H ≥ a (z. B. z2 a = 3/6/9 mit H = {9, 12, 15}; z7 `H = 8..15` und a ≤ 10).
- 04-zusammengesetzt.qmd:k9-prisma-z3 – Betonrohr mit 2 cm Wand (R = 10, r = 8 oder R = 12, r = 10) ist unrealistisch dünn. Vorschlag: `r = {5, 6, 7}`/`R = {10, 12, 15}` ohne die dünnen Kombinationen, Bedingung `R - r >= 3`.

## C – Kleinigkeiten

- 03-pyramide.qmd:p7–p10, p13, p14 – alle nutzen denselben Pool aus 4 Tripeln × 2 Vertauschungen (nur 8 Varianten; 3-4-5 und 6-8-10 sind ähnlich). Pool um 7-24-25 und 20-21-29 erweitern.
- 03-pyramide.qmd:k9-prisma-p17 (Knobel) – Tipp ("Wie weit ist die Würfelmitte von einer Würfelfläche entfernt?") verrät die Lösung; als ⭐-Knobel eher: "Wo liegt die gemeinsame Spitze?". Rechnung stimmt (a = 6/12/18 → V = 36/288/972).
- 05-test.qmd:t8 `tolerance: 0.1` bei Ganzzahlen (8, 20, 240) und t3 `0.5` (22,5 gilt noch als "22 volle Kannen") → für exakte Ganzzahlen keine Toleranz, t3 Gießkannen separat ohne Toleranz oder 0.1.
- 03-pyramide.qmd:p3 – Merke nennt nur Quadrat/Rechteck als Grundfläche, p3 nimmt ein Dreieck: Merke um "beliebige Grundfläche" ergänzen.

## Gesamturteil

Rechnerisch sauber: alle geprüften Lösungen, Tripel, π-Toleranzen und der Test (19 P., Felder = Punkte, 45 min) stimmen; der Knobel "Würfel in 6 Pyramiden" (Kanten 6/12/18) ist korrekt und gut gewählt, die Doppelrundung ist durch die Toleranzen abgefangen. Zwei echte Fehler (z10 mit doppelt genannten Stirnflächen, p16 mit der degenerierten Pyramide h = 0) müssen behoben werden. Danach: p15-Pool vergrößern, Test-Aufgabe 8 mit eigenen Zahlen versehen und die beiden Skizzen (Zylinder-Netz-Maßstab/Marke, a/2-Label) nachbessern.

## Nachbesserung (w8)
Erledigt: A z10, A p16, p15 (Vorgemacht Rechteck + 10 Varianten), t8 (a=6, h=4, ohne Toleranz), zylinder_netz, pyramide a/2, pyramide_kante + Merke + p11 tolerance 0.06, z2/z7 (Turm höher als breit), z3 (dünne Rohre raus).
Offen (C, nicht bearbeitet): p7–p10/p13/p14-Pool, p17-Tipp, t3-Toleranz, p3-Merke.
