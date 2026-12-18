# Planung: MatheGymNRW – Mathe-Lernseite für das Gymnasium NRW (G9)

Stand: 13.12.2026. Diese Datei ist die verbindliche Arbeitsgrundlage. Vor jeder Arbeitssitzung lesen,
Fortschritt unten im Abschnitt „Stand der Umsetzung“ abhaken.

Repo: https://github.com/N-W-G/MatheGymNRW · lokal: `C:\Programmieren random stuff\Lernwebseiten\mathe`
Veröffentlichung: GitHub Pages über GitHub Action (wie `python/` und `latex/`).

---

## 1. Ziel

Eine gamifizierte Selbstlern-Webseite für Mathematik am Gymnasium in NRW (G9), Klassen 5–13:

- **Startseite mit Auswahl** der Klasse (in der Q-Phase zusätzlich Grundkurs/Leistungskurs).
  - Zwei aufklappbare Blöcke: **Sekundarstufe I (Klasse 5–10)** und **Sekundarstufe II (Klasse 11–13)**,
    beide anfangs eingeklappt.
  - Jede Klassen-Karte nennt kurz ihre Themenfelder.
  - Die Auswahl wird gespeichert. Danach erscheint die Startseite nur noch über den Menüpunkt
    „Klasse wechseln“; beim nächsten Besuch geht es direkt zur gewählten Klasse.
- **Pro Klasse eine Übersichtsseite**, aufgebaut wie Python Path / LaTeX Path:
  - zuerst ein Modul **„Grundlagen“**, das Vorwissen wiederholt, unterteilt nach Inhaltsfeldern;
  - danach die **Themenfelder** des Schuljahres laut Kernlehrplan, jedes in Unterthemen (Lektionen) zerlegt;
  - Aufgaben in den Lektionen werden interaktiv mit **math-exercise** gelöst.
- **Gamifizierung** wie bisher (lernpfad-Extension): XP, Ränge, Erfolge, Tages-Serie, Fortschrittsringe,
  Hinweise → Lösung, Konfetti.
- **GK/LK** in der Q-Phase (Klasse 12, 13):
  - Im GK steht nach einzelnen Aufgaben ein Knopf **„🎓 So sähe das im LK aus“**. Er öffnet ein Pop-up
    mit der LK-Fassung der Aufgabe; die LK-Fassung ist dort lösbar, zählt aber nicht für den GK-Fortschritt.
  - Im LK sind diese Aufgaben normale Aufgaben. Dazu kommen reine LK-Lektionen bzw. LK-Module
    (z. B. Normalverteilung, Konfidenzintervalle, Abstände, Umkehrfunktionen).
- **KI-Hilfe** wie auf den anderen Seiten: eigener API-Schlüssel im Zahnrad, Hinweise ohne Chat,
  dazu die in math-exercise eingebaute Funktion „Ähnliche Aufgabe (leichter/ähnlich/schwerer)“.
- Sprache der Seite: **Deutsch**, Anrede „du“.

## 2. Quellen

- KLP Mathematik Sek I Gymnasium G9 (2019):
  `H:\Studium final\Master\M.A\Masterarbeit\literatur\wichtig\5.1\MSBNRW2019_KLPMatheSekI.pdf`
- KLP Mathematik gymnasiale Oberstufe (2023, gilt ab EF 2023/24):
  `H:\Studium final\Master\M.A\Masterarbeit\literatur\wichtig\5.1\MSBNRW2023_KLPMatheGOSt.pdf`
- QUA-LiS: *Beispiel für einen schulinternen Lehrplan Gymnasium Sek I Mathematik* (g9_m_silp_2020_01_31.docx)
  – liefert die Verteilung auf die **einzelnen Jahrgänge** 5–10 (UV 5.1 … 10.8).
- QUA-LiS: *Beispiel für einen schulinternen Lehrplan GOSt Mathematik* (gost_m_silp_gesamt_2024_03_18.docx)
  – Unterrichtsvorhaben EF, Q1/Q2 getrennt nach GK und LK.

**Wichtig (fachlich):** Der KLP Sek I legt Kompetenzerwartungen nur für Stufen fest:
*Ende der Erprobungsstufe* (Kl. 6), *Erste Stufe* (Kl. 7/8), *Zweite Stufe* (Kl. 9/10). Die Verteilung
auf einzelne Jahrgänge regelt jede Schule selbst. Die Seite folgt dem QUA-LiS-Beispiel-SiLP und sagt das
auf der Startseite offen („Reihenfolge an deiner Schule kann abweichen“). Die Oberstufe ist im KLP
klarer geregelt (EF, Q-Phase GK/LK); EF hat laut KLP 2023 **keine Stochastik**.

## 3. Inhaltsplan (Themenfelder → Unterthemen)

Kürzel in Klammern: Unterrichtsvorhaben im QUA-LiS-Beispiel. Inhaltsfelder Sek I: Arithmetik/Algebra (AA),
Funktionen (F), Geometrie (G), Stochastik (S). Sek II: Analysis (A), Analytische Geometrie/Lineare Algebra (G),
Stochastik (S). Lektionen sind Vorschläge; jede bekommt 3–6 Aufgaben.

### Klasse 5
0. **Grundlagen** (aus der Grundschule): Kopfrechnen & Einmaleins · Schriftlich addieren/subtrahieren/multiplizieren ·
   Geometrische Formen · Größen im Alltag (Uhr, Geld, Länge)
1. **Daten sammeln und darstellen** (S, 5.1): Strichlisten & Häufigkeiten · Säulendiagramme lesen ·
   Mittelwert, Median, Spannweite
2. **Natürliche Zahlen** (AA, 5.2): Stellenwerttafel & große Zahlen · Zahlenstrahl · Runden & Überschlag
3. **Größen und Einheiten** (AA, 5.3): Längen & Maßstab · Massen und Zeit · Geld und Kommaschreibweise
4. **Rechnen mit System** (AA, 5.4): Rechengesetze & vorteilhaft rechnen · Schriftliche Division ·
   Rechenterme & Fachbegriffe · Terme mit Variablen
5. **Geometrische Grundbegriffe** (G, 5.5): Strecke, Strahl, Gerade · Parallel und senkrecht ·
   Koordinatensystem · Besondere Vierecke
6. **Umfang und Flächeninhalt** (G, 5.6/5.7): Flächeneinheiten · Rechteck und Quadrat ·
   Rechtwinklige Dreiecke · Zusammengesetzte Figuren
7. **Zusammenhänge und Dreisatz** (F, 5.8): Tabellen & Diagramme · Dreisatz
8. **Brüche begreifen** (AA, 5.9): Anteile · Bruchteile von Größen · Bruch als Quotient
9. **Körper** (G, 5.10): Körperformen erkennen · Netze und Schrägbilder · Volumen und Oberfläche des Quaders

### Klasse 6
0. **Grundlagen** (aus Kl. 5): Natürliche Zahlen & Rechengesetze · Brüche als Anteile · Flächen & Einheiten · Daten
1. **Teiler und Primzahlen** (AA, 6.1): Teiler & Vielfache · Teilbarkeitsregeln · Primfaktorzerlegung (ggT/kgV) – Potenzschreibweise (Basis, Exponent) wird in Klasse 5 (04 Rechnen, 01) eingeführt und hier als Kurzschreibweise für gleiche Primfaktoren angewandt; Potenzen als eigenes Thema erst in Klasse 9.
2. **Ganze Zahlen** (AA, 6.2): Negative Zahlen & Zahlengerade · Zustände und Änderungen · Koordinaten in allen Quadranten
3. **Quader und Würfel** (G, 6.3): Netze & Schrägbilder · Volumeneinheiten · Oberfläche und Volumen
4. **Brüche, Dezimalzahlen, Prozente** (AA, 6.4): Kürzen & Erweitern · Brüche vergleichen ·
   Dezimalzahlen (endlich/periodisch) · Prozente als Brüche
5. **Addieren und Subtrahieren** (AA, 6.5): Gleichnamige Brüche · Ungleichnamige Brüche · Dezimalzahlen
6. **Winkel und Symmetrie** (G, 6.6): Winkel messen & benennen · Achsensymmetrie · Punktsymmetrie
7. **Multiplizieren und Dividieren** (AA, 6.7): Bruch mal Zahl · Bruch mal Bruch · Durch Brüche teilen ·
   Dezimalzahlen multiplizieren/dividieren
8. **Daten auswerten** (S, 6.8): Relative Häufigkeiten · Kreisdiagramme · Quartile & Boxplot
9. **Muster und Zahlenfolgen** (F, 6.9): Folgen fortsetzen · Folgen mit Termen beschreiben
10. **Abbildungen** (G, 6.10): Verschieben · Spiegeln · Drehen & Parkettierungen

### Klasse 7
0. **Grundlagen**: Bruchrechnung · Ganze Zahlen · Winkel · Häufigkeiten & Dreisatz
1. **Zuordnungen** (F, 7.1): Zuordnungen darstellen · Proportional · Antiproportional · Dreisatz in beiden Richtungen
2. **Prozentrechnung** (F, 7.2): Prozentwert, Grundwert, Prozentsatz · Prozentuale Veränderung & Wachstumsfaktor ·
   Rabatte und Mehrwertsteuer kombinieren
3. **Winkel und Dreiecke** (G, 7.3): Winkel an Geradenkreuzungen · Innenwinkelsumme · Basiswinkel & besondere Dreiecke ·
   Satz des Thales
4. **Rationale Zahlen** (AA, 7.4): Ordnen & Betrag · Addieren und Subtrahieren · Multiplizieren und Dividieren · Rechengesetze
5. **Terme** (AA, 7.5/7.6): Terme aufstellen · Terme vereinfachen · Klammern auflösen & ausklammern · Binomische Formeln
6. **Gleichungen** (AA, 7.6): Gleichungen durch Umformen lösen · Gleichungen mit Klammern · Sachaufgaben mit Gleichungen
7. **Zufall und Wahrscheinlichkeit** (S, 7.7): Zufallsexperimente & Ergebnisse · Relative Häufigkeit & Gesetz der großen Zahlen ·
   Laplace-Wahrscheinlichkeit

### Klasse 8
0. **Grundlagen**: Terme & Gleichungen · Zuordnungen · Prozente · Wahrscheinlichkeit
1. **Mehrstufige Zufallsexperimente** (S, 8.1): Baumdiagramme · Pfadregeln · Simulationen
2. **Dreiecke und Vierecke** (G, 8.2): Flächeninhalt von Dreieck, Parallelogramm, Trapez · Kongruenzsätze ·
   Besondere Linien im Dreieck (Mittelsenkrechte, Winkelhalbierende, Umkreis, Inkreis)
3. **Lineare Funktionen** (F, 8.3): Funktionsbegriff · Steigung und y-Achsenabschnitt · Graph zeichnen und ablesen ·
   Funktionsgleichung aufstellen · Anwendungen (Tarife)
4. **Lineare Gleichungssysteme** (AA, 8.4): Grafisch lösen · Gleichsetzungs- und Einsetzungsverfahren ·
   Additionsverfahren · Sachaufgaben
5. **Bruchterme und Bruchgleichungen** (AA, 8.5): Definitionsmenge · Bruchgleichungen lösen
6. **Zinsrechnung** (F, 8.6): Zinsen & Zinssatz · Zinseszins & Wachstumsfaktor · Laufzeit durch Probieren

### Klasse 9
0. **Grundlagen**: Lineare Funktionen · Gleichungen & LGS · Flächen · Binomische Formeln
1. **Satz des Pythagoras** (G, 9.1): Der Satz · Längen berechnen · Umkehrung & Anwendungen im Raum
2. **Wurzeln und reelle Zahlen** (AA, 9.2): Quadratwurzeln · Irrationale Zahlen · Wurzelgesetze · Heron-Verfahren
3. **Kreis** (G, 9.3): Umfang · Flächeninhalt · Kreisbogen und Kreissektor
4. **Quadratische Funktionen** (F, 9.4): Normalparabel & Verschiebung · Streckung & Scheitelpunktform ·
   Normalform ↔ Scheitelpunktform · Nullstellen & faktorisierte Form
5. **Quadratische Gleichungen** (AA, 9.5): Einfache Fälle · Quadratische Ergänzung · p-q-Formel · Satz von Vieta · Anwendungen
6. **Prismen, Zylinder, Pyramiden** (G, 9.6): Prisma und Zylinder · Pyramide · Zusammengesetzte Körper
7. **Potenzen** (AA, 9.7): Zehnerpotenzen & wissenschaftliche Schreibweise · Potenzgesetze · Negative und rationale Exponenten
8. **Ähnlichkeit** (G, 9.8): Zentrische Streckung · Ähnliche Figuren · Strahlensätze
9. **Statistik kritisch lesen** (S, 9.9): Irreführende Diagramme · Kenngrößen vergleichen

### Klasse 10
0. **Grundlagen**: Pythagoras · Quadratische Funktionen & Gleichungen · Potenzen · Ähnlichkeit
1. **Kegel und Kugel** (G, 10.1): Kegel · Kugel · Zusammengesetzte Körper
2. **Exponentialfunktionen** (F/AA, 10.2/10.5): Exponentielles Wachstum · Graphen von f(x)=a·qˣ ·
   Halbwertszeit & Verdopplungszeit · Logarithmus & Exponentialgleichungen
3. **Trigonometrie** (G, 10.3): Sinus, Kosinus, Tangens im rechtwinkligen Dreieck · Winkel und Seiten berechnen · Anwendungen
4. **Kosinussatz** (G, 10.4): Kosinussatz · Allgemeine Dreiecke berechnen
5. **Bedingte Wahrscheinlichkeit** (S, 10.6): Vierfeldertafel · Bedingte Wahrscheinlichkeit · Unabhängigkeit · Kombinatorik
6. **Sinusfunktionen** (F, 10.7): Einheitskreis & Bogenmaß · f(x)=a·sin(bx) · Periodische Vorgänge
7. **Modellieren mit Funktionen** (F, 10.8): Funktionstypen erkennen · Passendes Modell wählen

### Klasse 11 (Einführungsphase)
0. **Grundlagen** (aus der Sek I): Lineare & quadratische Funktionen · Gleichungen lösen · Potenzen · Pythagoras & Koordinaten
1. **Vektoren im Raum** (G, E-G1): Punkte im 3D-Koordinatensystem · Vektoren · Rechnen mit Vektoren · Länge & Kollinearität
2. **Eigenschaften von Funktionen** (A, E-A1): Potenzfunktionen · Ganzrationale Funktionen · Symmetrie & Verhalten im Unendlichen ·
   Nullstellen (Ausklammern, Substitution)
3. **Transformationen** (A, E-A2): Verschieben · Strecken & Spiegeln · Parameter deuten
4. **Änderungsraten und Ableitung** (A, E-A3): Mittlere Änderungsrate · Lokale Änderungsrate · Ableitungsfunktion & graphisches Ableiten ·
   Ableitungsregeln · Tangente & Normale
5. **Funktionen untersuchen** (A, E-A4): Monotonie · Extrempunkte · Krümmung & Wendepunkte · Vollständige Untersuchung
6. **Geraden im Raum** (G, E-G2): Parameterform · Lagebeziehungen · Schnittpunkte

### Klasse 12 (Q1) – GK und LK
Reihenfolge nach dem GK; LK-Inhalte als markierte LK-Lektionen/LK-Module.
0. **Grundlagen** (aus der EF): Ableiten · Kurvendiskussion · Vektoren & Geraden
1. **Optimierungsprobleme** (A, GK-1/LK-1): Extremwertaufgaben mit Nebenbedingung · *LK: mit Parametern*
2. **Funktionen aus Bedingungen** (A, GK-2/LK-2): Bedingungen aufstellen · LGS lösen (Gauß) · Steckbriefaufgaben ·
   *LK: Funktionsscharen*
3. **Von der Änderungsrate zum Bestand** (A, GK-3/LK-3): Rekonstruktion von Beständen · Orientierte Flächen · Integralfunktion
4. **Integralrechnung** (A, GK-4/LK-4): Stammfunktionen · Hauptsatz · Flächen berechnen · Flächen zwischen Graphen ·
   *LK: uneigentliche Integrale, Rotationsvolumen*
5. **Skalarprodukt** (G, GK-5/LK-6): Skalarprodukt & Orthogonalität · Winkel zwischen Vektoren
6. **Ebenen** (G, GK-6/LK-7/LK-8): Parameterform · Koordinatenform & Normalenvektor · Schnittpunkt Gerade–Ebene · Schnittwinkel ·
   *LK: Normalenform, Lagebeziehungen von Ebenen*
7. **Abstände** (G, nur LK-9): Punkt–Ebene · Punkt–Gerade · windschiefe Geraden
8. **Wahrscheinlichkeitsrechnung** (S, GK-7/LK-10): Mehrstufige Zufallsexperimente & Urnenmodelle · Vierfeldertafel & bedingte W. ·
   Unabhängigkeit · Zufallsgrößen & Erwartungswert · Varianz & Standardabweichung

### Klasse 13 (Q2) – GK und LK
0. **Grundlagen** (aus Q1): Integrale · Ebenen · Erwartungswert
1. **Binomialverteilung** (S, GK-8/GK-9, LK-11/LK-12): Bernoulli-Ketten · Binomialverteilung berechnen ·
   Kenngrößen & Histogramme · *LK: σ-Regeln, Prognoseintervalle*
2. **Konfidenzintervalle** (S, nur LK-13)
3. **Normalverteilung** (S, nur LK-14)
4. **Natürliche Exponentialfunktion** (A, GK-10/LK-5): e-Funktion · Ableiten · Wachstumsmodelle (begrenzt/unbegrenzt) · ln
5. **Ableitungsregeln** (A, GK-11/LK-16): Produktregel · Kettenregel · *LK: ln-Funktion, Potenzfunktionen mit rationalem Exponenten*
6. **Umkehrfunktionen** (A, nur LK-15)
7. **Modellieren mit zusammengesetzten Funktionen** (A, GK-12/LK-17): Funktionen untersuchen · Anwendungen
8. **Geometrische Körper** (G, GK-13/LK-18): Körper im Koordinatensystem · Spiegelung an Ebenen · *LK: Schattenwurf*

## 4. Technik

### 4.1 Projektgerüst
Quarto-**Website** (`project: type: website`), Theme wie die anderen Lernseiten (Morph + `theme/custom.scss`),
`lang: de`. Extensions aus `../python/_extensions` (CTM-Assessment-Paket 0.13 inkl. math-exercise und jsxgraph,
lokale Patches inklusive) und lernpfad.

```
index.qmd                      Startseite: Klassenwahl (Sek I / Sek II aufklappbar)
fortschritt.qmd                Fortschritt, Erfolge, Export/Import
klasse-5/index.qmd             Übersicht Klasse 5 (Dashboard der Klasse)
klasse-5/00-grundlagen/        Modul Grundlagen; Lektionen je Inhaltsfeld
klasse-5/01-daten/index.qmd    Themenfeld (Modul): title, short-title, icon, description, inhaltsfeld
klasse-5/01-daten/01-strichlisten.qmd   Lektion mit {math-exercise}-Aufgaben
…
klasse-12/…, klasse-13/…       LK-Lektionen/-Module mit `niveau: lk` im Front-Matter
achievements.yml               Erfolge
scripts/build_course.py        pre-render: course.json aus den .qmd (Klassen → Module → Lektionen → Aufgaben)
_quarto.yml                    pro Klasse eine Sidebar (id klasse-5 … klasse-13)
```

### 4.2 Gespeicherte Auswahl
- `localStorage['mathe-nrw:auswahl'] = {"klasse": "7", "kurs": "gk"|"lk"|null}`.
- Startseite: kleines Skript ganz oben im `<head>` (include-in-header nur auf index): ist eine Auswahl
  gespeichert und die URL hat kein `?wahl`, sofort `location.replace('klasse-7/')` – kein Aufblitzen.
- Navbar: „Klasse 7 ▾ / Klasse wechseln“ → `index.html?wahl`. Auswahl auf einer Klassenseite wird
  ebenfalls gespeichert (wer direkt per Link kommt, landet beim nächsten Mal dort).
- GK/LK: Umschalter auf der Q1/Q2-Übersicht und in der Navbar; setzt `body.kurs-gk` / `body.kurs-lk`.

### 4.3 lernpfad-Erweiterung (Kurs-Bereiche)
Neu in `lernpfad.js`, abwärtskompatibel (Python/LaTeX bleiben unverändert lauffähig):
- `course.json` bekommt `tracks: [{id: "klasse-5", title, modules:[…]}, …]`. Hat ein Kurs `tracks`, gelten
  Fortschritt, „Weitermachen“, Dashboard und Modul-Erfolge **für die aktuelle Klasse** (aus dem Seitenpfad
  bzw. der gespeicherten Auswahl). XP, Rang, Serie und Erfolge sind **seitenweit** (eine Person).
- Seiten/Aufgaben mit `niveau: lk` zählen nur im LK-Modus; im GK-Modus sind LK-Lektionen in Übersicht und
  Sidebar als „LK“ markiert und ausgegraut statt versteckt (Neugier erlaubt).
- Aufgaben-Container von math-exercise werden wie `.py-exercise-cell` erkannt (`data-ctm-id`).
- Ränge (Mathe): Zahlenneuling, Rechenprofi, Termtüftler, Formelfuchs, Beweisheld, Mathe-Ass.

### 4.4 GK/LK-Pop-up
Autorensyntax direkt nach einer Aufgabe:

```markdown
::: {.lk-blick}
Im LK kommt hier zusätzlich ein Parameter dazu …

```{math-exercise}
#| label: k12-opt-lk-1
…
```
:::
```
- GK-Modus: Block ist versteckt; unter der Aufgabe erscheint „🎓 So sähe das im LK aus“ → Pop-up (Dialog)
  mit dem Inhalt; die Aufgabe darin ist lösbar, zählt aber nicht (build_course markiert sie `niveau: lk`).
- LK-Modus: Block wird normal angezeigt, Überschrift „LK-Vertiefung“, zählt für den Fortschritt.

### 4.5 Aufgabenformate
- math-exercise: Zahlen (`_[…]`, numeric mit Toleranz bei Rundung), Terme (`equivalent`, `form: expanded/factored`),
  Lösungsmengen (`mode: set`), Vektoren (`vec[…]`), Ja/Nein bzw. Begriffe (`string_ci`), eigene Checker (`custom`).
- Abbildungen: JSXGraph (Extension ist im Paket) für Koordinatensysteme, Graphen, Geometrie – zunächst
  zur Veranschaulichung; bewertete Zeichenaufgaben (`response: jsxgraph:…`) erst später.
- Konstruktionen mit Zirkel/Lineal lassen sich nicht automatisch prüfen → stattdessen Rechen-, Begründungs-
  und Lückenaufgaben (z. B. „Welcher Kongruenzsatz?“), Konstruktion als Anleitung mit Beispielbild.
- Jede Lektion: kurze Erklärung (Merkkasten), 1 Beispiel, 3–6 Aufgaben steigend, je Aufgabe 1–2 Hinweise
  (`.hint`) + Lösung (`.solution`) wie bei Python Path.

### 4.6 KI
- `ai-feedback` wie bei Python/LaTeX: Modus api, Anthropic vorausgefüllt, `claude-haiku-5-5`, Schlüssel nur im Browser.
- Policy `mathe-schule` in `feedback.yml`: kein Chat, kurze Hinweise passend zur Klassenstufe, nie sofort die
  Lösung, Fachsprache des KLP, 3 Stufen (Frage → Idee → vollständiger Lösungsweg).
- Ähnliche Aufgaben: eingebaute math-exercise-Funktion (`ai-feedback: similar: true`, `generation-policy`)
  mit `#| harder:`/`#| simpler:`-Hinweisen an den Aufgaben, wo sinnvoll.

### 4.7 Qualitätssicherung
- `build_course.py`: eindeutige Labels, jede Lektion hat Aufgaben, Klassen-/Modul-Metadaten vollständig.
- math-exercise `tests:` bzw. Rendern prüft Musterantworten; CI rendert die ganze Seite.
- Headless-Test (wie `python/tools/headless-check.mjs`): Startseite → Auswahl → Weiterleitung, Aufgabe lösen → XP.
- Fachliche Durchsicht durch Noah je Klasse (Stichproben).

## 5. Umsetzungsreihenfolge

1. **Gerüst**: Repo, Extensions, `_quarto.yml`, Theme, Startseite mit Auswahl, alle 9 Klassen-Übersichten mit
   allen Themenfeldern (noch leere Module als „bald verfügbar“), build_course, lernpfad-Bereiche, GK/LK-Schalter,
   Workflow. → erster Push.
2. **Klasse 5** vollständig (Grundlagen + 9 Themenfelder).
3. **GK/LK-Mechanik** mit einem Beispielmodul in Klasse 12 testen (Optimierung).
4. Weitere Klassen in der Reihenfolge, die Noah festlegt (Vorschlag: 6, 7, 8, dann EF, Q1, Q2, dann 9, 10).
5. Danach: Feinschliff (Erfolge je Klasse, ähnliche Aufgaben, JSXGraph-Aufgaben).

## 6. Offene Fragen an Noah
- Reihenfolge der Klassen nach dem Gerüst?
- Sollen Grundlagen-Lektionen eigene Aufgaben haben oder auf die Lektionen der Vorjahre verlinken? (Plan: beides –
  kurze Wiederholungsaufgaben plus Link „ausführlich in Klasse 6 › Brüche“.)
- Sinussatz ist nicht im KLP (nur Kosinussatz) – weglassen oder als Zusatz?
- GitHub Pages im Repo einschalten: Settings → Pages → Source „GitHub Actions“ (muss Noah machen).

## 6a. Feedback-Runde 1 (Noah, 13.12.2026) – verbindlich

Reihenfolge: **erst Extension-Upgrades, dann Inhalte.** JSXGraph überall nutzen, wo es verdeutlicht.

**Oberfläche**
1. Startseite *sehr clean*: nur Titel + die zwei Ausklapp-Blöcke, alles darunter weg.
2. Navbar: „Klasse wechseln“ raus. Rechts neben der Suche ein **☰-Menü** mit: Klasse wechseln, Fortschritt,
   Testergebnisse, So funktioniert's, Einstellungen, Tastenkürzel.
3. **Tastatur**: Enter → nächste Seite (v. a. Modul-Übersichten); Tastenkürzel für vor/zurück,
   beim Hover über die Pfeile unten angezeigt.
4. **Zahnrad**: nur eins pro Seite, schönes Symbol (SVG), am besten ins ☰-Menü; die Zahnräder an jeder Aufgabe weg.
5. **LK-Pop-up**: immer die *ganze* Aufgabenstellung zeigen, nicht nur den geänderten Teil.

**Gamification**
6. **Deutlich mehr Erfolge**: pro Themenfeld einer für den Einstieg und einer für den Abschluss (automatisch erzeugt),
   dazu Erfolge für Testnoten.
7. **Beispieltests** (Klassenarbeit-Stil): große math-exercise-Blöcke ohne Feedback, ohne Hinweise/Lösungen;
   ein „Abgeben“-Knopf, gesichert durch zwei Rückfragen mit wechselnder Knopf-Reihenfolge (nicht versehentlich
   klickbar); danach gesperrt, Note + Auswertung, Ergebnis gespeichert (Übersicht im ☰-Menü).
8. **Eingangstest pro Schuljahr**: gleiche Mechanik, jede Aufgabe einem Themenfeld der Vorjahre zugeordnet →
   Empfehlung „Wiederhole …“ mit Links.
9. Nebenidee: kleiner **Helfer-Avatar** mit Sprechblasen (v. a. Klasse 5–7).

**Funktionsplotter** (eigener Baustein, auf `jsxgraphcore.js`)
10. Graph + **ein-/ausklappbare Seitenleiste** mit den Funktionsgleichungen.
    - Jede Gleichung antippen → bearbeiten; ausklappbar: **Parameter-Regler** (z. B. m, b bei `m·x + b`).
    - Ausklappbar: **Funktionswerte durchgehen** – x-Regler, Punkt (x | f(x)) leuchtet am Graphen,
      gestrichelte Linien zu beiden Achsen; zusätzlich Klick auf den Graphen setzt x.
    - **Vergrößerbar** (Vollbild) wie die anderen Extension-Fenster, PC und Handy.
    - **Skizzen-Modus**: Graph grob einzeichnen → Funktionsart erkennen, Koeffizienten runden, einrasten.
    - später als Aufgabentyp (automatisch geprüft).

**Inhalte (danach)**
11. Mehr Aufgaben je Lektion (Ziel 6–8, gestuft), weniger trocken: Bilder/Grafiken, Alltagskontexte,
    JSXGraph wo sinnvoll.

**Bücher**: Schulbücher/Lizenz-E-Books nicht hochladen (Lizenz erlaubt i. d. R. kein KI-/TDM-Auswerten).
Grundlage bleiben KLP, QUA-LiS, KMK-Bildungsstandards + Noahs eigene Einschätzung.

## 6b. Auftrag 13.12.2026 abends (Noah)

Notenschlüssel bestätigt. „Überarbeite alles und füge überall schon etwas ein“; ab 14.12. sucht Noah Bücher zum Ausbau.

- **Phase A – Klasse 5 überarbeiten:** je Lektion 6–8 Aufgaben (leicht → schwer, Alltagskontexte),
  Grafiken/JSXGraph wo es hilft; Test für jedes Themenfeld.
- **Phase B – überall etwas:** jedes leere Themenfeld (Kl. 6–13) bekommt mindestens die erste Lektion aus §3
  (Merke, Beispiel, 4–6 Aufgaben mit Hinweis/Lösung); Funktionen-Themen mit Funktionsplotter;
  Q-Phase mit `.lk-blick` wo sinnvoll. Reihenfolge Klasse 6 → 13, ein Commit je Klasse.

## 6c. Anschauung ausbauen (Auftrag 14.12.2026)

Muster: Abschnitt `## Im Bild` vor dem Merke-Kasten – kurzer Einstiegstext, dann
`::::: {.panel-tabset}` mit je einem Reiter pro Begriff; im Reiter
`:::: {.bild-erklaerung}` = farbiges SVG links, `::: {.be-text}` mit
„Erkennungszeichen“/Begründung rechts (auf dem Handy untereinander). CSS in
`theme/custom.scss`.

**Beispiele (Wunsch Noah 14.12.):** In jedem Reiter liegen **3 Beispiele** mit konkreten
Zahlen (`.ib-beispiele > .ib-bsp`, je SVG + `.bsp-cap`), durch die man mit ‹ › blättert.
„✨ Neues Beispiel (KI)“ fragt über die vorhandene KI-Anbindung (eigener Schlüssel im
Zahnrad) ein weiteres Text-Beispiel ab und hängt es als Nr. 4, 5 … an (Hinweis „bitte
selbst nachrechnen“). Skript: `_extensions/lernbausteine/imbild.js` (+ `imbild.css`). Generatoren:
`scripts/im_bild_a.py`, `scripts/im_bild_b.py` (+ `scripts/svgkit.py`); neue Lektionen
nach demselben Muster, immer 3 Beispiele. SVGs werden mit einem Python-Helfer (Winkelbögen, Rechte-
Winkel-Zeichen, Gleich-lang-Striche, Parallel-Pfeile) berechnet, nicht von Hand.

**Erledigt (14.12.):** K5 parallel/senkrecht, K5 besondere Vierecke (+ Haus der
Vierecke), K6 Winkelarten + Messen, K6 negative Zahlen, K6 Kürzen/Erweitern,
K7 Winkel an Geraden (Neben-/Scheitel-/Stufen-/Wechselwinkel, Winkelsumme),
K8 Flächen herleiten, K9 Pythagoras (Quadrate), K9 Kreis (Umfang abrollen,
Fläche umlegen), K9 Strahlensätze, K10 Sinus/Kosinus/Tangens (Sicht von α/β).

**Noch offen – Vorschläge nach Nutzen sortiert:**
1. K7 Gleichungen umformen → **Waage** (beide Seiten gleich behandeln).
2. K5 Körperformen → Reiter Würfel/Quader/Prisma/Zylinder/Pyramide/Kegel/Kugel mit Schrägbild, Ecken/Kanten/Flächen.
3. K6 Abbildungen → Reiter Verschiebung/Achsenspiegelung/Punktspiegelung/Drehung im Gitter.
4. K12 Integral → Rechtecksumme, Flächenbilanz (Flächen unter der x-Achse zählen negativ).
5. K11/K12 Vektoren, Geraden, Ebenen, Abstände → Schrägbilder im 3D-Koordinatensystem (Stütz-/Richtungsvektor, Lotfußpunkt).
6. K13 Binomial-/Sigma-Regeln → Histogramme mit markiertem Intervall.
7. K7 Terme → Algebra-Kacheln; K7 rationale Zahlen → Pfeile auf der Zahlengeraden.
8. K5/K6 Einheiten → Umrechnungstreppe; 1 cm² = 100 mm² als Gitter; 1 dm³ = 1000 cm³ als Würfel.
9. K5 Brüche/K6 gleichnamig addieren/Bruch mal Zahl → Streifen- und Kreisbilder.
10. K6 Teiler → Rechteck-Anordnungen von Plättchen; K6 Zahlenfolgen → Plättchenmuster.
11. K7 Prozente → 100-%-Streifen (Grundwert/Prozentwert/Prozentsatz); K8 Zinsen → Zinseszins-Säulen.
12. K9 Prisma/Zylinder, K10 Kegel/Kugel → Schrägbild + Netz; K10 Sinus-/Kosinussatz → allgemeines Dreieck mit Bezeichnungen.
13. K10 Vierfeldertafel ↔ Baumdiagramm nebeneinander; K7 Laplace → Glücksrad/Würfel.
14. K11 Extrempunkte → Vorzeichenwechsel von f′ mit Graph darunter; K13 Produkt-/Kettenregel → „innere/äußere Funktion“ farbig.

## 6d. Recherche 14.12.2026: Lernbegleitung und Altklausuren (Vorschlag, noch nicht entschieden)

**Altklausuren:** ZP10 gibt es am G9-Gymnasium seit 2024 (Mathe: Teil 1 ohne, Teil 2 mit
Hilfsmitteln). Original-Prüfungen ZP10 und Abitur (je 2024–2026) liegen nur im Schul-Login
der Standardsicherung; dort steht ausdrücklich, dass eine weitergehende Veröffentlichung,
z. B. auf einer Homepage, nicht zulässig ist → **nicht übernehmen**. Öffentlich: ZP10-GYM
Aufgabenbeispiele Teil 1 + Beispiel-Prüfungsteil mit Lehrerunterlagen, Formelsammlung,
Vorgaben 2027/2028; Abitur: Beispielaufgaben ab 2026 (GK/LK, CAS/WTR), Vorgaben 2027–2029,
Operatoren, Formelsammlung; IQB-Aufgabenpool-Beispiele (Lizenz unklar). Plan: auf diese
**verlinken** und **eigene Probeprüfungen im Stil** von ZP10/Abitur schreiben (interaktiv).
**Umgesetzt 14.12.:** `klasse-10/09-zp10` (Infos, Links, Probe Teil 1 + Teil 2) und `klasse-13/09-abitur`
(Aufbau ab 2026 laut organisatorischen Vorgaben, Schwerpunkte 2027, Operatoren, Links, Probe GK Teil A + Teil B WTR).
Alle Aufgaben selbst geschrieben, keine Originale. Zeitlimit (`zeit:` im Front-Matter) eingebaut. Offen: weitere Varianten, LK-Probeklausur.

**Lernbegleitung (Ideen, ohne Server/Konten, alles im Browser):** Wiederholungs-Modus
(verteiltes Üben), Diagnose → Förderempfehlung nach Tests (`thema`), „Ich kann …“-
Selbsteinschätzung mit Abgleich, Lösungsbeispiele mit Ausblenden, Fehler-Rückmeldungen,
Ziele/Kurzreflexion, Klassenarbeits-Check, Fortschrittsbericht zum Exportieren.

## 6e. Ideen für eigene Extensions (Vorschlag 14.12., noch nicht entschieden)

1. `geobrett` – interaktive Geometrie (JSXGraph): Punkte ziehen, Winkel/Längen live, Konstruktionsaufgaben mit Prüfung (K5–K9).
2. `zufallslabor` – Würfel/Münze/Urne simulieren, Häufigkeiten → Wahrscheinlichkeit, Galtonbrett, Binomial-Histogramm (K5–K13).
3. `raum3d` – drehbare 3D-Ansicht für Punkte, Geraden, Ebenen, Körper (K11–K13, Klasse-5-Körper).
4. `schrittweise` – Lösungsbeispiele Schritt für Schritt aufdecken, dann mit Lücken (fächerübergreifend).
5. `hilfsmittel` – Taschenrechner- und Formelsammlungs-Panel, in Tests per `hilfsmittel: keine` gesperrt.
6. `begriffe` – Glossar mit Tooltips und Begriffsseite (fächerübergreifend).
**Entscheidung 14.12.:** zwei Pakete statt sechs. `lernbausteine` (fachunabhängig): schrittweise ✅, Nachschlage-Leiste ✅ (`nachschlagen.qmd`, Begriffe per `[…]{.begriff}`)
(erste Beispiele K7 Gleichungen, K9 pq-Formel, K11 Extrempunkte), Nachschlage-Leiste (Formelsammlung/Spickzettel
+ Glossar, in Tests sperrbar), „Im Bild“ umgezogen ✅. „Vorgemacht“ inzwischen in K6 Brüche, K7 Gleichungen + Prozente, K8 LGS, K9 pq, K10 Wachstum, K11 Extrempunkte, K12 Integral, K13 Produkt/Kette. Geometrie-Bausteine eigenständig – Hauptsache ansprechend für SuS.
Keine eigene Extension: „Heute wiederholen“ und Lernbericht gehören in `lernpfad`; Rückmeldung zu typischen
Fehlern gehört in `math-exercise` (CTM-Repo, dort vorschlagen).

## 6f. Aufgabenumfang und Zufallsaufgaben (Auftrag 17.12.2026, Noah) – verbindlich

**Umfang wie im Schulbuch.** 4–7 Aufgaben je Lektion reichen nicht: Ein Schulbuch hat Dutzende Aufgaben
**pro Teilbereich** eines Themas. Die Themen werden deshalb **nach dem fachdidaktischen Lernschema des
Themas** feiner gegliedert, z. B. Bruchaddition: gleichnamig → ungleichnamig mit Vielfachem als Nenner →
beliebig ungleichnamig → gemischte Zahlen → Sachaufgaben. Jeder Teilbereich bekommt eigene Übung
(eigene Lektion oder eigener Abschnitt), nicht eine Aufgabe pro Teilbereich.

**Zufallsaufgaben so oft wie sinnvoll** (Bedingungen: lösbar, altersgerechte Zahlen, „schöne“ Ergebnisse).
Lernende bekommen mit „Neue Zahlen“ eine andere Variante.

**Entscheidungen:**
1. ~~Eingebaute Engine `#| variables:`~~ verworfen (17.12.): unter Windows ~2 min Renderzeit pro Aufgabe
   (frischer Python-Prozess je Variante). Stattdessen eigener Baustein `_extensions/zufall`: Pool wird beim
   Rendern aus einer Regel erzeugt, alle Varianten werden headless geprüft (`tools/zufall-pruefen.js`).
2. Jeder Teilbereich: **Musterlösung mit Erklärung + mindestens 5 Aufgaben** unterschiedlicher Schwierigkeit
   (★/★★/★★★, möglichst als Zufallsaufgaben), zusätzlich `#| simpler:`/`#| harder:` für die KI-Funktion.
3. Node.js auf dem neuen Rechner installieren (für die Headless-Prüfungen).
4. Ausbau-Reihenfolge: **von vorne nach hinten** (Klasse 5 → 13).

**Vorgehen:** Schritt für Schritt – erst Technik-Pilot (eine Lektion K5 umbauen, prüfen, Noah zeigen),
dann Muster in CLAUDE.md festschreiben, dann klassenweise ausbauen (ein Commit je Klasse bzw. Themenfeld).

**Offen/Auffällig:** Das ↻-Symbol (neue Zahlen) sieht komisch aus → überarbeiten.

## 7. Stand der Umsetzung
- [x] Planung geschrieben (13.12.2026)
- [x] Gerüst (Startseite mit Klassenwahl, 9 Klassen, 79 Module, Seitenleisten, Workflow) – headless getestet
- [x] GK/LK-Mechanik – Beispiel `klasse-12/01-optimierung` (GK-Lektion mit `.lk-blick`, LK-Lektion), headless getestet
- [x] Klasse 5 vollständig: Grundlagen + 9 Themenfelder, 32 Lektionen, 118 Aufgaben; alle Lösungen mit
      `tools/loesungen-pruefen.js` headless geprüft
- [x] Eingabehilfen: Dezimalkomma (`3,5`), Tausenderpunkte (`30.000`); bei Zahl-Antworten werden Rechnungen
      wie `17+56+83` abgelehnt (Hinweis „Gib das Ergebnis als Zahl ein“)
- [ ] Klasse 6
- [ ] Klasse 7–10
- [ ] Klasse 11 (EF)
- [ ] Klasse 12/13 GK + LK (bisher nur `klasse-12/01-optimierung`)
- [x] Feedback-Runde 1, Punkte 1–8: Startseite, ☰-Menü, Tastatur, ein Zahnrad, LK-Pop-up vollständig,
      Erfolge je Themenfeld/Inhaltsfeld/Note, Tests mit Note + Eingangstest mit Tipps (Beispiele in Klasse 5)
- [x] Funktionsplotter (§6a/10): Seitenleiste, Gleichung antippen, Parameter-Regler (Normal-/Scheitelpunktform),
      Werte durchgehen + Wertetabelle, Skizzieren mit Erkennung (linear/quadratisch/exponentiell), Vollbild,
      Handy-Layout; frei nutzbar unter ☰ → Funktionsplotter
- [ ] Plotter als Aufgabentyp („Zeichne …“ automatisch geprüft)
- [ ] Feedback-Runde 1, Rest: 9 Avatar · 11 mehr Aufgaben je Lektion
- [x] Phase A: Klasse 5 – 6–7 Aufgaben je Lektion (inkl. Sachaufgabe + ⭐ Knobelaufgabe), Plotter im Dreisatz,
      Test für jedes Themenfeld; alles headless geprüft (`tools/loesungen-pruefen.js`, `tools/test-pruefen.js`)
- [x] Phase B: erste Lektion in jedem leeren Themenfeld Kl. 6–13 (Merke, Beispiel, 4–5 Aufgaben inkl. ⭐;
      Plotter bei Funktionsthemen, LK-Blick mit voller Aufgabe in den GK-Modulen von Kl. 12/13) – 557 Aufgaben, alle headless geprüft
- [ ] Ausbau Kl. 6–13: weitere Lektionen je Themenfeld und Tests (Grundlage: Bücher, die der User heraussucht)
- [ ] Eingangstests für Klasse 6–13
- [ ] Ähnliche Aufgaben (`ai-feedback: similar`)
- [x] Baustein `zufall` (17.12.): Zufallsaufgaben als Pool beim Rendern, Lösung je Variante, `tools/zufall-pruefen.js`
- [ ] Ausbau nach §6f (Lernschema, Musterlösung + ≥ 5 Aufgaben je Teilbereich), Klasse 5 → 13:
  - [x] K5 Rechnen: schriftlich multiplizieren (4 Teilbereiche, 21 Aufg.) und dividieren (5 Teilbereiche, 26 Aufg.),
        1 352 Varianten headless geprüft
  - [x] K5 Grundlagen (Kopfrechnen 20, Schriftlich 25, Formen 20, Größen/Daten 25 Aufg.; 2 043 Varianten headless geprüft, Eingangstest 100 %)
  - [ ] K5 übrige Lektionen (Daten, Natürliche Zahlen, Größen, Rechengesetze, Terme, Geometrie, Flächen, Dreisatz, Brüche, Körper)
