# Befunde k13-efkt

## A
- 02-ln:k13-efkt-ln-13 – y mit auf 3 Stellen gerundetem x weitergerechnet weicht bis ca. 0,018 ab (k=4, q=7: -6,608 statt -6,621), Toleranz 0,002 wertet das als falsch. – Aufgabentext „mit ungerundetem x weiterrechnen“ ergänzen und `tolerance: 0.02`.

## B
- 01-ableitung:.py-frei nach k13-efkt-py-steigung – enthält `(a**h - 1) / h`, also die komplette Lösung der .py-aufgabe daneben (§9). – Anderes zeigen, z. B. `2**h` für kleiner werdende h ausgeschrieben, ohne Funktion von a; oder Block auf Nenner/Zähler als Teilschritt beschränken.
- 02-ln:k13-efkt-2 – `e^x = 20` ist genau das Vorgemachte (ln 20 ≈ 2,996, auch Ausgabe der py-Aufgabe); Lösung nur abzuschreiben. – Andere Zahl (z. B. `e^x = 45`, 3,807).
- 03-wachstum – `B'(t) = k(S - B)` steht im Merkkasten, wird aber in keiner Aufgabe geübt; der Test (test-7) verlangt `h'(0)`. – Eine Aufgabe „Zuwachsrate am Anfang / zur Zeit t“ (★★) ergänzen.
- 03-wachstum vs. 07-modellieren/01 – gleiche Formel, identischer Plot `1000 - 800e^(-0,2x)`, wieder Tee/Abkühlen (B(0), Schranke, Zeitpunkt). – In 03 anderen Plot (z. B. `600 - 450e^(-0,3x)`); 07 beim Ausbau auf Modellwahl/Anpassen ausrichten.
- 03-wachstum:k13-efkt-wt-7 – „Becken wird von selbst langsamer voll“ ist unrealistisch und sprachlich schief (Schlauch füllt linear). – Kontext mit Zulauf und mengenabhängigem Abfluss (Teich/Speicher) oder Aufladen eines Akkus.
- 01-ableitung:k13-efkt-abl-13 – `x_0 = 1/k` ohne Eingabehinweis; „0,333“ wird bei k=3 nicht passen. – „als Bruch angeben“ (ebenso abl-14).
- Sterne: 01 abl-4, abl-5 (reines A/B/C-Erkennen) und abl-8 (a steht direkt da) sind eher ★★, nicht ★★★; abl-3 eher ★.

## C
- abl-13 und abl-14 haben beide die Antwort 1/k; bei abl-14 z. B. `e^{kx}+c` mit anderem c oder andere Frage.
- py-ln: wer nur `break` entfernt, erzeugt eine Endlosschleife; besser Startcode mit `for`-Schleife fester Länge oder Warnhinweis.
- test-2 nutzt `3e^{2x}` wie Aufgabe 7 (k13-efkt-1); Vorfaktor ändern.
- k13-efkt-ln-3: bei c=-2 (x=0,135) ist Toleranz 0,005 großzügig; 0,002 wie sonst.

## Urteil
Stichprobe (01, 02, 03 quergelesen, Test nachgerechnet; kein Browser, nativer Prüfer nicht erneut verwertbar gelaufen): die Lösungen stimmen, die Zufallspools zeigen keine Float-Artefakte, der Test ist richtig und deckt die drei Teile ab. Nachzubessern sind vor allem die Toleranz in ln-13, die verratene Lösung im ersten .py-frei und die fehlende Übung zur Wachstumsgeschwindigkeit.

## Nachbesserung
Erledigt: A und alle B. Neu: k13-efkt-wt-10 (Zuwachsrate, 54 Aufgaben). Native Prüfung 0 Fehler, kein Browserlauf.

Offen:
- alle C-Punkte
- 07-modellieren/01 (anderes Themenfeld): beim Ausbau auf Modellwahl/Anpassen ausrichten
