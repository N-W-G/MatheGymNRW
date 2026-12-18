# Befunde Klasse 8 – Lineare Funktionen (Präfix k8-lin), Stichprobe

Geprüft: 01-steigung-achsenabschnitt, 02-graph (alle SVGs nachgerechnet), 04-anwendungen, 05-test.
Nicht geprüft: 00-funktionsbegriff, 03-gleichung-aufstellen. `native-pruefen.py`: 0 Fehler (77 Aufgaben, 1226 Varianten).
Alle fünf SVG-Graphen im 02-graph und der im Test stimmen mit den Musterlösungen überein (Punkte auf Gitterpunkten, m/b richtig).

## A – falsch / irreführend

1. 01-steigung-achsenabschnitt.qmd:k8-lin-st-4 – `#| field-labels: a (Steigung 3 gewünscht), …` ist fest auf „3“, die Zufallsregel nimmt aber k aus {-2, 2, 3, 4}. Bei k ≠ 3 ist das Feldlabel falsch (Feedback „Steigung 3 gewünscht“, obwohl z. B. 4 gefragt ist). Vorschlag: Label neutral („a (Steigung)“, „a (waagerecht)“).

## B – didaktisch / Sterne / Realismus / Layout

2. 01-…:k8-lin-st-4 (Aufgabe 5, ★★★) – Typ ist „a−c = k setzen“, eine einzige Ein-Schritt-Gleichung; das ist ★★, nicht ★★★ (Vergleich: st-12 mit „Nullstelle ⇒ a“ ist anspruchsvoller). Vorschlag: auf ★★ setzen oder den Parameter mit ins Produkt packen, z. B. `f(x) = (a − c)x + a`, „für welches a geht der Graph durch den Ursprung“.
3. 04-anwendungen.qmd:k8-lin-an-5 (★★★) – Rechnung identisch mit an-3 (★★, Gleichsetzen), einziger Zusatz ist das „+1“ bei „echt günstiger“. Das ist höchstens ★★(+). Vorschlag: auf ★★ zurück, oder echten ★★★-Gehalt (drei Tarife, „bis wann ist A am günstigsten“, Ungleichung begründen).
4. 04-…:k8-lin-an-10 (★★★) – gleicher Aufgabentyp wie an-3 (Gleichsetzen, dann einsetzen), nur ohne Vorgabe der Funktionen; ★★ genügt. Als ★★★ eher eine Aufgabe mit 3 Pflanzen oder „wann ist B doppelt so hoch wie A“.
5. 04-…:k8-lin-an-6 (★★) – nur Einsetzen in eine fertig beschriebene Funktion (20 + 3·10), das ist ★ (wie st-13).
6. 02-graph.qmd:k8-lin-gr-3 – Pool erzeugt nicht gekürzte „Brüche“: p=4,q=2 (4/2), p=2,q=2 (2/2), p=-2,q=2, p=3,q=3 (3/3). „Bruch als Steigung“ mit ganzzahligem Wert ist irreführend. Vorschlag: `bedingung: ggT(abs(p), q) == 1`.
7. 02-graph.qmd:k8-lin-gr-1, gr-4, gr-5 (Plotter) – der Plotter oben hat nur `bereich: -6, 6, -5, 7`. gr-1 (m bis 4, f(2) bis 11), gr-4 (x0 bis 16, y bis ca. 38) und gr-5 (Nullstelle bis 12) lassen sich in diesem Fenster nicht zeichnen/ablesen. gr-4 verlangt „im Plotter oben“ abzulesen. Vorschlag: Bereich auf 0..20 / 0..40 für gr-4 in eigenen Plotter direkt bei der Aufgabe, oder Zufallsbereiche kleiner (x0 6..10, b 2/4/6) und Hinweis „Zoom/Bereich im Plotter anpassen“. Außerdem ist bei m=0,5 und ungeradem x0 der Preis `y` keine ganze Zahl (z. B. 5.5 €): „Euro“ mit Dezimalpunkt im Aufgabentext.
8. 02-graph.qmd:Vorgemacht-SVG und k8-lin-gr-10 – Beschriftung der Geraden kollidiert mit Achsenzahlen: Vorgemacht „f“ (x=232, y=334) liegt direkt neben dem x-Tick „3“ (x=238, y=333); in gr-10 liegt das grüne „g“ (x=300, y=300) auf dem x-Tick „6“ (x=306, y=299). „f“ in gr-10 steht bei y=10 über dem Gitter (knapp am Rand). Vorschlag: Labels ins Gitterinnere setzen (z. B. nahe dem Linienende, 10–12 px nach innen/oben).
9. 02-graph.qmd:k8-lin-gr-8 – Hinweis verrät fast die ganze Aufgabe („Die beiden roten Punkte sind (0|−2) und (4|0). Steigungsdreieck: 4 rechts, 2 oben.“); §5b: Hinweise verraten die Lösung nicht. Vorschlag: „Lies zuerst b auf der y-Achse ab, dann gehe vom roten Punkt zum nächsten Gitterpunkt.“
10. 02-graph.qmd:k8-lin-gr-15 (★★★) – ist Gleichung nach b lösen, kaum schwerer als gr-13 (★★). Vorschlag: ★★ oder echte Umkehr mit zwei Parametern/„durch zwei Punkte“ (steht aber in 03-gleichung-aufstellen).
11. 01-…:k8-lin-st-8 (Rampe) – p=50 % bei dx=10 m ergibt 5 m Höhe, p=25 % bei 10 m = 2,5 m: für eine Skatepark-Rampe unrealistisch. Vorschlag: dx {2, 3, 4, 5}, p {10, 20, 25, 50} (max. 2,5 m) und „Rampe“ als „Anfahrtsrampe/Quarterpipe“ passend benennen.
12. 01-…:k8-lin-mb-3 (Test-Format) – `mode: exact`, Nullstelle `4/3`, aber der Text sagt nicht, dass ein Bruch einzugeben ist (st-10 und Test 7 sagen es). Dezimalzahl 1,333 wäre „falsch“. Vorschlag: „(Bruch, z. B. 7/2)“ ergänzen.
13. 01-…:k8-lin-st-10 – Lösungstext zeigt `\frac{-b}{m}` ungekürzt und mit negativem Nenner (z. B. 6/−4, −3/−3, ohne Ergebnis „= 1“). Der Checker akzeptiert es (0 Fehler), aber der Weg ist nicht schülertauglich. Vorschlag: Bruch vorzeichenbereinigt/gekürzt ausgeben (Hilfsvariablen für Zähler/Nenner mit ggT) oder in der Lösung „x₀ = −b/m = Wert“ als Dezimal-/ganzzahl ergänzen.
14. 01-…:k8-lin-mb-5 (Knobel) – Schnittpunkt zweier Geraden durch Gleichsetzen ist Variante von gr-10 (★★★) und an-3; keine echte Knobelei. Vorschlag: z. B. „Für welches a verläuft f(x)=ax+2 durch den Schnittpunkt von …“ oder Dreieck aus Achsen und Gerade (Fläche).

## C – Kleinigkeiten

15. Roller-Kontext dreimal (gr-4, gr-14, Test 8); Akku zweimal direkt nacheinander (st-15, st-16); Taxi im Vorgemacht und als Aufgabe 17 – Kontexte streuen (Skatepark, Streaming, Kino…).
16. 04-…:k8-lin-an-2 – Zufallswerte erscheinen mit Dezimalpunkt im Text („0.2 € je Gramm“) statt Komma; 0,05 €/g (5 € je kg) wirkt unrealistisch niedrig.
17. 04-…:k8-lin-an-1 – „0 € Grundgebühr“ ist ungewöhnlich formuliert; b1=0 besser als „ohne Grundgebühr“ oder weglassen.
18. 04-…:k8-lin-an-9 – Hinweis „Die Steigung ist negativ“, aber gefragt ist der positive Verbrauch (3 GB); Hinweis präzisieren („Steigung −3, Verbrauch 3“ lieber ohne Zahlen: „Der Verbrauch ist der Betrag der Steigung“).
19. 04-…:k8-lin-an-5 – Feldlabel „erste volle Anzahl Monate“ holprig; besser „Monate“.

## Gesamturteil

Inhaltlich sehr sauber: alle SVG-Graphen, Testaufgaben und stichprobenartig geprüften Zufallsregeln rechnen korrekt, der Test deckt alle Teilbereiche ab (23 P. in 45 min plausibel). Echter Fehler nur das feste Feldlabel in st-4. Hauptschwäche sind die Sterne: mehrere ★★★ (st-4, an-5, an-10, gr-15) sind eigentlich ★★. Außerdem sollten Plotter-Fenster und Zufallsbereiche zusammenpassen (gr-4/gr-5) und die zwei SVG-Beschriftungen verschoben werden.

## Nachbesserung (offen)

Erledigt: A1, B2-B13 (st-4 neutral+★★, an-5/an-10 ★★, an-6 ★, gr-15 ★★, gr-3 gekürzt, Plotter-Bereiche/Zufallsbereiche gr-1/4/5, SVG-Labels, gr-8-Hinweis, st-8 realistisch, mb-3 Bruchhinweis, st-10 gekürzter Bruch).
Offen: B14 (mb-5 Knobel), alle C-Punkte.
