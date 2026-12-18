# Befunde Klasse 8 – Bruchterme und Bruchgleichungen (Stichprobe)

Geprüft: Lektion 02 (komplett), 03 (komplett), 04 (komplett, inkl. Knobel sa-14), Test. Lektion 01 nicht.
Technik: `quarto render klasse-8/05-bruchgleichungen` ok. `native-pruefen.py` mit Ordnerargument meldet "0 Seiten" (Pfadproblem), ohne Argument: 5 Seiten, 80 Aufgaben, 1517 Varianten, 0 Fehler.
Alle Zufallsformeln in 02, 03, 04 und alle Test-Lösungen von Hand nachgerechnet: mathematisch korrekt, Scheinlösungen/D stimmen, Knobel sa-14 (harmonisches Mittel) stimmt.

## A (falsch/unlösbar/irreführend)

- 03-bruchgleichungen-loesen.qmd:k8-bruchgl-4 (Abschn. 1, Aufgabe 3) – Die Aufgabenstellung fehlt im Aufgabentext: "Löse: 3/x + 1/2 = 2" steht nur in `.solution`, der Hint ("3/x = 3/2") verrät schon den halben Weg. Sichtbar ist nur "Aufgabe 3 ★★" und `x = _`. Vorschlag: Text "Löse: $\frac{3}{x} + \frac{1}{2} = 2$." vor den Codeblock, Hint z. B. "Hauptnenner 2x", Solution nur Rechenweg.
- 02-erweitern-kuerzen.qmd:k8-bruch-kue-9 (Skatepark) – Feldbeschriftung "Gesamtpreis bei 10 Personen", aber erwartet ist k*10+k*a, also der Preis bei x = 10 (= 10+a Personen). Wer "10 Personen" wörtlich nimmt, rechnet 10*k und liegt falsch. Außerdem unnatürlich ("x + a Personen"). Vorschlag: Label "Gesamtpreis bei x = 10" und Text "für x = 10 (also {{10+a}} Personen)" oder Anzahl Personen direkt als Term "Personen: x + a" einführen.

## B (didaktisch/Sterne/Realismus)

- 03:k8-bruch-gl-18 (Abschn. 4, Aufgabe 2) und gl-19 b) – Jede Variante ist eine Scheinlösung (Antwort immer 0, in gl-19 b) fest `_[0]`). Lernt nur "immer 0 eintragen"; das Unterscheiden (echte Lösung vs. Schein) wird nicht geübt. Vorschlag: per Zufallsschalter (wie gl-17 mit s) in der Hälfte der Varianten rechte Seite so wählen, dass x != a herauskommt.
- 04:k8-bruch-sa-9 (★★★) – Einfacher als sa-7 (★★) und fast identisch zum Vorgemacht (Skater, gleiche Zeit); Gleichung ist vorgegeben, nur ein Bruch pro Seite. Vorschlag: ★★ (oder ★), und das ★★★ ohne vorgegebene Gleichung.
- 04:k8-bruch-sa-3 (★★★) und sa-8 (★★★) – Gleichung ist vorgegeben, Rechnung ist ein Schritt. Eher ★★. sa-14 (Knobel) ist dagegen angemessen schwer, keine Gleichung vorgegeben; für Klasse 8 machbar, Hint ist gut.
- 04:k8-bruch-sa-11 (Studentenfutter) – Nüsse 4-8 €/kg sind zu billig und billiger als Trockenfrüchte (10-14 €/kg); real ist es meist umgekehrt. Vorschlag: p1 (Trockenfrüchte) 6-10, Nüsse 10-14, oder "Nussmischung" Preise passend umdrehen.
- 04:k8-bruch-sa-10 – Zahlen b=3, m=2 ergeben genau das Vorgemacht (6 und 3 Tage, 1 Tag zusammen); Beet in bis zu 18 Tagen allein ist unrealistisch. Vorschlag: b in {3,4,5,6} beibehalten, aber Einheit Stunden ("Pflaster verlegen") oder m nur {2}, und Vorgemachtes anders wählen.
- 03:k8-bruch-gl-9 (Bus zum Festival) – 4-10 Personen mieten einen Bus für 120 oder 240 €, Preis pro Person 12-60 €: Bus für 6 Personen unrealistisch (Kleinbus/Van?). Vorschlag: "Kleinbus", oder K = 240/360/480 mit q in 6..12.
- Test:Aufg. 8 und 9 – nur 1 P. für Sachaufgaben (Gleichung muss aufgestellt/gelöst werden), dafür 3 P. für Definitionsmengen. Gewichtung wirkt umgekehrt zum Anspruch. Vorschlag: Aufg. 8 und 9 je 2 P., Aufg. 1 auf 2 P.; Gesamt 20 P. bleibt bei 40 min plausibel. Außerdem Aufg. 8 ohne vorgegebene Gleichung, Aufg. 9 mit – inkonsistent.
- 02:k8-bruch-kue-8 (★★★) – Nur Einsetzen in $(x+4)/4$; maximal ★★ (eher ★), dazu nur 4 Varianten.
- 03:k8-bruch-gl-11 (★) – Erst zwei Brüche addieren, dann Gleichung lösen: eher ★★ (zwei Schritte).

## C

- Kleine Pools: 03:gl-14 (6 Varianten), 04:sa-1/sa-2 (4), 04:sa-4 (4), 04:sa-13 (4), 04:sa-14 (3), 02:add-5 (6), 02:kue-8 (4).
- 04:sa-1 und sa-2 sind dieselben Zahlen vorwärts/rückwärts (Wandbild vs. Rampe) – Abwechslung gering.
- 03:gl-21 (Mias Fehler) wiederholt das Beispiel aus dem Vorgemacht (a/x + 1 = c); 03:gl-20 Umkehraufgabe ist gut.
- Labels uneinheitlich (k8-bruchgl-N vs. k8-bruch-gl-N), ohne Folgen.
- 03:gl-17 Feld "Linke Seite" erwartet unvereinfachten Bruch a/(x0+b); bei s=1 ist der Wert ganzzahl (c) – Eingabe "3" muss als gleich gewertet werden (laut native-pruefen ok, nur im Browser nachprüfen).

## Gesamturteil

Mathematik, Definitionsmengen und Scheinlösungen sind durchgehend korrekt, die Zufallspools sind sauber konstruiert (alle Lösungen ganzzahlig, keine Division durch 0, Bedingungen greifen). Zwei echte Fehler in der Darstellung (fehlender Aufgabentext, irreführendes Label) müssen vor Freigabe behoben werden. Danach noch Sterne/Realismus in der Sachaufgaben-Lektion und die Scheinlösungs-Vielfalt nachschärfen; Lektion 01 wurde nicht geprüft.

## Nachbesserung (erledigt)
A beide, gl-18/gl-19b gemischt (Zufallsschalter), Sterne (kue-8, gl-11, sa-3/8/9, ein-5), sa-10/sa-11/gl-9 Realismus, Test-Punkte (20 P.). Lektion 01 gegengelesen: nur Stern ein-5.
Offen: alle C-Punkte; Test Aufg. 8/9 jetzt beide ohne vorgegebene Gleichung.
