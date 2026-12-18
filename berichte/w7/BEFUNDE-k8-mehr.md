# Befunde Klasse 8 – Mehrstufige Zufallsexperimente (k8-mehr, Commit 4ce228b)

Stichprobe: 02 Ohne Zurücklegen, 03 Summenregel/Gegenereignis, 04 Simulation (Auszählungen nachgezählt), 05 Test.
Technik: `native-pruefen` auf `_site/klasse-8/01-mehrstufig`: 5 Seiten, 62 Aufgaben, 303 Varianten, 0 Fehler.
Labels kursweit eindeutig (keine Doppelten). Alle Bruch-/Dezimalwerte in 02/03/05 nachgerechnet und richtig.
Prozentzeichen: Der Checker akzeptiert „81 %“ für 0.81 und „42 %“ für 42 (checks.py), der Test-Hinweis stimmt also.

## A – falsch

- 05-test.qmd:k8-mehr-test-7 a) – Die Zeile hat 10 Ziffernpaare = **20 Ziffern**, nicht 10. Die Ziffern 0–3 kommen **10-mal** vor
  (12, 07, 31, 20, 93, 03 → 2+1+2+2+1+2), erwartet ist 4, und die Lösung „40 % von 10 sind 4“ passt nicht zur Zeile.
  Vorschlag: Frage „Wie viele der 20 Ziffern stehen für Treffer?“ mit Antwort 10, Lösung „10 von 20 Ziffern (0–3 kommen in
  12, 07, 31, 20, 93, 03 vor)“ – oder a) umformulieren zu „In wie vielen Durchgängen ist der 1. Wurf ein Treffer?“
  (12, 07, 31, 20, 03 = 5). b) = 4 und c) = 2/5 stimmen.

## B – didaktisch / Lehrplan / Rechenart

- 02-ohne-zuruecklegen.qmd:k8-mehr-ohne-7 – Würfel dreimal, „größer als k“: unabhängige Würfe, nichts mit „ohne Zurücklegen“
  (Rechenart/Thema gemischt, in einer Lektion zum Ziehen ohne Zurücklegen). Vorschlag: Aufgabe nach 01-baumdiagramme
  verschieben oder durch eine Aufgabe „3 Züge ohne Zurücklegen“ ersetzen.
- 02-ohne-zuruecklegen.qmd:k8-mehr-ohne-10 – Freiwurf „höchstens dreimal, Abbruch beim ersten Treffer“: unabhängige Versuche
  und verkürzter Baum, kein Ziehen ohne Zurücklegen; als ★★★ hier fehl am Platz. Vorschlag: eigener kleiner Abschnitt
  „Bäume mit Abbruch“ (kurz vorgemacht) oder in die Summenregel-Lektion verschieben.
- 02-ohne-zuruecklegen.qmd:k8-mehr-ohne-11 – Text sagt „Als Bruch oder Dezimalzahl“, aber 91/228 = 0,3991… ist als Dezimalzahl nicht
  exakt eintippbar; 0.399 wird im Standardmodus vermutlich als falsch gewertet (Abtipp-Falle). Vorschlag: Hinweis streichen und
  „Gib den Bruch an“ schreiben, oder `#| mode: numeric` + `#| tolerance: 0.001`.
- 03-summenregel.qmd:k8-mehr-sum-11 (★★★) – dieselbe Aufgabe wie sum-8 (Gegenereignis, mit größeren Zahlen), keine neue Denkstufe.
  Vorschlag: ★★ setzen oder ★★★ als Umkehrung („Wie oft muss man würfeln, damit …?“ – steht schon in sum-12 b) oder
  Fehler-finden-Aufgabe.
- 03-summenregel.qmd:k8-mehr-sum-12 – Teil b) („mindestens 4“) wird mit `tolerance: 0.6` geprüft, d. h. auch 3.5–4.5 gelten; a) hat
  die Toleranz dagegen nötig (Wert 42,13). Vorschlag: b) in eigene Aufgabe/Zahl ohne Toleranz (`mode: exact` oder getrennt),
  oder Toleranz 0.5 für a) und b) separat.

## C – Kleinigkeiten

- 03-summenregel.qmd:k8-mehr-sum-6 (Hinweis) – „Aufgabe 5 der vorigen Seite“ passt nicht zur Seite 02; vermutlich ist die Baum-Lektion
  (01) gemeint. Besser: „Aufgabe zum Münzbaum in der ersten Lektion“ bzw. den Verweis streichen.
- 03-summenregel.qmd:k8-mehr-mix-1 / mix-6 – Eingabeformat (Dezimalzahl, Prozent erlaubt) bei den Sachaufgaben nicht genannt; ein
  Satz „(als Dezimalzahl oder Bruch)“ genügt.
- Label-Namen uneinheitlich: in 03 stecken `k8-mehr-baum-1/-4/-5` (Lektion „sum“/„mix“), in 02 `k8-mehr-baum-3`. Eindeutig, aber bei
  späteren Greps verwirrend; optional umbenennen.
- 02 – drei Urnen-Aufgaben direkt nacheinander (ohne-2, -3, -9) mit fast gleicher Textform; Kontext (Socken, Tombola, Klassensprecher)
  zum Glück wechselnd. Optional: ohne-3 als Kontextaufgabe.

## Gesamturteil

Inhaltlich sauber: Alle Baum-/Pfadwerte, Summenregel- und Gegenereignisaufgaben, Zufallsregeln (Bedingungen, ggT-Kürzung,
Ganzzahligkeit) und die Simulationsauszählungen in 04 stimmen. Zufallsbereiche liefern realistische Größen. Einziger harter Fehler
ist die Ziffernzählung in Testaufgabe 7a. Sonst vor allem Themenmischung in Lektion 02 (unabhängige Würfe/Abbruchbaum) und zwei
Stellen mit unpassender Toleranz/Eingabehinweis. Test deckt alle fünf Lektionen ab, 19 P. in 45 min plausibel.

## Nachbesserung
Erledigt: A (test-7 a: 20 Ziffern, Antwort 10), B (ohne-7 ersetzt durch Ziehen ohne Zurücklegen, ohne-10 auf ★★ mit Zusatz-Hinweis, ohne-11 Hinweis „Bruch“, sum-11 auf ★★, sum-12 ohne Toleranz).
Offen: alle C-Punkte.
