# Befunde K10 „04 Kosinussatz" (Prüfer, Stichprobe)

Geprüft: 01, 02, 03, 04-test. Alle Zufallstabellen per Skript nachgerechnet (Länge der Tabellen, Dreiecksungleichung,
c²/c/cos/Winkel/Umfang/Kursänderung/Parallelogramm/Leiter/Rampe/Treppe/Zelt, Vergleichszeichen in idee-5): **keine Rechenfehler**.
`native-pruefen.py`: 47 Aufgaben, 352 Varianten, 0 Fehler. Testwerte (50,18; 13,38; 96,4; 228,3; 10,29/43,6/84,4; 13,3/9,7) stimmen.
Nicht im Browser geprüft (Auswahlfeld-Darstellung).

## A – falsch / unlösbar / irreführend

Keine.

## B – didaktisch / Lehrplan / Sterne / Realismus

1. 04-test:k10-kos-test-3 und -5 – `tolerance: 0.15` gilt auch für die Felder „cos 125°" (−0,5736) und „cos γ" (−0,1111): Es werden
   z. B. −0,45 bis −0,72 bzw. 0 und −0,2 akzeptiert, das Feld „vier Nachkommastellen" prüft nichts. Die Toleranz
   kann nicht je Feld gesetzt werden. – Cos-Feld in eine eigene Aufgabe mit `tolerance: 0.001` (bzw. 0.0006) auslagern oder
   die cos-Teilfrage streichen und nur c bzw. γ abfragen.
2. 01:Herleitung (Vorgemacht) – für 14–15-Jährige zu knapp: (a) „q" nicht definiert (Strecke CD, Abschnitt von C bis D),
   (b) die binomische Formel $(a-q)^2$ wird nicht erwähnt, (c) die Zeichnung gilt nur für spitze Winkel bei B und C; der
   Fall, dass $D$ außerhalb liegt (stumpfes $\gamma$), fehlt. – je einen Satz ergänzen; kurzer `.warum`-Block: „Bei stumpfem γ liegt D
   außerhalb von a, $q = -b\cos\gamma$ – das Minus kommt vom negativen Kosinus, die Formel bleibt gleich."
3. 01/02:stumpfer Winkel – Der Kosinus von Winkeln über 90° kommt in K10-03 (Trigonometrie) nicht vor; hier werden $\cos 120° = -0{,}5$,
   $\cos 125° \approx -0{,}5736$ einfach vorgegeben und nur im Hinweis „Kosinus ist negativ" erwähnt. – Merke im Abschnitt 2 ergänzen:
   „Für Winkel zwischen 90° und 180° ist der Kosinus negativ (der Taschenrechner kennt das, z. B. cos 120° = −0,5); dadurch wird
   $-2ab\cos\gamma$ positiv und c größer als $\sqrt{a^2+b^2}$." Idealerweise ein Vorgemacht-Beispiel mit stumpfem Winkel in Abschnitt 2
   (steht bisher nur als Aufgabe 3 ★★).
4. 02:Teil 4 (Merke „SWS/SSS") und PLANUNG Zeile 135 „Allgemeine Dreiecke berechnen" – Sinussatz bewusst weggelassen (PLANUNG ~272).
   Folge: Nur SWS und SSS lösbar, WSW/SsW/SWW nicht (WSW geht ohne Sinussatz nur über Winkelsumme + Höhe). Die Seite sagt das nirgends.
   – Hinweis an Leitung: Einordnung gegen den KLP-Text prüfen (ich bin nicht sicher, ob „nicht im KLP" stimmt; im G8-KLP NRW stand
   Sinus-/Kosinussatz). Wenn weggelassen, im Merke von 02 einen Satz „Andere Angaben (z. B. zwei Winkel und eine Seite) braucht
   man hier nicht; dafür gibt es den Sinussatz" ergänzen. Alternative: optionale Zusatzlektion.
5. 02:k10-kos-voll-1/-2/-3 (und analog 03:anw-4) – Folgewerte mit `tolerance: 0.2`: Wer c (bzw. a) auf eine Nachkommastelle rundet und
   damit weiterrechnet, liegt bis 0,7° daneben (z. B. voll-3 b=10,c=5,α=35°: 118,45 statt 119,1) und wird als falsch gewertet, obwohl
   der Hinweis dazu fehlt. – im Hinweis „Rechne mit dem ungerundeten c (Taschenrechner-Speicher)" ergänzen und/oder Toleranz auf 0.8 für
   die Folgefelder (nur eine Toleranz je Aufgabe, daher ggf. Feld aufteilen).
6. 02:k10-kos-win-7 ★★★ – Es wird nur $\cos\gamma$ als Zahl abgefragt; das eigentliche Urteil „Dreieck existiert nicht" wird nicht geprüft und die
   Dreiecksungleichung wurde nie eingeführt. Schwierigkeit ★★ (ein Bruch), nicht ★★★. – Sterne senken oder zweites Feld
   „Gibt es das Dreieck? (ja/nein)" ergänzen. Ebenso 02:k10-kos-win-6 ★★★: dreimal dieselbe Formel, nur mehr Rechnung → ★★.
7. 03:gem-4 „♿ Rampe" – Steigungen von 6° bis 12° (10–21 %) sind für eine barrierefreie Rampe unrealistisch (max. 6 % ≈ 3,4°). –
   Winkel 2°–4° wählen (dann Höhen ca. 0,14–0,35 m, tolerance 0.01 anpassen) oder den ♿-Kontext durch „Verladerampe" ersetzen.
8. 03:Teil 6 „entscheide selbst" – Die Hinweise verraten das Verfahren („Gibt es einen rechten Winkel?", „Welche Funktion verbindet Gegenkathete und
   Hypotenuse?", „Beide Katheten sind bekannt"). Damit entfällt die Methodenwahl. – Hinweise neutral halten (nur Skizzen-Impuls),
   Verfahren erst in `.solution` nennen. Außerdem ist Methodenwahl im Test nicht abgedeckt (kein Aufgabe mit Pythagoras/tan neben
   Kosinussatz).
9. 01:k10-kos-4 (Abschnitt 2, Aufgabe 6 „Zwei Wanderer", wanderer.html) – Skizze (aria-label „nach Südosten") zeigt einen Winkel von ca. 70° zwischen den Wegen
   (Q liegt rechts oberhalb von S), der Text verlangt 120°. Die Skizze widerspricht der Angabe und trägt keine Winkelbeschriftung. – Q so
   zeichnen, dass der Winkel stumpf ist (Q rechts unterhalb von S), 120° eintragen, „Südosten" aus dem aria-label streichen
   (Nordost→Südost wäre 135°).
10. 01:Aufgabe 3/5/7 (idee-2/-4/-6) – drei Aufgaben desselben Typs (SWS mit 60°/120°, 5 und 7 sogar mit derselben Skizze `beet.html`, P/Q/R).
    Aufgabe 5 ★★ „Andere Buchstaben" ist kaum schwerer als Aufgabe 3 ★. – Aufgabe 7 zu einem eigenen Typ machen (z. B. „Welche Seite ist die längste/der größte
    Winkel liegt gegenüber"), Stern bei Aufgabe 5 auf ★ oder Skizze mit nicht-trivialen Buchstaben.
11. 01:Aufgabe 2 (`k10-kos-5`, string_ci „Pythagoras") – akzeptiert nur exakt „Pythagoras" (Groß/Klein egal). „Satz des Pythagoras", „Phytagoras" oder
    „Pythagoras." (Punkt) werden abgelehnt, obwohl der Text „Satz des … ?" nur ein Wort verlangt. – Auswahlfeld/Mehrfachwahl nutzen oder Rechtschreibtoleranz
    prüfen; sonst im Hinweis „ein Wort, Nachname".

## C – Ton, Formulierung, Abwechslung

- 01:Label `k10-kos-5` passt nicht zum Schema (`k10-kos-idee-…`/`k10-kos-<lektion>-<n>`); gleiches für `k10-kos-1/-3/-4` (alte Aufgaben ohne Lektionskürzel).
- 03:Teil 5 und 6 sind in einer Datei, aber die Knobelaufgabe `k10-kos-knobel` steht ganz am Ende von 6; fachlich ok, nur Hinweis darauf, dass „2 < c < 8" die Dreiecksungleichung ist (schöne Verbindung ausbauen).
- 02:Vorgemacht „Ein ganzes Dreieck" – Zwischenwert c als 7,1 gezeigt, aber im Text mit 7,084 weitergerechnet; ein Satz „mit dem ungerundeten Wert" macht das transparent.
- 03:gem-6 „Zeltgiebel" – Variable $g$ bedeutet in der Lösung gleichzeitig Öffnungswinkel (Tabelle) und Grundseite (Skizze `giebel.html` beschriftet „g" als Spannweite). – Grundseite in der Lösung `b` oder `w` nennen.
- 01:Intro „Der Kosinussatz erweitert Pythagoras" gut; Rechnung mit „$-2ab\cos\gamma$" im Merke zweimal fett – ok.

## Gesamturteil

Rechnerisch sauber: Alle Zufallstabellen und Musterlösungen stimmen, Dreiecke sind möglich, Skizzen (außer Wanderer) passen zu den Buchstaben. Die
Schwächen liegen in der Didaktik: Herleitung und vor allem der negative Kosinus bei stumpfen Winkeln sind für Klasse 10 zu knapp erklärt,
im Test sind die Toleranzen für cos-Felder zu weit, und beim Weglassen des Sinussatzes fehlt ein Hinweis, was damit nicht berechenbar ist. Nach Abarbeiten von
B1–B3 und B9 ist das Themenfeld gut tauglich.

## Stand Nachbesserung

Erledigt: B1–B7, B9–B11, B8 (Hinweise neutral), C „Zwischenwert c" und „Zeltgiebel g/w".

Offen: B8 zweiter Teil (Methodenwahl im Test nicht abgedeckt); Leitung: Sinussatz-Weglassung gegen KLP prüfen (B4);
übrige C (Label-Schema, Dreiecksungleichung bei der Knobelaufgabe). Browserprüfung steht aus (zentral).
