# Befunde klasse-13/02-konfidenzintervalle und 03-normalverteilung

## A
- 03/01-gauss-kurve.qmd:k13-normal-sigma – "Wie groß darf σ höchstens sein", Lösung 3,04: exakt σ ≤ 3,0398; mit σ = 3,04 liegen 5,001 % (> 5 %) unter 495. Die Toleranz 0,011 akzeptiert sogar 3,05. – Text "(2 Nachkommastellen, abrunden)", Lösung 3,03, `tolerance: 0.001`, Lösungsweg anpassen (vgl. Aufgabe 14, dort wird aufgerundet).

## B
- 02/02-test.qmd:k13-konf-test-3 (.solution) – genaue obere Grenze ist 0,47262, also 0,473 statt 0,472.
- 02/02-test.qmd:k13-konf-test-1 – dieselben Zahlen wie 01:k13-konf-rueck (n = 400, h = 0,36, [0,313; 0,407]), die Lösung ist dort verraten. – Test z. B. "164 von 400": [0,362; 0,458].
- 02/01:k13-konf-py-passt – Tests bestehen auch mit dem Näherungsintervall, obwohl die genaue Bedingung verlangt ist. – Ergänzen: `assert passt(60, 500, 0.15) is True` (Näherung endet bei 0,1485, genau bei 0,1514).
- 02/01 §1 `.py-frei` (Simulation) – enthält mit `e = 1.96*sqrt(h*(1-h)/n)`, `h-e`, `h+e` die komplette Lösung von k13-konf-py-naeherung (§9). §2 `.py-frei` zeigt ebenso die Verträglichkeitsbedingung für k13-konf-py-genau. – §1: Simulation erst hinter die Aufgabe stellen oder Grenzen nicht ausrechnen; §2: nur Abstände ausgeben bzw. bewusst als Teilschritt belassen.
- 03/01:k13-normal-py-flaeche – beide Tests sind symmetrisch um μ, linke/rechte Rechtecke statt Mitte bestehen ebenfalls. – Ergänzen: `assert abs(flaeche(0, 1, 0, 1, 100) - 0.34134) < 0.0002`.

## C
- 03/02-test:k13-normal-test-5 – Toleranz 0,1 lässt die 2σ-Faustregel (244/256) knapp bzw. je nach Gleitkomma zu; `tolerance: 0.06` wäre eindeutig.
- 02/01 §2 – Python-Suche liefert für 60/200 die Grenze 0,366, Vorgemacht 0,367; ein Satz "die Suche rundet nach innen" hilft.

## Gesamturteil
Beide Themenfelder sind rechnerisch sehr solide: Zufallspools, Intervallgrenzen, Stichprobenumfänge (alle korrekt aufgerundet) und normCdf-/invNorm-Werte stimmen, auch mit exaktem z. Nachzubessern sind die Rundungsrichtung bei σ, eine Rundung im Test, eine Dopplung Lektion/Test und die Trennschärfe bzw. Verraten bei einigen Python-Aufgaben.

## Stand Nachbesserung
A und B erledigt. Offen (C): Toleranz k13-normal-test-5, Satz "die Suche rundet nach innen" in 02/01 §2.
