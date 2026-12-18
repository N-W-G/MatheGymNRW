# Befunde k7-terme (Stichprobe: 03-klammern, 04-binomisch, 05-test)

Native Prüfung: 5 Seiten, 59 Aufgaben, 1285 Varianten, 0 Fehler. Zusätzlich habe ich den Checker (ctm_checkers) mit
alternativen Schülerantworten gefüttert (Skript im scratchpad, `probe_k7.py`).

## A (Aufgabe wird durch Abtippen der Angabe „gelöst“)

Ursache: Ohne `form` nimmt der Checker jeden äquivalenten Term an, und `form: expanded` lehnt nur Potenzen/Produkte
von Binomen ab (`(x+6)^2`, `(x+8)*(x-8)` → not_form), **nicht** `k*(x+a)` oder `a*x+(b*x+c)` (→ correct).
Geprüft: `4*(x+7)` für Antwort `4*x+28` → correct; `(n+1)^2-n^2` für `2*n+1` → correct.

- 05-test.qmd:k7-terme-test-4 – alle 4 Punkte (a–d) durch Abschreiben der Angabe erreichbar (`5*x+(3*x-2)`, `9*x-(4*x+6)`, `4*(x+7)`, `3*(2*x-5)`) – Vorschlag: Checker/Option, die Klammern in der Eingabe ablehnt (eigener Checker oder `reject`-Ausdruck, Syntax prüfen: `reject: "("` führt zu einem Fehler, es erwartet wohl einen Python-Ausdruck), alternativ Angabe als Text/Bild und Eingabe nur Ergebnis mit Wert-Prüfung für zwei Einsetzwerte.
- 03-klammern.qmd:k7-terme-kla-1, kla-2, kla-3, kla-4 (Term), kla-5, k7-term-verein-5 – gleiches Problem: Eingabe der Angabe wird akzeptiert. Gleicher Vorschlag.
- 04-binomisch.qmd:k7-terme-bin-6 – „Vereinfache (x+a)^2-(x-a)^2“: Abtippen der Angabe richtig (kein `form`). Vorschlag: `form: expanded` setzen (lehnt die Potenzen ab) – dann ist `4*a*x` die einzige gängige Form.
- 04-binomisch.qmd:k7-terme-bin-17 Feld „Term“ – `(n+1)^2-n^2` wird als richtig gewertet, die Knobelaufgabe ist trivial. Vorschlag: `form: expanded` für das Feld (Feld 2 ist reine Zahl, daher getrennte Aufgabe oder `form` nur wirkungsvoll bei Feld 1 – ggf. zwei Aufgaben).

(Dasselbe gilt für Test-Aufgabe 3 und 02-vereinfachen – vom Autor als bekannte Grenze gemeldet, hier nur der Vollständigkeit halber.)

## B

- 05-test.qmd:k7-terme-test-7c – `(2-3*x)^2` (mathematisch richtig) wird als not_form abgelehnt (`(3*x-2)^2` nur in dieser Orientierung). Auch Test-5c `x*(8*x-12)` → not_form (ok, da nicht „so weit wie möglich“). Vorschlag für 7c: Lösung/Angabe so wählen, dass kein Vorzeichen-Doppelweg entsteht (z. B. `9x^2 + 12x + 4`), oder Hinweis „Schreibe die Klammer mit x vorn“.
- 05-test.qmd:k7-terme-test-8 – „als ausmultiplizierten Term“ verlangt, aber `x*(x+5)` und `2*x+2*(x+5)` werden akzeptiert. Vorschlag: `form: expanded` setzen (lehnt hier aber nur Binom-Produkte ab, `x*(x+5)` ist eventuell ein Grenzfall – testen) oder Hinweis „ohne Klammern“.
- 05-test.qmd:k7-terme-test-5a – Feld mit `form: factored` für nur den Klammerinhalt (`2*x+5`); funktioniert (auch `x*2+5`), aber `form: factored` ist dort ohne Wirkung und könnte beim Autor als Schutz missverstanden werden. Entfernen oder kommentieren.
- 04-binomisch.qmd:k7-terme-bin-10 – x ist die Seite eines Beets, `x - a` kann bei `a` bis 4 negativ werden; es fehlt eine Angabe wie „x > 4“. Vorschlag: „(mit x größer als 4)“ oder `a = 1..2`.
- 04-binomisch.qmd:k7-terme-bin-6 ★★★ vs. bin-9 ★★ – Sterne ok; Titel „Differenz zweier Quadrate“ ist missverständlich (es sind Binomquadrate; „Differenz zweier Quadrate“ ist die 3. Formel). Vorschlag: „Zwei Binome im Quadrat subtrahieren“.
- 03-klammern.qmd:k7-term-verein-5 – Aufgabe 5 hat nur eine feste Variante, anders als alle Nachbarn (kein `zufall`, Label-Schema `k7-term-verein-5` statt `k7-terme-kla-…`, Hint steht vor Solution im anderen Layout). Vorschlag: auf Zufall umstellen (`2(ax - b) - (cx - d)`) und Label `k7-terme-kla-5` vergeben (dann „Summe mal Summe“ auf kla-6).

## C

- Label-Präfix uneinheitlich: `k7-term-verein-*` (01-aufstellen:244, 02-vereinfachen, 03-klammern:138) neben `k7-terme-*`. Vorschlag: einheitlich `k7-terme-…`.
- 03-klammern.qmd:kla-5 Aufgabe 6 Feld c) – Ergebnis mit `1*x`-Fall nicht möglich (p ≥ 2), ok; Musterlösung zeigt aber `+ x` nur im Text, passt.
- 04-binomisch.qmd:bin-1/2/12/13 – a), b), c) nutzen teils gleiche Variable und zufällig gleiche Zahl (a = c möglich) – harmlos.
- 04-binomisch.qmd:bin-16 – ggT-Bedingung wirkt, aber `n = 1..5` mit `k = 2..5`: Variante `k=2,n=1` ist sehr leicht; unproblematisch.

## Gesamturteil

Inhalt, Rechnung und Aufbau von 03/04 und dem Test sind korrekt und gut gestuft; die Zufallsregeln haben in der Stichprobe keine unlösbaren
oder mehrdeutigen Varianten (bei den Faktorisier-Aufgaben sorgen die ggT-Bedingungen dafür, dass die „so weit wie möglich“-Form eindeutig ist).
Das ernste Problem ist technisch-didaktisch: Bei „Klammern auflösen“ und „Vereinfachen“ genügt das Abtippen der Angabe, im Test sind dadurch
4 von 28 Punkten (Aufgabe 4) geschenkt. Das sollte vor Freigabe über eine strengere Form-Prüfung gelöst werden.
