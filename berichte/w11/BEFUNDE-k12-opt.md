# Befunde k12-opt (klasse-12/01-optimierung)

Nativ: 4 Seiten, 51 Aufgaben, 298 Varianten, 0 Fehler. Nachgerechnet: feste Aufgaben, Zufallsregeln, Test. Kein Browser; .py-aufgaben nur gelesen.

## A
keine

## B
- `03-suchverfahren.qmd:k12-opt-py-verfeinern` (auch Merkkasten §1 und .py-frei) – Die neuen Grenzen x±h verlassen [a; b]: Liegt das Maximum am Rand, sucht die nächste Runde außerhalb (verfeinern(lambda x: x, 0, 5, 1, 2) liefert 6). Vorschlag: Merkkasten "in [x*-h; x*+h], aber nicht über a und b hinaus"; im Code `max(links, x-h)`, `min(rechts, x+h)` mit den ursprünglichen Grenzen; Testfall mit Randmaximum ergänzen.
- `03-suchverfahren.qmd` Merkkästen §1/§2 – Grenzen der Verfahren fehlen: Raster kann schmale Spitzen übersehen (steht erst in der Lösung zu k12-opt-such-11); Gradient findet nur ein lokales Extremum, kann den Definitionsbereich verlassen, und "fast 0" hat keine Schwelle. Vorschlag: je ein Satz, Abbruch z. B. |f'(x)| < 0,001.
- `01-extremwertaufgaben.qmd:k12-opt-extrem-2` – Das Feldlabel "x_max" meint die obere Grenze des Definitionsbereichs, liest sich aber wie die Maximalstelle. Vorschlag: "obere Grenze" (wie im Test).
- `01:k12-opt-py-zielfunktion, k12-opt-py-kiste, k12-opt-py-umsatz; 02:k12-opt-py-parameter, k12-opt-py-schar` – Das .py-frei direkt darunter enthält die gesuchte Zeile (b = 20 - a, 32 / x**2, preis * besucher, u/4, x, y = 2*a, -4*a**2). Vorschlag: .py-frei mit anderen Zahlen bzw. anderer Aufgabe, oder nur Ergebnisse vergleichen lassen.
- `04-test.qmd` – Keine Parameteraufgabe, LK-Stoff (02) wird nicht geprüft. Vorschlag: eine LK-Zusatzaufgabe, falls der Testmodus .lk-blick unterstützt (nicht geprüft).
- `04-test.qmd:k12-opt-test-1, -2, -4, -5, -6` – Kein Arbeitsauftrag im Text, die Frage steckt nur in Überschrift bzw. Feldlabels. Vorschlag: je ein Satz mit Operator ("Bestimme ...").

## C
- `01` Vorgemacht Kino: Definitionsbereich (Schritt 4 des Schemas) fehlt, ergänzen 0 ≤ x ≤ 15.
- `02:k12-opt-param-1/-3` – ★★ steht vor ★; tauschen.
- `02:k12-opt-param-7` – Aufgabentext verrät die Lösung von param-2; andere Schar nehmen.

## Gesamturteil
Rechnerisch ist alles Geprüfte korrekt, Zufallsregeln und Testwerte stimmen, Parameter und Rundung der Suchaufgaben sind genannt. Die wichtigsten Nacharbeiten sind die Randbehandlung der Rastersuche, das Label "x_max" und die .py-frei-Blöcke, die Lösungen vorwegnehmen.

## Nachbesserung
Alle B erledigt außer:
- offen: LK-Zusatzaufgabe im Test (02).
- offen: alle C.
- Kein Browserlauf (Vorgabe).
