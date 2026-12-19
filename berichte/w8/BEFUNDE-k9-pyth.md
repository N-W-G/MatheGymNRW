# Befunde k9-pyth (Stichprobe: 03-umkehrung-raum, 02-laengen Abschnitte 3-5, 04-test, satz-5/-16)

Native Prüfung: 4 Seiten, 73 Aufgaben, 520 Varianten, 0 Fehler. Alle Zahlen per Hand nachgerechnet (Test, Raum 1-17, Len 13-28): korrekt.

## A (falsch/unlösbar/irreführend)
keine.

## B
- 03-umkehrung-raum.qmd:k9-pyth-raum-4 – Euklid-Formel ★★, aber nur Einsetzen in drei gegebene Formeln – Stern auf ★ senken (oder zusätzlich Probe a²+b²=c² als 4. Feld verlangen).
- 03-umkehrung-raum.qmd:raum-9 und Merke Quader – a·√2 und a·√3 ohne Herleitung (Wurzelgesetze kommen erst in 9.2). Vertretbar, weil nur als Merkformel und Aufgaben numerisch/gerundet; Vorschlag: im Merke einen Halbsatz „(Warum das so ist, siehst du später bei den Wurzelgesetzen; hier genügt die Rechnung mit √(2a²))“ und die Lösung weiter über √(2a²) belassen (so ist es schon).
- 02-laengen.qmd:k9-pyth-len-26 – Laderampe 6,5 m / 2,5 m Höhe: Steigung ca. 40 %, unrealistisch steil für eine Laderampe; zudem gleiche Zahlen wie len-23-Typ und raum-17 (Leiter) und nur eine Kathete wie ★★ len-23 – Stern auf ★★ und Zahlen z. B. 3,25 m lang / 0,60 m hoch... Kathete 3,19 (Taschenrechner, tolerance 0.01) oder Kontext „Skaterrampe“.
- 02-laengen.qmd:k9-pyth-len-20 (Zufall) – Hinweis „Das Ergebnis ist keine ganze Zahl“ stimmt nicht immer (z. B. dx=3, dy=4 oder dx=6, dy=8 möglich) – Hinweis streichen („runde am Schluss“) oder Bedingung auf Nicht-Quadratzahl.
- 02-laengen.qmd:k9-pyth-len-22 – ★★★ ist zu leicht (nur zweimal Abstand, Werte 3-4-5 vorgegeben) – auf ★★ senken oder Frage „Ist das Dreieck rechtwinklig?“ ergänzen.
- 02-laengen.qmd:k9-pyth-len-28 (Knobel) – Lösung „passt nur das bekannte Tripel“ ist kein Beweis, Eindeutigkeit nicht gezeigt – Lösung: (a+b)²=289, a²+b²=169, also 2ab=120, ab=60; mit a+b=17 folgt 5 und 12.
- 01-satz.qmd:k9-pyth-satz-5 (Fernseher ★★) – Zahlen realistisch (55″, 16:9, 48″ breit, Höhe 26,9″), aber „auf ganze Zoll gerundet“ ohne tolerance: Eingabe 26,85 wird abgelehnt – akzeptabel wegen Vorgabe; besser `tolerance: 0.5`? Nein, dann ginge auch 26,6. Empfehlung: lassen, Frage „auf ganze Zoll“ fett.

## C
- 04-test.qmd – Vorspann „Die Skizzen sind nicht maßstabsgetreu“, aber der Test enthält keine Skizzen – Satz streichen oder Skizze zu Aufgabe 1/5 ergänzen.
- 02-laengen.qmd:len-27 ★★★ und len-25 ★★ sind beide „zwei Schritte“ – ★★ für len-27 wäre konsistent.
- 02-laengen.qmd:len-26 und 03:raum-17 – gleiche Zahlentripel (6,5 / 2,5 / 6), Abwechslung.
- 03-umkehrung-raum.qmd:raum-19-Entsprechung len-19 – bei m=3,n=1 entstehen negative Koordinaten (B(-7|…)), gewollt („Achte auf die Vorzeichen“), aber im Lehrplan-Kontext Klasse 9 unproblematisch; nur Hinweis.

## Zufallsregeln (Grenzfälle)
- raum-1: p+q > h in allen Fällen (z. B. 3,4,6; 8,6,11; 15,8,18), Dreiecksungleichung erfüllt; h immer längste Seite, rechter Winkel gegenüber. In Ordnung.
- raum-7: Bedingung d*d==s liefert genug Varianten (u. a. 1,2,2→3; 2,3,6→7), keine Endlosschleife. raum-8/9/14: Rundung round(…,2) + tolerance 0.01 passt (12,6886→12,69 usw.).
- raum-12/13: Grundkante 2p bis 30 cm bei Höhe 8 cm – unrealistisch flach, mathematisch ok.
- len-17: p+x > p, a>c immer; len-14: beliebig. In Ordnung.
- Skizzen sind allgemein (nur Buchstaben), nur trapez.html trägt feste Zahlen 14/8 passend zu len-15 – nicht irreführend.

## Gesamturteil
Inhaltlich sauber, keine Rechenfehler, Lernschema vollständig und der Test deckt alle drei Lektionen ab (24 P. in 45 min plausibel, ohne Hinweise). Der Vorgriff auf a·√2/a·√3 ist vertretbar, wenn er im Merke kurz als Merkformel gekennzeichnet wird. Offene Punkte betreffen nur Sterne (raum-4, len-22, len-26), einen falschen Hinweis (len-20), die Knobel-Lösung (len-28) und den unrealistischen Rampenkontext. Nach diesen kleinen Korrekturen freigabefähig.
