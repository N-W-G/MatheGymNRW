# Befunde Klasse 10 / 02 Exponentialfunktionen (Stichprobe: 02, 03, 04, 05, 06, 07)

Alle Zahlen (Nachschlagetabellen 06-a-1/a-2, feste Musterwerte, Test, Vorgemacht) nachgerechnet; "x zuerst"-Pools per Skript auf Rundungsabweichung geprüft.

## A (falsch/irreführend)

- 06-anwendungen.qmd:k10-exp-a-8 – Pool q=1,3 / n=20 liefert f = 380 m² (< 1000 m² Teichfläche), Vielfaches `round(0,38)` = 0. Die Lösung sagt trotzdem "unmöglich", die Aufgabe heißt "Absurde Vorhersage". Auch q=1,3 / n=25 (1411 m², nur 1-faches) ist nicht absurd. -> Bedingung `bedingung: f > 2000` (oder n/q so wählen, dass das Vielfache >= 3 ist).

## B (didaktisch/Sterne/Realismus)

- 04-gleichungen-ohne-log.qmd Abschnitt 2 – "Probieren und Annähern" ist knapp: Es fehlt, wie man den Taschenrechner bedient (Potenztaste, Hochzahl 10,3 eintippen) und wie man entscheidet, in welche Richtung das nächste Zehntel geht (zu klein -> größeres x). Vorgemacht springt von 10 direkt zu 10,3/10,4. -> ein Schritt "Wie entscheidest du die nächste Probe?" mit Tabelle x | 1,04^x | zu klein/zu groß.
- 04:k10-exp-e-5 (★★★ gleiche Basis) – Das Verfahren steht nur als Fließtext vor der Aufgabe, ohne `.schrittweise`-Vorgemacht (Nutzer verlangt ausführliche Wege). -> Vorgemacht mit Schritten: beide Seiten als Potenz derselben Zahl, Potenz einer Potenz, Hochzahlen gleichsetzen, Probe.
- 05-logarithmus.qmd Merke Abschnitt 2 – Regel "Hochzahl nach vorn" wird nur behauptet und an einem Beispiel (lg 10³) geprüft, nicht begründet; auf ihr beruht der Basiswechsel und Aufgabe 11. -> eine Begründungszeile ("q = 10^m, also q^x = 10^(m·x), also lg(q^x) = m·x = x·lg q") im `.warum`.
- 05:Abschnitt 3 Merke – "Ist q < 1, sind lg(q) und lg(c/a) beide negativ" stimmt nur, wenn c/a < 1 (Abnahme bis zu einem kleineren Wert). -> "… und der Zielwert kleiner als der Startwert ist".
- 05: Es fehlt der Hinweis, Zwischenergebnisse nicht zu runden (Vorgemacht rechnet mit 4 Stellen, Schüler mit 3 Stellen bekommen 12,0 statt 11,98). -> Satz im Merke/Tipp "erst am Ende runden; im Taschenrechner als Bruch in einer Zeile eingeben".
- 05:k10-exp-l-6 (★★★ Fehler finden) – "Bens Ergebnis" steht im Aufgabentext und wird nur abgetippt (Abtipp-Falle), der richtige Wert ist ein einfaches Log wie in Aufgabe 1. Sterne zu hoch. -> ★★ und nur "richtiger Wert" als Feld, oder zweites Feld: "Was hat Ben gerechnet?" (Auswahl geteilt/multipliziert) bzw. nach dem Ergebnis des richtigen Wegs mit anderem Fehler.
- 05:k10-exp-l-5 (pH, ★★) – Antwort ist nur der Betrag der Hochzahl aus dem Text (k), also fast Abtippen; ★ genügt. Außerdem "wie sauer": pH 9 und 12 sind basisch. -> k auf {2,…,7} begrenzen oder Text "wie sauer oder basisch".
- 03:k10-exp-h-5 – Zinssätze 8, 10, 12 % pro Jahr sind für ein Sparkonto unrealistisch (Anlage ok, Sparbuch nicht). -> p auf {3,4,5,6} (n = 24, 18, 15, 12) oder Kontext "Geldanlage/Kredit".
- 06-anwendungen.qmd Vorgemacht Verdopplungszeit 5 % – "Beim Probieren in Lektion 4 …1,05^14 ≈ 1,98" stimmt nicht: Diese Werte stehen in Lektion 3 (Aufgabe h-5), in Lektion 4 nicht. -> "in Lektion 3" bzw. die Werte hier selbst angeben.
- 06:k10-exp-a-15 (★★★) – gleiche Geschichte und gleiches Verfahren wie das Vorgemacht direkt davor (Dosen 8/13/18 Uhr, Halbwertszeit 5 h), nur andere Zahlen. -> ★★ oder Variante: drei Dosen / andere Zeitpunkte (z. B. 8, 11, 18 Uhr), damit nicht nur die Zahlen getauscht sind.
- 06:k10-exp-a-6 – ja/nein ist zu 50 % erratbar. -> Hint/Lösung ok; optional Feld pro Teil mit kurzer Begründung als Auswahl (ja – Zeitraum kurz / nein – Grenze überschritten).

## C (Kleinigkeiten, max. 5)

- 05:k10-exp-l-12/-13 – Toleranz 0,05 bei "zwei Nachkommastellen"; Musterlösung zeigt gerundetes x (z. B. 2,6 statt 2,61, Rundung durch c). Funktioniert, nur Lösungstext "≈ 2,6" weicht vom Taschenrechnerwert ab (max. 0,012). Ggf. `tolerance: 0.02`.
- 03:k10-exp-h-13 (⭐ Knobel) – zu leicht für Knobel (zwei Mal Halbieren zählen). -> z. B. "Nach wie vielen Tagen ist von A so viel übrig wie von B nach 12 Tagen?".
- 02:k10-exp-g-5 – "ab welchem ganzzahligen x … bleibt es für alle größeren" ist für negative x (2^x > 5x+20 für x ≤ −5) formal heikel; Plotter zeigt nur x ≥ −1. -> "für x ≥ 0".
- 04:k10-exp-e-7 – bei q=1,5/x=2,5 ist c=2,8 mit exaktem x=2,54; Antwort 2,5 korrekt, Toleranz 0,1 akzeptiert auch 2,6. Unkritisch.
- Stale: `_site/…/99-tmp.html` und `.quarto/idx/…/99-tmp.qmd.json` im Worktree (keine Quelle), vor Veröffentlichung entfernen; `native-pruefen.py` bricht unter cp1252 an Zeichen "✗" ab (PYTHONUTF8=1 setzen).

## Geprüft und in Ordnung

- 06-a-1 (23,45 / 17,67 / 14,21 / 11,90 / 9,01 / 7,27) und a-2 (13,51 / 6,58 / 4,27 / 3,11 / 1,94) stimmen; a-3-Pool, a-12 (29,99 / 21,57 / Gleichstand ab 22 Jahren), a-9 (9,8 J.), a-10 (Feld 21).
- x-zuerst-Pools (04-e-7, 05-l-8/-12/-13/-14/-15, 06-a-4/-5/-13/-14, 03-h-5): Abweichung durch Rundung der Angabe höchstens 0,04 (Toleranzen 0,05–0,1 passen), `ceil(x)` bleibt in l-14 und a-13 in allen Varianten gleich.
- Wachstumsfaktor-Vorzeichen bei Abnahme: l-15, a-2, h-12, Test 2 korrekt erklärt (beide Logs negativ, Quotient positiv).
- Test 07: alle Musterwerte stimmen (84,9; 7,6; 6,64; 17,28/18/23,45; 14/4183), 25 P. in 45 min plausibel, Teilbereiche abgedeckt (Lektion 1 nur durch Aufgaben 1–2, Lektion 4 und 6 knapp).

## Gesamturteil

Mathematisch sauber, Zahlenwerte und Tabellen stimmen; die Zufallsrundungen sind unkritisch. Ein echter Fehler (a-8-Pool mit Fläche unter der Teichgröße). Der Schwachpunkt ist die vom Nutzer verlangte ausführliche Erklärung: Probieren (04), gleiche Basis (04) und die Regel "Hochzahl nach vorn" (05) sind zu knapp bzw. nur behauptet. Danach ist das Themenfeld freigabefähig.

## Offen (nicht bearbeitet)

C-Punkte (l-12/-13 Toleranz, h-13 Knobel, g-5 "x >= 0", e-7). Stale 99-tmp.html in _site und .quarto/idx: Entfernen vom Sicherheits-Hook blockiert (rm), manuell loeschen; nicht im Git.
