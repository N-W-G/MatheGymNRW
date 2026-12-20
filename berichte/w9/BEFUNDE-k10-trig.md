# Befunde K10 03 Trigonometrie (Stichprobe: 01, 03, 04, 05; Reihenentwicklungen aller Zufallsregeln in 01-04 nachgerechnet)

Technik: Alle Regeln mit sin/cos/atan-Reihen (1500 Zufallsziehungen je Regel, 01-04) gegen math.sin/cos/atan: Abweichung < 1e-6 (Winkel < 1e-6 Grad). Kein Reihenfehler, keine Rundungskipper. `native-pruefen.py`: 79 Aufgaben, 1325 Varianten, 0 Fehler. Testaufgaben 1-9 von Hand nachgerechnet: alle Musterwerte stimmen.

## A
- 04-anwendungen.qmd:k10-trig-anw-13 – Musterlösung rechnet s = h/sin(gerundeter Winkel), Antwortfeld erwartet aber h/sin(ungerundeter Winkel). Beispiel p=12 %, h=2,4: Lösung zeigt sin 6,8° und "≈ 20,1", mit 6,8° (Ergebnis aus Feld 1) kommt aber 20,3 heraus, Toleranz 0,1 -> wer korrekt mit seinem eigenen gerundeten Winkel weiterrechnet, wird als falsch gewertet. Vorschlag: s über sqrt(1+(p/100)^2)*h/(p/100) (Pythagoras/exakt), Lösung als s = h·sqrt(1+p²)/p bzw. über Pythagoras (b = h/0,12, s = sqrt(b²+h²)) darstellen, oder Toleranz 0,3 und Hinweis "mit ungerundetem Winkel rechnen".

## B
- 04:anw-2 – "Bahngleis steigt unter 12° / 15° an" (= 21 % / 27 %) ist unrealistisch (Bahn ≤ ~4 %, Zahnradbahn ≤ ~25 %). Vorschlag: al = {1, 2, 3, 4, 5} oder Kontext "Seilbahn/Skipiste/Zahnradbahn".
- 04:anw-13 – Tiefgaragenzufahrt mit 18 % Gefälle: zulässig sind in der Praxis 15 % (Garagenverordnung). Vorschlag: p = {10, 12, 14, 15}.
- 04:anw-6 – Baumhöhen bis 58,7 m (d=40, 55°) und 49 m sind unrealistisch (Bäume ≲ 40 m). Vorschlag: d = {10, 15, 20, 25}, al = {25...50} oder bedingung: h <= 35.
- 04:anw-8 – Flussbreite bis 220 m (ab=80, 70°) ist für diese Messmethode zu groß. Vorschlag: ab = {20, 30, 40, 50}, be ≤ 60, bedingung w <= 80.
- 03-winkel:win-14 – Skipiste: waagerecht 300 m, Höhe 150 m = 26,6° mittlerer Winkel bzw. 600 m/60 m = 5,7° (kaum Piste). Realistisch 10° bis 25°. Vorschlag: bedingung h/b zwischen 0,2 und 0,45. Die Skizze ist `rampe.html` (Rampe mit α, b, h, s); passt, aber Beschriftung "Rampe/Straße" im alt-Text.
- 01:aehn-4 und 01:ben-5 – beide ★★★, sind aber reine Ja/Nein-Verständnisfragen (eher ★★); 01:aehn-5 (★★★) ist ein einziger Quotient. 04:anw-5 ★★★ ist Winkel umrechnen + Differenz (eher ★★). Vorschlag: Sterne anpassen oder die Aufgaben anspruchsvoller machen (z. B. Prozent über zwei Wege vergleichen).
- 04:Dach-Skizze (`dach.html`) zeigt Spannweite b als Maßlinie unter dem Haus; Text der Zufallsaufgabe nennt "Haus der Breite b" - passt, aber α sitzt nahe der Traufe, das ist richtig. Kein Fehler, nur Hinweis: im Vorgemacht wird "halbe Spannweite" gerechnet, die Skizze zeigt aber b ganz; Vorschlag: gestrichelte Hilfslinie b/2 in dach.html.
- 04:turm.html – Die Blicklinie endet bei y=52 an der Turmwand, die Turmspitze liegt bei y=20; Skizze zeigt also nicht die Spitze, obwohl "Höhenwinkel zur Turmspitze" gemeint ist. Vorschlag: Linie und h bis y=20 verlängern.
- 04:Aufgabe 3 (anw-3) – Rampe 6 %: bei h=1,2 m wäre b=20 m; nach DIN 18040 darf ein Rampenlauf max. 6 m lang sein, dann Podest. Vorschlag: h = {0.15, 0.3, 0.45, 0.6} (b = 2,5 bis 10 m) oder Nebensatz "mit Zwischenpodesten".
- 04:anw-14 – "den Baumfuß unter ... Höhenwinkel" bei positivem Winkel nur bei Fuß oberhalb Augenhöhe; im Text klarstellen: "der Baumfuß liegt höher als deine Augen" (sonst denken Lernende an Tiefenwinkel). Außerdem Knobel anw-15 ist ★-ohne-Stern-Notation ok.

## C
- 01:Vorgemacht Turm (04): "Dreieck aus Augenhöhe-Waagerechter ..." sperrig. Vorschlag: "Das rechtwinklige Dreieck aus der Waagerechten in Augenhöhe, der Blicklinie und dem Turm".
- Labels `k10-trig-2`, `k10-trig-3`, `k10-trig-5` weichen vom Schema (win-/anw-) ab, sind aber eindeutig.
- 04:anw-1 – Merke-Tabelle 5 % = 2,9° etc. korrekt; Hinweis "100 % = 45°" gut.
- 01:def-5 b) Produkt tan·tan = 1,000 ist für jede Variante gleich; Aufgabe ist eher Einsicht als Rechnen - ok, nur Abwechslung.

## Geprüft ohne Befund
- 01 Begriffe: Gegen-/Ankathete jeweils aus Sicht des Winkels; Zufallsregeln ben-1 bis ben-4 (inkl. alphabetische Seitenbezeichnung) und Rollentausch α/β stimmen; SVG gedreht/klm/abc: Beschriftung p/q/r bzw. k/l/m liegt an den richtigen Seiten, α/β an den richtigen Ecken. DEG/RAD: sin 30 rad = -0,988 stimmt, Merke DEG-Test korrekt.
- 03: win-3 (α/β-Wechsel), win-8 (sin/cos-Wechsel), win-9 (Leiter 65,2° bis 75,5° passend zum Text "65° bis 75°"), win-10 (Pythagoras-Tripel, Lea-Fehler = β), win-11 bis win-16 korrekt, Toleranz 0,1 deckt Rundung von Zwischenwerten ab.
- 04: Steigung % (anw-1/2/3/4/5), Leiter (anw-11: 70° bis 75°, ok), Dach (anw-10: 21,8° bis 42°), Flug 3° (anw-12), Hügel (anw-14: Differenz der tan-Werte stimmt, h 19 bis 40 m), Knobel anw-15: h = 40·tan30°/(1-tan30°) = 54,64 stimmt.
- 05-test: Punkte 3+3+3+3+2+3+3+3+2 = 25, 45 min plausibel, alle Teilbereiche (Begriffe, sin/cos/tan, Taschenrechner, Seiten, Winkel, vollständig, Steigung, Höhe) abgedeckt, Musterwerte 0,602 / 0,469 / 1,111 / 9,6 / 11,5 / 8,4 / 14,6 / 32,0 / 35,7 / 53,1 / 36,9 / 8,0 / 17,6 / 46,5 / 77,6 stimmen. Kein Vorgriff auf Sinus-/Kosinussatz gefunden. Sachaufgaben im Test (Steigung, Hochhaus) realistisch.

## Gesamturteil
Mathematisch sehr sauber: Die selbstgerechneten Reihen für sin/cos/atan sind in allen Varianten auf < 1e-6 genau, Rundung und Toleranz passen bis auf anw-13, wo Musterlösung (gerundeter Winkel) und Musterantwort (ungerundet) um bis zu 0,2 auseinanderliegen. Der Rest sind Realismus-Wertebereiche (Bahngleis, Garage, Baumhöhe, Skipiste, Fluss), einige zu hoch vergebene Sterne und kleine Skizzenmängel (turm.html). Nach Korrektur von anw-13 und den Wertebereichen freigabefähig.

## Nachbesserung (erledigt)
A anw-13 (Länge über Pythagoras, p 10-15 %, Hinweis). B: anw-2 (Zahnradbahn, max. 12°), anw-3 (h 0,15-0,36 m, b ≤ 6 m), anw-6, anw-8, win-14 (h/b 0,2-0,45), Sterne aehn-4/aehn-5/ben-5/anw-5 auf ★★, turm.html bis zur Spitze, anw-14 Klarstellung.
## Offen
Alle C-Punkte; dach.html Hilfslinie b/2 (Hinweis).
