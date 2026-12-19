# Befunde Klasse 9 – 09 Statistik kritisch lesen (Stichprobe: 02, 03, 04, 05-test; 01 nur Konvention)

## A (falsch/irreführend)

- 03-diagramme.qmd:Vorgemacht Abschnitt 2 (ags) – „Jeder Schritt zählt zwölfmal so viel wie in Diagramm 1 (0 bis 70)“ ist falsch. Diagramm 1 hat 150 px für 70 Einheiten, Diagramm 2 150 px für 12 Einheiten (50 bis 62). Das ist das 70/12 ≈ 5,8-Fache. Die Zahl 12 ist die Länge der Achse, nicht der Streckfaktor. Vorschlag: „etwa sechsmal so viel“ oder „Diagramm 2 streckt die Achse auf einen Bereich von nur 12 statt 70 Einheiten“.
- 03-diagramme.qmd:k9-stat-diag-13 (_svg/torte3d.html) – Das 3D-Diagramm hat vier Stücke und nur drei Beschriftungen. C (50 %) ist als zwei getrennte graue Stücke gezeichnet (108° rechts, 72° links, dazwischen B und A). Das Etikett „C: 50 %“ sitzt auf dem rechten Stück, das nur 30 % ausmacht, das linke Stück hat kein Etikett. A (20 %) und B (30 %) sind korrekt (72° und 108°). Vorschlag: C als ein zusammenhängendes Stück (A und B nebeneinander, C gegenüber) oder beide grauen Stücke mit „C: 30 %“ und „C: 20 %“ beschriften. Außerdem prüfen, dass A (vorn, herausgezogen) wirklich größer wirkt als B.

## B (didaktisch/Realismus/Umfang)

- 04-schluesse.qmd:k9-stat-schl-3 – „Grundschule (Klasse 1 bis 6)“ ist unrealistisch (Grundschule in NRW: 1 bis 4). Vorschlag: „In einer Schule (Klasse 1 bis 10)“ oder „Klasse 1 bis 4“.
- 03-diagramme.qmd:k9-stat-diag-19 – Der Hinweis nennt alle Ablesewerte (Jan 80, Apr 98, Dez 60). Diagramm 2 hat keine Wertbeschriftung, nur Gitterlinien, und Apr 98 liegt zwischen den Linien. Außerdem hat auch Diagramm 1 eine gestreckte Achse (70 bis 100). Der Hinweis nimmt die Leseleistung vorweg. Vorschlag: die Werte im Hinweis streichen und den Dezember-Punkt in Diagramm 2 beschriften (60), sonst ist die Aufgabe nicht ablesbar. Dann ist sie in Ordnung. Der Schalter „Diagramm 1 oder 2 = ganzes Jahr“ ist eindeutig.
- 05-test.qmd (Abdeckung) – 32 P. in 45 min sind plausibel, aber 14 P. sind Boxplot und 6 P. Kenngrößen, während Zeitachse, Ausschnitt, Flächen-Piktogramm-Tricks und Simpson fehlen. Stichproben und Korrelation stehen nur als Wahr/Falsch (4 P.). Vorschlag: Aufg. 3 (5 P.) um 1 Feld kürzen und eine kleine Hochrechnung (Stichprobe in den Anteil und auf N hochrechnen) oder eine Ausschnitt-Frage ergänzen.
- 04-schluesse.qmd:k9-stat-schl-15 (Preis +20 % / −20 %) – ist Prozentrechnung (Klasse 7), keine Statistik. Als „gemischte“ Aufgabe vertretbar, aber ohne Statistikbezug. Vorschlag: durch eine Aufgabe mit Statistikbezug ersetzen (z. B. Anteil „stieg um 20 %, dann sank er um 20 %“ in Umfragewerten) oder als Wiederholung kennzeichnen.

## C

- 02-kenngroessen.qmd:k9-stat-kenn-15 (Aufg. 16) – „ungefähr“ im Text, aber genaue Zahlenfelder ohne `tolerance`. Entweder „genau“ schreiben oder Toleranz setzen. Bei 24 und 28 Kindern geht es auf, solange die Quartile genau diese Viertel abgrenzen.
- 02-kenngroessen.qmd:k9-stat-kenn-6 – Der größte Taschengeldwert kann bis 72 € gehen (x5 = x4 + 15..40). Vorschlag: g = 15..30.
- 02-kenngroessen.qmd:k9-stat-box-5 (Aufg. 12) – Das Label gehört zum Schema der Lektion 01 (box), nicht zu `kenn`. Vorschlag: `k9-stat-kenn-17`. Außerdem steht „★ ⭐“ in der Aufgabe. Eines davon streichen.
- 03-diagramme.qmd:k9-stat-diag-18 – „Das Risiko hat sich mehr als verdoppelt“ passt bei k = 2 (genau verdoppelt) nicht. Vorschlag: „hat sich verdoppelt bzw. verdreifacht“ oder „stark gestiegen“.
- 02-kenngroessen.qmd:Aufg. 2, 3, 13, 14, 16 – ein Drittel der Lektion liest Boxplots ab, vom Typ her gleich wie 01 Aufg. 6–9. Die Mischung mit den Vergleichsfragen ist neu, passt aber. Zuwachs unproblematisch.

## Geprüft und in Ordnung

- Quartilkonvention (Median bei ungerader Anzahl gehört zu keiner Hälfte) ist in 01 (Vorgemacht, Aufg. 14), 02 (Vorgemacht, Aufg. 4/5, Hinweis) und im Test (Aufg. 1) einheitlich und richtig gerechnet (Aufg. 4: 14/18 und 11/21; Aufg. 5: 5,5/8,5 und 5/8; Test 1: 11/20).
- Alle Boxplot-SVG-Werte stimmen mit den Aufgabenzahlen überein (nachgerechnet aus den Koordinaten): bp_vergleich 9a 18/30/38/46/56, 9b 8/28/38/50/60; bp_schulweg Fuß 3/8/12/15/25, Bus 10/15/20/25/32, Rad 5/9/12/14/20; bp_test A 5/12/15/22/28+Kreuz 41, B 9/13/16/18/24.
- Balken-/Liniendiagramme stimmen: tarife (Achse ab 19, Höhen 0,9/2,9), ags, vereine (beide 84 % der Achse), zeitabstand (40/60/72/81/90), zeitraum (Jan 80, Apr 98, Dez 60), abs_rel (30/45), bar_test (124/130, Achse ab 120), Quadrate/Piktogramme (Faktor 4). Streudiagramme: A steigend, B fallend, C ohne Trend, Eis steigend.
- Die „irreführenden“ Diagramme täuschen tatsächlich, und die Rechnungen stimmen (u. a. 3,2 und 1,1; 2,3 €; 15,4 %; 2,4; Simpson 70/80/20/30/65/35; Taschengeld 49,375 → 49,38 mit Toleranz 0,01).
- Faustregel 1,5·IQR ist als Faustregel gekennzeichnet und vertretbar. Der Test kombiniert Kreuz (41) und Grenze (37) stimmig.
- Zahlencodes (1/2/3, 1/0, 1–6) haben an jeder Aufgabe die Legende und sind zumutbar. Aufg. 11 in 04 mit 6 Kategorien ist die Obergrenze, aber lösbar.
- Aufgabenzahl und Sterne: 17/20/16 Aufgaben, je Teilbereich mindestens 5 (04 Abschnitt 3: 6), Knobel vorhanden, Sterne steigen sinnvoll. Test: 9 Aufgaben, 32 P., 45 min.

## Gesamturteil

Inhaltlich sauber und rechnerisch sehr zuverlässig: Alle SVG-Werte passen zu den Zahlen in den Aufgaben, die Quartilkonvention ist durchgehend einheitlich. Zwei A-Befunde (falscher Faktor „zwölfmal“ in der ags-Erklärung, widersprüchlich beschriftetes 3D-Tortendiagramm) müssen vor Freigabe korrigiert werden, danach ist das Themenfeld gut. Aufgabe 19 und die Test-Abdeckung (Ausschnitt, Hochrechnung fehlen) sind die wichtigsten B-Punkte.
