# Prüfbericht k6-dar (Klasse 6, Themenfeld 04 Brüche, Dezimalzahlen, Prozente)

## Runde 1 (Befunde vor dem Reparieren, unverändert)

Stand: 01 Kürzen/Erweitern (15 Aufgaben), 02 Vergleichen (23), 03 Dezimalzahlen (22), 04 Prozente (19), 05 Test (11).

### Nativ (`tools/native-pruefen.py`, 1,1 s, 5 Seiten, 90 Aufgaben, 1756 Varianten, 2604 Felder) – 188 Fehler

- `k6-dar-erw-1` (30 Varianten, alle): `mode: exact` mit erweitertem Bruch (z. B. `6/8`) -> „Musterantwort wird nicht angenommen -> not_exact“. exact verlangt vollständig gekürzte Brüche; zum Erweitern unbrauchbar.
- `k6-dar-pack-1` (120 Fehler, alle Felder a–d, Erweitern-Teil): gleicher Grund (exact + erweiterter Bruch).
- `k6-dar-dez-1` (5 Varianten, z. B. `6/10`), `k6-dar-dez-2` (17 Varianten, z. B. `26/100`), `k6-dar-proz-1` (14 Varianten, z. B. `62/100`): exact + Antwort „nicht kürzen“, aber der Bruch ist kürzbar -> not_exact.
- `k6-dar-verg-2`, `k6-dar-verg-8`: „keine Antwortfelder gefunden“ (Pool-Parser; im Browser sind beide Aufgaben unauffällig – vermutlich liest der native Parser das `>` in `data-context`/`data-pool` als Tag-Ende).
- Nicht gefunden (nur Browser): Warnung wegen zu vieler field-labels (verg-12).

### Browser, volle Prüfung (`zufall-pruefen.js` je Seite, alle Varianten; Test mit `test-pruefen.js`)

- 01: 381 Varianten, 351 ok, **30 Fehler** `k6-dar-erw-1` („Mathematisch korrekt, aber nicht in der gesuchten Form“). `k6-dar-pack-1` meldet im Browser **keine** Fehler, obwohl native 120 Fehler sieht (das Browser-Skript prüft offenbar nur auf „Richtig“ im Mehrfeld-Feedback).
- 02: 570/570 ok. Nur Konsolenwarnung: „Überzählige field-labels-Einträge wurden ignoriert für k6-dar-verg-12“ (2 Labels, 1 Feld).
- 03: 443 Varianten, 421 ok, **22 Fehler** (`dez-1`: 5, `dez-2`: 17, gleiche Ursache wie nativ).
- 04: 409 Varianten, 395 ok, **14 Fehler** (`proz-1`, gleiche Ursache wie nativ).
- 05 Test: 100 %, keine Fehler.

### Vergleich der Methoden (Runde 1)

- Beide fanden: erw-1 (30), dez-1 (5), dez-2 (17), proz-1 (14) – exact + ungekürzter Bruch.
- Nur nativ: pack-1 (120 Feldfehler; Browser-Skript übersah es), dazu zwei Fehlalarme (verg-2, verg-8).
- Nur Browser: field-labels-Warnung verg-12 (Konsole).
- Zeit: nativ 1,1 s gegen etwa 12 Minuten für den Browserlauf.

## Reparaturen und Runde 2

- `erw-1`: statt `exact` zwei Felder (Zähler, Nenner). `pack-1` a–d: „Zähler im Kästchen“ bei vorgegebenem Nenner.
- `dez-1`, `dez-2`, `proz-1`: Zähler im Kästchen erfragt statt ungekürzter Bruch (exact entfällt).
- `verg-12`: überzähliges field-labels entfernt. `verg-2`, `verg-8` (native Fehlalarm): `>` in Text/Lösung als `\gt` geschrieben; danach verschwand der Fehlalarm.
- Runde 2: nativ 0 Fehler (5 Seiten, 90 Aufgaben, 1814 Varianten, 2694 Felder). Browser `STICHPROBE=3`: alle vier Lektionen grün (01: 43/43, 02: 65/65, 03: 64/64, 04: 57/57), keine Warnungen. Test 100 %.

## Nachbesserungsrunde 1

Nach `git merge main` (Auswahlfeld, ggT/kgV): Auswahlfelder in 02, Opus-Befunde A1–B9 und C10–C21 eingearbeitet. Nativ 0 Fehler (98 Aufgaben, 2041 Varianten), Browser STICHPROBE=3 alle vier Lektionen grün, Test 100 %.
