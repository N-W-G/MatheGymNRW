# Befunde K9 07 Potenzen (Stichprobe: 01, 02, 03, 04-test)

## A – falsch / irreführend
1. 01-zehnerpotenzen:k9-pot-zehn-6 – Die Überschriftzeile vor dem Block enthält `{{d}}$\cdot 10^{12}$ … {{f}}$\cdot 10^6$` außerhalb des Zufallsblocks; auf der Seite steht wörtlich „{{d}}“ / „{{f}}“ (im gebauten HTML bestätigt). – Den Satz „Eine Festplatte fasst … Ein Foto braucht …“ aus der Zeile streichen (steht ohnehin im Block).
2. 01-zehnerpotenzen:k9-pot-zehn-8 – Aufgabentext `${{z}} = {{m/10}}$ (Faktor) · 10^n` zeigt den gesuchten Faktor schon an (z. B. „1200 = 1,2 (Faktor) · 10^n“); das Feld „Faktor“ ist reines Abtippen. – Schreiben: `${{z}} = \text{Faktor} \cdot 10^{n}$`.

## B – didaktisch / Lehrplan / Realismus / Sterne
1. 02-potenzgesetze:k9-pot-gl-5 – 3 von 4 Paaren (4·0,25; 0,5·2; 0,2·5) ergeben Produkt 1, Antwort immer 1; Paar 1 (2·5) dupliziert Vorgemacht (2^4·5^4). – Basen mit Produkt 10 / 100 / 0,1 mischen (z. B. 25·4, 0,5·20, 2·0,05), Vorgemacht-Beispiel meiden.
2. 02-potenzgesetze:k9-pot-pot-5 d) – `2^{3^2}` (Potenzturm) wurde nirgends eingeführt (Lehrplan: nicht nötig). – d) ersetzen, z. B. `(2^3)^2 > 2^3 · 2^3`? (=, Vergleich der Gesetze) oder `(2^2)^3 < 2^{2^3}` erst nach Erklärung; sonst streichen.
3. 01-zehnerpotenzen:k9-pot-zehn-6 und k9-pot-zehn-17 – Quotient von Zehnerpotenzen (10^12 : 10^6, 10^-3 : 10^-10) kommt vor, bevor das Divisionsgesetz in Lektion 02 steht. – Hinweis „Zehnerpotenzen teilt man durch Kürzen der Nullen“ ergänzen oder die Aufgaben nach 02 verschieben (zehn-17 als Knobel akzeptabel).
4. 03-negative-rationale:k9-pot-rat-1/-2/-4 – Zufall erzeugt unkürzbare Brüche im Exponenten: m=4,n=2 → a^{4/2}; m=2,n=4 → a^{2/4}; rat-4: m=n → a^{-2/2}, a^{-3/3}. – Bedingung `ggT(m, n) == 1` (rat-4: auch `m != n`), rat-2 Zähler ungerade {3,5}.
5. 03:k9-pot-rat-7 (Planet T = a^{3/2}) – Altersgerecht und gut (Kepler, 4/9/16 AE → 8/27/64 Jahre, realistisch zwischen Jupiter und Uranus). Aber nur 3 Varianten, „Neue Zahlen“ wiederholt schnell. – Pool auf {4, 9, 16, 25, 36} erweitern (125/216 Jahre bei 25/36 AE gehen noch, 25 AE ≈ Uranus+).
6. 03:k9-pot-wur-7 – Sandkasten bis 9 m × 9 m (81 m²) unrealistisch. – `s = 2..4` (4–16 m²) oder „Spielplatz/Beet“ bei großen Werten.
7. 03:k9-pot-wur-6 – ★★★, aber Vergleich ist leicht (c trivial, a/b/d direkt ausrechenbar). – ★★ setzen.
8. 02:k9-pot-gl-4 / 03:k9-pot-neg-1 und Test – Abtipp-Falle: Termfelder ohne `form` werten `(2/3)^2` oder `2^-3` beim Parsen selbst aus (CLAUDE.md-Hinweis); „Schreibe als Bruch/gekürzten Bruch“ lässt sich durch Abtippen der Angabe lösen. – Bei Aufgaben, die Anwenden eines Gesetzes verlangen, Exponenten-Felder (☐) nutzen; gl-4 mit `#| form: simplified` o. Ä. prüfen, ob der Checker den Rohtext ablehnt. Im Test ist Berechnen (6a, 6d, 7) legitim.
9. 02:Abschnitt 4 – Merke nennt auch (a/b)^n = a^n/b^n, Vorgemacht/„warum“ behandelt nur das Produkt. – Eine Zeile zum Bruch ergänzen („Zähler und Nenner sind Faktoren“).
10. Test 04 – Deckt Teilbereiche ab (Punkte 25 = Felder, 45 min plausibel, Ergebnisse alle nachgerechnet richtig). Es fehlen Division mit Variable (x^8 : x^3) und (a/b)^n; Aufgabe 4 hat keine Zehnerpotenz-Division mit Exponentenfeld außer Aufg. 3. – Optional 4b) auf `x^{9} : x^{6}` oder Bruchpotenz erweitern.

## C
- 02:k9-pot-mul-2 – 10^8 (100000000) als Zahl eintippen unhandlich; Exponent max. 3 oder Basen 2/3/5 statt 10.
- 02:k9-pot-ges-1 a) = Vorgemacht-Beispiel 2^3·2^4 (nur Exponenten ändern: 2^3·2^5).
- 01:k9-pot-zehn-1 Lösung: „$5^3 = 5$ wird 3-mal als Faktor …“ holprig.
- 01:k9-pot-zehn-10 – `\cdot 10^{ }` mit leerem Exponenten vor dem Feld wirkt seltsam; besser „· 10^ [Feld]“ ohne leere Klammer.
- Rundung/wiss. Schreibweise mit Rundung (z. B. 9,46 aus 9 460 730 …) kommt nirgends vor – bewusst? sonst eine ★★★ ergänzen.

## Gesamturteil
Inhaltlich sauber: alle geprüften Rechnungen, Lösungen und Testwerte stimmen; die Erklärungen („Faktoren zählen“, Kürzen, Reihen halbieren, „Gesetze sollen weitergelten“) sind für 14–15-Jährige gut verständlich; Wurzeln/rationale Exponenten decken die n-ten Wurzeln ab, Planetenumlauf ist altersgerecht; je Teilbereich ein Gesetz (nur Päckchen/Abschnitt 5 gemischt, wie vorgesehen). Vor Freigabe müssen die zwei A-Befunde (sichtbare Platzhalter in zehn-6, Antwort verraten in zehn-8) behoben werden; die Zufallsbedingungen für unkürzbare Exponentenbrüche (rat-1/2/4) und gl-5 sind schnell gemacht.

## Nachbesserung (offen geblieben)
- C komplett nicht bearbeitet. B7 (wur-6 Sterne) auf ★★ gesetzt. gl-4 und neg-1 auf Zahlenfelder (Zähler/Nenner bzw. Nenner) umgestellt, nicht mit form-Checker getestet.
