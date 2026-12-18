# BEFUNDE k7-grund (Stichprobe: Eingangstest, 01-bruchrechnung, 02-ganze-zahlen, 03-winkel, 04-haeufigkeiten-dreisatz)

Native Pruefung: 0 Fehler (52 Aufgaben, 841 Varianten); nur Hinweis "k7-grund-haeuf-3: 25 von 30 Varianten" (harmlos, Pool ist kleiner).
Eingangstest: alle `#| thema:`-Pfade existieren, Punkte = Felder (18), Themen gedeckt, Loesungen stimmen. Keine A-Befunde.

## A (falsch/unloesbar/irrefuehrend)
Keine.

## B (Didaktik/Realismus/Eingabeform)
1. 01-bruchrechnung.qmd:k7-grund-bruch-1 und -bruch-2 (Festaufgaben, `mode: exact`) - Aufgabentext sagt nicht "Kuerze vollstaendig" (3/5*10/9 = 30/45 verlangt 2/3; 5/6-1/2 = 2/6 verlangt 1/3); Schueler mit 30/45 oder 2/6 scheitern ohne Grund. - Vorschlag: Zeile "Kuerze vollstaendig." in den Aufgabenkopf (oder `mode` weglassen, wenn Gleichwertiges ok ist).
2. 01-bruchrechnung.qmd:k7-grund-bruch-10 (Zahl mal Bruch, Zufall) - Ergebnis b*a/n kann kuerzbar oder ganzzahlig sein (z. B. 4*1/4 -> "4/4", 3*1/6 -> "3/6"), Loesung zeigt nur ungekuerzten Bruch, Text "Gib das Ergebnis als Bruch an". - Vorschlag: Bedingung `ggT(b, n) == 1` oder Text "Kuerze" + Kuerzschritt in `#| loesung`.
3. 02-ganze-zahlen.qmd:k7-grund-ganz-5 (Winter-Temperatur) - Bereiche t 4..9, e 4..15 ergeben Abendwerte bis -21 °C (z. B. -9, +3, -15); fuer NRW unrealistisch und ueberraschend. - Vorschlag: `t = 2..6`, `d = 4..10`, `e = 3..8` mit `bedingung: d - t - e >= -8`.
4. 04-haeufigkeiten-dreisatz.qmd:k7-grund-haeuf-2 (Wuerfel) - a = 3..30 bei n = 20/25/40/50: bis 19 Sechsen in 20 Wuerfen ist absurd (erwartet ~n/6). - Vorschlag: `a` nur 2..(n/3) bzw. `bedingung: 3*a < n`.
5. 04-haeufigkeiten-dreisatz.qmd:k7-grund-haeuf-5 - Eingabeform: Antwort 0.25 (Dezimal) - Prozent/Bruch (25%, 1/4) werden nur akzeptiert, wenn der Checker aequivalent zaehlt; im Text nicht gesagt. - Vorschlag: Hinweis "(als Dezimalzahl)" im Feldlabel.
6. 04-haeufigkeiten-dreisatz.qmd:k7-grund-haeuf-1 (Bruch) - Loesung zeigt nur den Bruch a/n ohne Hinweis, dass Kuerzen erlaubt/nicht noetig ist (bei n=20, a=10 wird 10/20 verlangt). - Vorschlag: "Kuerzen ist nicht noetig" im Text oder `#| loesung` mit gekuerzter Form.

## C (Kleinigkeiten)
- 04:dreis-2 und dreis-3 (gleicher Videokontext, nur Umkehrung) - dreis-3 mit anderem Kontext (z. B. Lesen/Seiten) fuer Abwechslung.
- 03-winkel.qmd:wink-1 und wink-2 sehr aehnlich (Nebenwinkel zweimal) - wink-1 als Stufenwinkel oder Nebenwinkel mit Gleichung variieren.
- 01-bruchrechnung.qmd:bruch-19 a) und c) haben beide Loesung 20 - c) auf anderen Nenner (z. B. 9/□ = 0,36 -> 25) aendern.
- Labels in 01-bruchrechnung nicht fortlaufend (bruch-5..-19 gemischt) - nur kosmetisch, eindeutig.
- Known/akzeptiert: Winkelaufgaben ohne Grafik; bruch-1 Plus/Minus blockweise.

## Gesamturteil
Inhaltlich sauber: Rechnungen, Loesungen und Zufallsregeln stimmen, Eingangstest ist vollstaendig und passend (Tests decken alle Lektionen ab, Punkte = Felder). Offene Punkte sind vor allem fehlende "Kuerze"-Hinweise bei `mode: exact` (bruch-1/-2) und unrealistische Zufallsbereiche (ganz-5, haeuf-2). Nach diesen Korrekturen ist das Themenfeld ohne Bedenken freigebbar.
