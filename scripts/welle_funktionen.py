# Bilder und Plotter zum Inhaltsfeld Funktionen.  PYTHONPATH=scripts python scripts/welle_funktionen.py
from bilder import fig, plot, schreiben
from geo_svgs import bild, rect, pfad, pfeil, LIGHT, OR_H, GR_H
from k12_integral_svgs import Achsen
from svgkit import line, text, dot, BL, OR, GR, TX, GY


def doppelleiste(oben, unten, stellen, label):
    """Doppelter Zahlenstrahl: stellen = [(anteil 0..1, text_oben, text_unten)]"""
    out = [line((60, 55), (360, 55), BL, 3), line((60, 95), (360, 95), OR, 3),
           text((30, 55), oben, 14, BL, bold=True), text((30, 95), unten, 14, OR, bold=True)]
    for a, o, u in stellen:
        x = 60 + 290 * a
        out += [line((x, 47), (x, 103), TX, 1.5, '4 3'), text((x, 32), o, 15), text((x, 120), u, 15)]
    return bild(380, 140, label, out)


def band(anteil, oben, unten, label, p_text, farbe=BL, fuell=LIGHT):
    """Prozentband: oben Größen, unten Prozente."""
    x = 30 + 320 * anteil
    out = [rect(30, 50, 320, 40, '#fff', TX, 1.5), rect(30, 50, 320 * anteil, 40, fuell, farbe, 2.5),
           line((x, 40), (x, 100), farbe, 2), text((x, 26), oben[0], 15, farbe, bold=True), text((350, 26), oben[1], 15, TX, bold=True),
           text((30, 114), '0 %', 14), text((x, 114), p_text, 15, farbe, bold=True), text((350, 114), '100 %', 14)]
    return bild(390, 130, label, out)


def kette(werte, ops, label, farbe=GR):
    """Kästen mit Bögen dazwischen."""
    n = len(werte)
    w, d = 72, (370 - 76) / (n - 1)
    out = []
    for i, v in enumerate(werte):
        x = 43 + i * d
        out += [rect(x - w / 2, 62, w, 38, LIGHT), text((x, 82), v, 16, bold=True)]
        if i < n - 1:
            out += [pfad(f'M{x + 12:.0f} 56Q{x + d / 2:.0f} 14 {x + d - 12:.0f} 56', stroke=farbe, sw=2),
                    pfeil((x + d - 19, 49), (x + d - 12, 56), farbe), text((x + d / 2, 22), ops[i], 14, farbe, bold=True)]
    return bild(380, 110, label, out)


def saeulen(werte, namen, label, basis=None, ymax=None, farben=None, hoehe=190):
    ymax = ymax or max(werte) * 1.15
    n = len(werte)
    d = 320 / n
    out = [line((35, hoehe - 30), (370, hoehe - 30), TX, 1.6)]
    for i, (v, nm) in enumerate(zip(werte, namen)):
        h = (hoehe - 60) * v / ymax
        x = 45 + i * d
        if basis:
            hb = (hoehe - 60) * basis / ymax
            out += [rect(x, hoehe - 30 - hb, d * .65, hb, LIGHT, BL, 1.8), rect(x, hoehe - 30 - h, d * .65, h - hb, OR_H, OR, 1.8)]
        else:
            out.append(rect(x, hoehe - 30 - h, d * .65, h, (farben or [LIGHT] * n)[i], BL, 1.8))
        out.append(text((x + d * .32, hoehe - 14), nm, 13))
    return bild(380, hoehe, label, out)


L = []
E = 'klasse-10/02-exponentialfunktionen/'
L += [(E + '03-halbwertszeit', 1, plot('-1, 10, -5, 45', ['f(x) = a*2^(x/d) | a = 5, d = 3'],
       'Stell $d$ um: Nach jeweils $d$ Zeiteinheiten hat sich der Wert verdoppelt, egal wo du startest.', 'f')),
      (E + '03-halbwertszeit', 2, plot('-1, 12, -5, 45', ['f(x) = a*0.5^(x/d) | a = 40, d = 4'],
       'Nach jeweils $d$ Zeiteinheiten ist nur noch die Hälfte da. Null wird der Wert nie.', 'f')),
      (E + '05-logarithmus', 1, plot('-3, 6, -2, 20', ['f(x) = 2^x', 'g(x) = c | c = 12'],
       'Gesucht ist die Hochzahl: die Stelle $x$, an der $2^x$ den Wert $c$ erreicht. Das ist $\\log_2 c$.', 'g')),
      (E + '05-logarithmus', 3, plot('-3, 10, -5, 30', ['f(x) = a*q^x | a = 3, q = 1.3', 'g(x) = c | c = 20'],
       'Die Lösung der Gleichung $a \\cdot q^x = c$ ist die Stelle, an der sich beide Graphen schneiden.', 'f')),
      (E + '06-anwendungen', 1, plot('-1, 14, -10, 110', ['f(x) = a*q^x | a = 20, q = 1.15', 'g(x) = 2*a | a = 20'],
       'Die Verdopplungszeit liest du dort ab, wo der Graph den doppelten Startwert erreicht.', 'f')),
      (E + '06-anwendungen', 2, plot('-1, 16, -10, 140', ['f(x) = 5*1.4^x', 'g(x) = 100 - 95*0.7^x'],
       'Am Anfang sehen sich beide ähnlich. Das exponentielle Wachstum $f$ (blau) schießt davon, das begrenzte $g$ (orange) nähert sich $100$.')),
      ]

D = 'klasse-5/07-dreisatz/02-dreisatz'
L += [(D, 1, fig(doppelleiste('Stück', 'Euro', [(0, '0', '0'), (.2, '1', '?'), (1, '5', '10')], 'Doppelter Zahlenstrahl: 5 Stück kosten 10 Euro, gesucht ist der Preis für 1 Stück'),
                'Von $5$ Stück auf $1$ Stück: Beide Seiten werden durch $5$ geteilt.')),
      (D, 3, fig(doppelleiste('Stück', 'Euro', [(0, '0', '0'), (.125, '1', '3'), (1, '?', '24')], 'Doppelter Zahlenstrahl: 1 Stück kostet 3 Euro, gesucht ist die Anzahl für 24 Euro'),
                'Rückwärts gefragt: Wie oft passt der Preis für ein Stück in den ganzen Betrag?'))]

F = 'klasse-6/09-zahlenfolgen/02-mal-und-teilen'
L += [(F, 1, fig(kette(['2', '10', '50', '250'], ['· 5', '· 5', '· 5'], 'Zahlenfolge 2, 10, 50, 250, jedes Mal mal 5'), 'Von jeder Zahl zur nächsten führt derselbe Faktor. Die Zahlen wachsen immer schneller.')),
      (F, 2, fig(kette(['96', '48', '24', '12'], [': 2', ': 2', ': 2'], 'Zahlenfolge 96, 48, 24, 12, jedes Mal durch 2', OR), 'Jedes Mal durch dieselbe Zahl: Die Zahlen werden kleiner, aber in immer kleineren Schritten.'))]

Z = 'klasse-7/01-zuordnungen/03-dreisatz'
L += [(Z, 1, plot('-1, 10, -2, 20', ['f(x) = a*x | a = 1.5'], 'Proportional: eine Gerade durch den Ursprung. Doppeltes $x$ gibt doppeltes $y$.', 'f')),
      (Z, 2, plot('-1, 14, -2, 26', ['f(x) = a/x | a = 24'], 'Antiproportional: doppeltes $x$ gibt halbes $y$. Das Produkt $x \\cdot y = a$ bleibt gleich.', 'f'))]

P = 'klasse-7/02-prozente/'
L += [(P + '01-grundaufgaben', 1, fig(band(.3, ('W = ?', 'G'), None, 'Prozentband: Gesucht ist der Prozentwert zu 30 Prozent', '30 %'), 'Gesucht ist der Teil $W$, der zu $p\\,\\%$ vom Ganzen $G$ gehört.')),
      (P + '01-grundaufgaben', 2, fig(band(.4, ('W', 'G = ?'), None, 'Prozentband: Gesucht ist der Grundwert', '40 %'), 'Jetzt kennst du den Teil und suchst das Ganze, also die $100\\,\\%$.')),
      (P + '01-grundaufgaben', 3, fig(band(.65, ('W', 'G'), None, 'Prozentband: Gesucht ist der Prozentsatz', 'p = ?'), 'Gesucht ist, welcher Anteil vom Ganzen der Teil ist.')),
      (P + '02-veraenderung', 1, fig(saeulen([100, 125, 100, 80], ['alt', '+25 %', 'alt', '−20 %'], 'Säulen: Erhöhung um 25 Prozent und Senkung um 20 Prozent', ymax=135),
        'Die prozentuale Änderung bezieht sich immer auf den **alten** Wert.')),
      (P + '02-veraenderung', 2, fig(kette(['alt', 'neu'], ['· q'], 'Vom alten zum neuen Wert durch Multiplikation mit dem Wachstumsfaktor q'), 'Plus $p\\,\\%$ heißt $q = 1 + \\frac{p}{100}$, minus $p\\,\\%$ heißt $q = 1 - \\frac{p}{100}$.')),
      (P + '03-rabatt-mwst', 1, fig(kette(['netto', 'brutto', 'Endpreis'], ['· 1,19', '· 0,90'], 'Netto mal 1,19 ergibt brutto, mal 0,90 ergibt den Preis mit 10 Prozent Rabatt'), 'Nacheinander heißt: die Faktoren **multiplizieren**, nicht die Prozentzahlen addieren. Beispiel mit $10\\,\\%$ Rabatt.'))]

a = Achsen(-1, 7, -2, 7).graph(lambda x: .75 * x + 1.5, -1, 6.8).punkt(2, 3).punkt(6, 6)
a.out += [line(a.p(2, 3), a.p(6, 3), GR, 2.5, '6 4'), line(a.p(6, 3), a.p(6, 6), GR, 2.5, '6 4')]
a.txt(4, 2.4, 'Δx', GR).txt(6.5, 4.5, 'Δy', GR).txt(1.6, 3.7, 'P').txt(5.6, 6.4, 'Q')
K8 = 'klasse-8/03-lineare-funktionen/03-gleichung-aufstellen'
L += [(K8, 1, plot('-6, 6, -6, 8', ['f(x) = m*(x - 2) + 3 | m = 1'], 'Alle diese Geraden gehen durch $P(2 \\mid 3)$. Erst die Steigung $m$ legt fest, welche es ist.', 'f')),
      (K8, 2, fig(a.svg('Gerade durch zwei Punkte P und Q mit Steigungsdreieck'), 'Zwei Punkte liefern das Steigungsdreieck: $m = \\dfrac{\\Delta y}{\\Delta x}$.'))]

zeit = lambda n, g, label: bild(380, 80, label, [rect(20 + i * 340 / n, 20, 340 / n - 2, 30, OR_H if i < g else LIGHT, OR if i < g else BL, 1.5) for i in range(n)]
                                 + [text((190, 66), f'{g} von {n} Teilen des Jahres', 14)])
Zi = 'klasse-8/06-zinsen/'
L += [(Zi + '01-zinsrechnung', 1, fig(band(.2, ('Zinsen Z', 'Kapital K'), None, 'Prozentband: Zinsen als Anteil am Kapital', 'p %', OR, OR_H), 'Zinsrechnung ist Prozentrechnung: $K$ ist der Grundwert, $Z$ der Prozentwert.')),
      (Zi + '01-zinsrechnung', 3, fig(zeit(12, 5, '12 Monatsfelder, 5 davon markiert'), 'Für $m$ Monate gibt es nur $\\frac{m}{12}$ der Jahreszinsen.')),
      (Zi + '02-zinseszins', 1, fig(saeulen([1000, 1100, 1210, 1331, 1464], ['Start', 'Jahr 1', 'Jahr 2', 'Jahr 3', 'Jahr 4'], 'Säulen für das Guthaben bei 10 Prozent Zinseszins über vier Jahre', basis=1000),
        'Beispiel mit $10\\,\\%$: Der orange Zuwachs wird jedes Jahr größer, weil die Zinsen selbst mitverzinst werden.')),
      (Zi + '02-zinseszins', 3, plot('-2, 30, -500, 6000', ['f(x) = 1000*q^x | q = 1.05', 'g(x) = 1000 + 1000*(q - 1)*x | q = 1.05'],
        'Mit Zinseszins $f$ und ohne $g$: Der Unterschied wächst mit der Laufzeit.', 'f')),
      (Zi + '03-laufzeit', 1, plot('-2, 30, -500, 5000', ['f(x) = 1000*q^x | q = 1.06', 'g(x) = 2000'],
        'Probieren heißt: die Stelle suchen, an der $f$ die Zielmarke $g$ überschreitet.', 'f'))]

Q = 'klasse-9/04-quadratische-funktionen/'
L += [(Q + '03-normalform', 1, plot('-6, 8, -6, 10', ['f(x) = (x - d)^2 + e | d = 2, e = -3'], 'Die Parabel bleibt beim Ausmultiplizieren dieselbe, nur die Schreibweise ändert sich.', 'f')),
      (Q + '03-normalform', 2, plot('-8, 8, -10, 10', ['f(x) = x^2 + b*x + c | b = 2, c = -3'], 'Beobachte den Scheitel: $c$ schiebt nach oben und unten, $b$ verschiebt schräg.', 'f')),
      (Q + '04-nullstellen', 1, plot('-6, 8, -8, 10', ['f(x) = (x - d)^2 + e | d = 1, e = -4'], 'Die Nullstellen liegen symmetrisch links und rechts vom Scheitel. Für $e > 0$ gibt es keine.', 'f')),
      (Q + '04-nullstellen', 2, plot('-6, 8, -10, 10', ['f(x) = (x - r)*(x - s) | r = -2, s = 3'], 'In der faktorisierten Form liest du die Nullstellen direkt ab: Ein Produkt ist null, wenn ein Faktor null ist.', 'f')),
      (Q + '04-nullstellen', 3, plot('-8, 8, -10, 10', ['f(x) = x^2 - b*x | b = 4'], 'Ohne Zahl am Ende geht die Parabel immer durch den Ursprung. Eine Nullstelle ist also $0$.', 'f')),
      (Q + '06-faktorisierte-form', 1, plot('-6, 8, -12, 12', ['f(x) = a*(x - r)*(x - s) | a = 1, r = -1, s = 4'], 'Die Nullstellen allein legen die Parabel noch nicht fest: $a$ braucht einen weiteren Punkt.', 'f'))]
a = Achsen(-1, 7, -5, 3)
a.graph(lambda x: .5 * (x - 1) * (x - 5), -.2, 6.2).punkt(1, 0).punkt(5, 0).punkt(3, -2)
a.out.append(line(a.p(3, -4.5), a.p(3, 2.5), GY, 1.4, '5 4'))
a.txt(1.4, .6, 'r').txt(4.6, .6, 's').txt(3, -2.7, 'S', OR).txt(4.3, -4, 'x = (r + s) : 2', OR, 13)
L += [(Q + '06-faktorisierte-form', 2, fig(a.svg('Parabel mit zwei Nullstellen, der Scheitel liegt genau in der Mitte'), 'Der Scheitel liegt in der Mitte zwischen den Nullstellen.'))]

if __name__ == '__main__':
    schreiben(L)
