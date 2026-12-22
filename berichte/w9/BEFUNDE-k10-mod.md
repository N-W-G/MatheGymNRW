# Befunde k10-mod (Stichprobe: SVG-Graphen, Pools, Test; Lektionen quergelesen)

A: 0 · B: 3 · C: 4. `native-pruefen.py _site/klasse-10/07-modellieren`: 0 Fehler. Kein Browserlauf.
SVGs aus den Koordinaten nachgerechnet (A–P, Wasserstand, Flugbahn, I–K, Test L/M/N/P): Typ und Ablesewerte passen.

## B

1. `01-funktionen-vergleichen.qmd:k10-mod-e-10` – Gitter und Beschriftung der y-Achse stehen bei −1, 1, 3, …, 17. Die
   abzulesenden Punkte (2, 4, 8, 10, 16) liegen zwischen den Linien, die 0 (x-Achse) hat weder Linie noch Zahl.
   → Ticks bei 0, 2, 4, …, 16 erzeugen (alle drei Graphen I, J, K).
2. `03-modelle-anwenden.qmd:k10-mod-v-12` – Die zweite Frage ist mit „15“ direkt aus dem Aufgabentext abschreibbar
   („20 °C um 15 Uhr“) und damit ohne Modell lösbar. → Fragen: „Es ist 16 Uhr. In wie vielen Stunden ist es das nächste
   Mal am wärmsten?“ → 23 (Lösungstext anpassen).
3. `04-test.qmd` – Der Teilbereich „Grenzen eines Modells / sinnvoller Bereich“ (Lektion 3, Abschnitt 2) kommt nicht vor.
   → z. B. in `k10-mod-test-8` oder als eigene 2-P.-Aufgabe: „$f(t)=96-8t$: bis zu welchem t sinnvoll?“ → 12.

## C

- `04-test.qmd:k10-mod-test-3`, `-test-8`, `03:k10-mod-v-5`, `-v-7`: Zahlenfelder unter `mode: string_ci` – „1,50“, „6,0“
  oder „805,0“ gelten als falsch. → Zahlen in eigene Zelle (equivalent/numeric), nur Wortfelder als string_ci.
- `01:k10-mod-e-10`: ★★★ ist hoch für „Differenzen/Quotienten prüfen“. → ★★.
- `04-test.qmd:k10-mod-test-1 d`: „Karussell, das auf und ab fährt“ → „ein Sitz, der sich beim Drehen gleichmäßig hebt und senkt“.

## Gesamturteil

Das Themenfeld ist fachlich sauber: Die nachgerechneten Lösungen stimmen, die Graphen sind eindeutig und passen zu den
Zahlen, die Modellwahl ist jeweils eindeutig, Rundungsvorgaben und Toleranzen passen. Test-Punkte (23) und 40 Minuten
sind plausibel. Vor dem Merge sollten die drei B-Punkte (Raster bei I–K, abschreibbare Antwort in v-12, Lücke im Test)
nachgebessert werden.

## Nachbesserung

Erledigt: B1-B3, C (Karussell-Text).

Offen: C (Zahlenfelder unter string_ci in test-3, test-8, v-5, v-7; Sterne bei e-10).
