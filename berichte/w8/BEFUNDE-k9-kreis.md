# Befunde Klasse 9 / 03 Kreis (Stichprobe: 02, 03, Test)

## A (falsch / irreführend)
- 02-halbkreis-ring.qmd:Vorgemacht „Umfang eines Halbkreises“ – 188,5 + 120 = 308,5 wird zu „≈ 309“ gerundet; exakt ist 308,4956 = **308 cm**. Doppelrundung. – Mit 188,50 rechnen und „≈ 308“ schreiben (oder auf eine Nachkommastelle fragen: 308,5).
- 02-halbkreis-ring.qmd:k9-kreis-z-10 – Text sagt „unten ohne Rahmen, also Seiten und Bogen“, Musterantwort/Lösung/Hinweis enthalten aber den Boden (u = b + 2h + πb/2). Aufgabe und Lösung widersprechen sich. – Text ändern: „Rahmen rundherum, also zwei Seiten, Boden und Bogen“ (Klammer streichen).
- 03-bogen-sektor.qmd:k9-kreis-bs-6 – Toleranz 0,1 bei b auf 1 NK gerundet: für (r;w) = (3;45), (4;45), (10;45), (11;45) liefert korrektes Rechnen 3,1 / 3,9 / 10,1 / 10,9, Abstand exakt 0,1 zur Musterantwort, Gleitkommagrenze, kann abgelehnt werden. Auch mit 3,14 (3; 4; 10). – tolerance: 0.2 (oder b mit 2 NK vorgeben).

## B
- 04-test.qmd:k9-kreis-test-3 – 1 % für „Umdrehungen“ (980) lässt 970–990 zu, das Aufrunden wird nicht geprüft (979 oder 975 richtig). Gleiche Toleranz gilt für den Umfang. – In zwei Aufgaben/Blöcke teilen (Umfang tol 0.01, Umdrehungen tol 0.5) oder Toleranz 0.5 und Umfang 2,04 ± 0,5 vermeiden. Wer mit gerundeten 2,04 rechnet, bekommt 981 (979,4→980 vs. 980,4→981): Feld als „980 oder 981“ erlauben oder Hinweis „mit dem ungerundeten Wert rechnen“.
- 03-bogen-sektor.qmd:k9-kreis-bs-17 (Weide) – ★★★, aber nur ein Halbkreis mit gegebenem r; faktisch ★. – Sterne senken oder echte Knobelei (Mauerecke, Viertel-/Dreiviertelkreis, Leine um die Ecke).
- 03-bogen-sektor.qmd:k9-kreis-bs-18 – Lösung nennt „1 im Bogenmaß“ / Trigonometrie: Vorgriff auf K10. Als Ausblick vertretbar, aber Lehrplan-Hinweis. – Satz streichen oder als „(später mehr dazu)“ ohne Begriff. Die Frage „Hängt er vom Radius ab?“ wird vom Feld nicht geprüft; Lösung beantwortet sie, ok.
- 02-halbkreis-ring.qmd:k9-kreis-z-11, z-12, z-13 (+ Test 6) – dreimal derselbe Kontext Laufbahn, dazu z-12 (★★★) nur Rechteck + Kreis wie z-11. – z-12 als Sportplatz mit Rasen im Vergleich neu fassen, z-13 anderes Kontextbeispiel (Rennbahn/Tunnel), Sterne z-12 auf ★★.
- 03-bogen-sektor.qmd:k9-kreis-bs-1 / bs-2 – nahezu identische ★-Aufgaben (nur Winkelpool). – bs-2 als Rückwärts-/Kontextaufgabe oder Winkel in Pool von bs-1 mischen.

## C
- bs-3 (Wischer) und bs-16 (Wischer) gleicher Kontext; bs-16 evtl. anderer (Radarfeld, Leuchtturm-Lichtkegel).
- 03: Zahlen in Test und Lektion „auf eine Nachkommastelle“ mit 3,14-Toleranz sonst ok; π-Regel konsistent in Lektion und Test formuliert, Test-Toleranzen (1 %) tragen beide Wege.
- SVGs liegen als Einzeiler im Code (maschinell erzeugt, `aria-label` vorhanden); Geometrie von bogen.html und bahn.html stimmt (70° exakt). Bei Pflege besser den Generator-Aufruf dokumentieren.
- Test 7a: Variable „b“ für Bogenlänge ok, Aufgabe 7 mischt Bogen und Winkelrückrechnung (2 P., ok).

## Geprüft ohne Befund
Test 1, 2, 4, 5, 6, 7, 8 nachgerechnet, Musterwerte und Toleranzen stimmen; Test deckt alle drei Lektionen ab, 16 P. / 45 min plausibel. bs-5/bs-12 (Winkel aus gerundetem b/A) bleiben für alle Pool-Werte mit Toleranz 1 (π und 3,14). bs-13..16, bs-18 (57,3), z-1..z-9, z-13 (Bedingung 0,1–0,9) stimmen. Pool-Grenzfälle der Bedingungen ok.

## Gesamturteil
Inhaltlich solide, Zahlen und Pools stimmen bis auf drei Stellen: eine falsch gerundete Vorgemacht-Zahl (308/309), ein Widerspruch zwischen Text und Lösung (z-10) und eine zu knappe Toleranz bei bs-6. Die Toleranz von Test 3 sollte nachgeschärft werden, da Aufrunden nicht geprüft wird. Nach den A-Korrekturen und kleinen B-Anpassungen freigabefähig.

## Nachbesserung
Erledigt: A1-A3, Test 3 (geteilt: test-3 Umfang tol 0.01, test-3b Umdrehungen tol 0.5), bs-17 auf ★, bs-18 Ausblick, z-12 Sportplatz ★★, z-13 und Test 6 Radrennbahn, bs-2 Minutenzeiger.
Offen: C (bs-3/bs-16 gleicher Kontext, Generator-Dokumentation).
