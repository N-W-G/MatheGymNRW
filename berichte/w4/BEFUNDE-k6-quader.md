# Befunde K6 „03 Quader und Würfel“ (klasse-6/03-quader)

Geprüft: 7 Lektionen, 106 Aufgaben (Quelltext gelesen, SVGs per Code nachgerechnet; _site nicht gebaut, daher keine Pool-Varianten angesehen).

## A – falsch / unlösbar / irreführend

- 01-volumeneinheiten.qmd:k6-quader-vol-24 – Musterantwort falsch: `m = max(a*1000, b, c*1000000)` vergleicht Zahlen verschiedener Einheiten (cm³, ml, mm³). Wegen `c*1000000` gewinnt immer C, Antwort `m/1000 = c*1000` dm³ (1000 oder 2000), richtig wäre `max(a, b/1000, c)` (also 3..9 oder 2,5..4,5). Die Lösung nennt außerdem Einzelwerte, die zur Endzahl nicht passen. Vorschlag: `m = max(a, b/1000, c)` und Antwort `_[{{m}}]`; Lösungstext entsprechend.

## B – didaktisch / Lehrplan / Sterne / Realismus

- Gesamtes Themenfeld vs. klasse-5/09-koerper – starke Dopplung: K5 hat dieselbe Gliederung (Netze und Schrägbilder, Volumen, Raumeinheiten inkl. m³, Oberfläche, gemischte Sachaufgaben, Test) mit fast identischen Aufgabentypen (Netzbreite 2a+2b / Höhe 2b+c, Tiefe halbieren, wahre Tiefe, gestrichelte Kanten 3/9, Volumen aus Grundfläche, Aquarium offen, Würfel-Oberfläche 6a²). Echte Vertiefung in K6 nur: Fehler finden, zusammengesetzte Körper/Ausschnitt/Zusammenkleben, Wanddicke, Verdrängung, Würfel-Netz-Umfang. Vorschlag: Einstieg/Wiederholung kürzer fassen, Kernlektionen 02–04 stärker auf neue Typen (Rückwärts, Zusammensetzen, Skalierung, mehrstufig) umbauen; im index kurz „Wiederholung aus Klasse 5“ erwähnen.
- 03-volumen.qmd:k6-quader-volumen-10 – Kubikwurzel als ★★★: nur per Probieren, V bis 1000; ohne Kubikzahlen-Übersicht oder Vorgemacht schwer und erinnert an Kl. 9/10. Vorschlag: Vorgemacht oder kleine Kubikzahlen-Tabelle (1³…10³) im Merkkasten, Hinweis dazu; ★★★ ist dann als Umkehrung vertretbar. Gleiches (Quadratwurzel, unproblematisch) bei ober-10.
- 03-volumen.qmd:k6-quader-volumen-15 – ★★★ unverdient: nur Einheitenumrechnung + eine Division, kaum schwerer als volumen-14. Vorschlag: ★★ oder echte Zusatzhürde (z. B. Kartons nur in ganzen Lagen, Höhe begrenzt).
- 03-volumen.qmd:k6-quader-volumen-5 und 01-volumeneinheiten.qmd:k6-quader-vol-24 – ★★★ für reine Mischeinheiten-Aufgabe (volumen-5) bzw. Vergleichen (vol-24) grenzwertig; volumen-5 eher ★★.
- 06-gemischte-sachaufgaben.qmd:k6-quader-misch-6 – ★★★ für zwei einfache Schritte (Volumen, dann Division); Zimmerhöhe 2 m unrealistisch (auch ober-13). Vorschlag: ★★, Höhe 2,5 m (Dezimalzahl), t ≤ 3 Personen.
- 04-oberflaeche.qmd:k6-quader-ober-13 – Zimmer mit h = 2 m und f = 2 m² für Fenster und Tür unrealistisch (Tür allein ca. 2 m²). Vorschlag: h = {2.5, 3}, f = {4, 5, 6}.
- 01-volumeneinheiten.qmd:k6-quader-vol-18 – Tankwagen mit 2–9 m³ unrealistisch klein. Vorschlag: a = 10..30 (Tankwagen 10–30 m³) oder „Gartenteich/Wassertank“.
- 06-gemischte-sachaufgaben.qmd:misch-1…misch-5 – Hinweise und Lösungen verraten die Entscheidung („Streichen betrifft die Oberfläche“, „Wie viel hineinpasst = Volumen“); das widerspricht „entscheide selbst“. Vorschlag: Hinweise neutraler (nur Rechenhilfe), Entscheidung erst in der Lösung begründen.
- 07-test.qmd:Aufgabe 4 und 6 – Zahlen aus der Lektion übernommen: Aquarium 6 × 4 × 3 dm ohne Deckel = Vorgemacht in 04-oberflaeche; Aquarium 5 × 4 × 3 dm = Kiste im Vorgemacht von 06. Vorschlag: andere Maße (z. B. 7 × 4 × 3 bzw. 8 × 3 × 4). Test deckt Würfelnetze/Nicht-Netze und Oberfläche zusammengesetzter Körper nicht ab (nur Würfel-Kleben); bei 28 P./45 min aber ausgewogen und plausibel – optional Aufgabe 8 durch Treppe/zwei Quader ergänzen.
- 05-zusammengesetzte-koerper.qmd:k6-quader-zus-9 – Wasserverdrängung ist ein neues Prinzip ohne Vorgemacht (Vorgemacht dort ist die Nut). Vorschlag: Einen Satz im Merkkasten oder ein Hinweis-Bild; ggf. ★★★.
- Wiederkehrende Kontexte: Aquarium 6-mal (vol-9, ober-11, ober-Vorgemacht, zus-9, misch-5, Test), Badewanne 2-mal (vol-4, misch-2), Schwimmbecken/Becken 3-mal (volumen-13, ober-15, Test-9), Zimmer 2-mal, Regentonne 2-mal. Vorschlag: Hälfte ersetzen (Schuhkarton, Blumenkasten, Sandsack, Mülltonne, Kühlschrank, Kleiderschrank).

## C – Ton, Formulierung, Kleinigkeiten

- 02-netze-schraegbilder.qmd:netz-1 – „meistens“ drei Paare irritiert; Würfel hat ja drei Paare, Quader immer. Streichen.
- 02-netze-schraegbilder.qmd, Text Abschnitt 2 – „Kein 2×2-Block, nicht mehr als 4 in einer Reihe“ liest sich wie hinreichende Bedingung; sind aber nur notwendige. Vorschlag: „Daran erkennst du Nicht-Netze:“.
- 02-netze-schraegbilder.qmd:netz-6 – Figuren A–D korrekt bewertet; Hinweis „2×2-Block oder Reihe > 4 = kein Netz“ ist nur notwendig: 1-4-1 mit beiden Zusatzquadraten auf derselben Seite hat weder 2×2 noch 5er-Reihe und ist trotzdem kein Netz. Vorschlag: im Hinweis „sonst falte in Gedanken“ ergänzen (wie in K5).
- 02-netze-schraegbilder.qmd:schraeg-6, 03-volumen:volumen-16, 04-oberflaeche:ober-16, 05:zus-16 – Knobelaufgaben stark an vorherige Aufgaben angelehnt (Tiefe verdoppeln / Faktor 8 / Faktor 4); Skalierungs-Knobelei kommt in volumen-16 und ober-16 doppelt vor. Vorschlag: eine davon als Zusammenhang „Kante verdoppeln: V ×8, O ×4“ in einer Aufgabe verbinden.
- 05-zusammengesetzte-koerper.qmd:zus-4 – „Holzquadern“ → „Holzquader“ (Dativ Plural: „drei Holzquadern“ ist korrekt, aber „Holzquader“ üblicher); sonst unproblematisch.
- 05-zusammengesetzte-koerper.qmd:zus-12 – feste Zahlen, nicht randomisiert; Verweis „Treppe aus Abschnitt 1“ ohne das Bild zu wiederholen. Bild erneut einfügen.
- 06-gemischte-sachaufgaben.qmd:misch-4 – Eiswürfel mit 4 cm Kante (64 ml) groß; a = {2, 3} reicht.
- 06-gemischte-sachaufgaben.qmd:misch-8 – Werte aus a–f werden in g–l wiederverwendet (z. B. b1·c2·d3), Päckchen wirkt gleichförmig; Würfel/Quader gemischt in Block – erlaubt.

## Geprüft und in Ordnung

- SVGs: Quadernetz (Abmessungen 4/3/2 stimmen, Kreuznetz 2l+2b × 2b+h), Würfelnetze A–D (A ja, B nein, C ja, D nein – korrekt), Schrägbilder (3 verdeckte Kanten korrekt, Tiefe um 25,5/25,5 = halbe Länge), L-Körper (72 cm³), Treppe (Fläche 12, Umfang 18, O = 96), Quader mit Nut (56 cm³) – alle passen zum Text.
- Test: 6+3+3+3+2+4+4+1+2 = 28 Punkte, alle Musterantworten richtig, Zeit 45 min plausibel.
- Alle Lösungen der übrigen Zufallsregeln (Formeln, Rundung, Bedingungen) bei Grenzfällen gegengerechnet: ohne Fehler.

## Gesamturteil

Sachlich sauber bis auf einen echten Rechenfehler in vol-24 (Mischeinheiten-Max). Die SVGs sind alle korrekt und zum Text passend. Größtes Problem ist die inhaltliche Nähe zu K5 „09 Körper“: viele Typen sind dort schon geübt, die Vertiefung steckt hauptsächlich in Lektion 05 und in einzelnen ★★★-Aufgaben. Die Kubikwurzel-Aufgabe (volumen-10) ist als Probieren mit Tabelle vertretbar, aber ohne Hilfe zu schwer. Sterne und Realismus (Tankwagen, Zimmerhöhe) sowie wiederholte Kontexte sind überarbeitbar.
