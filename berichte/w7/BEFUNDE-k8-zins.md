# Befunde Klasse 8 Zinsrechnung (k8-zins), Stichprobe

Geprüft: 01-zinsrechnung (alle), 03-laufzeit (alle), 02-zinseszins (überflogen, Rechnung stichprobenartig), 04-test (alle nachgerechnet).
`quarto render` ok; `native-pruefen.py` (ohne Argument): 4 Seiten, 65 Aufgaben, 0 Fehler. Mit Ordnerargument fand es 0 Seiten.
Nachgerechnet und in Ordnung: Test komplett (90/48/36, 31,50/12, 3,5 %/3200, 3248, 1687,30, 2015,87, 7 Jahre, 5 %/2564,41), k8-zins-40 Verdopplungszeiten (3 %:24, 4 %:18, 5 %:15, 6 %:12, 8 %:10, 10 %:8, 12 %:7; jeweils n-1 knapp unter 2, auch 1,08^9 = 1,999), 30/360-Logik in k8-zins-14/16/17/18/20, Knobel k8-zins-22 (4000 €) und k8-zins-56.

## A (falsch / unlösbar / irreführend)

- 03-laufzeit.qmd:k8-zins-55 (Kapital aus Zinsen für Monate) – Bei K = 4000 und p·t nicht durch 3 teilbar (12 von 100 Varianten, z. B. 4000 €, 2 %, 2 Monate: Z = 13,33 €) ist die angezeigte Zinssumme gerundet. Wer korrekt zurückrechnet, erhält 3999 (bzw. 4000,50 / 3999,75 / 4000,20), erwartet ist 4000 bei Toleranz 0,01. Richtige Rechnung wird als falsch gewertet. Vorschlag: K = 4000 aus dem Pool nehmen (z. B. durch 3600 ersetzen) oder `bedingung: K*p*t % 1200 == 0`.

## B (didaktisch / Realismus)

- 03-laufzeit.qmd:k8-zins-53 (Zinssatz aus Monatszinsen) – K = 8000 mit t = 4 und p = 1, 2, 4 gibt Z = 26,67 / 53,33 / 106,67; Rückrechnung ergibt 1,0001 statt 1 (Lösungsweg zeigt dann "= p", stimmt nicht exakt). Vorschlag: 8000 durch 7200 ersetzen oder Bedingung wie oben.
- 01-zinsrechnung.qmd:k8-zins-3 (Aufgabe 8) – Hinweis "1 % sind 22,50 €" verrät den Zwischenschritt der Lösung. Vorschlag: Hinweis "Zuerst 1 % des Kapitals bestimmen."
- Realismus Zinssätze (Konto/Sparen): k8-zins-10 (Zinssatz bis 7,5 % auf "Konto"), k8-zins-40 (Sparen mit 10 % und 12 % Zinseszins), k8-zins-41 (Konten mit 8 % und 10 %), k8-zins-39 (Gaming-PC, bis 8 %), k8-zins-33 (bis 6 % über 15 Jahre). Reine Rechenwerte sind für Klasse 8 ok, aber als Sachkontext unrealistisch. Vorschlag: bei Sachkontexten Sparzinsen auf höchstens 5 % begrenzen; hohe Sätze nur bei Krediten/Dispo oder als "Aktien-Fonds".
- 04-test.qmd – Punkteverteilung: Aufgabe 6 (4 P., reine Umrechnung q/p) ist deutlich leichter als Aufgabe 8 (1 P., Probieren) oder Aufgabe 5 (3 P.). Vorschlag: Aufgabe 6 auf 2 P., Aufgabe 8 auf 2 P.; Summe 21 P. in 40 Min. ist sonst plausibel.
- 02-zinseszins.qmd:k8-zins-32 vs. k8-zins-33 – Sterne ★ gegen ★★ unterscheiden sich nur durch größere n und halbe Prozent, kein neuer Gedanke. Vorschlag: so lassen oder k8-zins-33 auf ★ bis ★★ mit Hinweis auf Potenztaste begründen (ist schon im Hinweis).

## C

- 04-test.qmd Aufgabe 4: Überschrift "Sparbuch", Text "Tagesgeldkonto" – einheitlich benennen.
- 01-zinsrechnung.qmd:k8-zins-22 Sternesymbol ⭐ statt ★★★ (Knobelaufgabe, evtl. Absicht).
- 02-zinseszins.qmd:k8-zins-36 Hinweis ("Wie oft wird mit q multipliziert? Und wie schreibt man das kurz?") nennt fast die Lösung, ok für ★★★, nur zur Kenntnis.

## Gesamturteil

Inhaltlich sehr sauber: alle nachgerechneten Aufgaben, die 30/360-Regel, die Verdopplungszeiten (k8-zins-40) und der gesamte Test stimmen. Es gibt einen echten Fehler (k8-zins-55: Rundungsfalle durch K = 4000, 12 % der Varianten) und eine verwandte kleinere Stelle (k8-zins-53). Danach ist das Themenfeld abnahmefähig; die Realismus-Punkte bei Zinssätzen sind eine Geschmacksfrage. Halbcent-Rundung (z. B. 13,125 gibt 13,13 im Pool) ist konsistent mit Standardrundung.
