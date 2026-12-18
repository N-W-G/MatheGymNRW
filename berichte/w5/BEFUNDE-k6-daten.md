# Befunde K6 08 Daten auswerten (Prüfer)

Geprüft: index, 01-05 (alle Aufgaben, Hinweise, Lösungen, alle SVGs rechnerisch nachgeprüft). `native-pruefen.py`
für den Ordner meldet 0 Aufgaben (Aufruf mit anderem Pfad nötig, nicht weiter verfolgt); Labels sind eindeutig.
Dezimalausgabe im Pool geprüft: `0{,}14` etc., kein Punkt in der Anzeige.

## A – falsch / unlösbar / irreführend

Keine. Alle Musterlösungen stimmen, alle Zufallsregeln erzeugen ganzzahlige/endliche Ergebnisse. Quartilmethode
(Median der Hälften, bei ungerader Anzahl Median weglassen) ist in Merke, Vorgemacht, quart-1…6, box-4, test-6,
Lösungen und Hinweisen durchgehend gleich. `quart-6` hat genau eine Lösung (4, 6, 7, 11, 14, 20: a2 = Q1, a5 = Q3,
(7 + a4)/2 = 9). `vgl-4` ist eindeutig (22/50 = 44 %). Alle SVGs (Winkel, Pfadendpunkte, Labelpositionen, Skalen)
stimmen rechnerisch mit den Aufgabenwerten überein.

## B – didaktisch / Lehrplan / Sterne / Realismus

1. 05-test.qmd:k6-daten-test-7 und 04:box-1 – Werte werden am Boxplot auf 1 Einheit genau abgelesen, Skala hat aber nur 5er-Ticks
   (10 px je Einheit). Q3 = 21 liegt nur 10 px neben dem Tick 20, Q1 = 27 (box-1) 2 Einheiten neben 25. Im Test
   gibt es keine Hilfe, ein Fehlgriff um 1 kostet den Punkt. Vorschlag: Hilfsgitter alle 1 Einheit (dünne Ticks)
   oder Werte auf Tick-Positionen legen bzw. ablesen auf 5 genau lassen.
2. 04:box-5 – „Um wie viel unterscheiden sich die Mediane?“ = 4 s. Skala 0–70 auf 300 px, also ca. 4,3 px je Sekunde;
   Median 34 liegt zwischen den Ticks 30 und 40 und ist praktisch nicht auf 1 s genau ablesbar (bei 400 px Breite
   Fehlertoleranz ca. ±4 px). Vorschlag: Median 35 (Mitte zwischen Ticks) und Mediane 30/35, Q3 40, oder Tickabstand 5 s.
   Außerdem unrealistisch: derselbe Lauf mit 10 s bis 60 s (Gruppe 1). Vorschlag: Skala 10–40 s, Gruppe 1 z. B. 12–38 s.
3. 02:vgl-8 (★★★), 02:misch-4/5, 05-test:test-3 d) – Grundwert aus Prozentsatz und Prozentwert („15 Kinder sind 25 %,
   wie viele insgesamt?“) und beliebige Prozentsätze wie 12 % von 150 sind Kernstoff K7 Prozentrechnung (PLANUNG 7.2).
   In K6 sind Prozente nur als Brüche (6.4). Vorschlag: bei „einfachen“ Prozenten (10/20/25/50/75) bleiben, test-3 c) auf
   z. B. 20 % von 150 ändern; vgl-8 als Umkehr über den Bruch („ein Viertel sind 15“) beibehalten ist vertretbar, dann
   Lösungsweg über Bruch statt „ein Hundertstel“.
4. 04:Lektion insgesamt – Boxplot wird nur gelesen. Es gibt keine Aufgabe, die aus Rohdaten alle fünf Kennwerte
   (Min, Q1, M, Q3, Max) verlangt (Fünf-Werte-Zusammenfassung zum Zeichnen im Heft), obwohl Min/Max im Merke vorkommen.
   Vorschlag: eine ★★-Aufgabe „Gib die fünf Werte für den Boxplot an“ (Zufall, 9 oder 10 Werte, ungeordnet).
5. 05-test – Quartile nur mit gerader Anzahl (test-6, 10 Werte). Die zentrale Besonderheit („Median bei ungerader
   Anzahl weglassen“) wird im Test nicht geprüft. Vorschlag: test-6 auf 9 oder 11 Werte (dann sind Q1/Q3 bei 11 Werten
   ganze Zahlen), oder zusätzlicher Teil.
6. 05-test:test-2 d) – „Um wie viele Prozentpunkte?“: Begriff Prozentpunkte kommt in der Lektion nicht vor. Vorschlag:
   „Um wie viel Prozent (Prozentpunkte) …“ erklären oder d) als „Wie viel Prozent mehr Treffer hat Lea?“ vermeiden,
   z. B. streichen und c) mit Begründung ersetzen.
7. 02:misch-5 – „Ben würfelt 30-mal und bekommt 12-mal eine Sechs … erwarten“: 40 % Sechsen bei einem Würfel ist
   unrealistisch und widerspricht dem Erwartungswert 1/6, der in Klasse 6 oft schon genannt wird. Vorschlag: anderer
   Kontext (Basketball-Freiwürfe 12 von 30), „derselben Trefferquote“.
8. 02:vgl-2 (Zufall) – Elfmeterschießen mit 20 bis 50 Schüssen je Kind und Quoten wie 6 % oder 96 %/82 %; AG-Kontext
   unglaubwürdig. Vorschlag: „Torwandschießen im Training“, Treffer a zwischen 25 % und 85 % (bedingung).
9. 03:kreis-4 (Zufall) – Taschengeld T = 20…60 €, a bis T−1: z. B. „38 € von 40 € für Süßigkeiten“ ist unrealistisch.
   Vorschlag: `bedingung: a * 2 <= T` (höchstens die Hälfte).
10. 03:kreis-5 (★★★) und 01:rel-9 (★★★) – beide sind „Rest bestimmen, dann einmal umrechnen“, also ★★-Niveau
    (Teilschritt + bekannter Schritt); kein neuer Typ. Vorschlag: auf ★★ setzen und eine echte ★★★ ergänzen (z. B.
    Fehler finden: „Winkel 100°, 150°, 120°, 100° – kann das stimmen?“, oder Diagramm mit Summe ≠ 100 %).
11. 03:kreis-12 (⭐ Knobel) und 01:rel-15 (⭐) – beide nur „Rest bestimmen“ mit bekannter Rechnung, kein Knobeln;
    kreis-12 ist praktisch Kopie von kreis-3 (Stunden pro Winkel). Vorschlag: etwas Neues, z. B. „Sektor A hat 40 %,
    B doppelt so viel wie C, … “ oder „Winkel ist 3-mal so groß wie 30°-Sektor – wie viele Kinder bei n = 36?“.
12. 02:vgl-3 (★★ Sachaufgabe) und 02:vgl-1 (★) – ★ hat Brüche wie 20/20 und 9/10 vs 20/20 (Bruch > 1 nicht, aber
    „gleich 1“ ist erste Begegnung); passt, aber die Aufgabe b) $\frac{20}{20}$ als „relative Häufigkeit 1“ ist ohne
    Erklärung einziges Beispiel. Vorschlag: kurzer Satz im Merke oder b) ändern (z. B. 9/10 < 19/20).
13. 01:rel-3/rel-8/rel-6 – drei fast gleiche Aufgaben „Anzahl von Gesamt → gekürzter Bruch“ (rel-6 ★, rel-3 ★★, rel-8 ★★)
    und rel-6 ist wie rel-8 Zufall mit demselben Muster; ★-Unterschied nur durch Zahlen. Eine davon (rel-3, nicht zufällig,
    8 von 40) streichen oder durch neuen Typ ersetzen (z. B. Strichliste mit Bruch, Anteil mit „fehlenden“ Werten).
    Außerdem: §1 mischt Dezimal- und Bruchaufgaben abwechselnd (rel-1 Dez, rel-6 Bruch, rel-3 Bruch, rel-7 Dez, rel-8 Bruch,
    rel-9 Dez). Vorschlag: erst Dezimal-Block, dann Bruch-Block (§3: Rechenart nicht abwechselnd).
14. 01:rel-14 (★★★) – Strichliste auszählen und in Prozent umrechnen: Zählen ist K5-Stoff; Aufgabe ist Zählarbeit,
    also ★★. Vorschlag: ★★ oder mit Umkehrung kombinieren („Wie viele Kinder bräuchte man …?“).
15. 04:quart-2/quart-3 – ★/★★ ohne Kontext (reine Zahlenreihen). Alters-/Tonvorgabe (§4) verlangt Geschichte. Vorschlag:
    Kontext „Minuten Hausaufgaben“ / „Weiten beim Weitsprung“ bei den Zufallsaufgaben (Zahlenbereich dann passend, z. B.
    x1 = 3..12, Schritte 1..3 für Meter oder 5er-Schritte für Minuten).
16. 04:box-3 – Aussage „Unterhalb von Q1: n/4“ stimmt nur wegen n durch 4 teilbar; Merke erwähnt das nicht („gleich große
    Viertel“ fehlt als Bedingung). Unkritisch, aber Formulierung „etwa“ vermeiden: im Aufgabentext „n ist durch 4 teilbar“
    sinngemäß oder Hinweis, dass Werte genau auf Q1/Q3 nicht mitgezählt werden.
17. 04:box-6 (⭐) – Knobel ist Zwei-Schritt-Rechnung mit überflüssigen Angaben (Min, Max, 20 Werte). Als ★★ ok, als
    Knobelaufgabe zu leicht. Vorschlag: Median **nicht** in der Mitte, sondern „Der Median liegt 2 näher an Q1 als an Q3“
    o. ä.

## C – Ton, Formulierung, Abwechslung

1. 02:rel-4 (Datei 02, Label `k6-daten-rel-4`) und `k6-daten-rel-5` – Label-Präfix `rel-` in der Datei `02-gruppen-vergleichen`
   (anderswo `vgl-`); kursweit eindeutig, aber verwirrend. Vorschlag: auf `vgl-9`/`vgl-10` umbenennen.
2. 02:rel-4 – Zahlen (15 von 25, 13 von 20) wortgleich zum Vorgemacht (Mia/Ben Körbe), nur „Team A/B“. Dazu „gewann Spiele“
   und „Trefferquoten“ – Wortmix. Vorschlag: andere Zahlen, „Siegquote“.
3. 02:rel-5 – 40 % von 25 Kindern = 10 steht schon identisch im Merke-Kasten. Vorschlag: andere Zahlen (z. B. 60 % von 20).
4. 03:Kreisdiagramm Lieblingstier (50/25/15/10) und Lieblingseis (180/90/54/36) sind dieselbe Verteilung, ebenso
   test-4 (10/5/3/2 von 20 = 50/25/15/10 %). Vorschlag: beim Test oder Eis andere Anteile (z. B. 45/30/15/10).
5. 03:kreis-3 – „Lieblingsstation“ mit Fußball/Schwimmen/Reiten/Tennis in einer AG unklar. Vorschlag: „Lieblingssportart“.
6. 01:rel-8 (Autos/Parkplatz) wiederholt den Kontext Autos aus dem Vorgemacht; rel-9 und Kreisdiagramm 1 beide
   „Lieblingstier“; vgl-5 und rel-5, kreis-2, … stets „Kinder“. Vorschlag: einzelne Kontexte tauschen (Bücher in der Bücherei,
   Spiele am Kiosk).
7. 01:rel-6 – Aufgabentitel „Von n befragten Kindern essen a am liebsten Äpfel“: Beim Schulkiosk ist „befragt“ ok, a=2 von 10 fine.
   Kein Fehler, nur: Aufgabentyp fast identisch zu rel-8 (siehe B 13).
8. 04:quart-4 – Satz „Dezimalzahlen kannst du mit Komma eingeben“ gehört in den Test (dort fehlt er bei test-6).
   Vorschlag: im Test bei Aufgabe 6 den Hinweis ergänzen.
9. 05-test:Aufgabe 6 – „Bestimme zuerst die Werte.“ klingt unfertig. Vorschlag: „Bestimme $Q_1$, den Median und $Q_3$.“
10. 05-test – 29 Punkte bei 45 min: stimmig, aber die Lektion 03 (Winkel aus Anteil) hat nur 4 P., Lektion 04 insgesamt nur 7 P.
    (Aufgabe 6 + 7) bei weniger Teilbereich-Abdeckung als 01 (6 P.). Ausgewogen genug; nur zur Kenntnis.
11. 03:Vorgemacht „Aus dem Diagramm lesen“ löst Zitrone bereits; kreis-7 fragt Zitrone dann nochmals ab (kreis-8 hängt am
    Vorgemacht). Vorschlag: im Vorgemacht Vanille lesen, in den Aufgaben Zitrone abfragen.
12. SVGs: breite 360 px fest; bei 400 px vollständig sichtbar, Legende endet bei x ≈ 295, Schrift 12 px, Beschriftung
    in Sektoren (kleinster: 36° bei r = 65 → Bogenbreite ca. 41 px, Text „36°“ ca. 22 px) passt. Kontrast weiß auf
    #3b5bdb/#e8590c/#2b8a3e/#a61e4d ausreichend (Orange knapp). Boxplots ohne Achsenbeschriftung (Einheit, z. B. „Punkte“, „m“)
    – Einheit nur im Text. Vorschlag: Einheit unter die Skala schreiben (box-1, test-7 °C, box-5 s).

## Gesamturteil

Inhaltlich sauber: keine falschen oder unlösbaren Aufgaben, Quartilmethode durchgängig einheitlich, SVGs stimmen
rechnerisch exakt mit den Aufgabenwerten überein, Aufbau (Vorgemacht, Sterne, Test mit 7 Aufgaben/29 P.) ist stimmig.
Schwächen sind vor allem Ablesegenauigkeit der Boxplots (Test 7, box-1, box-5), Vorgriff auf K7 (Grundwert/Prozentwert)
in vgl-8, misch-4/5 und test-3, einige ★★★/Knobel-Aufgaben ohne echten Anspruch sowie Wiederholungen von Zahlen und
Kontexten. Mit den B-Punkten 1, 2, 3, 5 sollte der Autor nachbessern, der Rest ist kosmetisch.

## Nachbesserung (Stand)

Erledigt: B1, B2, B3 (vgl-8 über Bruch, misch-4/5, test-3 c), B4 (box-7), B5 (test-6 mit 9 Werten), B6, B7, B8, B9, B10, B11, B13, B14, B15, B16, B17;
dazu C1–C5, C8, C9, C11, C12 (Einheit unter Skala) mitgenommen. 60 Aufgaben (Obergrenze).
Offen: B12 (Erklärung zu „Anteil gleich 1“, nur Beispiel b geändert), C6 (weitere Kontextwechsel), C7, C10.
Gestrichen für die Obergrenze: rel-11, rel-17 (neue Fehler-finden-Aufgabe), kreis-13 (Fehler finden Winkel) – echte ★★★ in 01 §2 und 03 §1 fehlen daher weiter (offen).
