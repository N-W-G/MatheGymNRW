# Befunde Klasse 5 · Brüche (klasse-5/08-brueche)

Geprüft: alle 4 Lektionen + Test, Seite im worktree gebaut. `native-pruefen.py`: 76 Aufgaben, 1481 Varianten, 0 Fehler.
`tools/test-pruefen.js` auf 04-test.html (Port 8793): **100 %, keine Fehler – belegt.**

## A – falsch / unlösbar / irreführend

- 02-bruchteile-von-groessen.qmd:k5-bruch-teil-12 (Aufgabe 5) – `.hint` enthält `{{g}}` ("ursprünglichen {{g}} Murmeln"); im Hint wird nicht ersetzt, auf der Seite steht der rohe Platzhalter – Hint ohne Zahl: „Beide Anteile gehören zum ursprünglichen Haufen – rechne jeden einzeln.“

## B – didaktisch / Lehrplan / Sterne / Realismus

- 01-anteile.qmd:k5-bruch-anteil-20 (Päckchen, f) – $\frac56 \lt \frac53$ nutzt einen unechten Bruch, der erst in Lektion 3 eingeführt wird – durch echten Bruch ersetzen, z. B. $\frac58 \lt \frac56$.
- 01-anteile.qmd:k5-bruch-anteil-12 (Eis) – p ∈ {50, 100, …} Cent: Eis für 0,50 €/1 € ist 2026 unrealistisch – p ∈ {150, 200, 250, 300}.
- 01-anteile.qmd:k5-bruch-anteil-13 (★★★ „Umkehren“) – ein Subtraktionsschritt, nicht schwerer als ★★ Aufgabe 8 – echte ★★★-Umkehrung (z. B. „Anteil Mädchen 5/8, es sind 15 Mädchen → Klassengröße“ ist Teil von Lektion 2, daher hier besser: Fehler finden bei Anteilen im Alltag) oder auf ★★ senken.
- 01-anteile.qmd:k5-bruch-anteil-19 (★★★ Grenzen finden) – Frage verwirrend formuliert („Wie klein darf z höchstens sein … kleinster Zähler“) – umformulieren: „Welcher ist der kleinste ganze Zähler, für den der Bruch größer als 1/2 ist? Welcher der größte, für den er kleiner ist?“
- 02-bruchteile-von-groessen.qmd:k5-bruch-teil-14 (Aufgabe 7, ★★★) – Einschrittige Rest-Aufgabe, gleicher Typ wie Aufgabe 4 (★★); Emil mit bis zu 180 € unrealistisch (g = a·k·2) – auf ★★ setzen, g auf realistische Beträge begrenzen (k ≤ 4 bzw. Taschengeld 20–60 €).
- 02-…:k5-bruch-teil-6 (Fahrrad-Rabatt) – Rabatte 3/4 und 3/5 (75 %/60 %) unrealistisch, Rad ab 120 € – bedingung `z*2 <= n` bzw. nur z=1, 2 bei n=5/10; p ≥ 200.
- 02-…:k5-bruch-teil-19 (Skateboard) – n·t ab 18 € (t = 6, n = 3) ist kein Skateboard – t = 15..40 → Preis ≥ 45 €.
- 02-…:k5-bruch-teil-19 (Klasse mit dem Rad) – n·t kann 8 Kinder ergeben (n=4, t=2) – t = 5..7 mit n ≥ 4 (Klassenstärke 20–30) oder Kontext „Gruppe“.
- 02-…:k5-bruch-teil-26 (Garten) – Garten ab 18 m² klein, Tulpen auf 1/a der Beete – t ≥ 10 reicht, t = 10..30.
- 03-bruch-als-quotient.qmd:k5-bruch-quot-10 (Aufgabe 8, Pizzen) – a bis 30 Pizzen für 3 Kinder (≈ 10 Pizzen je Kind) – `bedingung: a < 3*b`.
- 03-…:k5-bruch-quot-8 (Aufgabe 5, ★★★ „Umkehren“) – Antwort ist der Zähler selbst, Hint („Der Zähler ist die Zahl, die geteilt wurde“) verrät sie – echte Umkehrung verlangen (z. B. „jedes Kind bekommt 3/8 Pizza, 8 Kinder; wie viele Pizzen?“ plus Begründung/Probe) oder auf ★★ senken; Hint abschwächen.
- 03-…:k5-bruch-quot-3 (Kanne) – 19 L auf 2 Kannen = 9,5 L je Kanne, Kannen unrealistisch – a ≤ 3·b (≤ 15) oder Behälter „Eimer/Tank“.
- 03-…:k5-bruch-quot-22 (Aufgabe 21, Rabatt „Ganzes gesucht“) – Rabatt 3/4 oder 4/5 unrealistisch; Preis ab 12 € – nur z/n ∈ {1/4, 1/5, 2/5, 1/3}-artig, Rabatt-Betrag realistisch (t = 5..20); zudem fast gleich zu k5-bruch-teil-19/20 (siehe C).
- 03-…:k5-bruch-quot-6 (Knobel, 7 : 5) – ist nur eine Variante von k5-bruch-quot-3/16 (Verteilen als Kommazahl) – echte Knobelaufgabe, z. B. „Welcher Bruch liegt zwischen 1/4 und 1/3 …“ oder Verteilen mit Bedingung („Wie viele Kinder können 3 Pizzen gerecht teilen, wenn jedes mehr als 1/3 …“).
- 03-…:k5-bruch-quot-17 (Aufgabe 16, ★★★ Bruch gegen Kommazahl) – Lösungsweg nennt das Ergebnis des Vergleichs nicht; für ★★★ zu mechanisch (Bruch in Kommazahl umwandeln, vergleichen) – ok als ★★, oder ★★★ mit Zufall bei nicht-abbrechenden Fällen vermeiden; Lösung ergänzen („also $\lt$“).
- 04-test.qmd – kein `zeit:` im Front-Matter (andere Klasse-5-Tests: `zeit: 30`); 23 P. – `zeit: 30` ergänzen.
- 04-test.qmd:k5-bruch-test-5 – Test deckt Anteil-Aufgabe fast wortgleich zu Lektion (25 Kinder, Mädchen-Anteil) ab – andere Zahlen/Kontext (Ausnahme eher C).
- 04-test.qmd – Teilbereich „Verteilen/Als Kommazahl“ (Lektion 3 Teil 3 und 4) wird nur durch k5-bruch-test-4 (zwei Felder) geprüft; gemischte Entscheidungsaufgabe (Teil/Ganzes/Anteil) fehlt – eine Sachaufgabe „entscheide selbst“ ergänzen (3 P.).

## C – Ton, Formulierung, Abwechslung

- 01-anteile.qmd:k5-bruch-anteil-1 – verweist auf „Pizza oben“; in Kompakt-Ansicht/nach Scrollen schlecht auffindbar – Zeichnung direkt unter die Aufgabe setzen oder Frage „Eine Pizza mit 8 Stücken, 3 gefärbt“.
- 01-anteile.qmd:k5-bruch-anteil-5/anteil-9 – Pizza als Kontext taucht in Lektion 1 viermal auf (Merke, Aufgabe 5, Aufgabe 16 …) – Kontexte mischen (Kuchen, Tafel, Garten).
- 02-…:k5-bruch-teil-11 (Fußball-AG) – 1/3 der AG gleichzeitig im Torwart-Training (bis 10 Kinder) unrealistisch – „Gruppe“, n ≥ 5 oder anderer Kontext.
- 02-…:k5-bruch-teil-15/16 – praktisch dieselbe Aufgabe (nur andere Einheit) – eine davon durch Dezimal-/Einheitenvariante ersetzen oder entfernen.
- 02-…:k5-bruch-teil-8 (★) hat bei n=3 nur z=2 – ok, nur Hinweis: Hint „Erst durch den Nenner…“ wiederholt Merkkasten, kann bleiben.
- 03-…:k5-bruch-quot-7 – „Kanister mit 1 Litern Saft“ (a = 1) – Grammatik: a ∈ {3,5,7} oder „… mit {{a}} l“.
- 03-…:k5-bruch-quot-11 (Aufgabe 9) – bei r = 2, n = 4 ergibt sich „g 2/4“ (ungekürzt) – `bedingung: ggT(r, n) == 1`.
- 03-…:k5-bruch-quot-3, -16 (Verteilen) – Aufgabe 17 (Torten) und Aufgabe 3 (Pizzen) sind bis auf den Gegenstand gleich – Aufgabe 17 durch andere Verteil-Konstellation ersetzen (z. B. mehr Personen als Torten *und* unechte Brüche).
- 03-…:k5-bruch-quot-5/-4 – Kontexte Pizza/Tafel/Saft/Kanister wiederholen sich (Pizza dreimal, Saft/Limo dreimal) – variieren (Wasserflaschen, Bänder, Papier).

## Gesamturteil

Rechnerisch ist das Themenfeld sauber: keine falschen Musterantworten, alle Zufallsregeln erzeugen lösbare Varianten, der Test ergibt auf `tools/test-pruefen.js` belegbar 100 % bei 23 Punkten. Lernschema und Reihenfolge (Anteile → Bruchteile → Quotient, jeweils mit Vorgemacht, Päckchen und gemischten Sachaufgaben) stimmen. Einziger A-Befund ist ein roher Platzhalter im Hint von k5-bruch-teil-12. Überarbeitet werden sollten vor allem Realismus (Rabatt 3/4, 19 L auf 2 Kannen, 12-€-Skateboard), einige Sterne (≥ 3 „★★★“ sind nur ★★) und die Knobelaufgabe in Lektion 3; im Test fehlt `zeit:`.
