# Bilder für Zahlen, Brüche, Größen, Terme, Gleichungen, Daten und Stochastik.
# PYTHONPATH=scripts python scripts/welle_rest.py
import math
from bilder import fig, plot, schreiben
from geo_svgs import bild, rect, kreis, pfad, pfeil, raster, LIGHT, WEISS, OR_H, GR_H, BL_H
from k12_integral_svgs import Achsen
from svgkit import line, poly, text, dot, pt, BL, OR, GR, RD, PU, TX, GY
import geo_svgs, geo2_svgs


def balken(zeilen, label, breite=270, x0=30):
    """Bruchstreifen: (teile, gefärbt, name[, farbe, füllung])"""
    out = []
    for i, z in enumerate(zeilen):
        n, k, name = z[:3]
        farbe, fuell = z[3:] if len(z) > 3 else (BL, BL_H)
        y, w = 15 + i * 48, breite / n
        out += [rect(x0 + j * w, y, w, 32, fuell if j < k else WEISS, farbe, 1.5) for j in range(n)]
        out.append(text((x0 + breite + 40, y + 16), name, 15, farbe, bold=True))
    return bild(390, 15 + 48 * len(zeilen), label, out)


def kreise(anteile, label, namen):
    """Tortenbilder: anteile = [(teile, gefärbt)]"""
    out = []
    d = 380 / len(anteile)
    for i, (n, k) in enumerate(anteile):
        c = (d * i + d / 2, 55)
        for j in range(n):
            a, b = 90 - j * 360 / n, 90 - (j + 1) * 360 / n
            p, q = pt(c, a, 44), pt(c, b, 44)
            out.append(pfad(f'M{c[0]:.1f} {c[1]}L{p[0]:.1f} {p[1]:.1f}A44 44 0 0 1 {q[0]:.1f} {q[1]:.1f}Z', BL_H if j < k else WEISS, BL, 1.8))
        out.append(text((c[0], 118), namen[i], 15, bold=True))
    return bild(380, 132, label, out)


def strahl(von, bis, striche, marken, label, boegen=(), beschrift=None):
    """Zahlenstrahl. marken: (wert, name, farbe); boegen: (a, b, text, farbe)"""
    X = lambda v: 30 + 320 * (v - von) / (bis - von)
    out = [pfeil((15, 75), (372, 75), TX, 1.6)]
    for v in striche:
        out += [line((X(v), 69), (X(v), 81), TX, 1.5), text((X(v), 96), (beschrift or {}).get(v, str(v).replace('.', ',')), 13)]
    for v, name, farbe in marken:
        out += [dot((X(v), 75), 5.5, farbe), text((X(v), 118), name, 14, farbe, bold=True)]
    for a, b, t, farbe in boegen:
        m = (X(a) + X(b)) / 2
        out += [pfad(f'M{X(a):.1f} 68Q{m:.1f} 20 {X(b):.1f} 68', stroke=farbe, sw=2), pfeil((X(b) - (X(b) - X(a)) * .1, 58), (X(b), 68), farbe),
                text((m, 32), t, 13, farbe, bold=True)]
    return bild(390, 132, label, out)


def leiter(einheiten, faktoren, label):
    n = len(einheiten)
    d = (350 - 50) / (n - 1)
    out = []
    for i, e in enumerate(einheiten):
        x = 40 + i * d
        out += [rect(x - 24, 62, 48, 36, LIGHT), text((x, 81), e, 15, bold=True)]
        if i < n - 1:
            out += [pfad(f'M{x + 10:.0f} 56Q{x + d / 2:.0f} 20 {x + d - 10:.0f} 56', stroke=GR, sw=2), pfeil((x + d - 16, 49), (x + d - 10, 56), GR),
                    text((x + d / 2, 24), f'· {faktoren[i]}', 13, GR, bold=True),
                    pfad(f'M{x + d - 10:.0f} 104Q{x + d / 2:.0f} 140 {x + 10:.0f} 104', stroke=OR, sw=2), pfeil((x + 16, 111), (x + 10, 104), OR),
                    text((x + d / 2, 138), f': {faktoren[i]}', 13, OR, bold=True)]
    return bild(390, 154, label, out)


def baum(stufe1, stufe2, label):
    """stufe1: [(name, p)], stufe2: je Ast eine Liste [(name, p)]"""
    out = [dot((30, 110))]
    for i, (n1, p1) in enumerate(stufe1):
        y1 = 55 + i * 110
        out += [line((30, 110), (150, y1), GY, 1.8), text((78, (110 + y1) / 2 + (-12 if i == 0 else 14)), p1, 13, OR, bold=True),
                kreis((163, y1), 14, LIGHT), text((163, y1), n1, 14, bold=True)]
        for j, (n2, p2) in enumerate(stufe2[i]):
            y2 = y1 - 30 + j * 60
            out += [line((177, y1), (295, y2), GY, 1.8), text((228, (y1 + y2) / 2 + (-11 if j == 0 else 13)), p2, 13, OR, bold=True),
                    kreis((308, y2), 14, LIGHT), text((308, y2), n2, 14, bold=True), text((348, y2), n1 + n2, 13, GY)]
    return bild(380, 220, label, out)


def tafel(kopf, zeilen, label, mark=()):
    """Tabelle: kopf = Spaltennamen (erste leer), zeilen = Listen; mark = (zeile, spalte) orange"""
    n = len(kopf)
    w = 360 / n
    out = []
    for z, zeile in enumerate([kopf] + zeilen):
        for s, v in enumerate(zeile):
            fuell = OR_H if (z, s) in mark else LIGHT if z == 0 or s == 0 else WEISS
            out += [rect(10 + s * w, 10 + z * 34, w, 34, fuell, BL, 1.3), text((10 + s * w + w / 2, 27 + z * 34), v, 14, bold=z == 0 or s == 0)]
    return bild(380, 20 + 34 * (len(zeilen) + 1), label, out)


def histo(n, p, farbig, label, klammer=None):
    werte = [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    m = max(werte)
    d = 340 / (n + 1)
    out = [line((20, 140), (370, 140), TX, 1.5)]
    for k, v in enumerate(werte):
        h = 115 * v / m
        out.append(rect(22 + k * d, 140 - h, d * .8, h, OR_H if farbig(k) else LIGHT, OR if farbig(k) else BL, 1.4))
        if n <= 12 or k % 2 == 0:
            out.append(text((22 + k * d + d * .4, 154), str(k), 11))
    if klammer:
        a, b, t = klammer
        xa, xb = 22 + a * d, 22 + b * d + d * .8
        out += [pfeil((xa, 170), (xb, 170), OR, 1.8, True), text(((xa + xb) / 2, 185), t, 14, OR, bold=True)]
    return bild(380, 195 if klammer else 165, label, out)


def punkte(gruppen, je, rest, label):
    out = []
    for g in range(gruppen):
        x = 10 + g * 74
        out.append(rect(x, 20, 68, 70, LIGHT, BL, 1.8))
        out += [dot((x + 18 + (i % 2) * 30, 34 + (i // 2) * 20), 7, BL) for i in range(je)]
    out += [dot((10 + gruppen * 74 + 16 + i * 20, 55), 7, OR) for i in range(rest)]
    out.append(text((10 + gruppen * 74 + 16 + (rest - 1) * 10, 80), 'Rest', 14, OR, bold=True))
    return bild(390, 105, label, out)


def waage(links, rechts, label):
    out = [poly([(190, 80), (170, 130), (210, 130)], TX, '#ced4da', 1.8), line((60, 80), (320, 80), TX, 4)]
    for x0, teile in ((65, links), (235, rechts)):
        x = x0
        for t in teile:
            w = 34 if t == 'x' else 24
            out += [rect(x, 78 - w, w, w, OR_H if t == 'x' else LIGHT, OR if t == 'x' else BL, 1.8), text((x + w / 2, 78 - w / 2), t, 14, bold=True)]
            x += w + 4
    return bild(380, 140, label, out)


def flaechen(spalten, zeilen, felder, label):
    """Rechteckmodell: spalten/zeilen = [(name, breite)], felder[z][s] = Text"""
    out = []
    y = 28
    for z, (zn, h) in enumerate(zeilen):
        x = 90
        for s, (sn, w) in enumerate(spalten):
            out += [rect(x, y, w, h, [LIGHT, OR_H, GR_H, '#f3d9fa'][(z * len(spalten) + s) % 4], BL, 1.6), text((x + w / 2, y + h / 2), felder[z][s], 16, bold=True)]
            if z == 0:
                out.append(text((x + w / 2, 15), sn, 16, italic=True, bold=True))
            x += w
        out.append(text((48, y + h / 2), zn, 16, italic=True, bold=True))
        y += h
    return bild(380, y + 10, label, out)


def reihe(teile, label, farbe=GR):
    """Kästen mit Pfeilen: Vorgehen oder Umwandlung."""
    # Kastenbreite nach Textlänge; passt es nicht in eine Zeile, wird umbrochen
    breiten = [len(t) * 8.2 + 16 for t in teile]
    zeilen, x = [[]], 0
    for t, w in zip(teile, breiten):
        if zeilen[-1] and x + w > 370:
            zeilen.append([]); x = 0
        zeilen[-1].append((t, w)); x += w + 18
    out, i = [], 0
    for z, zeile in enumerate(zeilen):
        x, y = (380 - sum(w for _, w in zeile) - 18 * (len(zeile) - 1)) / 2, 8 + z * 50
        for t, w in zeile:
            out += [rect(x, y, w, 36, LIGHT), text((x + w / 2, y + 19), t, 14, bold=True)]
            if i < len(teile) - 1:
                out.append(pfeil((x + w + 2, y + 18), (x + w + 15, y + 18), farbe))
            x += w + 18
            i += 1
    return bild(380, 8 + 50 * len(zeilen), label, out)


def venn(a, mitte, b, namen, label):
    out = [kreis((145, 100), 80, 'none', BL), kreis((235, 100), 80, 'none', OR),
           text((105, 100), a, 16, bold=True), text((190, 100), mitte, 16, GR, bold=True), text((275, 100), b, 16, bold=True),
           text((95, 16), namen[0], 15, BL, bold=True), text((285, 16), namen[1], 15, OR, bold=True)]
    return bild(380, 190, label, out)


def saeulen(werte, namen, label, mittel=None, farben=None):
    ymax = max(werte) * 1.2
    d = 320 / len(werte)
    out = [line((30, 130), (370, 130), TX, 1.5)]
    for i, (v, nm) in enumerate(zip(werte, namen)):
        h = 105 * v / ymax
        x = 45 + i * d
        out += [rect(x, 130 - h, d * .6, h, (farben or [LIGHT] * len(werte))[i], BL, 1.8), text((x + d * .3, 144), nm, 13),
                text((x + d * .3, 130 - h + 12), str(v), 13, bold=True)]
    if mittel is not None:
        y = 130 - 105 * mittel / ymax
        out += [line((35, y), (365, y), OR, 2.5, '7 4'), text((372, y - 10), 'Ø', 15, OR, 'end', bold=True)]
    return bild(380, 156, label, out)


L = []
def add(datei, abschnitt, code, satz):
    L.append((datei, abschnitt, fig(code, satz)))

# ================= Klasse 5 =================
K = 'klasse-5/'
add(K + '00-grundlagen/04-groessen-daten', 1, strahl(8, 11, [8, 9, 10, 11], [(8 + 40 / 60, '8:40', BL), (10.25, '10:15', OR)], 'Zeitstrahl von 8:40 bis 10:15 in zwei Sprüngen',
    [(8 + 40 / 60, 9, '20 min', GR), (9, 10.25, '1 h 15 min', GR)], {8: '8:00', 9: '9:00', 10: '10:00', 11: '11:00'}),
    'Zeitspannen in Etappen: erst bis zur vollen Stunde, dann weiter.')
add(K + '01-daten/01-strichlisten', 1, bild(380, 85, 'Strichliste: zwei Fünferbündel und drei einzelne Striche',
    [line((40 + g * 90 + i * 14, 20), (40 + g * 90 + i * 14, 62), TX, 3.5) for g in range(2) for i in range(4)] + [line((30 + g * 90, 52), (92 + g * 90, 30), OR, 3.5) for g in range(2)]
    + [line((220 + i * 14, 20), (220 + i * 14, 62), TX, 3.5) for i in range(3)] + [text((320, 42), '= 13', 20, bold=True)]),
    'Der fünfte Strich geht quer. So zählst du in Fünferschritten.')
add(K + '01-daten/03-kenngroessen', 1, strahl(0, 12, range(0, 13, 2), [(3, 'Minimum', BL), (11, 'Maximum', OR), (5, '', GY), (6, '', GY), (9, '', GY)], 'Werte auf dem Zahlenstrahl, Spannweite zwischen kleinstem und größtem Wert',
    [(3, 11, 'Spannweite', GR)]), 'Die Spannweite ist der Abstand zwischen dem kleinsten und dem größten Wert.')
add(K + '01-daten/03-kenngroessen', 2, saeulen([3, 8, 4], ['Ali', 'Bea', 'Cem'], 'Drei Säulen mit den Werten 3, 8 und 4 und der Mittelwertlinie bei 5', mittel=5),
    'Der Mittelwert verteilt gerecht: Was über der Linie liegt, füllt die Lücken darunter.')
reiheD = lambda werte, mitte, label: bild(380, 80, label, [t for i, v in enumerate(werte) for t in (rect(20 + i * 350 / len(werte), 15, 350 / len(werte) - 8, 38, OR_H if i in mitte else LIGHT, OR if i in mitte else BL, 1.8),
    text((20 + i * 350 / len(werte) + (350 / len(werte) - 8) / 2, 34), str(v), 16, bold=True))] + [text((191, 70), 'sortiert', 13, GY)])
add(K + '01-daten/04-median', 1, reiheD([2, 4, 7, 9, 15], [2], 'Fünf sortierte Werte, der mittlere ist markiert'), 'Erst sortieren, dann den Wert in der Mitte nehmen: links und rechts gleich viele.')
add(K + '01-daten/04-median', 2, reiheD([1, 3, 6, 8, 10, 14], [2, 3], 'Sechs sortierte Werte, die beiden mittleren sind markiert'), 'Bei gerader Anzahl gibt es zwei Werte in der Mitte. Der Median liegt genau dazwischen.')
add(K + '02-natuerliche-zahlen/01-stellenwerttafel', 3, strahl(398, 402, range(398, 403), [(400, 'Zahl', BL), (399, 'Vorgänger', OR), (401, 'Nachfolger', GR)], 'Zahlenstrahl mit 400, Vorgänger und Nachfolger'),
    'Der Vorgänger ist um $1$ kleiner, der Nachfolger um $1$ größer.')
add(K + '02-natuerliche-zahlen/03-runden', 1, strahl(340, 350, range(340, 351), [(347, '347', OR)], 'Zahlenstrahl von 340 bis 350, 347 liegt näher an 350', [(347, 350, 'näher', GR)]),
    'Runden heißt: den näheren Nachbarn wählen. Genau in der Mitte wird aufgerundet.')
add(K + '03-groessen/01-laengen', 1, leiter(['km', 'm', 'dm', 'cm', 'mm'], ['1000', '10', '10', '10'], 'Längeneinheiten mit Umrechnungszahlen'), 'Zur kleineren Einheit wird die Zahl größer: mal. Zur größeren: durch.')
add(K + '03-groessen/02-massstab', 1, *geo2_svgs.B['massstab'])
add(K + '03-groessen/03-massen', 1, leiter(['t', 'kg', 'g', 'mg'], ['1000', '1000', '1000'], 'Masseneinheiten mit der Umrechnungszahl 1000'), 'Bei Massen ist jeder Schritt $1\\,000$.')
add(K + '03-groessen/04-zeit', 1, leiter(['d', 'h', 'min', 's'], ['24', '60', '60'], 'Zeiteinheiten mit den Umrechnungszahlen 24, 60 und 60'), 'Bei der Zeit sind die Schritte nicht $10$ oder $100$.')
add(K + '03-groessen/04-zeit', 3, strahl(13, 16, [13, 14, 15, 16], [(13 + 50 / 60, '13:50', BL), (15 + 20 / 60, '15:20', OR)], 'Zeitstrahl von 13:50 bis 15:20',
    [(13 + 50 / 60, 14, '10 min', GR), (14, 15, '1 h', GR), (15, 15 + 20 / 60, '20 min', GR)], {13: '13:00', 14: '14:00', 15: '15:00', 16: '16:00'}), 'Erst zur vollen Stunde, dann ganze Stunden, dann der Rest.')
add(K + '03-groessen/05-geld-komma', 1, leiter(['€', 'ct'], ['100'], 'Euro und Cent mit der Umrechnungszahl 100') if False else reihe(['4,35 €', '4 € 35 ct', '435 ct'], 'Dreimal derselbe Betrag: mit Komma, gemischt und in Cent'),
    'Vor dem Komma stehen die Euro, die ersten zwei Stellen danach die Cent.')
add(K + '04-rechnen/03-schriftlich-dividieren', 3, punkte(4, 4, 3, '19 Punkte in vier Vierergruppen, 3 bleiben übrig'), '$19 : 4 = 4$ Rest $3$: Der Rest ist immer kleiner als die Zahl, durch die du teilst.')
add(K + '08-brueche/02-bruchteile-von-groessen', 1, balken([(5, 1, '1/5')], 'Streifen in fünf gleiche Teile, einer ist gefärbt'), 'Ein Fünftel von etwas: in $5$ gleiche Teile teilen, einen nehmen.')
add(K + '08-brueche/02-bruchteile-von-groessen', 2, balken([(5, 3, '3/5')], 'Streifen in fünf gleiche Teile, drei sind gefärbt'), 'Für $\\frac35$: durch den Nenner teilen, dann mit dem Zähler malnehmen.')
add(K + '08-brueche/02-bruchteile-von-groessen', 3, balken([(4, 3, '3/4'), (4, 4, 'Ganzes', OR, OR_H)], 'Drei Viertel und darunter das Ganze'), 'Kennst du den Teil, rechnest du erst auf ein Stück zurück und dann auf das Ganze.')
add(K + '08-brueche/03-bruch-als-quotient', 1, kreise([(4, 3), (4, 3), (4, 3), (4, 3)], 'Vier Personen bekommen je drei Viertel', ['3/4'] * 4), '$3$ Pizzen für $4$ Personen: Jede bekommt $\\frac34$, also ist $3 : 4 = \\frac34$.')
add(K + '08-brueche/03-bruch-als-quotient', 2, kreise([(4, 4), (4, 4), (4, 1)], 'Zwei ganze Kreise und ein Viertel', ['1', '1', '1/4']), '$\\frac94 = 2\\frac14$: Neun Viertel sind zwei Ganze und ein Viertel.')
add(K + '08-brueche/03-bruch-als-quotient', 3, strahl(0, 1, [0, .25, .5, .75, 1], [(.25, '1/4', BL), (.75, '3/4', OR)], 'Zahlenstrahl von 0 bis 1 mit Brüchen und Kommazahlen'), 'Jeder Bruch hat eine Stelle auf dem Zahlenstrahl und damit auch eine Kommazahl.')

# ================= Klasse 6 =================
K = 'klasse-6/'
rechtecke = []
x = 20
for a_, b_ in [(12, 1), (6, 2), (4, 3)]:
    rechtecke += [raster(x, 20, a_, b_, 15), text((x + a_ * 7.5, 82), f'{a_} · {b_}', 14, bold=True)]
    x += a_ * 15 + 25
add(K + '01-teiler/01-teiler-vielfache', 1, bild(400, 95, '12 Kästchen als Rechtecke 12 mal 1, 6 mal 2 und 4 mal 3', rechtecke), 'Jedes Rechteck aus $12$ Kästchen zeigt zwei Teiler von $12$.')
add(K + '01-teiler/01-teiler-vielfache', 2, strahl(0, 30, range(0, 31, 5), [(v, '', OR) for v in (0, 7, 14, 21, 28)], 'Sprünge in Siebenerschritten auf dem Zahlenstrahl', [(7 * i, 7 * i + 7, '+7', GR) for i in range(4)]),
    'Vielfache bekommst du durch gleich große Sprünge. Die Reihe hört nie auf.')
def faktorbaum():
    o = [text((190, 20), '84', 18, bold=True)]
    for p, q, t in [((180, 30), (130, 58), None), ((200, 30), (250, 58), None), ((120, 80), (80, 108), None), ((140, 80), (170, 108), None), ((240, 80), (215, 108), None), ((262, 80), (295, 108), None)]:
        o.append(line(p, q, GY, 1.8))
    o += [text((130, 70), '4', 17, bold=True), text((250, 70), '21', 17, bold=True)]
    for x_, v in [(75, '2'), (172, '2'), (212, '3'), (298, '7')]:
        o += [kreis((x_, 122), 14, OR_H, OR), text((x_, 122), v, 15, bold=True)]
    return bild(380, 145, 'Faktorbaum: 84 wird zerlegt in 2, 2, 3 und 7', o)
add(K + '01-teiler/03-primzahlen-primfaktoren', 2, faktorbaum(), 'So lange zerlegen, bis nur noch Primzahlen übrig sind: $84 = 2 \\cdot 2 \\cdot 3 \\cdot 7$.')
add(K + '01-teiler/04-ggt-kgv', 1, venn('3', '2 · 2', '5', ['12', '20'], 'Mengenbild der Primfaktoren von 12 und 20'), 'Gemeinsame Primfaktoren in der Mitte: $\\text{ggT}(12, 20) = 2 \\cdot 2 = 4$.')
add(K + '01-teiler/04-ggt-kgv', 2, strahl(0, 36, range(0, 37, 6), [(12, 'gemeinsam', RD), (24, 'gemeinsam', RD)], 'Vielfache von 4 und 6 als Sprünge, sie treffen sich bei 12',
    [(4 * i, 4 * i + 4, '4', BL) for i in range(6)] + [(6 * i, 6 * i + 6, '', OR) for i in range(4)]), 'Sprünge der Länge $4$ und $6$: Zuerst treffen sie sich beim kgV, hier bei $12$.')
B6 = K + '04-bruchdarstellungen/'
add(B6 + '02-vergleichen', 1, balken([(7, 3, '3/7'), (7, 5, '5/7')], 'Zwei Streifen mit Siebteln'), 'Gleiche Stücke: Wer mehr davon hat, hat mehr.')
add(B6 + '02-vergleichen', 2, balken([(4, 3, '3/4'), (8, 3, '3/8')], 'Drei Viertel und drei Achtel untereinander'), 'Gleich viele Stücke: Die größeren Stücke gewinnen. Größerer Nenner heißt kleineres Stück.')
add(B6 + '02-vergleichen', 3, balken([(3, 2, '2/3'), (5, 3, '3/5'), (15, 10, '10/15', OR, OR_H), (15, 9, '9/15', OR, OR_H)], 'Zwei Drittel und drei Fünftel, darunter beide als Fünfzehntel'), 'Erst gleich große Stücke machen, dann vergleichen.')
hundert = lambda k: [raster(120, 10, 10, 10, 14, WEISS, BL, .8)] + [rect(120 + (i // 10) * 14, 10 + (i % 10) * 14, 14, 14, BL_H, BL, .8) for i in range(k)]
add(B6 + '03-dezimalzahlen', 1, bild(380, 160, '100 Kästchen, 37 davon gefärbt', hundert(37)), '$0{,}37$ sind $37$ von $100$ Kästchen, also $\\frac{37}{100}$.')
add(B6 + '04-prozente', 1, bild(380, 160, '100 Kästchen, 25 davon gefärbt', hundert(25)), '$25\\,\\%$ heißt $25$ von $100$. Das ist dasselbe wie ein Viertel des Feldes.')
A6 = K + '05-addieren/'
add(A6 + '01-gleichnamig', 1, balken([(7, 2, '2/7'), (7, 3, '3/7', OR, OR_H), (7, 5, '5/7', GR, GR_H)], 'Zwei Siebtel plus drei Siebtel sind fünf Siebtel'), 'Siebtel plus Siebtel bleiben Siebtel. Nur die Zähler werden addiert.')
add(A6 + '01-gleichnamig', 2, balken([(8, 7, '7/8'), (8, 3, '−3/8', OR, OR_H), (8, 4, '4/8', GR, GR_H)], 'Sieben Achtel minus drei Achtel'), 'Beim Wegnehmen bleibt der Nenner ebenfalls gleich.')
add(A6 + '02-vielfaches', 1, balken([(3, 1, '1/3'), (6, 2, '2/6'), (6, 1, '1/6', OR, OR_H), (6, 3, '3/6', GR, GR_H)], 'Ein Drittel wird zu zwei Sechsteln, dann kommt ein Sechstel dazu'), 'Erst auf denselben Nenner erweitern: Ein Drittel sind zwei Sechstel.')
add(A6 + '03-beliebig', 1, balken([(2, 1, '1/2'), (3, 1, '1/3'), (6, 3, '3/6', OR, OR_H), (6, 2, '2/6', OR, OR_H)], 'Ein Halb und ein Drittel als Sechstel'), 'Halbe und Drittel passen erst zusammen, wenn beide als Sechstel geschrieben sind.')
add(A6 + '04-gemischte-zahlen', 1, kreise([(4, 4), (4, 3), (4, 4), (4, 2)], 'Ein Ganzes und drei Viertel sowie ein Ganzes und zwei Viertel', ['1', '3/4', '1', '2/4']), 'Ganze zu Ganzen, Brüche zu Brüchen. Mehr als $\\frac44$ ergibt ein weiteres Ganzes.')
add(A6 + '05-dezimalzahlen', 1, tafel(['', 'Z', 'E', 'z', 'h'], [['', '1', '2', '5', '0'], ['+', '', '3', '0', '8']], 'Stellenwerttafel: 12,50 und 3,08 stehen Komma unter Komma'), 'Komma unter Komma: Zehntel zu Zehnteln, Hundertstel zu Hundertsteln.')
M6 = K + '07-multiplizieren/'
add(M6 + '01-bruch-mal-zahl', 1, balken([(7, 2, '2/7'), (7, 6, '6/7', OR, OR_H)], 'Zwei Siebtel und darunter das Dreifache'), '$3 \\cdot \\frac27$: dreimal zwei Siebtel. Nur der Zähler wird malgenommen.')
add(M6 + '01-bruch-mal-zahl', 2, balken([(4, 3, '3/4')], 'Streifen in vier Teile, drei gefärbt'), '„$\\frac34$ von“ bedeutet: durch $4$ teilen, mal $3$ nehmen.')
add(M6 + '03-durch-brueche-teilen', 1, balken([(5, 4, '4/5'), (5, 2, '2/5', OR, OR_H)], 'Vier Fünftel geteilt durch zwei'), '$\\frac45 : 2$: Die vier Fünftel auf zwei verteilen, jeder bekommt zwei Fünftel.')
add(M6 + '03-durch-brueche-teilen', 2, balken([(4, 3, '3/4'), (8, 6, '6/8', OR, OR_H)], 'In drei Viertel passen sechs Achtel'), '$\\frac34 : \\frac18$ fragt: Wie oft passt ein Achtel in drei Viertel?')
zehntel = [rect(120 + i * 14, 10 + j * 14, 14, 14, GR_H if i < 4 and j < 3 else BL_H if i < 4 else OR_H if j < 3 else WEISS, BL, .8) for i in range(10) for j in range(10)]
add(M6 + '04-dezimalzahlen-multiplizieren', 2, bild(380, 160, 'Quadrat aus 100 Kästchen, 4 Spalten und 3 Zeilen überlappen', zehntel), '$0{,}4 \\cdot 0{,}3$: Die Überlappung sind $12$ von $100$ Kästchen.')
add(K + '08-daten/01-relative-haeufigkeit', 1, balken([(20, 7, '7/20')], '20 Felder, 7 gefärbt'), 'Relative Häufigkeit: Anteil der Treffer an allen, hier $7$ von $20$.')
add(K + '08-daten/02-gruppen-vergleichen', 1, balken([(20, 12, '6a'), (25, 14, '6b', OR, OR_H)], 'Zwei gleich lange Streifen mit verschiedener Teilung'), 'Verschieden große Gruppen vergleichst du über die **Anteile**, nicht über die Anzahlen.')

# ================= Klasse 7 =================
K = 'klasse-7/'
add(K + '00-grundlagen/01-bruchrechnung', 1, balken([(2, 1, '1/2'), (4, 1, '1/4', OR, OR_H), (4, 3, '3/4', GR, GR_H)], 'Ein Halb plus ein Viertel sind drei Viertel'), 'Addieren und Subtrahieren geht nur mit gleich großen Stücken.')
add(K + '00-grundlagen/02-ganze-zahlen', 1, strahl(-5, 5, range(-5, 6), [(-3, 'Start', BL), (2, 'Ziel', OR)], 'Sprung von minus 3 um 5 nach rechts', [(-3, 2, '+5', GR)]), 'Plus heißt nach rechts, minus heißt nach links.')
add(K + '00-grundlagen/04-haeufigkeiten-dreisatz', 1, balken([(10, 3, '3/10')], 'Zehn Felder, drei gefärbt'), 'Relative Häufigkeit = absolute Häufigkeit geteilt durch die Gesamtzahl.')
add(K + '04-rationale-zahlen/03-multiplizieren-dividieren', 1, tafel(['·', '+', '−'], [['+', '+', '−'], ['−', '−', '+']], 'Vorzeichentabelle beim Multiplizieren'), 'Gleiche Vorzeichen ergeben plus, verschiedene ergeben minus. Beim Teilen genauso.')
add(K + '05-terme/01-aufstellen', 1, bild(380, 110, 'Streichholzfiguren mit einem, zwei und drei Quadraten',
    [t for n, x0 in [(1, 20), (2, 100), (3, 225)] for t in [line((x0 + i * 40, 20), (x0 + i * 40 + 34, 20), OR, 4) for i in range(n)] + [line((x0 + i * 40, 62), (x0 + i * 40 + 34, 62), OR, 4) for i in range(n)]
     + [line((x0 - 3 + i * 40, 24), (x0 - 3 + i * 40, 58), OR, 4) for i in range(n + 1)] + [text((x0 + n * 20 - 3, 90), f'n = {n}', 14, bold=True)]]),
    'Jedes neue Quadrat braucht drei Hölzer mehr: Für $n$ Quadrate sind es $3n + 1$. So entsteht ein Term.')
plaettchen = [rect(20 + i * 70, 20, 60, 24, OR_H, OR) for i in range(3)] + [text((50 + i * 70, 32), 'x', 15, italic=True) for i in range(3)] + [rect(250 + i * 30, 20, 24, 24, LIGHT) for i in range(2)] + [text((262 + i * 30, 32), '1', 14) for i in range(2)]
add(K + '05-terme/02-vereinfachen', 1, bild(380, 62, 'Drei x-Streifen und zwei Einerplättchen', plaettchen), 'Gleichartiges zählt man zusammen: $x + x + x + 1 + 1 = 3x + 2$. Streifen und Einer bleiben getrennt.')
add(K + '05-terme/03-klammern', 1, flaechen([('b', 150), ('c', 90)], [('a', 70)], [['a · b', 'a · c']], 'Rechteck aus zwei Teilen zum Distributivgesetz'), 'Die ganze Fläche ist $a(b + c)$, die beiden Teile sind $ab + ac$.')
add(K + '05-terme/04-binomisch', 1, flaechen([('a', 120), ('b', 60)], [('a', 120), ('b', 60)], [['a²', 'ab'], ['ab', 'b²']], 'Quadrat mit der Seite a plus b in vier Teilen'), '$(a + b)^2 = a^2 + 2ab + b^2$: Das Rechteck $ab$ kommt **zweimal** vor.')
add(K + '05-terme/04-binomisch', 2, flaechen([('a − b', 90), ('b', 50)], [('a − b', 90), ('b', 50)], [['(a−b)²', ''], ['', 'b²']], 'Großes Quadrat mit zwei Teilquadraten'), 'Nimmst du vom großen Quadrat $a^2$ das kleine $b^2$ weg, lassen sich die Reste zu $(a+b)(a-b)$ zusammenlegen.')
Gl = K + '06-gleichungen/'
add(Gl + '01-umformen', 1, waage(['x', '1', '1'], ['1', '1', '1', '1', '1'], 'Waage im Gleichgewicht: x und zwei Einer links, fünf Einer rechts'), 'Eine Gleichung ist eine Waage. Nimmst du auf **beiden** Seiten gleich viel weg, bleibt sie im Gleichgewicht.')
add(Gl + '01-umformen', 2, waage(['x', 'x', '1'], ['x', '1', '1', '1'], 'Waage mit x auf beiden Seiten'), 'Steht $x$ auf beiden Seiten, nimm zuerst auf beiden Seiten gleich viele $x$ weg.')
add(Gl + '02-klammern', 1, flaechen([('x', 150), ('4', 90)], [('3', 70)], [['3x', '12']], 'Rechteck zu 3 mal x plus 4'), '$3 \\cdot (x + 4) = 3x + 12$: Der Faktor gilt für **jeden** Summanden in der Klammer.')
add(Gl + '03-sachaufgaben', 1, reihe(['Text', 'x wählen', 'Gleichung', 'lösen', 'Probe'], 'Ablauf einer Sachaufgabe in fünf Schritten'), 'Lege zuerst fest, wofür $x$ steht. Die Probe machst du am **Text**.')
W = K + '07-wahrscheinlichkeit/'
def rad(farben, label):
    c, o = (190, 85), []
    n = len(farben)
    for i, fa in enumerate(farben):
        p, q = pt(c, 90 - i * 360 / n, 70), pt(c, 90 - (i + 1) * 360 / n, 70)
        o.append(pfad(f'M{c[0]} {c[1]}L{p[0]:.1f} {p[1]:.1f}A70 70 0 0 1 {q[0]:.1f} {q[1]:.1f}Z', fa, TX, 1.6))
    o += [pfeil((190, 85), (222, 42), TX, 3), dot(c, 6)]
    return bild(380, 165, label, o)
r_, b_, g_ = '#ffc9c9', BL_H, GR_H
add(W + '01-zufallsexperimente', 1, rad([r_, b_, g_, r_, b_, r_], 'Glücksrad mit sechs gleich großen Feldern: drei rot, zwei blau, eines grün'), 'Ergebnisse sind alles, was herauskommen kann. Hier: rot, blau oder grün.')
add(W + '02-relative-haeufigkeit', 2, (lambda: (lambda a: (a.out.append(line(a.p(0, .5), a.p(10, .5), OR, 2, '6 4')), a.graph(lambda x: .5 + .42 * math.sin(3.1 * x) * math.exp(-.35 * x), .2, 10, BL, 2.2), a.svg('Relative Häufigkeit schwankt und nähert sich 0,5'))[2])(Achsen(-.4, 10.6, -.1, 1.15, xt=2, yt=1)))(),
    'Schema: Bei wenigen Würfen schwankt die relative Häufigkeit stark, bei vielen pendelt sie sich bei der Wahrscheinlichkeit ein.')
add(W + '03-laplace', 1, rad([r_, b_, b_, b_, r_, b_, b_, b_], 'Glücksrad mit acht Feldern, zwei rot'), 'Gleich große Felder: Wahrscheinlichkeit = günstige durch alle. Für Rot $\\frac28$.')
add(W + '03-laplace', 2, balken([(8, 2, 'E'), (8, 6, 'nicht E', OR, OR_H)], 'Ereignis und Gegenereignis ergänzen sich zum Ganzen'), 'Ereignis und Gegenereignis ergeben zusammen $1$.')

# ================= Klasse 8 und 9 =================
K = 'klasse-8/'
L.append((K + '00-grundlagen/02-zuordnungen', 1, plot('-1, 10, -2, 20', ['f(x) = a*x | a = 2'], 'Proportional: Gerade durch den Ursprung.', 'f')))
L.append((K + '00-grundlagen/02-zuordnungen', 2, plot('-1, 14, -2, 26', ['f(x) = a/x | a = 24'], 'Antiproportional: Das Produkt bleibt gleich.', 'f')))
add(K + '00-grundlagen/03-prozente', 1, balken([(10, 3, '30 %')], 'Zehn Felder, drei gefärbt'), 'Grundwert = ganzer Streifen, Prozentwert = gefärbter Teil, Prozentsatz = Anteil.')
add(K + '00-grundlagen/04-wahrscheinlichkeit', 2, rad([r_, b_, b_, g_, r_], 'Glücksrad mit fünf Feldern'), 'Laplace: Alle Felder sind gleich groß, also zählt nur die Anzahl.')
L.append((K + '04-lgs/01-gleichsetzen-einsetzen', 1, plot('-4, 8, -4, 10', ['f(x) = m*x + b | m = 1, b = 1', 'g(x) = 7 - x'], 'Die Lösung des Systems ist der Schnittpunkt: Dort erfüllen $x$ und $y$ beide Gleichungen.', 'f')))
L.append((K + '04-lgs/02-additionsverfahren', 1, plot('-4, 8, -5, 9', ['f(x) = 5 - x', 'g(x) = x - 1'], 'Beim Addieren von $y = 5 - x$ und $y = x - 1$ fällt $x$ weg. Am Graphen ist es der Schnittpunkt.')))
L.append((K + '05-bruchgleichungen/01-bruchterme', 2, plot('-5, 9, -8, 8', ['f(x) = 1/(x - a) | a = 2'], 'Bei $x = a$ wäre der Nenner null. Dort hat der Graph eine Lücke: Diese Zahl gehört nicht zur Definitionsmenge.', 'f')))
add(K + '05-bruchgleichungen/02-erweitern-kuerzen', 2, reihe(['Faktoren suchen', 'gemeinsame streichen', 'Rest notieren'], 'Vorgehen beim Kürzen in drei Schritten'), 'Gekürzt werden darf nur aus **Produkten**, nie aus Summen.')
add(K + '05-bruchgleichungen/03-bruchgleichungen-loesen', 1, reihe(['D bestimmen', '· Nenner', 'lösen', 'mit D prüfen'], 'Vorgehen bei Bruchgleichungen'), 'Erst die verbotenen Zahlen festhalten, sonst rutscht eine Scheinlösung durch.')
add(K + '05-bruchgleichungen/04-sachaufgaben', 1, balken([(3, 1, 'A: 1/3'), (6, 1, 'B: 1/6', OR, OR_H), (6, 3, 'A+B', GR, GR_H)], 'Anteile der Arbeit, die zwei Personen in einer Stunde schaffen'), 'Rechne mit dem Anteil pro Stunde: Wer $3$ Stunden braucht, schafft in einer Stunde $\\frac13$.')

K = 'klasse-9/'
L.append((K + '00-grundlagen/01-lineare-funktionen', 1, plot('-5, 5, -6, 8', ['f(x) = m*x + b | m = 2, b = 1'], '$m$ ist die Steigung, $b$ der $y$-Achsenabschnitt.', 'f')))
L.append((K + '00-grundlagen/01-lineare-funktionen', 3, plot('-5, 7, -6, 8', ['f(x) = 2x - 4', 'g(x) = -x + 5'], 'Nullstelle: Schnitt mit der $x$-Achse. Schnittpunkt: beide Terme gleichsetzen.')))
L.append((K + '00-grundlagen/02-gleichungen-lgs', 3, plot('-4, 8, -4, 10', ['f(x) = 2x - 1', 'g(x) = -x + 8'], 'Ein lineares Gleichungssystem lösen heißt: den Schnittpunkt der Geraden finden.')))
add(K + '00-grundlagen/04-binomische-formeln', 1, flaechen([('c', 130), ('d', 70)], [('a', 90), ('b', 60)], [['ac', 'ad'], ['bc', 'bd']], 'Rechteck in vier Teilen zum Ausmultiplizieren'), '$(a + b)(c + d)$: jeder mit jedem, vier Teilflächen.')
add(K + '00-grundlagen/04-binomische-formeln', 2, flaechen([('a', 120), ('b', 60)], [('a', 120), ('b', 60)], [['a²', 'ab'], ['ab', 'b²']], 'Quadrat zur ersten binomischen Formel'), 'Das Bild zur ersten Formel: vier Teile, $ab$ zweimal.')
add(K + '02-wurzeln/01-quadratwurzeln', 1, *geo2_svgs.B['quadrat'])
add(K + '02-wurzeln/01-quadratwurzeln', 3, strahl(4, 5, [4, 4.2, 4.4, 4.6, 4.8, 5], [(20 ** .5, '√20', OR)], 'Wurzel 20 liegt zwischen 4 und 5'), '$16 < 20 < 25$, also liegt $\\sqrt{20}$ zwischen $4$ und $5$.')
mengen = [rect(20, 15, 340, 160, '#f3d9fa', PU), rect(35, 45, 240, 120, OR_H, OR), rect(50, 75, 160, 80, GR_H, GR), rect(65, 105, 80, 40, LIGHT, BL),
          text((105, 125), 'ℕ', 20, bold=True), text((175, 92), 'ℤ', 20, bold=True), text((240, 62), 'ℚ', 20, bold=True), text((320, 32), 'ℝ', 20, bold=True), text((318, 110), 'irrational', 13, PU)]
add(K + '02-wurzeln/02-irrationale-zahlen', 1, bild(380, 185, 'Zahlenmengen ineinander: natürliche, ganze, rationale und reelle Zahlen', mengen), 'Jede Menge steckt in der nächsten. Die irrationalen Zahlen liegen in $\\mathbb R$, aber nicht in $\\mathbb Q$.')
w2 = [rect(110, 40, 100, 100, LIGHT), line((110, 140), (210, 40), OR, 3.5), pfad('M210 40A141.4 141.4 0 0 1 251.4 140', stroke=OR, sw=1.8, dash='5 4'), line((90, 140), (300, 140), TX, 1.6),
      text((110, 156), '0', 14), text((210, 156), '1', 14), dot((251.4, 140), 5, OR), text((254, 160), '√2', 16, OR, bold=True), text((145, 80), '√2', 16, OR, bold=True)]
add(K + '02-wurzeln/02-irrationale-zahlen', 3, bild(380, 175, 'Die Diagonale des Einheitsquadrats wird auf den Zahlenstrahl übertragen', w2), '$\\sqrt2$ hat einen festen Platz auf dem Zahlenstrahl, aber keine abbrechende oder periodische Dezimalzahl.')
add(K + '02-wurzeln/04-heron-verfahren', 1, bild(380, 145, 'Ein langes Rechteck und daneben ein fast quadratisches mit gleichem Flächeninhalt', [rect(20, 70, 180, 40, LIGHT), text((110, 90), 'A', 16, bold=True), pfeil((210, 90), (240, 90), GR), rect(255, 48, 88, 82, OR_H, OR), text((299, 90), 'A', 16, bold=True), text((299, 25), 'fast ein Quadrat', 13, OR)]),
    'Heron: Die Fläche bleibt, die Seiten werden gemittelt. So nähert sich das Rechteck dem Quadrat mit der Seite $\\sqrt A$.')
L.append((K + '05-quadratische-gleichungen/01-einfache-faelle', 1, plot('-6, 6, -4, 20', ['f(x) = x^2', 'g(x) = c | c = 9'], '$x^2 = c$ hat für $c > 0$ **zwei** Lösungen, für $c = 0$ eine und für $c < 0$ keine.', 'g')))
L.append((K + '05-quadratische-gleichungen/06-anwendungen', 2, plot('-0.5, 5, -2, 22', ['f(x) = -5x^2 + v*x + 1 | v = 18'], 'Flugbahn eines Balls: Höhe über der Zeit. Die positive Nullstelle ist der Aufprall.', 'f')))
add(K + '07-potenzen/01-zehnerpotenzen', 2, bild(380, 90, 'Das Komma von 45000 wandert um vier Stellen', [text((95, 45), '45 000', 24, bold=True), pfeil((160, 45), (215, 45), GR), text((290, 45), '4,5 · 10⁴', 24, OR, bold=True), text((188, 72), '4 Stellen', 13, GR)]),
    'Der Exponent zählt, um wie viele Stellen das Komma wandert.')
add(K + '07-potenzen/02-potenzgesetze', 1, bild(380, 80, 'a hoch 3 mal a hoch 2 ausgeschrieben sind fünf Faktoren a', [rect(20 + i * 62, 22, 50, 36, LIGHT if i < 3 else OR_H, BL if i < 3 else OR) for i in range(5)] + [text((45 + i * 62, 40), 'a', 18, italic=True, bold=True) for i in range(5)]),
    '$a^3 \\cdot a^2$: erst drei, dann zwei Faktoren, zusammen $a^5$. Die Exponenten werden addiert.')
add(K + '07-potenzen/03-negative-rationale-exponenten', 1, leiter(['8', '4', '2', '1', '½'], ['½'] * 4, 'x') if False else reihe(['2³ = 8', '2² = 4', '2¹ = 2', '2⁰ = 1', '2⁻¹ = ½'], 'Zweierpotenzen mit fallendem Exponenten'),
    'Von Kasten zu Kasten wird durch $2$ geteilt. So ergeben sich $2^0$ und die negativen Exponenten von selbst.')

# ================= Stochastik Oberstufe =================
L_ = [('klasse-10/05-bedingte-wahrscheinlichkeit/01-vierfeldertafel', 1, tafel(['', 'B', 'nicht B', 'Summe'], [['A', '·', '·', 'A'], ['nicht A', '·', '·', 'nicht A'], ['Summe', 'B', 'nicht B', 'alle']], 'Aufbau einer Vierfeldertafel'), 'Vier Felder innen, die Summen am Rand. Jede Zeile und jede Spalte muss aufgehen.'),
      ('klasse-10/05-bedingte-wahrscheinlichkeit/01-vierfeldertafel', 3, tafel(['', 'B', 'nicht B', 'Summe'], [['A', '12', '8', '20'], ['nicht A', '18', '22', '40'], ['Summe', '30', '30', '60']], 'Vierfeldertafel, die Zeile A ist markiert', mark={(1, 1), (1, 3)}), 'Bedingt auf $A$: Du schaust nur in die Zeile $A$. $P_A(B) = \\frac{12}{20}$.'),
      ('klasse-10/05-bedingte-wahrscheinlichkeit/03-formel-unabhaengigkeit', 1, baum([('A', 'P(A)'), ('Ā', '')], [[('B', 'P_A(B)'), ('B̄', '')], [('B', ''), ('B̄', '')]], 'Baumdiagramm mit bedingten Wahrscheinlichkeiten auf der zweiten Stufe'), 'Auf der zweiten Stufe stehen bedingte Wahrscheinlichkeiten: $P(A \\cap B) = P(A) \\cdot P_A(B)$.'),
      ('klasse-10/05-bedingte-wahrscheinlichkeit/03-formel-unabhaengigkeit', 2, flaechen([('B', 90), ('nicht B', 150)], [('A', 60), ('nicht A', 100)], [['', ''], ['', '']], 'Flächenbild zweier unabhängiger Ereignisse'), 'Unabhängig: Der Anteil von $B$ ist in beiden Zeilen gleich groß, die Trennlinie läuft gerade durch.')]
for d, a, c, s in L_:
    add(d, a, c, s)
W12 = 'klasse-12/08-wahrscheinlichkeit/'
add(W12 + '01-mehrstufig', 1, baum([('R', '3/5'), ('B', '2/5')], [[('R', '3/5'), ('B', '2/5')]] * 2, 'Baumdiagramm mit Zurücklegen: 3 rote, 2 blaue Kugeln'), 'Mit Zurücklegen bleiben die Wahrscheinlichkeiten auf jeder Stufe gleich. Beispiel: $3$ rote, $2$ blaue Kugeln.')
add(W12 + '01-mehrstufig', 2, baum([('R', '3/5'), ('B', '2/5')], [[('R', '2/4'), ('B', '2/4')], [('R', '3/4'), ('B', '1/4')]], 'Baumdiagramm ohne Zurücklegen'), 'Ohne Zurücklegen fehlt beim zweiten Zug eine Kugel: Nenner und Zähler ändern sich.')
add(W12 + '02-vierfeldertafel', 1, tafel(['', 'B', 'nicht B', 'Summe'], [['A', '0,12', '0,28', '0,4'], ['nicht A', '0,18', '0,42', '0,6'], ['Summe', '0,3', '0,7', '1']], 'Vierfeldertafel mit Wahrscheinlichkeiten'), 'In der Mitte stehen Schnittwahrscheinlichkeiten, am Rand die einfachen.')
add(W12 + '02-vierfeldertafel', 2, baum([('A', '0,4'), ('Ā', '0,6')], [[('B', '0,3'), ('B̄', '0,7')]] * 2, 'Baumdiagramm mit zwei Stufen'), 'Im Baum steht die bedingte Wahrscheinlichkeit direkt am zweiten Ast.')
add(W12 + '03-erwartungswert', 1, histo(6, .35, lambda k: False, 'Säulendiagramm einer Verteilung'), 'Der Erwartungswert ist der Schwerpunkt der Verteilung: Dort wäre das Diagramm im Gleichgewicht.')
add(W12 + '04-streuung', 1, bild(380, 130, 'Zwei Verteilungen mit gleichem Mittelwert: eine schmal, eine breit',
    [rect(30 + i * 22, 100 - h, 18, h, LIGHT) for i, h in enumerate([0, 8, 28, 70, 28, 8, 0]) if h] + [rect(215 + i * 22, 100 - h, 18, h, OR_H, OR) for i, h in enumerate([18, 24, 30, 34, 30, 24, 18])]
    + [text((106, 118), 'kleine Streuung', 13, BL, bold=True), text((291, 118), 'große Streuung', 13, OR, bold=True)]),
    'Beide haben denselben Erwartungswert. Die Standardabweichung misst, wie weit die Werte um ihn verteilt sind.')
W13 = 'klasse-13/01-binomialverteilung/'
add(W13 + '01-bernoulli', 1, baum([('T', 'p'), ('N', '1−p')], [[('T', 'p'), ('N', '1−p')]] * 2, 'Baumdiagramm einer Bernoulli-Kette der Länge 2'), 'Bernoulli-Kette: auf jeder Stufe nur Treffer oder Niete, immer mit derselben Wahrscheinlichkeit.')
add(W13 + '01-bernoulli', 3, histo(10, .3, lambda k: k == 3, 'Binomialverteilung mit n = 10 und p = 0,3, die Säule bei 3 ist markiert'), 'Eine Säule ist eine Wahrscheinlichkeit $P(X = k)$, hier $n = 10$, $p = 0{,}3$, $k = 3$.')
add(W13 + '02-kumuliert', 1, histo(12, .4, lambda k: k <= 4, 'Säulen von 0 bis 4 markiert', (0, 4, 'X ≤ 4')), 'Höchstens $k$: alle Säulen von $0$ bis $k$ addieren.')
add(W13 + '02-kumuliert', 2, histo(12, .4, lambda k: 5 <= k <= 8, 'Säulen von 5 bis 8 markiert', (5, 8, '5 ≤ X ≤ 8')), '$P(a \\le X \\le b) = P(X \\le b) - P(X \\le a - 1)$.')
add(W13 + '04-sigma-prognose', 1, histo(30, .5, lambda k: 13 <= k <= 17, 'Binomialverteilung, der Bereich um den Erwartungswert ist markiert', (13, 17, 'μ ± σ')), 'Rund $68\\,\\%$ der Ergebnisse liegen im Bereich $\\mu \\pm \\sigma$.')
def interv():
    o = [line((20, 90), (360, 90), TX, 1.6), line((190, 25), (190, 95), OR, 2, '6 4'), text((190, 15), 'p', 17, OR, italic=True, bold=True)]
    for y, m, ok in [(38, 180, True), (56, 215, True), (74, 270, False)]:
        o += [line((m - 45, y), (m + 45, y), BL if ok else RD, 4), dot((m, y), 4.5, BL if ok else RD)]
    o += [text((190, 112), 'Intervalle aus drei Stichproben', 13, GY)]
    return bild(380, 125, 'Drei Konfidenzintervalle, zwei enthalten den wahren Anteil, eines nicht', o)
add('klasse-13/02-konfidenzintervalle/01-sigma-regeln', 1, interv(), 'Jede Stichprobe liefert ein anderes Intervall. Die meisten enthalten das wahre $p$, aber nicht alle.')

if __name__ == '__main__':
    schreiben(L)
