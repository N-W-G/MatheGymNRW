# Befunde k13-umk (Stichprobe, ohne Browser; native Prüfung: 278 Varianten, 0 Fehler)

## A

- `01-ln.qmd:k13-umk-mon-5` (.solution zu D) – Das Gegenbeispiel `-1/x` ist falsch: Auf (-∞;0) sind die Werte positiv, auf (0;∞) negativ, die Funktion ist also auf beiden zusammen umkehrbar. Die Antwort „f“ stimmt. – Vorschlag: „z. B. $f(x)=x$ auf $[0;1]$ und $f(x)=x-2$ auf $[2;3]$: beide steigen, beide liefern die Werte von 0 bis 1.“

## B

- `01-ln.qmd:k13-umk-dw-2` – Die Antwort ist die abgetippte Zahl c aus der Angabe. Bei negativem c steht zudem „$e^x + -1$“ auf der Seite. – Vorschlag: `c = 1..9`, „$f(x)=e^x+c$ mit $D_f=[0;\infty)$; $\bar f$ ist definiert für alle $x$ ab“, Antwort `_[{{c+1}}]`; Lösung und Hinweis anpassen.
- `03-test.qmd:k13-umk-test-3` – Die Grenze -4 lässt sich aus „$-4$“ in der Angabe abschreiben. – Vorschlag: „für $x \ge 1$“. Dann ist die Grenze `_[0]`, der Term bleibt; .solution: $D_{\bar f}=[0;\infty)$.
- `03-test.qmd:test-2/test-3` – Im Test fehlt die Angabe des Eingabeformats (Hinweise gibt es dort nicht). – Vorschlag: im Aufgabentext „Eingabe: Wurzel als sqrt(…), natürlicher Logarithmus als ln(…)“.
- `02-ableitung.qmd:k13-umk-abl-2` – Bei c = 1 wird „$x^3 + 1x$“ angezeigt. – Vorschlag: `c = 2..7`.
- `02-ableitung.qmd:k13-umk-abl-3` – Bei k = 1 wird „$1t^2$“ angezeigt. Bei k = 3, t = 6 sind es 108 m Rampe und 36 m/s, für ein Skateboard unrealistisch. – Vorschlag: fest $s(t)=0{,}5t^2$, `t = {2, 4, 6, 8}`, `w = t*t//2`, `m = t`.

## C

- `02-ableitung.qmd` (py-aufgabe): „Gegeben ist die Stelle $a$ mit $f(a)=y$ nicht.“ → „Die Stelle $a$ mit $f(a)=y$ ist nicht gegeben.“
- `01-ln.qmd` §2: Der Merkkasten löst erst auf und tauscht dann, `.weg-tr` tauscht zuerst. Kurz als gleichwertig benennen.
- `02-ableitung.qmd:k13-umk-5`: übt nur die Kettenregel, nicht die Ableitung der Umkehrfunktion (optional ersetzen).

## Gesamturteil

Lösungen, Definitions- und Wertemengen der Stichprobe sind richtig, die Eingaben in den Lektionen überwiegend eindeutig. Der einzige echte Fachfehler ist das Gegenbeispiel in mon-5. Daneben sollten die zwei abschreibbaren Antworten und die Anzeigen „+ -“, „1x“ und „1t²“ behoben werden. Der Test ist rechnerisch richtig (17 P., 30 min plausibel). `.py-aufgabe`-Lösungen und Darstellung wurden nicht im Browser geprüft.

## Stand Nachbesserung

A und alle B erledigt; einzeln gerendert, native-pruefen 0 Fehler, kein Browserlauf.

Offen: die drei C-Punkte.
