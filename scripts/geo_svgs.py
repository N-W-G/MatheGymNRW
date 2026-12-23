# Bilder zur Geometrie, Klasse 5–7. Aufruf im Projektordner: PYTHONPATH=scripts python scripts/geo_svgs.py
# Setzt jedes Bild vor das „Vorgemacht“ des genannten Abschnitts, zwischen <!-- bild:geo-N --> … <!-- /bild:geo-N -->.
# Erneuter Aufruf ersetzt die Bilder. Bilder verraten kein Ergebnis aus „Vorgemacht“.
import math
import re
from svgkit import (svg, line, poly, text, dot, pt, wedge, right, ticks, f,
                    BL, OR, GR, PU, RD, TX, GY, LIGHT)

WEISS = '#fff'; OR_H = '#ffe3d3'; GR_H = '#d8f0dc'; BL_H = '#cfd9ff'


def bild(w, h, label, *teile):
    flach = []
    for t in teile:
        flach += t if isinstance(t, list) else [t]
    return svg(w, h, label, flach)


def rect(x, y, w, h, fill='none', stroke=BL, sw=2.5, dash=None):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], stroke, fill, sw, dash)


def kreis(c, r, fill='none', stroke=BL, sw=2.5):
    return f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def pfad(d, fill='none', stroke=BL, sw=2.5, dash=None):
    s = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{s}/>'


def pfeil(p, q, color=TX, sw=1.8, beide=False):
    out = [line(p, q, color, sw)]
    for a, b in ((p, q), (q, p)) if beide else ((p, q),):
        w = math.degrees(math.atan2(-(a[1] - b[1]), a[0] - b[0]))
        for d in (-28, 28):
            out.append(line(b, pt(b, w + d, 8), color, sw))
    return ''.join(out)


def quader(x, y, w, h, d, farben=(LIGHT, BL_H, WEISS), stroke=BL, verdeckt=True):
    """Schrägbild; (x, y) = vorne links unten, d = Tiefe (wird halbiert unter 45° gezeichnet)."""
    t = d * .5 * .7071
    A, B, C, D = (x, y), (x + w, y), (x + w, y - h), (x, y - h)
    E, F, G, H = [(p[0] + t, p[1] - t) for p in (A, B, C, D)]
    vorn, seite, oben = farben
    out = [poly([A, B, C, D], stroke, vorn), poly([B, F, G, C], stroke, seite), poly([D, C, G, H], stroke, oben)]
    if verdeckt:
        out += [line(A, E, stroke, 1.3, '4 4'), line(E, F, stroke, 1.3, '4 4'), line(E, H, stroke, 1.3, '4 4')]
    return ''.join(out)


def raster(x, y, nx, ny, s, fill=LIGHT, stroke=BL, sw=1):
    return ''.join(rect(x + i * s, y + j * s, s, s, fill, stroke, sw) for i in range(nx) for j in range(ny))


def wuerfelberg(x, y, l, b, h, s, farben=(LIGHT, BL_H, WEISS), stroke=BL):
    """Quader aus l·b·h Einheitswürfeln, sichtbare Flächen mit Fugen."""
    t = s * .5 * .7071
    out = [quader(x, y, l * s, h * s, b * s, farben, stroke, False)]
    for i in range(1, l):
        out += [line((x + i * s, y), (x + i * s, y - h * s), stroke, 1),
                line((x + i * s, y - h * s), (x + i * s + b * t, y - h * s - b * t), stroke, 1)]
    for j in range(1, h):
        out += [line((x, y - j * s), (x + l * s, y - j * s), stroke, 1),
                line((x + l * s, y - j * s), (x + l * s + b * t, y - j * s - b * t), stroke, 1)]
    for k in range(1, b):
        out += [line((x + k * t, y - h * s - k * t), (x + l * s + k * t, y - h * s - k * t), stroke, 1),
                line((x + l * s + k * t, y - k * t), (x + l * s + k * t, y - h * s - k * t), stroke, 1)]
    return ''.join(out)


def netz(x, y, a, b, c, namen=False):
    """Netz eines Quaders: Streifen aus vier Rechtecken, Deckel oben und unten. Gleiche Farbe = gleich groß."""
    out = [rect(x, y + c, a, b, LIGHT), rect(x + a, y + c, c, b, OR_H, OR), rect(x + a + c, y + c, a, b, LIGHT),
           rect(x + 2 * a + c, y + c, c, b, OR_H, OR), rect(x, y, a, c, GR_H, GR), rect(x, y + c + b, a, c, GR_H, GR)]
    if namen:
        out += [text((x + a / 2, y + c + b + c + 13), 'a', italic=True), text((x - 11, y + c + b / 2), 'b', italic=True),
                text((x - 11, y + c / 2), 'c', italic=True)]
    return ''.join(out)


def kugel(cx, cy, r):
    return (kreis((cx, cy), r, LIGHT)
            + f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{r}" ry="{f(r * .32)}" fill="none" stroke="{BL}" stroke-width="1.3" stroke-dasharray="4 4"/>')


def zylinder(cx, y, r, h):
    ry = r * .32
    return (pfad(f'M{f(cx - r)} {f(y - h)}V{f(y)}A{r} {f(ry)} 0 0 0 {f(cx + r)} {f(y)}V{f(y - h)}', LIGHT)
            + pfad(f'M{f(cx - r)} {f(y)}A{r} {f(ry)} 0 0 1 {f(cx + r)} {f(y)}', sw=1.3, dash='4 4')
            + f'<ellipse cx="{f(cx)}" cy="{f(y - h)}" rx="{r}" ry="{f(ry)}" fill="{BL_H}" stroke="{BL}" stroke-width="2.5"/>')


def kegel(cx, y, r, h):
    ry = r * .32
    return (pfad(f'M{f(cx)} {f(y - h)}L{f(cx - r)} {f(y)}A{r} {f(ry)} 0 0 0 {f(cx + r)} {f(y)}Z', LIGHT)
            + pfad(f'M{f(cx - r)} {f(y)}A{r} {f(ry)} 0 0 1 {f(cx + r)} {f(y)}', sw=1.3, dash='4 4'))


def pyramide(x, y, a, h):
    t = a * .5 * .7071
    A, B, C, D = (x, y), (x + a, y), (x + a + t, y - t), (x + t, y - t)
    S = (x + (a + t) / 2, y - t / 2 - h)
    return (poly([A, B, S], BL, LIGHT) + poly([B, C, S], BL, BL_H)
            + line(A, D, BL, 1.3, '4 4') + line(D, C, BL, 1.3, '4 4') + line(D, S, BL, 1.3, '4 4'))


def prisma(x, y, a, h, d):
    t = d * .5 * .7071
    A, B, C = (x, y), (x + a, y), (x + a / 2, y - h)
    D, E, F = [(p[0] + t, p[1] - t) for p in (A, B, C)]
    return (poly([A, B, C], BL, LIGHT) + poly([B, E, F, C], BL, BL_H)
            + line(A, D, BL, 1.3, '4 4') + line(D, E, BL, 1.3, '4 4') + line(D, F, BL, 1.3, '4 4'))


B = {}

# ---- Ebene Figuren und Körper ----
ecken = lambda cx, cy, r, n, a0: [pt((cx, cy), a0 + 360 / n * i, r) for i in range(n)]
formen = []
for P, name in [(ecken(65, 62, 46, 3, 90), 'Dreieck'), ([(150, 25), (228, 25), (228, 103), (150, 103)], 'Quadrat'),
                ([(262, 40), (366, 40), (366, 100), (262, 100)], 'Rechteck'), (ecken(65, 185, 42, 5, 90), 'Fünfeck'),
                (ecken(190, 185, 42, 6, 0), 'Sechseck')]:
    formen += [poly(P, BL, LIGHT)] + [dot(p, 4, OR) for p in P]
    x = sum(p[0] for p in P) / len(P)
    formen.append(text((x, 122 if P[0][1] < 120 else 242), name, 14))
formen += [kreis((314, 185), 42, LIGHT), text((314, 242), 'Kreis', 14)]
B['formen'] = (bild(380, 256, 'Dreieck, Quadrat, Rechteck, Fünfeck, Sechseck und Kreis, die Ecken sind markiert', formen),
               'Die orangen Punkte sind die Ecken. Der Kreis hat keine.')

koerper = [quader(22, 92, 58, 58, 58), text((64, 114), 'Würfel', 14),
           quader(136, 92, 86, 46, 58), text((189, 114), 'Quader', 14),
           pyramide(272, 92, 62, 70), text((313, 114), 'Pyramide', 14),
           zylinder(58, 214, 32, 62), text((58, 244), 'Zylinder', 14),
           kegel(186, 214, 36, 72), text((186, 244), 'Kegel', 14),
           kugel(316, 182, 40), text((316, 244), 'Kugel', 14)]
B['koerper'] = (bild(380, 258, 'Würfel, Quader, Pyramide, Zylinder, Kegel und Kugel als Schrägbild', koerper),
                'Gestrichelte Linien sind Kanten, die man eigentlich nicht sehen kann.')

B['flaechen'] = (bild(380, 258, 'Sieben Körper: Würfel, Quader, Prisma und Pyramide sind eckig, Zylinder, Kegel und Kugel rund',
                      quader(12, 92, 50, 50, 50), text((46, 112), 'Würfel', 14), quader(100, 92, 66, 40, 50), text((142, 112), 'Quader', 14),
                      prisma(200, 92, 54, 50, 56), text((237, 112), 'Prisma', 14), pyramide(292, 92, 54, 64), text((329, 112), 'Pyramide', 14),
                      zylinder(70, 214, 32, 62), text((70, 244), 'Zylinder', 14), kegel(190, 214, 36, 72), text((190, 244), 'Kegel', 14),
                      kugel(308, 182, 40), text((308, 244), 'Kugel', 14)),
                 'Oben haben alle Körper nur ebene Flächen. Unten hat jeder eine gekrümmte Fläche.')

B['ekf'] = (bild(380, 200, 'Quader, an dem eine Ecke, eine Kante und eine Fläche beschriftet sind',
                 quader(105, 170, 140, 90, 100), line((105, 170), (245, 170), OR, 5), dot((105, 80), 7, RD),
                 text((52, 55), 'Ecke', color=RD, bold=True), pfeil((66, 62), (98, 76), RD),
                 text((175, 190), 'Kante', color=OR, bold=True), text((175, 125), 'Fläche', color=BL, bold=True)),
            'An einer Kante stoßen zwei Flächen zusammen, an einer Ecke mehrere Kanten.')

haus = [(40, 170), (40, 90), (95, 40), (150, 90), (150, 170)]
B['sym'] = (bild(380, 210, 'Ein Haus mit einer Symmetrieachse und ein Rechteck mit zwei Symmetrieachsen',
                 poly(haus, BL, LIGHT), rect(80, 130, 30, 40, WEISS), line((95, 22), (95, 188), RD, 2, '7 5'),
                 rect(215, 75, 130, 80, LIGHT), line((280, 55), (280, 175), RD, 2, '7 5'), line((198, 115), (362, 115), RD, 2, '7 5'),
                 text((95, 202), '1 Achse', 14), text((280, 202), '2 Achsen', 14)),
            'Faltest du entlang einer roten Achse, liegen beide Hälften genau aufeinander.')

# ---- Strecken ----
lineal = [rect(30, 92, 320, 46, '#fdf1c7', '#b08900', 1.5)]
for mm in range(71):
    x = 50 + mm * 4
    lineal.append(line((x, 92), (x, 92 + (14 if mm % 10 == 0 else 10 if mm % 5 == 0 else 6)), TX, 1))
    if mm % 10 == 0:
        lineal.append(text((x, 120), str(mm // 10), 12))
B['lineal'] = (bild(380, 150, 'Eine Strecke AB liegt über einem Lineal, A genau bei 0', lineal,
                    line((50, 70), (50 + 56 * 4, 70), BL, 3.5), dot((50, 70), 5), dot((274, 70), 5),
                    line((50, 70), (50, 92), GY, 1, '3 3'), line((274, 70), (274, 92), GY, 1, '3 3'),
                    text((50, 50), 'A', italic=True), text((274, 50), 'B', italic=True)),
               'Lege die Null an den ersten Endpunkt, nicht den Rand des Lineals. Am zweiten Endpunkt liest du ab.')

P, Q, R = (60, 150), (320, 130), (170, 35)
B['dreipunkte'] = (bild(380, 185, 'Drei Punkte A, B und C, paarweise durch Strecken verbunden', line(P, Q), line(Q, R, OR), line(R, P, GR),
                        dot(P, 5), dot(Q, 5), dot(R, 5), text((44, 163), 'A', italic=True), text((338, 135), 'B', italic=True), text((170, 17), 'C', italic=True)),
                   'Zähle geordnet: zuerst alle Strecken ab $A$, dann die neuen ab $B$. So vergisst du keine.')


# ---- Flächen und Umfang ----
def hundert(titel_aussen, titel_innen):
    return [raster(100, 20, 10, 10, 18, LIGHT, BL, .8), rect(100, 20, 180, 180, 'none', BL, 2.5), rect(100, 20, 18, 18, OR, OR, 2),
            pfeil((60, 29), (96, 29), OR), text((32, 29), titel_innen, 14, OR, bold=True),
            pfeil((100, 214), (280, 214), BL, beide=True), text((190, 228), titel_aussen, 14, BL, bold=True)]


B['dm2'] = (bild(380, 240, 'Quadrat mit 1 dm Seitenlänge, unterteilt in 10 mal 10 Quadrate mit je 1 cm Seitenlänge', hundert('1 dm = 10 cm', '1 cm²')),
            '10 Reihen mit je 10 Kästchen: $1\\,\\text{dm}^2 = 100\\,\\text{cm}^2$. (Vergrößert gezeichnet.)')

B['cm2'] = (bild(380, 240, 'Quadrat mit 1 cm Seitenlänge, unterteilt in 10 mal 10 Quadrate mit je 1 mm Seitenlänge', hundert('1 cm = 10 mm', '1 mm²')),
            '10 Reihen mit je 10 Kästchen: $1\\,\\text{cm}^2 = 100\\,\\text{mm}^2$. (Stark vergrößert gezeichnet.)')

B['reihen'] = (bild(380, 200, 'Rechteck aus 4 Reihen mit je 6 Kästchen', raster(100, 30, 6, 4, 30), rect(100, 30, 180, 30, BL_H),
                    raster(100, 30, 6, 1, 30, BL_H), pfeil((100, 168), (280, 168), beide=True), text((190, 184), '6 Kästchen in einer Reihe', 14),
                    pfeil((84, 30), (84, 150), beide=True), text((46, 82), '4', 14), text((46, 99), 'Reihen', 14)),
               'Du musst nicht einzeln zählen: Kästchen in einer Reihe mal Anzahl der Reihen.')

B['umfang'] = (bild(380, 200, 'Rechteck mit den Seiten a und b, der Rand ist ringsum mit Pfeilen markiert',
                    rect(90, 45, 200, 110, LIGHT, OR, 5), pfeil((140, 45), (200, 45), OR, 4), pfeil((290, 80), (290, 120), OR, 4),
                    pfeil((240, 155), (180, 155), OR, 4), pfeil((90, 120), (90, 80), OR, 4), dot((90, 45), 7, TX),
                    text((190, 28), 'a', italic=True), text((190, 175), 'a', italic=True), text((72, 100), 'b', italic=True),
                    text((310, 100), 'b', italic=True), text((190, 100), 'Fläche innen', 14, BL), text((68, 28), 'Start', 13)),
               'Der Umfang ist der orange Weg einmal außen herum: zweimal $a$ und zweimal $b$.')

L = [(60, 40), (210, 40), (210, 100), (320, 100), (320, 180), (60, 180)]
B['ergaenzen'] = (bild(380, 205, 'Ein Rechteck, dem oben rechts eine Ecke fehlt; die fehlende Ecke ist gestrichelt ergänzt',
                       poly(L, BL, LIGHT), rect(210, 40, 110, 60, OR_H, OR, 2, '7 5'),
                       text((160, 140), 'gesucht', color=BL, bold=True), text((265, 70), 'fehlt', color=OR, bold=True)),
                  'Gesucht = großes Rechteck minus fehlende Ecke.')


# ---- Volumen ----
def einheitswuerfel(kante, klein, liter):
    s, x, y = 15, 90, 215
    t = s * .5 * .7071
    out = [wuerfelberg(x, y, 10, 10, 10, s), quader(x, y, s, s, s, (OR, OR, OR), OR, False),
           pfeil((x, 228), (x + 150, 228), BL, beide=True), text((x + 75, 243), kante, 14, BL, bold=True),
           pfeil((52, y - 8), (x - 3, y - 8), OR), text((28, y - 9), klein, 14, OR, bold=True)]
    if liter:
        out.append(text((332, 150), liter, 14, BL, bold=True))
    return out


B['liter'] = (bild(380, 255, 'Würfel mit 1 dm Kante aus 10 mal 10 mal 10 kleinen Würfeln mit 1 cm Kante', einheitswuerfel('1 dm = 10 cm', '1 cm³', '1 Liter')),
              'Ein Würfel mit $1\\,\\text{dm}$ Kante fasst genau $1$ Liter. Der orange Würfel ist $1\\,\\text{cm}^3$, also $1\\,\\text{ml}$.')

B['m3'] = (bild(380, 255, 'Würfel mit 1 m Kante aus 10 mal 10 mal 10 Würfeln mit 1 dm Kante', einheitswuerfel('1 m = 10 dm', '1 dm³', None)),
           'Würfel für Würfel passen $10 \\cdot 10 \\cdot 10$ Literwürfel in einen Kubikmeter.')

s = 9
platten = [quader(20, 80, s, s, s, (OR, OR, OR), OR, False), text((25, 105), '1 cm³', 13),
           wuerfelberg(68, 80, 10, 1, 1, s), text((115, 105), 'Stange: 10', 13),
           wuerfelberg(185, 80, 10, 10, 1, s), text((240, 105), 'Platte: 100', 13),
           wuerfelberg(120, 235, 10, 10, 10, s), text((270, 205), 'Würfel: 1 000', 13, anchor='start')]
B['stangen'] = (bild(380, 245, 'Ein kleiner Würfel, eine Stange aus 10, eine Platte aus 100 und ein großer Würfel aus 1000 kleinen Würfeln', platten),
                'Jeder Schritt ist das Zehnfache. Drei Schritte ergeben $1\\,000$: $1\\,\\text{dm}^3 = 1\\,000\\,\\text{cm}^3$.')

leiter = []
for i, e in enumerate(['m³', 'dm³', 'cm³', 'mm³']):
    x = 45 + i * 97
    leiter += [rect(x - 29, 62, 58, 38, LIGHT), text((x, 82), e, 16, bold=True)]
    if i < 3:
        leiter += [pfad(f'M{x + 12} 56Q{x + 48} 20 {x + 85} 56', stroke=GR, sw=2), pfeil((x + 78, 49), (x + 85, 56), GR),
                   text((x + 48, 24), '· 1 000', 13, GR, bold=True),
                   pfad(f'M{x + 85} 106Q{x + 48} 142 {x + 12} 106', stroke=OR, sw=2), pfeil((x + 19, 113), (x + 12, 106), OR),
                   text((x + 48, 140), ': 1 000', 13, OR, bold=True)]
B['leiter'] = (bild(380, 158, 'Die Einheiten m³, dm³, cm³ und mm³ nebeneinander; nach rechts mal 1000, nach links durch 1000', leiter),
               'Nach rechts zur kleineren Einheit: mal $1\\,000$. Nach links zur größeren: durch $1\\,000$.')

B['schichten'] = (bild(380, 200, 'Eine Schicht aus 4 mal 3 Würfeln und daneben ein Quader aus zwei solchen Schichten',
                       wuerfelberg(25, 150, 4, 3, 1, 30), text((100, 175), '1 Schicht', 14),
                       wuerfelberg(210, 150, 4, 3, 2, 30), text((285, 175), '2 Schichten', 14)),
                  'Länge mal Breite sagt, wie viele Würfel in einer Schicht liegen. Die Höhe sagt, wie viele Schichten es sind.')

B['kante'] = (bild(380, 190, 'Quader mit bekannter Länge und Breite, die Höhe ist gesucht',
                   quader(105, 150, 150, 80, 100), text((180, 170), 'l', italic=True), text((282, 140), 'b', italic=True),
                   text((76, 110), 'h = ?', color=OR, bold=True), line((105, 150), (105, 70), OR, 5),
                   text((180, 108), 'V bekannt', 14, BL)),
              'Sind Volumen, Länge und Breite bekannt, fehlt nur noch die Anzahl der Schichten: die Höhe.')

wasser = '#a5c4ff'
B['vo'] = (bild(380, 190, 'Zwei gleiche Quader: einer ist mit Wasser gefüllt, der andere außen in Papier eingepackt',
                quader(30, 135, 100, 80, 80, (wasser, '#7fa6f5', '#c5d8ff')),
                quader(230, 135, 100, 80, 80, (OR_H, '#ffc9a8', '#fff0e8'), OR, False),
                line((280, 135), (280, 55), RD, 5), line((280, 55), (308, 27), RD, 5), line((230, 95), (330, 95), RD, 5), line((330, 95), (358, 67), RD, 5),
                text((94, 165), 'Volumen: hinein', 14, BL, bold=True), text((294, 165), 'Oberfläche: außen', 14, OR, bold=True)),
           'Gleicher Quader, zwei Fragen: Wie viel passt hinein? Wie viel Material braucht man außen?')

# ---- Oberfläche ----
B['wnetz'] = (bild(380, 190, 'Würfel und daneben sein Netz aus sechs gleich großen Quadraten',
                   quader(25, 140, 78, 78, 78), text((64, 158), 'a', italic=True),
                   raster(180, 68, 4, 1, 45, LIGHT, BL, 2), rect(180, 23, 45, 45, LIGHT, BL, 2), rect(180, 113, 45, 45, OR_H, OR, 2),
                   text((202, 135), 'a · a', 13, OR, bold=True)),
              'Aufgeklappt besteht der Würfel aus sechs gleichen Quadraten.')

B['qnetz'] = (bild(380, 205, 'Quader mit Kanten a, b, c und daneben sein Netz; gegenüberliegende Rechtecke haben dieselbe Farbe',
                   quader(14, 140, 70, 46, 72, (LIGHT, OR_H, GR_H), TX), text((49, 158), 'a', italic=True),
                   text((3, 117), 'b', italic=True), text((106, 130), 'c', italic=True),
                   netz(150, 25, 64, 46, 46, True)),
              'Gleiche Farbe heißt gleich groß: Die Oberfläche besteht aus drei Paaren von Rechtecken.')

B['offen'] = (bild(380, 195, 'Oben offene Kiste neben ihrem Netz aus nur fünf Rechtecken, der Deckel fehlt gestrichelt',
                   pfad('M30 75H130V155H30Z', LIGHT), pfad('M130 75L158 47V127L130 155Z', BL_H), pfad('M30 75L58 47H158L130 75Z', '#8ea4e8'),
                   rect(230, 75, 80, 50, LIGHT), rect(230, 35, 80, 40, GR_H, GR), rect(230, 125, 80, 40, GR_H, GR),
                   rect(190, 75, 40, 50, OR_H, OR), rect(310, 75, 40, 50, OR_H, OR),
                   text((270, 100), 'Boden', 13), text((270, 183), 'kein Deckel', 13, GY), text((94, 180), 'oben offen', 13)),
              'Überlege vor dem Rechnen, welche Flächen wirklich da sind. Hier sind es nur fünf.')

# ---- Winkel ----
ergaenz = []
for cx, name, ges in [(30, 'rechter Winkel: 90°', 90), (190, 'gestreckt: 180°', 180), (325, 'voll: 360°', 360)]:
    v = (cx, 100)
    if ges == 90:
        ergaenz += [wedge(v, 0, 35, 55, BL, label='α'), wedge(v, 35, 90, 55, OR, label='?'), line(v, (cx + 80, 100), TX), line(v, (cx, 20), TX),
                    line(v, pt(v, 35, 80), TX)]
        x = cx + 35
    elif ges == 180:
        ergaenz += [wedge(v, 0, 55, 42, BL, label='α'), wedge(v, 55, 180, 42, OR, label='?'), line((cx - 60, 100), (cx + 60, 100), TX),
                    line(v, pt(v, 55, 75), TX)]
        x = cx
    else:
        ergaenz += [wedge(v, 0, 110, 36, BL, label='α'), wedge(v, 110, 360, 36, OR, label='?'), line(v, (cx + 50, 100), TX),
                    line(v, pt(v, 110, 50), TX)]
        x = cx
    ergaenz += [dot(v), text((x, 160), name, 13)]
B['ergaenzen-w'] = (bild(390, 175, 'Ein rechter, ein gestreckter und ein voller Winkel, jeweils in zwei Teile zerlegt', ergaenz),
                    'Kennst du den blauen Teil, bekommst du den orangen durch Abziehen vom Ganzen.')

m = (190, 118)
uhr = [kreis(m, 95, WEISS, TX), wedge(m, 30, 90, 70, OR, label='60°', lr=45, italic=False)]
for i in range(60):
    uhr.append(line(pt(m, i * 6, 95 - (9 if i % 5 == 0 else 4)), pt(m, i * 6, 94), TX, 2 if i % 5 == 0 else 1))
for i in range(1, 13):
    uhr.append(text(pt(m, 90 - i * 30, 74), str(i), 13))
uhr += [line(m, pt(m, 90, 62), GY, 2.5, '5 4'), line(m, pt(m, 30, 62), TX, 3), dot(m, 5)]
B['uhr'] = (bild(380, 225, 'Uhr, deren Minutenzeiger sich von der 12 zur 2 gedreht hat, das sind 60 Grad', uhr),
            'In $10$ Minuten dreht sich der Minutenzeiger von der $12$ zur $2$: $10 \\cdot 6^\\circ = 60^\\circ$.')

# Gleichschenklig, Basiswinkel 65° wäre das Beispiel: hier andere Form
A, Bq, C = (100, 170), (280, 170), (190, 30)
bw = math.degrees(math.atan2(140, 90))
B['gleichschenklig'] = (bild(380, 200, 'Gleichschenkliges Dreieck ABC mit markierten gleich langen Schenkeln und gleich großen Basiswinkeln',
                             poly([A, Bq, C], BL, LIGHT), wedge(A, 0, bw, 34, OR, label='α'), wedge(Bq, 180 - bw, 180, 34, OR, label='β'),
                             wedge(C, 180 + bw, 360 - bw, 32, GR, label='γ'), ticks(A, C), ticks(Bq, C),
                             text((86, 180), 'A', italic=True), text((295, 180), 'B', italic=True), text((190, 15), 'C', italic=True),
                             text((190, 188), 'Basis', 14, GY)),
                        'Die Striche zeigen: Diese beiden Schenkel sind gleich lang. Darum sind die beiden orangen Winkel gleich groß.')

A, Bq, C = (25, 150), (185, 150), (25, 55)
a = math.degrees(math.atan2(95, 160))
E, F_, G = (230, 150), (360, 150), (295, 150 - 130 * math.sqrt(3) / 2)
gs = [poly([A, Bq, C], BL, LIGHT), right(A, 0), wedge(Bq, 180 - a, 180, 46, GR), wedge(C, 270, 270 + 90 - a, 30, GR),
      text((105, 176), 'rechtwinklig', 14), poly([E, F_, G], BL, LIGHT), ticks(E, F_), ticks(F_, G), ticks(G, E),
      wedge(E, 0, 60, 26, OR), wedge(F_, 120, 180, 26, OR), wedge(G, 240, 300, 26, OR), text((295, 176), 'gleichseitig', 14)]
B['rechtgleich'] = (bild(380, 190, 'Links ein rechtwinkliges, rechts ein gleichseitiges Dreieck', gs),
                    'Links ist ein Winkel schon festgelegt, rechts sogar alle drei.')

M, r = (190, 160), 125
A, Bq = (M[0] - r, M[1]), (M[0] + r, M[1])
th = [pfad(f'M{A[0]} {A[1]}A{r} {r} 0 0 1 {Bq[0]} {Bq[1]}', stroke=GY, sw=2), line(A, Bq, TX, 2.5)]
for w, farbe in [(140, GR), (100, BL), (50, OR)]:
    C = pt(M, w, r)
    ra = math.degrees(math.atan2(-(A[1] - C[1]), A[0] - C[0])) % 360
    th += [line(A, C, farbe), line(C, Bq, farbe), right(C, ra, 13, farbe), dot(C, 4, farbe)]
th += [dot(M), dot(A, 4), dot(Bq, 4), text((52, 168), 'A', italic=True), text((328, 168), 'B', italic=True), text((190, 178), 'M', italic=True)]
B['thales'] = (bild(380, 190, 'Halbkreis über der Strecke AB mit drei Dreiecken, die alle beim Punkt C einen rechten Winkel haben', th),
               'Wo auch immer $C$ auf dem Halbkreis liegt: Der Winkel bei $C$ ist ein rechter Winkel.')

A, Bq, C = (40, 160), (240, 160), (170, 40)
al = math.degrees(math.atan2(120, 130)); be = 180 - math.degrees(math.atan2(120, 70))
B['aussen'] = (bild(380, 185, 'Dreieck mit verlängerter Grundseite; der Außenwinkel bei B ist so groß wie die beiden anderen Innenwinkel zusammen',
                    poly([A, Bq, C], BL, LIGHT), line(Bq, (345, 160), TX, 2, '6 4'), wedge(A, 0, al, 36, OR, label='α'),
                    wedge(C, 180 + al, 360 - (180 - be), 30, GR, label='γ'), wedge(Bq, 0, be, 36, PU, label='δ'),
                    text((27, 170), 'A', italic=True), text((244, 175), 'B', italic=True), text((170, 24), 'C', italic=True)),
               'Der Außenwinkel $\\delta$ ist der Nebenwinkel zum Innenwinkel bei $B$.')

S = (110, 90)
nw = [line((15, 90), (205, 90), TX), line(pt(S, 50, 85), pt(S, 230, 85), TX), wedge(S, 0, 50, 34, OR, label='α'),
      wedge(S, 180, 230, 34, OR, label='γ'), wedge(S, 50, 180, 30, BL, label='β'), wedge(S, 230, 360, 30, BL, label='δ'), dot(S)]
A, Bq = (240, 150), (370, 150)
C = (300, 45)
nw += [poly([A, Bq, C], BL, LIGHT), wedge(A, 0, math.degrees(math.atan2(105, 60)), 24, OR), wedge(Bq, 180 - math.degrees(math.atan2(105, 70)), 180, 24, GR),
       wedge(C, 180 + math.degrees(math.atan2(105, 60)), 360 - math.degrees(math.atan2(105, 70)), 24, PU),
       text((110, 182), 'Geradenkreuzung', 13), text((305, 182), 'Dreieck: 180°', 13)]
B['kreuzung'] = (bild(390, 195, 'Zwei sich kreuzende Geraden mit vier Winkeln und daneben ein Dreieck', nw),
                 'Gleiche Farbe an der Kreuzung: Scheitelwinkel. Nebeneinander liegende Winkel: Nebenwinkel.')

# (Datei, Abschnittsnummer, Bild)
ORT = [
    ('klasse-5/00-grundlagen/03-formen', 1, 'formen'), ('klasse-5/00-grundlagen/03-formen', 2, 'koerper'),
    ('klasse-5/00-grundlagen/03-formen', 3, 'sym'),
    ('klasse-5/05-geometrie-grundbegriffe/01-strecke-gerade', 2, 'lineal'),
    ('klasse-5/05-geometrie-grundbegriffe/01-strecke-gerade', 3, 'dreipunkte'),
    ('klasse-5/06-umfang-flaeche/01-flaecheneinheiten', 2, 'dm2'),
    ('klasse-5/06-umfang-flaeche/01-flaecheneinheiten', 3, 'cm2'),
    ('klasse-5/06-umfang-flaeche/02-rechteck', 1, 'umfang'), ('klasse-5/06-umfang-flaeche/02-rechteck', 2, 'reihen'),
    ('klasse-5/06-umfang-flaeche/03-dreiecke-zusammengesetzt', 3, 'ergaenzen'),
    ('klasse-5/09-koerper/01-koerperformen', 1, 'flaechen'), ('klasse-5/09-koerper/01-koerperformen', 2, 'ekf'),
    ('klasse-5/09-koerper/03-quader-volumen', 2, 'kante'),
    ('klasse-5/09-koerper/04-raumeinheiten', 1, 'liter'), ('klasse-5/09-koerper/04-raumeinheiten', 2, 'm3'),
    ('klasse-5/09-koerper/05-oberflaeche', 1, 'wnetz'), ('klasse-5/09-koerper/05-oberflaeche', 2, 'qnetz'),
    ('klasse-5/09-koerper/06-gemischte-sachaufgaben', 1, 'vo'),
    ('klasse-6/00-grundlagen/03-flaechen-einheiten', 1, 'reihen'), ('klasse-6/00-grundlagen/03-flaechen-einheiten', 2, 'umfang'),
    ('klasse-6/00-grundlagen/03-flaechen-einheiten', 3, 'dm2'),
    ('klasse-6/03-quader/01-volumeneinheiten', 1, 'stangen'), ('klasse-6/03-quader/01-volumeneinheiten', 2, 'leiter'),
    ('klasse-6/03-quader/01-volumeneinheiten', 3, 'liter'),
    ('klasse-6/03-quader/03-volumen', 1, 'schichten'), ('klasse-6/03-quader/03-volumen', 2, 'kante'),
    ('klasse-6/03-quader/04-oberflaeche', 1, 'qnetz'), ('klasse-6/03-quader/04-oberflaeche', 2, 'wnetz'),
    ('klasse-6/03-quader/04-oberflaeche', 3, 'offen'),
    ('klasse-6/03-quader/06-gemischte-sachaufgaben', 1, 'vo'),
    ('klasse-6/06-winkel-symmetrie/02-winkel-berechnen', 1, 'ergaenzen-w'),
    ('klasse-6/06-winkel-symmetrie/02-winkel-berechnen', 2, 'uhr'),
    ('klasse-7/00-grundlagen/03-winkel', 1, 'kreuzung'),
    ('klasse-7/03-winkel-dreiecke/02-besondere-dreiecke', 1, 'gleichschenklig'),
    ('klasse-7/03-winkel-dreiecke/02-besondere-dreiecke', 2, 'rechtgleich'),
    ('klasse-7/03-winkel-dreiecke/03-thales', 1, 'thales'), ('klasse-7/03-winkel-dreiecke/03-thales', 2, 'aussen'),
]


def einsetzen(t, nr, abschnitt, name):
    marke = f'geo-{abschnitt}'
    t = re.sub(rf'<!-- bild:{marke} -->.*?<!-- /bild:{marke} -->\r?\n\r?\n', '', t, flags=re.S)
    start = re.search(rf'^## {abschnitt} ·', t, re.M)
    assert start, (nr, abschnitt)
    i = t.index('### Vorgemacht', start.start())
    naechster = re.search(r'^## ', t[start.end():], re.M)
    assert not naechster or i < start.end() + naechster.start(), (nr, abschnitt, 'ohne Vorgemacht')
    code, unterschrift = B[name]
    block = f'<!-- bild:{marke} -->\n\n::: {{.lp-bild}}\n```{{=html}}\n{code}\n```\n\n{unterschrift}\n:::\n\n<!-- /bild:{marke} -->\n\n'
    if '\r\n' in t:
        block = block.replace('\n', '\r\n')
    return t[:i] + block + t[i:]


def schreiben(orte):
    for datei, abschnitt, name in orte:
        p = f'{datei}.qmd'
        with open(p, encoding='utf8', newline='') as fh:
            t = fh.read()
        t = einsetzen(t, datei, abschnitt, name)
        with open(p, 'w', encoding='utf8', newline='') as fh:
            fh.write(t)
    print(len(orte), 'Bilder eingesetzt')


if __name__ == '__main__':
    schreiben(ORT)
