# Befunde K6 00 Grundlagen (Präfix k6-grund)

Geprüft: index, 00-eingangstest, 01-zahlen-rechengesetze, 02-brueche-anteile, 03-flaechen-einheiten, 04-daten.
Alle Musterlösungen und Zufallsregeln auf Grenzfälle durchgerechnet. Keine rechnerisch falsche Aufgabe gefunden;
Stoff bleibt durchgehend bei Klasse 5 (kein Vorgriff).

## A – falsch / unlösbar / irreführend

(keine rechnerischen Fehler)

- 04-daten.qmd:k6-grund-daten-6 – Aufgabe ist inhaltlich verworren: Ben „sagt“, es seien 3 Tiere gewählt worden, gefragt wird aber, ob die Aussage „über die Zahl der befragten Kinder“ stimmt (Bens Aussage betrifft gar keine Kinderzahl); Label „richtig oder falsch“ passt nicht zu „ja/nein“; Textantwort „nein“ ist fehleranfällig (Tippfehler/Schreibweise) und die Zahlen (9/7/3) sind identisch mit dem Vorgemacht-Beispiel. – Umbauen: Ben sagt „Es wurden 3 Kinder befragt, weil es drei Spalten gibt.“ Frage: „Wie viele Kinder wurden wirklich befragt?“ (Zahlenfeld, andere Zahlen als im Vorgemacht) und die Fehlerbegründung in die Lösung.

## B – didaktisch / Lehrplan / Sterne / Realismus

- 04-daten.qmd:k6-grund-daten-18, -19, -20, -21 (Median) – Anzeigereihenfolge fest: bei -18 steht der Median immer an letzter Stelle, bei -19 immer an 4. Stelle, bei -20/-21 stehen die beiden mittleren Werte immer an denselben Positionen. Wer das Muster merkt, muss nicht ordnen. – Reihenfolge der Zahlen zufällig mischen (z. B. mehrere Permutationen per Index-Auswahl oder Werte als Zufallszahlen mit Rest-Bedingung) und die Lösung die geordnete Liste zeigen lassen.
- 04-daten.qmd:k6-grund-daten-7, -8, -9 (Spannweite) – ebenfalls feste Positionen (Minimum immer 4./2./letzte Stelle, Maximum immer 2./3./3.). Gleiches Mischproblem. – Reihenfolge variieren.
- 04-daten.qmd:k6-grund-daten-9 – Aprilmittagstemperaturen bis 30 °C (lo bis 16, s bis 14) sind unrealistisch für NRW. – lo = 5..11, s = 5..10 (höchstens ca. 21 °C).
- 04-daten.qmd:k6-grund-daten-21 – Hunde von nur 2 kg bis 48 kg (a - p - q kann 2 kg sein; Streuung bis ca. 20 kg zwischen den Hunden). – a = 14..30, p, q = 1..3, r, t = 1..3, dann schwerster Hund unter ca. 45 kg und leichtester ab 8 kg.
- 04-daten.qmd:k6-grund-daten-14 – Fußball-AG mit Ø bis 6 Toren pro Spiel und Einzelspielen mit 8 Toren ist unrealistisch. – m = 1..3, Einzelwerte 0..6.
- 04-daten.qmd:k6-grund-daten-1, -2 – Klasse mit nur 9 Kindern möglich (5+3+1). – bedingung: 20 <= h + k + f <= 30, oder Bereiche anheben (h = 8..12, k = 6..10, f = 3..6).
- 04-daten.qmd:k6-grund-daten-17 (Knobel ⭐) – gleicher Typ wie -15 („fehlenden Wert aus Mittelwert“), also „Knobelaufgabe = Variante einer Aufgabe davor“. – Eigenen Typ nehmen, z. B. „Mittelwert 8, alle fünf Zahlen verschieden und aufsteigend um gleiche Schritte: Welche?“ oder Mittelwert + Spannweite kombinieren.
- 04-daten.qmd:k6-grund-daten-22 (★★★ „Median oder Mittelwert?“) – Titel verspricht eine Entscheidung, gefragt werden aber nur zwei Rechnungen; die Werte sind schon aufsteigend geordnet (Ordnen entfällt); „Ausreißer“ wird ohne Erklärung benutzt. – Zusätzliches Auswahlfeld „Welcher Wert beschreibt die Kinder besser?“ (Median/Mittelwert) oder Frage nach dem Mittelwert ohne den Ausreißer; Werte ungeordnet geben; „Ausreißer = Wert, der weit weg von den anderen liegt“ kurz erklären.
- 04-daten.qmd:k6-grund-daten-3 (Säulendiagramm) – Ablesbarkeit: nur Striche bei 0, 5, 10; die Säulen 8, 3, 6 liegen zwischen den Marken und müssen geschätzt werden (Pixelhöhe 72/27/54 bei 9 px je Einheit). Für ★ zu ungenau. – Teilstriche bzw. feine Hilfslinien bei jedem Wert (1,2,…,10) oder Zahlen über den Säulen weglassen aber Gitternetz zeichnen; außerdem `#| field-labels: Blau, insgesamt`, damit die zwei Felder im Feedback benannt sind und die Felder auf getrennte Zeilen.
- 04-daten.qmd:k6-grund-daten-16 (★★★) – gleiches Prinzip wie -15 (Summe = Mittelwert · Anzahl), nur ein Schritt mehr; als ★★★ grenzwertig. – Als ★★★ belassen ist vertretbar, besser: -15 auf ★ ... ★★ halten und -16 mit Umkehrfrage („Welche Punktzahl braucht sie im 5. Lauf, um im Mittel n zu erreichen?“) nur wenn das Neue klar vom Vorigen abgegrenzt ist; sonst Stern auf ★★ senken.
- 02-brueche-anteile.qmd:k6-grund-bruch-5 – Kein Schutz vor Rest 0: n=12, a=7, b=5 ergibt „0/12“ (Torte komplett weg, Frage „welcher Anteil ist noch auf dem Teller“ ist dann Unsinn/0). – bedingung: n - a - b >= 2.
- 02-brueche-anteile.qmd:k6-grund-bruch-11 und 00-eingangstest.qmd:k6-grund-eingang-6c – Tafel Schokolade, die ganz nur 9 g (n=3, q=3) bis 36 g wiegt; im Eingangstest 36 g. – q = 8..16 und n so, dass g = n·q zwischen 80 und 120 liegt (z. B. n ∈ {4,5,8}, q passend), im Eingangstest 24 g → „Das sind 60 g“, Tafel 90 g (3/... passend umbauen, z. B. 2/3 von 90 g = 60 g).
- 00-eingangstest.qmd:k6-grund-eingang-9 – Mittelwert und Median sind beide 7. Verwechselt ein Kind die beiden, bekommt es trotzdem alles richtig; der Test zeigt die Lücke nicht. – Werte so wählen, dass Mittelwert ≠ Median (z. B. 6, 9, 4, 9, 2: Mittelwert 6, Median 6 – nein; besser 3, 9, 4, 9, 5: Mittelwert 6, Median 5; Spannweite 6).
- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-22 – „tauscht c Karten an Emil weg“ ist mehrdeutig (beim Tausch bekommt man Karten zurück). – „verschenkt c Karten an Emil“.
- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-9 – „Pokalspiel der Fußball-AG-Stars“ mit bis zu 49 999 Zuschauern: unpassend (AG, Schule) und in Kombination „genau“. – „Pokalspiel des Stadtvereins“ / ein Fußballverein, Zuschauerzahl ruhig bis 49 999.
- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-19 (★★★) – Typ ist wie Aufgabe 4 (Verteilungsgesetz rückwärts, nur ergänze statt rechne): kein anderer Aufgabentyp; außerdem ist das Feld „Summe in der Klammer“ mehrdeutig (Term „x + y“ oder Wert „100“?). – Als ★★★ echten Typ nehmen (z. B. Fehler finden: „Mia rechnet 17 · 99 = 17 · 100 + 17. Was ist falsch?“ mit Zahlenantwort) oder auf ★★ senken; Label „Wert der Klammer“.
- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-13 (Päckchen) – nur 6 Teilaufgaben, Vorgabe sind 8–20; Gruppen (a–c ohne, d–f mit Klammer) sind sauber, aber a) und b) sind derselbe Typ mit anderen Zahlen. – auf 8–10 Teilaufgaben ausbauen (z. B. je 4–5 pro Gruppe).
- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-4 (Abschnitt 4) – Hinweis „12 480 − 9 875.“ verrät die komplette Rechenart und widerspricht „Entscheide selbst“; ebenso zahlen-5 .hint „Gleich große Beutel heißt: Es wird gerecht verteilt.“ (verrät „geteilt“). – Hinweise auf Denkweise statt Rechnung („Wird etwas verglichen, zusammengefasst oder verteilt?“). Abschnitt 4 hat zudem keine Sterne.
- 02-brueche-anteile.qmd – Abwechslung: Pizza in Vorgemacht + Aufgabe 1 + 2 + Eingangstest 5 (4 Mal); Torte in Aufgabe 5 und Knobel 12. – Aufgabe 2 auf anderen Kontext (z. B. Schokotafel/Bücherregal), Knobel 12 auf Kuchenblech/Schulfest-Buffet.
- 04-daten.qmd – Eis/„Schulfest“ in Aufgabe 4, 5 und Eingangstest 10 (gleiche Frageform „insgesamt/mehr“), Fußball in Daten 14 und Zahlen 9 und Fläche 17. – Eingangstest 10 auf anderen Kontext (z. B. Pausensnacks), Fußball in Daten 14 durch Basketball-/Handball-AG ersetzen.
- 00-eingangstest.qmd – Teilgebiet „Diagramm (Säulen) lesen“ aus 04-daten Abschnitt 1 wird nicht getestet (nur Tabelle in Aufgabe 10). – Aufgabe 10 mit kleinem SVG-Säulendiagramm statt Tabelle, oder Aufgabe 11 ergänzen.

## C – Ton, Formulierung, Kleinigkeiten

- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-8 – „kann die ursprüngliche Zahl höchstens gewesen sein“ ist schief für „kleinste Zahl“. – „Welche Zahlen können es gewesen sein? Gib die kleinste und die größte an.“
- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-5/-6/-7/-9 – vier Rundungsaufgaben fast identisch (nur Stelle wechselt); Rest der Reihe ist ok. – -9 ist als Sachaufgabe gut, -5/-6/-7 evtl. zu einer Aufgabe mit mehreren Feldern zusammenfassen oder eine Zahl mit Nullen („3 996 auf Hunderter“) als Stolperfall aufnehmen.
- 01-zahlen-rechengesetze.qmd:k6-grund-zahlen-16 – 100 − x ist nur ein Hilfsterm, Aufgabe ist sehr leicht (3 Summanden); als ★ ok.
- 02-brueche-anteile.qmd:k6-grund-bruch-7 Hinweis „Stammbruch“ – Begriff wird nirgends eingeführt. – „Bei 1 im Zähler wird nur geteilt.“
- 02-brueche-anteile.qmd:k6-grund-bruch-2, -4, -5 – Eingabeformat (Bruch mit Schrägstrich) steht nur im Hinweis von bruch-1 und im Eingangstest; Hinweis nur dort, wo eine Zahl mit Schrägstrich erwartet wird. – Einmal im Merkkasten/Abschnittsstart ergänzen („Brüche tippst du mit Schrägstrich, z. B. 3/8“).
- 03-flaechen-einheiten.qmd:k6-grund-flaeche-10 (★★★) – zwei Rechenschritte, aber kein neuer Typ; wirkt eher wie ★★. – Stern ★★ oder echten ★★★-Typ (Fehler finden: „Wenn man die Seite verdoppelt, verdoppelt sich die Fläche – stimmt das?“ bleibt aber Vorgriff, daher besser unverändert lassen).
- 03-flaechen-einheiten.qmd:k6-grund-flaeche-16 (★★★) – reine Vergleichsaufgaben (bereits Umrechnen gelernt); als ★★ ausreichend. – Stern ★★ oder ein „Fehler finden“ ergänzen.
- 03-flaechen-einheiten.qmd:k6-grund-flaeche-17 – Platz 80 m × 50 m bzw. 120 m × 50 m ist kein regulärer Fußballplatz (üblich ca. 100–105 × 64–68 m). – a ∈ {90, 100, 110}, b ∈ {60, 70} (Flächen weiter durch 100 teilbar) oder „Bolzplatz“.
- 03-flaechen-einheiten.qmd:k6-grund-flaeche-3 .solution – „$a \cdot b = f$“ mit Variablen „a“ nutzt Zufallszahl, „b“ wird als Buchstabe und im Ergebnis gleichzeitig verwendet; verständlich, aber der Text „${{a}} \cdot b$“ vermischt Zahl und Variable. – „Länge mal Breite = Fläche: ${{a}} \cdot b = {{f}}$“ ist ok, nur Stil.
- 04-daten.qmd:k6-grund-daten-11 – „Wer streut mehr?“: „streuen“ nicht erklärt. – Titel „Wer hat die größere Spannweite?“.
- 04-daten.qmd:k6-grund-daten-18…-21 – Median bei gerader Anzahl (Mittelwert der Mitte) ist in Klasse 5 bereits grenzwertig; im Merkkasten und als ★★ ist das akzeptabel, nur nicht höher gewichten.
- 00-eingangstest.qmd – kein `zeit:` im Kopf; Klasse-5-Eingangstest hat ebenfalls keins, also konsistent. Wenn eine Zeitangabe gewünscht ist, wären ca. 20 min plausibel (10 Aufgaben, 24 Felder).
- 00-eingangstest.qmd:k6-grund-eingang-4 – sehr leichte Sachaufgabe (5·2+4); als Einstieg ok, aber im Test nicht prüfend. – 3 Brötchen + 2 Brezeln mit zwei Preisen, o. ä.

## Gesamturteil

Inhaltlich sauber: alle Zufallsregeln, Musterlösungen und Hinweise sind rechnerisch korrekt, der Stoff bleibt bei Klasse 5, die
Lernschemas (Merke, Vorgemacht, 5–6 Aufgaben mit sinnvollen Sternen, Knobelaufgabe) sind vollständig und knapp.
Hauptmängel: eine verworrene Aufgabe (daten-6), feste Anzeigereihenfolgen bei Median-/Spannweite-Aufgaben (verrät die Antwort),
einige unrealistische Größen (April bis 30 °C, 9-g-Schokotafel, Tierheimhunde 2 kg, Fußball-AG mit 6 Toren/Spiel), ein Degenerationsfall
(bruch-5 mit Rest 0), ein Eingangstest-Item, das Mittelwert/Median nicht trennt (eingang-9), und ein paar Sterne ★★★ ohne eigenen Aufgabentyp
(zahlen-19, flaeche-10/-16, daten-16, daten-17). Nach Abarbeitung der A- und B-Befunde ist das Themenfeld freigabereif.
