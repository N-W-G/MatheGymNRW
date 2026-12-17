# Prüfbericht k6-add – Runde 1 (vor dem Reparieren)

Stand: alle 7 Seiten (6 Lektionen + Test) fertig geschrieben und gerendert, danach beide Prüfungen auf dem unveränderten Stand.

## Nativ (`python tools/native-pruefen.py _site/klasse-6/05-addieren`)
7 Seiten, 87 Aufgaben, 2030 Varianten, 2954 Felder, 1,9 s – **0 Befunde**.

## Browser, volle Prüfung (`zufall-pruefen.js`, alle Varianten; Test mit `test-pruefen.js`)
| Seite | Aufgaben | Varianten | ok | Befunde |
|---|---|---|---|---|
| 01-gleichnamig | 13 | 361 | 361 | 0 |
| 02-vielfaches | 13 | 361 | 361 | 0 |
| 03-beliebig | 13 | 361 | 361 | 0 |
| 04-gemischte-zahlen | 13 | 361 | 361 | 0 |
| 05-dezimalzahlen | 13 | 361 | 361 | 0 |
| 06-sachaufgaben-paeckchen | 14 | 217 | 217 | 0 |
| 07-test | – | – | 100 % | 0 |
Dauer: ca. 50 s je Seite (Browser) gegenüber < 2 s für alle Seiten nativ.

## Anmerkungen zur Methode
- Bei der Entstehung (vor Runde 1) hat die native Prüfung nach dem Rendern von `03-beliebig` sofort Fehler in den
  Zufallsregeln gezeigt (`kgV` statt `kgv`: Rendern lief ohne Abbruch durch, Aufgabentexte enthielten Fehlertexte).
  Das wurde beim Schreiben behoben, bevor die Runde-1-Läufe oben stattfanden. Der Browser hat diesen Fehler nie gesehen.
- Parallel gestartete Browserläufe (5 gleichzeitig) lieferten falsche Befunde (nur eine Aufgabe, JS-Ausnahmen) –
  Browserprüfungen müssen nacheinander laufen.
- Runde 1 fand auf dem fertigen Stand weder nativ noch im Browser etwas; Mängel, die nur ein inhaltlicher Prüfer sieht,
  stehen im Rückmeldungstext an die Leitung.
