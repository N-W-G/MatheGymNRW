# Befunde K6 07 Multiplizieren und Dividieren (Stichprobe)

Geprüft: 03-durch-brueche-teilen, 05-dezimalzahlen-dividieren (Risiko-Hinweise des Autors), 06-sachaufgaben-paeckchen,
04 (Fehler-finden-Aufgaben, Kontexte), 07-test komplett nachgerechnet (alle 11 Aufgaben stimmen, 40 P. / 45 min plausibel).
gem-3, ddz-6, bb-6 (nicht in dieser Stichprobe, ggf. nicht vorhanden), Dezimal-Antworten: gem-3 korrekt (Viertel/Halbe -> exakte Dezimalzahl); ddz-6 korrekt, Toleranz 0,01 sinnvoll.

## A

- 03-durch-brueche-teilen.qmd:k6-mult-dk-4 – `mode: exact` + Zufall erzeugt in 35 von 280 Kombinationen ein **ganzzahliges** Ergebnis
  (z. B. 9/10 : 9/10, 3/4 : 1/8 = 6). Musterantwort lautet dann `_[1/1]` bzw. `_[6/1]`, Lösungsweg endet auf „= 6/1“.
  Das ist für Kinder irreführend, und ob `exact` die Eingabe „6“ akzeptiert, ist unsicher – Vorschlag: Bedingung `n*b//g > 1`
  ergänzen (wie bei gsach-1), dann bleibt immer ein echter Bruch/Bruchantwort.

## B

- 03:dz-1 – Der gegebene Bruch ist in 8 von 41 Varianten nicht gekürzt (z. B. 4/10 : 4, 4/12 : 4); §5b verlangt gekürzte Angaben –
  `bedingung: ggT(a, n) == 1` statt `ggT(c, n) == 1` (folgt dann daraus).
- 03:dz-3 – `mode: exact` mit „Kürze vollständig“, aber der Lösungsweg zeigt nur `a/(n*k)` ungekürzt (z. B. 3/18), Musterantwort 1/6. Kürzschritt
  (`= a//g / (n*k//g)`) in `#| loesung` ergänzen.
- 03:dz-4 („Zuerst kürzen oder zuletzt?“) – Die Vorgemacht-Rechnung in Abschnitt 1 zeigt Kürzen nicht; die Aufgabe setzt es voraus. Ein Kürz-Schritt
  im Vorgemacht (z. B. 6/8 : 3 oder 4/9 : 6) oder Verweis auf Merke ergänzen; Titel erklärt die Frage nicht.
- 03:dz-5 – Gegebener Bruch a/n kann ungekürzt sein (z. B. 2/4 : _ = 2/8); mit `ggT(a, n) == 1` eingrenzen.
- 06:gsach-2 – Aufgabe ist **wortgleich das Vorgemacht-Beispiel** (3/4 kg Teig, 6 Muffins, 1/8 kg). Kontext/Zahlen ändern (z. B. 4/5 kg Teig, 8 Muffins) – die Aufgabe ist sonst nur Abschreiben.
- 06:gsach-1 – Achtelstunden (7/8 h = 52,5 min Radfahrt täglich ins Schwimmbad) unrealistisch (§5b: Halbe/Drittel/Viertel/Sechstel). `n = {2, 3, 4, 6}`, evtl. a/n ≤ 3/4.
- 05-dezimalzahlen-dividieren.qmd:ddz-6 – 3 Kinder teilen bis 50 € „Eisgeld“ (16,67 € pro Kind) unrealistisch. T = 5..20 oder „Taschengeld-Sammlung/Ausflugskasse“.
- 05:ddd-4 – Leiste bis 12 m (b=8, q=15) mit Stücken von 0,2–0,8 m im Werkunterricht unrealistisch. q auf 4..9 begrenzen (Leiste ≤ ca. 4 m).
- 05:ddd-6 – ★★★ ist kaum schwerer als ddd-3 (nur Rest = halber Teiler). Entweder ★★ oder echter ★★★-Typ (z. B. Ergebnis mit zweiter Nachkommastelle erklären / Umkehraufgabe).
- 04-dezimalzahlen-multiplizieren.qmd:dmd-6 („Drei Faktoren“) – ★★★ eher ★★ (dieselbe Technik, nur ein Faktor mehr); optional herabstufen.
- 07-test.qmd:Aufgabe 8 – Zweite Frage mehrdeutig: „trinkt später 2/3 des Safts“ – 2/3 von den ganzen 3/4 L (Musterlösung 1/2) oder von dem, was nach dem Einfüllen übrig ist? Eindeutig formulieren („2/3 dieser 3/4 Liter“).

## C

- 05:ddz-1 – Wegen `a = k*q` kann der Dividend ganzzahlig sein (6 : 5, 8 : 5); gewollt wäre ein Komma. Bedingung `a % 10 != 0` ergänzen. Ähnlich ddz-5 (z. B. 4,2 statt 4,20 angezeigt, harmlos).
- 05:ddz-2 / Merke – Merke nennt „durch 10, 100, 1000“, geübt werden nur 10 und 100; 1000 ergänzen.
- 05:ddd-1 / 03:dk-2 / 03-Intro – Gläser-/Saftkontext kommt in 03 (Intro, Vorgemacht, dk-2) und Test 8 mehrfach vor; dk-2 auf anderen Kontext (z. B. Bänder/Schnüre sind schon dk-5 – Tintenpatronen? Blumentöpfe/Gießkanne) umstellen.
- 06:gsach-7 – 1,25 € für eine Packung Buntstifte unrealistisch (2026 eher 3,50–5 €); Rückgeld = Einzelpreis (1,25) ist Zufallstreffer, der verwirren kann. Z. B. 3 Hefte zu 1,45 €, Rückgeld von 5 €.
- 06:pack-4 – ★ passt kaum (Ergebnisse bis 0,00999, 8 Felder); ★★ erwägen.
- 07-test:Aufgabe 10 – „entscheide selbst“ im Titel, aber Teilfragen (Fläche, Dünger) geben die Schritte vor. Titel „Schulgarten“ genügt; Kontext Beet auch in 04:dmd-4.

## Gesamturteil

Inhaltlich sehr sauber: alle Musterlösungen, der Test (inkl. Punkte/Zeit) und die geprüften Zufallsregeln stimmen, Hinweise und Kontexte sind altersgerecht,
Rechenarten sind je Teilbereich getrennt. Der einzige echte Mangel ist die ganzzahlige Antwort-Randfälle-Lücke in dk-4 (A); dazu kommen
Realismus-Feinheiten und ein Beispiel, das als Aufgabe wiederholt wird (gsach-2). Nach Abarbeitung der B-Liste ist das Themenfeld freigabefähig.
Nicht geprüft: Lektionen 01/02 außer gem-3, `bb-6` (in den vorliegenden Dateien nicht gefunden), Browserdarstellung der Zufallsvarianten.
