# Checker-Anpassung (18.12.2026)

`checks.py` ist die geänderte `ctm_checkers/math_exercise/checks.py` (Rohtext-Prüfung für `form: expanded|simplified`,
Prozentzeichen in Antworten). Das Original-Wheel liegt daneben. Test: `python tools/checker-patch/test_checks.py <entpackter Wheel-Ordner>`
(Wheel entpacken, Ordner mit `ctm_checkers/` übergeben).

Neu bauen: geänderte `checks.py` ins Wheel (`ctm_checkers/math_exercise/checks.py`) schreiben, RECORD-Zeile erneuern,
sha256 des Wheels in `checkers.json` **und** `ctm-checkers.js` (`sha256`, `dependency` und Base64 `data`) eintragen.
