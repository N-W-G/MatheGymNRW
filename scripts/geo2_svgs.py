# Bilder zur Geometrie, Klasse 8–10 (nur Abschnitte, die noch keins hatten).
# Aufruf im Projektordner: PYTHONPATH=scripts python scripts/geo2_svgs.py
import geo_svgs as G
from geo_svgs import (bild, rect, kreis, pfad, pfeil, quader, raster, zylinder, pyramide, LIGHT, WEISS, OR_H, GR_H, BL_H)
from k12_integral_svgs import Achsen
from svgkit import line, poly, text, dot, right, ticks, pt, BL, OR, GR, RD, TX, GY

B = {}
hoehe = lambda x, y0, y1, name='h': [line((x, y0), (x, y1), OR, 2, '6 4'), text((x + 12, (y0 + y1) / 2), name, color=OR, italic=True, bold=True),
                                     right((x, y1), 0, 11)]

B['trapez'] = (bild(300, 170, 'Ein Trapez, daneben gedreht angesetzt ein zweites gleiches; zusammen bilden sie ein Parallelogramm',
                    poly([(20, 130), (170, 130), (130, 40), (50, 40)], BL, LIGHT),
                    poly([(170, 130), (250, 130), (280, 40), (130, 40)], OR, OR_H, dash='7 5'),
                    hoehe(70, 40, 130), text((95, 145), 'a', italic=True), text((90, 26), 'c', italic=True),
                    text((210, 145), 'c', color=OR, italic=True), text((205, 26), 'a', color=OR, italic=True)),
               'Zwei gleiche Trapeze ergeben ein Parallelogramm mit der Grundseite $a + c$. Ein Trapez ist davon die Hälfte.')

B['vielecke'] = (bild(390, 230, 'Rechteck, Dreieck, Parallelogramm und Trapez mit ihren Grundseiten und Höhen',
                      rect(30, 25, 130, 65, LIGHT), text((95, 102), 'a', italic=True), text((172, 57), 'b', italic=True),
                      poly([(220, 90), (370, 90), (320, 20)], BL, LIGHT), hoehe(320, 20, 90), text((270, 102), 'g', italic=True),
                      poly([(20, 200), (140, 200), (175, 135), (55, 135)], BL, LIGHT), hoehe(70, 135, 200), text((100, 213), 'g', italic=True),
                      poly([(215, 200), (375, 200), (340, 135), (255, 135)], BL, LIGHT), hoehe(265, 135, 200),
                      text((320, 213), 'a', italic=True), text((300, 123), 'c', italic=True)),
                 'Die Höhe $h$ steht immer senkrecht auf der Grundseite, nie entlang einer schrägen Seite.')

B['quadrat'] = (bild(380, 190, 'Ein Quadrat aus 7 mal 7 Kästchen mit der Seite a und dem Flächeninhalt A',
                     raster(120, 15, 7, 7, 20), rect(120, 15, 140, 140),
                     pfeil((120, 167), (260, 167), beide=True), text((190, 182), 'a', italic=True),
                     text((315, 70), 'A = a²', 17, bold=True), text((315, 100), 'a = √A', 17, OR, bold=True)),
                'Von der Seite zur Fläche wird quadriert, von der Fläche zurück zur Seite zieht man die Wurzel.')

B['diagonale'] = (bild(380, 185, 'Rechteck mit Diagonale d, die es in zwei rechtwinklige Dreiecke teilt',
                       poly([(80, 150), (300, 150), (300, 30)], BL, LIGHT), rect(80, 30, 220, 120),
                       line((80, 150), (300, 30), OR, 3.5), right((300, 150), 90, 14),
                       text((190, 168), 'a', italic=True), text((316, 90), 'b', italic=True), text((178, 76), 'd', 17, OR, italic=True, bold=True)),
                  'Die Diagonale ist die Hypotenuse eines rechtwinkligen Dreiecks mit den Katheten $a$ und $b$.')

a = Achsen(-.8, 7.6, -.8, 5.6, w=380, h=260)
P, Q, R = a.p(1, 1), a.p(6, 4), a.p(6, 1)
a.out += [line(P, R, GR, 3), line(R, Q, GR, 3), line(P, Q, OR, 3.5), right(R, 90, 12), dot(P, 5), dot(Q, 5),
          text((P[0] - 4, P[1] - 16), 'A', italic=True, bold=True), text((Q[0] + 12, Q[1] - 10), 'B', italic=True, bold=True),
          text(a.p(3.6, .6), 'x₂ − x₁', 14, GR, bold=True), text(a.p(6.85, 2.5), 'y₂ − y₁', 14, GR, bold=True),
          text(a.p(3.1, 2.9), 'd', 17, OR, italic=True, bold=True)]
B['abstand'] = (a.svg('Zwei Punkte A und B im Koordinatensystem mit waagrechtem und senkrechtem Unterschied und der Strecke d'),
                'Von $A$ nach $B$ erst waagrecht, dann senkrecht: Schon steht ein rechtwinkliges Dreieck da.')

B['tonne'] = (bild(380, 210, 'Zylinderförmige Tonne und ein Würfel mit 1 dm Kante, der 1 Liter fasst',
                   zylinder(90, 180, 55, 120), line((90, 60), (145, 60), OR, 2.5), text((118, 70), 'r', color=OR, italic=True),
                   line((163, 60), (163, 180), GY, 1.5), text((176, 120), 'h', italic=True),
                   quader(230, 150, 60, 60, 60, (BL_H, '#a9bcf5', LIGHT)), text((265, 172), '1 dm³ = 1 Liter', 14, BL, bold=True)),
              'Rechnest du $r$ und $h$ in Dezimetern, ist das Volumen gleich die Zahl der Liter.')

B['dose'] = (bild(380, 234, 'Zylinder und daneben sein Netz aus zwei Kreisen und einem Rechteck',
                  zylinder(55, 158, 36, 80), text((55, 196), 'Dose', 14),
                  rect(130, 78, 226, 80, LIGHT), kreis((243, 42), 36, OR_H, OR), kreis((243, 194), 36, OR_H, OR),
                  pfeil((130, 70), (200, 70), TX, beide=True), text((165, 56), '2πr', italic=True),
                  text((368, 118), 'h', italic=True), text((243, 118), 'Mantel', 14, BL, bold=True), text((243, 42), 'πr²', 14, OR, bold=True)),
             'Zum Bekleben brauchst du das ganze Netz. Der Inhalt ist der Raum darin.')

t = 90 * .5 * .7071
B['turm'] = (bild(380, 225, 'Turm aus Quader mit Pyramidendach; die Fläche zwischen beiden ist gestrichelt und zählt nicht',
                  quader(70, 205, 90, 100, 90), pyramide(70, 105, 90, 75),
                  poly([(70, 105), (160, 105), (160 + t, 105 - t), (70 + t, 105 - t)], RD, 'none', 2.5, '6 4'),
                  pfeil((250, 85), (178, 92), RD), text((258, 76), 'Berührfläche:', 14, RD, 'start', bold=True),
                  text((258, 95), 'zählt nicht', 14, RD, 'start', bold=True),
                  text((258, 55), '4 Dreiecke', 14, BL, 'start'), text((258, 160), '4 Wände', 14, BL, 'start')),
             'Zur Außenfläche gehört nur, was man von außen sehen und anstreichen kann.')

B['aehnlich'] = (bild(390, 190, 'Zwei ähnliche Rechtecke und ein drittes, das deutlich länglicher ist',
                      rect(15, 80, 75, 50, LIGHT), rect(115, 55, 112.5, 75, LIGHT), rect(255, 100, 120, 30, OR_H, OR),
                      line((15, 130), (90, 80), GY, 1.2, '5 4'), line((115, 130), (227.5, 55), GY, 1.2, '5 4'),
                      text((52, 150), 'Original', 14), text((171, 150), 'ähnlich', 14, GR, bold=True),
                      text((315, 150), 'nicht ähnlich', 14, OR, bold=True)),
                 'Beim ähnlichen Rechteck wachsen beide Seiten mit demselben Faktor. Die Form bleibt gleich.')

w = 48
B['faktor'] = (bild(390, 190, 'Bei Streckfaktor 2 passt das kleine Quadrat viermal und der kleine Würfel achtmal hinein',
                    rect(15, 92, w, w, OR_H, OR), raster(85, 44, 2, 2, w, LIGHT, BL, 2), rect(85, 92, w, w, OR_H, OR),
                    quader(215, 140, 34, 34, 34, (OR_H, '#ffc9a8', '#fff0e8'), OR, False),
                    G.wuerfelberg(285, 140, 2, 2, 2, 34),
                    text((100, 165), 'Fläche: 4-mal', 14, bold=True), text((300, 165), 'Volumen: 8-mal', 14, bold=True),
                    text((100, 182), 'k = 2', 13, GY), text((300, 182), 'k = 2', 13, GY)),
               'Bei $k = 2$: Jede Länge wird doppelt so lang, aber es passen $2 \\cdot 2$ Quadrate und $2 \\cdot 2 \\cdot 2$ Würfel hinein.')

B['massstab'] = (bild(380, 170, 'Ein Zentimeter auf der Karte entspricht 500 Metern in Wirklichkeit',
                      rect(20, 40, 110, 80, GR_H, GR), pfad('M30 105Q60 60 85 85T120 55', stroke=OR, sw=3),
                      line((45, 135), (85, 135), TX, 3), text((65, 153), '1 cm', 14), text((75, 25), 'Karte 1 : 50 000', 14, bold=True),
                      pfeil((145, 80), (195, 80), TX),
                      line((210, 100), (365, 100), OR, 6), ticks((210, 100), (213, 100)), ticks((362, 100), (365, 100)),
                      text((287, 80), '50 000 cm = 500 m', 14, bold=True), text((287, 25), 'Wirklichkeit', 14, bold=True)),
                 'Jede Länge auf der Karte ist in Wirklichkeit $50\\,000$-mal so lang.')

A, Bq, C = (150, 150), (230, 150), (150, 90)
ab = (Bq[0] - C[0], Bq[1] - C[1])
n = (ab[1], -ab[0])
B['pyth'] = (bild(380, 250, 'Rechtwinkliges Dreieck mit den Quadraten über allen drei Seiten',
                  poly([A, Bq, C], TX, WEISS), rect(150, 150, 80, 80, LIGHT), rect(90, 90, 60, 60, GR_H, GR),
                  poly([C, Bq, (Bq[0] + n[0], Bq[1] + n[1]), (C[0] + n[0], C[1] + n[1])], OR, OR_H), right(A, 0, 13),
                  text((190, 190), 'a²', 17, BL, bold=True), text((120, 120), 'b²', 17, GR, bold=True),
                  text((220, 90), 'c²', 17, OR, bold=True)),
             'Die beiden kleinen Quadrate haben zusammen denselben Flächeninhalt wie das große über der Hypotenuse.')

a = Achsen(-.9, 5.4, -2.6, 4.2)
a.graph(lambda x: (x - 2.5) ** 2 - 1.5, .35, 4.65).punkt(2.5, -1.5)
a.out.append(line(a.p(2.5, -1.5), a.p(2.5, 4), GY, 1.4, '5 4'))
a.txt(3.5, -1.95, 'S(d | e)', OR).txt(3.15, 3.7, 'Achse', GY, 13)
B['scheitel'] = (a.svg('Nach oben geöffnete Parabel mit markiertem Scheitelpunkt und Symmetrieachse'),
                 'Aus $f(x) = a(x - d)^2 + e$ liest du den Scheitelpunkt $S$ direkt ab. Beachte das Minus vor $d$.')

a = Achsen(-.9, 9.4, -2.6, 5.4)
for m, e, farbe, t_ in [(1.6, -1.8, BL, '2 Lösungen'), (4.7, 0, GR, '1 Lösung'), (7.7, 1.5, OR, 'keine')]:
    a.graph(lambda x: 2 * (x - m) ** 2 + e, m - 1.2, m + 1.2, farbe)
    a.txt(m, 5, t_, farbe, 13)
    for x in ([m - .9 ** .5, m + .9 ** .5] if e < 0 else [m] if e == 0 else []):
        a.punkt(x, 0)
B['anzahl'] = (a.svg('Drei Parabeln: eine schneidet die x-Achse zweimal, eine berührt sie, eine liegt darüber'),
               'Die Lösungen sind die Stellen, an denen die Parabel die $x$-Achse trifft.')

B['kegel-r'] = (bild(380, 200, 'Kegel mit bekannter Höhe und gesuchtem Radius',
                     G.kegel(190, 165, 75, 140), line((190, 25), (190, 165), BL, 2, '6 4'), line((190, 165), (265, 165), OR, 3.5),
                     right((190, 165), 0, 12), text((175, 100), 'h', italic=True, bold=True), text((232, 152), 'r = ?', color=OR, bold=True),
                     text((95, 100), 'V bekannt', 14, BL)),
                'Sind $V$ und $h$ bekannt, stellst du $V = \\frac13 \\pi r^2 h$ nach $r^2$ um und ziehst die Wurzel.')

B['kugel-r'] = (bild(380, 200, 'Kugel mit gesuchtem Radius',
                     G.kugel(190, 100, 85), line((190, 100), (275, 100), OR, 3.5), dot((190, 100), 4),
                     text((232, 82), 'r = ?', color=OR, bold=True), text((55, 60), 'V oder O', 14, BL), text((55, 80), 'bekannt', 14, BL)),
                'Bei der Oberfläche steht $r^2$ in der Formel, beim Volumen $r^3$. Darum brauchst du verschiedene Wurzeln.')

B['silo'] = (bild(380, 225, 'Zylinder mit Halbkugel obendrauf; der Kreis dazwischen ist gestrichelt und zählt nicht',
                  zylinder(120, 190, 60, 100),
                  pfad(f'M60 90A60 60 0 0 1 180 90A60 {60 * .32:.1f} 0 0 1 60 90Z', OR_H, OR),
                  f'<ellipse cx="120" cy="90" rx="60" ry="{60 * .32:.1f}" fill="none" stroke="{RD}" stroke-width="2.5" stroke-dasharray="6 4"/>',
                  text((215, 50), 'Halbkugel: 2πr²', 14, OR, 'start', bold=True), text((215, 90), 'Kreis innen: zählt nicht', 14, RD, 'start', bold=True),
                  text((215, 140), 'Mantel: 2πrh', 14, BL, 'start', bold=True), text((215, 195), 'Boden: nur wenn gefragt', 14, GY, 'start')),
             'Erst die sichtbaren Flächen aufzählen, dann rechnen.')

K9 = 'klasse-9/'
ORT = [
    ('klasse-8/02-dreiecke-vierecke/02-trapez-zusammengesetzt', 3, 'trapez'),
    (K9 + '00-grundlagen/03-flaechen-quadrate', 1, 'vielecke'), (K9 + '00-grundlagen/03-flaechen-quadrate', 2, 'quadrat'),
    (K9 + '01-pythagoras/02-laengen', 1, 'diagonale'), (K9 + '01-pythagoras/02-laengen', 4, 'abstand'),
    (K9 + '06-prisma-zylinder/01-volumen', 3, 'tonne'), (K9 + '06-prisma-zylinder/02-oberflaeche', 3, 'dose'),
    (K9 + '06-prisma-zylinder/04-zusammengesetzt', 2, 'turm'),
    (K9 + '08-aehnlichkeit/02-aehnliche-figuren', 1, 'aehnlich'), (K9 + '08-aehnlichkeit/02-aehnliche-figuren', 2, 'faktor'),
    (K9 + '08-aehnlichkeit/02-aehnliche-figuren', 3, 'massstab'),
    ('klasse-10/00-grundlagen/01-quadratisch-pythagoras', 1, 'pyth'), ('klasse-10/00-grundlagen/01-quadratisch-pythagoras', 2, 'scheitel'),
    ('klasse-10/00-grundlagen/01-quadratisch-pythagoras', 3, 'anzahl'),
    ('klasse-10/01-kegel-kugel/01-volumen', 2, 'kegel-r'), ('klasse-10/01-kegel-kugel/03-kugel', 2, 'kugel-r'),
    ('klasse-10/01-kegel-kugel/04-zusammengesetzt', 2, 'silo'),
]

if __name__ == '__main__':
    G.B.update(B)
    G.schreiben(ORT)
