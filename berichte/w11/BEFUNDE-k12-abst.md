# Befunde k12-abst (Stichprobe per Nachrechnen, ohne Browser)

## A
keine

## B
- 04-test.qmd:k12-abst-test-5 – Turmspitze T(18|24|0) liegt am Boden (Höhe 0), unrealistisch. Vorschlag: Flugbahn `(0|0|2{,}3)`, `T(18|24|0{,}3)`; t = 6 und Abstand 2 km bleiben, Lösungstext anpassen.
- 03-windschief.qmd „Vorgemacht: nur die Länge“ – hat `.weg-hand` und `.weg-tr`, aber kein `.weg-python` (§9: jedes Vorgemacht alle drei). Vorschlag: kurzes `.py-frei` (z. B. Skalarprodukt von n mit u, v und b−a ausgeben) oder die `.py-aufgabe` abstand_windschief hierher verschieben und beim zweiten Vorgemacht eine andere ergänzen.
- 01-punkt-ebene.qmd „Vorgemacht“ `.weg-tr` – `abs(2*5-4+2*2-1)/3` steht als fester Befehlstext (§9: Befehle nur per `{{< tr >}}`). Vorschlag: Eintrag für den Betrag einer Zahl in taschenrechner.yml anlegen und per `tr` einbinden.

## C
- 04-test.qmd:k12-abst-test-7 – Buchstabenwahl mit 3 Optionen ist für 2 P. leicht erratbar; drittes Feld „Punkt und Ebene“ ergänzen oder auf 1 P. senken.
- 03-windschief.qmd:k12-abst-ws-4 – `string_ci` lässt „3,0“ nicht gelten; Abstand und ja/nein ggf. auf getrennte Zellen.
- 01-punkt-ebene.qmd:k12-abst-pe-5 – bei kleinem d (bis 1) liegt das „Hallendach“ am bzw. unter dem Boden; `bedingung: d >= 24`.

## Gesamturteil
Alle stichprobenartig und darüber hinaus nachgerechneten Ergebnisse (Lotfußpunkte, Abstände, Testlösungen, Python-Tests, Zufallsregeln) stimmen. Rundung und Toleranzen sind unkritisch, weil fast alles glatt aufgeht; test-1 (1/3, Toleranz 0,01) ist in Ordnung. Die `.py-frei`-Blöcke verraten die Lösung der benachbarten `.py-aufgabe` nicht. Der Test deckt alle drei Teilbereiche ab (16 P., 40 min). Nach den B-Punkten freigabefähig.

## Nachbesserung

Alle drei B erledigt. Offen (C, nicht bearbeitet): test-7, ws-4, pe-5.
