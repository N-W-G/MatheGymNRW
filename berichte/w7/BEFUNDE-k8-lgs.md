# Befunde K8 Lineare Gleichungssysteme (k8-lgs), Commit 94d323a

Stichprobe: alle fünf Dateien gelesen, jede Zufallsregel auf Grenzfälle gerechnet (Musterlösungen von Hand
nachgerechnet, alle stimmen), SVG-Gitter von gr-7, gr-8 und test-2 aus den Pixelkoordinaten zurückgerechnet,
`native-pruefen.py` auf `_site/klasse-8/04-lgs`: 5 Seiten, 64 Aufgaben, 1409 Varianten, 0 Fehler.

## A (falsch / unlösbar / Lösung verraten)

1. 00-grafisch.qmd:k8-lgs-gr-7 – Die Lösung steht schon im Fließtext über dem ersten Plotter: „Die beiden Geraden
   schneiden sich in (3 | 2) … y = 2x − 4, y = −x + 5“. Das SVG von Aufgabe 7 zeigt genau diese beiden Geraden
   (nachgerechnet: g: y = 2x − 4, h: y = −x + 5, Schnittpunkt (3 | 2)); Abtippen genügt. – Einleitungsbeispiel auf ein anderes Paar umstellen (z. B. y = x − 1 und y = −x + 7, Schnittpunkt (4 | 3)) oder den
   Ergebnissatz streichen; alternativ Aufgabe 7 auf andere Geraden umstellen.

## B (didaktisch / Sterne / Darstellung)

1. 00-grafisch.qmd (gr-7, gr-8) und 04-test.qmd:test-2 – Im SVG steht an allen Achsenbeschriftungen `text−anchor`
   mit Unicode-Minus (U+2212) statt Bindestrich (39 Stellen in 00-grafisch, 18 im Test). Das Attribut wird ignoriert:
   y-Zahlen starten bei x = 25 und ragen ins Gitter, x-Zahlen sind nicht mittig unter den Linien. – Im Generator
   `text-anchor` mit normalem Bindestrich schreiben und die drei SVGs neu erzeugen.
2. 00-grafisch.qmd:k8-lgs-gr-11 (★★★) – Antwort ist nur 0 oder 1, und der Text verrät das („hier kommt nur 0 oder 1
   vor“): 50 % Raten, und die Aufgabe ist nicht schwerer als Aufgabe 10. – Auf ★★ senken oder ein dritter Fall
   (gleiche Gerade, „unendlich“ als Antwort, z. B. mode string oder 99) ergänzen; dann ist Aufgabe 13 nicht mehr die
   einzige mit „unendlich viele“.
3. Sterne: gr-5 (★★★: nur Punkt einsetzen, c = a·px + py) wirkt wie ★★, leichter als gr-4; 02-additionsverfahren
   ad-10 (★★★) rechnet wie ad-9 (★★) nur mit einem Minuszeichen bei y, Vorschlag ★★; ad-16 (★) „beide Gleichungen
   vervielfachen“ ist inhaltlich ★★ (Vorgemacht deckt es aber ab, daher vertretbar). – Sterne angleichen.
4. 01-gleichsetzen-einsetzen.qmd:k8-lgs-ei-5 (Text „Vorsicht bei den Vorzeichen: Das Minus in II gilt für die ganze
   Klammer“) – In II steht „− q·y“ außerhalb der Klammer; die Falle ist p·(d − c·y), also der Faktor vor der Klammer
   und das Minus in der Klammer. Der Satz ist so falsch. – Ersetzen durch „Der Faktor vor x gilt für beide Glieder
   der Klammer, achte auf das Minus darin.“
5. 00-grafisch.qmd:gr-9 und gr-12 (Plotter mit Beispielgeraden) – Verraten die Lösung **nicht**: gr-9 zeigt y = x und
   y = −x + 4 (Schnitt (2 | 2)); die Pool-Bedingungen (b1 ≠ 0, m1 ≠ m2 …) erlauben den Treffer praktisch nur, wenn
   die Aufgabe zufällig genau y = −x + 4 und x0 = 2 würfelt (unter 1 %). gr-12 zeigt y = x und y = 2x + 3 (Schnitt
   bei x = −3, außerhalb des Bereichs 0..12); Tarif B kann zufällig y = 2x + 3 sein (p1=1, dd=1, g2=3), dann ist eine
   der beiden Geraden vorgezeichnet, die Lösung bleibt verborgen. Aber: Die Aufgabentexte sagen nicht, dass die
   Beispielgeraden ersetzt werden müssen; Schüler halten sie leicht für „ihre“ Geraden. – Zusatz in 9 und 12:
   „Die Geraden im Plotter sind nur Beispiele, ersetze sie durch deine.“ Aufgabe 10 und 11 haben gar keinen Plotter
   (Text „zeichne“ verweist auf den von 9) und die Gerade I bei 10 kann bei s = 11 außerhalb des Bereichs −10..10
   starten; besser eigener Plotter vor 10 (Bereich −10, 12, −10, 12).

## C (Kleinigkeiten, höchstens 5)

1. Abtipp-Fallen: keine offen. Alle Antwortzahlen kommen in den Texten nicht direkt vor (geprüft gr-1…13, gs-1…13,
   ad-1…19, pk-1…2, sa-4…9, Test). Nur gr-4 und test-1 fragen nicht nach dem Schluss „Lösung ja/nein“, nur nach <, =, >.
2. 00-grafisch.qmd Vorgemacht Abschnitt 2 hat Schnittpunkt (2 | 3), test-2 ebenfalls (2 | 3) (andere Geraden);
   test-1/test-7 (Freibad) wiederholt Kontext von ad-15. – test-2 auf (2 | 4) o. ä. ändern.
3. 03-sachaufgaben.qmd:sa-4 („Beute-Kisten“, Handyspiel) und 01-…:gs-7 (🎮 XP): zweimal Spielkontext; Lootbox-Kauf
   ist für Klasse 8 ein heikler Kontext. – sa-4 auf z. B. Kopfhörer/Hülle oder Pizza/Eis umstellen.
4. Kleine Textmakel: gs-6-Hinweis „in der keine Unbekannte außer y fehlt“ ist unverständlich; ad-6-Lösung nennt
   $x$, $y$ ohne Definition; Zufallsterme geben bei b2 = 0 / r1 = 0 „y = 2x + 0“ bzw. „x = 0 − 2y“ aus (gr-11, ei-4).
5. Labelnamen uneinheitlich (`gl-1`, `gs-2`, `gl-3`, `ei-2`, `gl-4`, `gl-5`); funktioniert, nur unübersichtlich.

## Gesamturteil

Mathematisch sauber: alle geprüften Musterlösungen und Zufallsregeln stimmen, die Bedingungen schließen Parallelen,
Nullkoeffizienten und unlösbare Fälle zuverlässig aus, die Gitter von gr-7, gr-8 und test-2 passen zu den Lösungen.
Der Test (19 P., 45 min) deckt alle vier Teilbereiche ab. Ernst ist nur, dass die Lösung von Aufgabe 7 im Einleitungs-
text steht; dazu kommen die kaputten SVG-Attribute (Beschriftung sitzt schief) und ein paar Sterne, die nicht ganz
passen. Nach diesen Korrekturen freigabefähig.

## Nachbesserung
Erledigt: A1, B1-B5. Offen: C-Punkte (nicht bearbeitet), ad-16 Sterne unveraendert.
