# Bilder und Plotter für Analysis und Analytische Geometrie (Oberstufe).
# PYTHONPATH=scripts python scripts/welle_oberstufe.py
import math
from bilder import fig, plot, schreiben
from welle_rest import reihe
from geo_svgs import bild, rect, kreis, pfad, pfeil, quader, pyramide, LIGHT, WEISS, OR_H, GR_H, BL_H
from k12_integral_svgs import Achsen
from svgkit import line, poly, text, dot, right, BL, OR, GR, RD, PU, TX, GY


class Raum:
    """Schrägbild: x1 nach vorne links, x2 nach rechts, x3 nach oben."""
    def __init__(s, o=(170, 150), e=34, n=(4, 5, 3), h=230):
        s.o, s.e, s.h = o, e, h
        s.out = []
        for i, name in enumerate(['x₁', 'x₂', 'x₃']):
            v = [0, 0, 0]
            v[i] = n[i]
            ende = s.p(*v)
            s.out.append(pfeil(s.p(0, 0, 0), ende, GY, 1.4))
            s.out.append(text((ende[0] + (10 if i == 1 else -12), ende[1] + (4 if i == 0 else -4 if i == 1 else 7)), name, 13, GY))
            for k in range(1, int(n[i])):
                v[i] = k
                s.out.append(dot(s.p(*v), 1.8, GY))

    def p(s, a, b, c):
        t = a * s.e * .5 * .7071
        return (s.o[0] + b * s.e - t, s.o[1] - c * s.e + t)

    def strecke(s, a, b, farbe=BL, w=3, dash=None):
        s.out.append(line(s.p(*a), s.p(*b), farbe, w, dash)); return s

    def vektor(s, a, b, farbe=BL, name=None, dx=0, dy=-10):
        p, q = s.p(*a), s.p(*b)
        s.out.append(pfeil(p, q, farbe, 3))
        if name:
            s.out.append(text(((p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + dy), name, 15, farbe, italic=True, bold=True))
        return s

    def punkt(s, a, name=None, farbe=TX, dx=10, dy=-9):
        s.out.append(dot(s.p(*a), 4.5, farbe))
        if name:
            s.out.append(text((s.p(*a)[0] + dx, s.p(*a)[1] + dy), name, 14, farbe, italic=True, bold=True))
        return s

    def flaeche(s, ecken, farbe=BL, fuell=LIGHT):
        s.out.append(poly([s.p(*e) for e in ecken], farbe, fuell, 2, op=.65)); return s

    def bild(s, label):
        return bild(380, s.h, label, s.out)


def ebene2d(vektoren, label, w=380, h=190, namen_dy=-11):
    """Pfeile in der Ebene: (von, nach, farbe, name, gestrichelt)"""
    out = []
    for x in range(20, w, 25):
        out.append(line((x, 10), (x, h - 10), '#e3e8f2', 1))
    for y in range(15, h, 25):
        out.append(line((15, y), (w - 15, y), '#e3e8f2', 1))
    for p, q, farbe, name in vektoren:
        out.append(pfeil(p, q, farbe, 3))
        out.append(text(((p[0] + q[0]) / 2 - 10, (p[1] + q[1]) / 2 + namen_dy), name, 15, farbe, italic=True, bold=True))
    return bild(w, h, label, out)


L = []
# ---- K11 Vektoren ----
V = 'klasse-11/01-vektoren/'
L += [
    (V + '02-rechnen', 1, fig(ebene2d([((40, 165), (170, 115), BL, 'a'), ((170, 115), (270, 40), OR, 'b'), ((40, 165), (270, 40), GR, 'a + b')], 'Vektoraddition: b wird an die Spitze von a gesetzt'),
                              'Addieren heißt aneinanderhängen: erst $\\vec a$, dann $\\vec b$. Die Summe führt direkt vom Anfang zum Ende.')),
    (V + '02-rechnen', 2, fig(ebene2d([((60, 165), (260, 140), BL, 'a'), ((60, 165), (160, 40), OR, 'b'), ((160, 40), (260, 140), GR, 'a − b')], 'Vektorsubtraktion: a minus b führt von der Spitze von b zur Spitze von a'),
                              'Beginnen beide am selben Punkt, führt $\\vec a - \\vec b$ von der Spitze von $\\vec b$ zur Spitze von $\\vec a$.')),
    (V + '02-rechnen', 3, fig(ebene2d([((30, 110), (105, 85), BL, 'a'), ((130, 110), (280, 60), OR, '2a'), ((370, 135), (295, 160), RD, '−a')], 'Ein Vektor, sein Doppeltes und sein Gegenvektor'),
                              'Eine Zahl vor dem Vektor ändert die Länge. Ein Minus dreht die Richtung um.')),
]
r = Raum((150, 165), 36, (4, 6, 4), 240)
r.strecke((0, 0, 0), (2, 0, 0), GR).strecke((2, 0, 0), (2, 4, 0), GR).strecke((2, 4, 0), (2, 4, 3), GR).strecke((0, 0, 0), (2, 4, 0), GY, 2, '6 4').vektor((0, 0, 0), (2, 4, 3), OR, 'a', -6, -14)
L += [(V + '03-laenge-mittelpunkt', 1, fig(r.bild('Vektor im Raum als Raumdiagonale eines Quaders'), 'Zweimal Pythagoras: erst die Diagonale am Boden, dann nach oben. So entsteht $|\\vec a| = \\sqrt{a_1^2 + a_2^2 + a_3^2}$.'))]
r = Raum((150, 165), 36, (4, 6, 4), 240)
r.strecke((1, 1, 1), (2, 5, 3), BL).punkt((1, 1, 1), 'A', dx=-12).punkt((2, 5, 3), 'B').punkt((1.5, 3, 2), 'M', OR)
L += [(V + '03-laenge-mittelpunkt', 2, fig(r.bild('Strecke AB im Raum mit Mittelpunkt M'), 'Der Mittelpunkt liegt auf halbem Weg: Jede Koordinate ist der Durchschnitt der beiden Endpunkte.')),
      (V + '04-kollinear', 1, fig(ebene2d([((30, 90), (150, 50), BL, 'a'), ((90, 160), (330, 80), OR, '2a'), ((370, 30), (250, 70), GR, '−a')], 'Drei parallele Pfeile unterschiedlicher Länge'),
                                  'Kollinear heißt parallel: Der eine Vektor ist ein Vielfaches des anderen.')),
      (V + '04-kollinear', 2, fig(ebene2d([((40, 160), (160, 115), BL, 'AB'), ((160, 115), (320, 55), OR, 'BC')], 'Drei Punkte auf einer Geraden mit zwei gleich gerichteten Vektoren'),
                                  'Drei Punkte liegen auf einer Geraden, wenn $\\overrightarrow{BC}$ ein Vielfaches von $\\overrightarrow{AB}$ ist.'))]

# ---- K11 Ableitung, Kurvendiskussion ----
A = 'klasse-11/04-ableitung/03-ableitungsregeln'
L += [(A, 1, plot('-3, 3, -5, 8', ['f(x) = x^3', 'g(x) = 3*x^2'], 'Blau: $f(x) = x^3$. Orange: ihre Ableitung $f'(x) = 3x^2$. Die Höhe der orangen Kurve ist die Steigung der blauen an derselben Stelle.')),
      (A, 2, plot('-3, 3, -6, 8', ['f(x) = x^3 - 3x', 'g(x) = 3*x^2 - 3'], 'Blau: $f(x) = x^3 - 3x$. Orange: $f'(x) = 3x^2 - 3$. Jeder Summand wird für sich abgeleitet. Wo die orange Kurve die $x$-Achse trifft, hat die blaue eine waagrechte Tangente.')),
      ('klasse-11/05-kurvendiskussion/03-untersuchung', 1, plot('-4, 4, -8, 8', ['f(x) = 0,5x^3 - 3x', 'g(x) = 1,5x^2 - 3'],
        'Blau ist $f$, orange $g = f'$. Vergleiche: Nullstellen von $g$ liegen unter den Extrempunkten von $f$, der Scheitel von $g$ unter dem Wendepunkt.'))]

# ---- K11 Geraden ----
G = 'klasse-11/06-geraden/'
r = Raum((140, 165), 36, (4, 6, 4), 240)
r.strecke((3, 0, .5), (-.5, 5.25, 3.125), BL, 2.5).vektor((0, 0, 0), (2, 1.5, 1.25), GR, 'p', -10, -4).vektor((2, 1.5, 1.25), (1, 3, 2), OR, 'u', 4, -12).punkt((2, 1.5, 1.25), 'P', dx=2, dy=14)
L += [(G + '01-geradengleichung', 1, fig(r.bild('Gerade im Raum mit Stützvektor p und Richtungsvektor u'), 'Der Stützvektor $\\vec p$ führt auf die Gerade, der Richtungsvektor $\\vec u$ führt an ihr entlang.'))]
r = Raum((140, 165), 36, (4, 6, 4), 240)
r.strecke((2, 0, 1), (2, 5, 3), BL).punkt((2, 2.5, 2), 'A', GR).punkt((2, 3.5, 1), 'B', RD, 12, 4)
L += [(G + '01-geradengleichung', 3, fig(r.bild('Gerade mit einem Punkt A darauf und einem Punkt B daneben'), 'Punktprobe: Gibt es **ein** $t$, das alle drei Koordinaten erfüllt? Bei $A$ ja, bei $B$ nein.'))]
r = Raum((140, 165), 36, (4, 6, 4), 240)
r.strecke((1, 0, 1), (1, 5, 2.5), BL).strecke((1, .5, 2.3), (1, 5.5, 3.8), OR)
L += [(G + '02-lagebeziehungen', 1, fig(r.bild('Zwei parallele Geraden im Raum'), 'Sind die Richtungsvektoren Vielfache voneinander, sind die Geraden parallel. Teilen sie zusätzlich einen Punkt, sind sie identisch.'))]
w = [line((100, 170), (220, 170), GY, 1.5), line((220, 170), (270, 120), GY, 1.5), quader(100, 170, 120, 110, 140)]
w += [line((100, 60), (220, 60), BL, 4), line((220, 170), (269.5, 120.5), OR, 4), line((100, 170), (220, 60), GR, 2.5, '7 4')]
L += [(G + '02-lagebeziehungen', 2, fig(bild(380, 190, 'Quader mit zwei windschiefen Kanten und einer Flächendiagonale', w),
        'Die blaue und die orange Kante sind **windschief**: nicht parallel und trotzdem ohne Schnittpunkt. Das geht nur im Raum.'))]
r = Raum((170, 150), 36, (4, 5, 4), 240)
r.strecke((2, 4, 0), (3, 0, 3), BL).strecke((3, 0, 3), (3.3, -1.2, 3.9), BL, 2, '5 4').punkt((2, 4, 0), 'S₁₂', OR, 14, 12).punkt((3, 0, 3), 'S₁₃', OR, -18, -6)
L += [(G + '03-schnittpunkte', 1, fig((lambda s: s.strecke((0, 1, 1), (4, 4, 2), BL).strecke((3, 0, 0), (1, 5, 3), OR).punkt((2, 2.5, 1.5), 'S', TX) and s)(Raum((140, 165), 36, (5, 6, 4), 250)).bild('Zwei Geraden im Raum, die sich in S schneiden'),
        'Am Schnittpunkt liefern beide Gleichungen dieselben drei Koordinaten.')),
      (G + '03-schnittpunkte', 2, fig(r.bild('Gerade durchstößt zwei Koordinatenebenen in den Spurpunkten'), 'Spurpunkt: Dort ist eine Koordinate null. Für die $x_1x_2$-Ebene setzt du $x_3 = 0$.'))]

# ---- K12 Optimierung ----
O = 'klasse-12/01-optimierung/'
zaun = [rect(40, 20, 300, 24, '#e9ecef', GY, 2), text((190, 32), 'Mauer', 13), rect(100, 44, 180, 100, GR_H, 'none'),
        line((100, 44), (100, 144), OR, 4), line((100, 144), (280, 144), OR, 4), line((280, 144), (280, 44), OR, 4),
        text((85, 95), 'x', italic=True), text((295, 95), 'x', italic=True), text((190, 160), 'b', italic=True), text((190, 95), 'A = x · b', 15, bold=True)]
L += [(O + '01-extremwertaufgaben', 1, fig(bild(380, 172, 'Rechteckiges Gehege an einer Mauer mit drei Zaunseiten', zaun),
        'Erst die Größe, die maximal werden soll ($A$), dann die **Nebenbedingung** (hier die Zaunlänge $2x + b$), dann einsetzen.')),
      (O + '01-extremwertaufgaben', 2, plot('-1, 13, -10, 90', ['f(x) = x*(20 - 2x)'], 'Eine Zielfunktion als Graph: Am höchsten Punkt ist die Steigung null. Prüfe immer auch die Ränder des sinnvollen Bereichs.'))]
kiste = [rect(30, 25, 140, 140, LIGHT)] + [rect(x, y, 30, 30, OR_H, OR, 2) for x in (30, 140) for y in (25, 135)]
kiste += [text((45, 17), 'x', color=OR, italic=True), pfeil((190, 95), (225, 95)), quader(240, 140, 80, 40, 80, (LIGHT, BL_H, WEISS)), text((232, 120), 'x', color=OR, italic=True)]
L += [(O + '01-extremwertaufgaben', 3, fig(bild(380, 180, 'Aus den Ecken eines Blatts werden Quadrate geschnitten, dann entsteht eine offene Schachtel', kiste),
        'Die ausgeschnittene Seitenlänge $x$ wird zur Höhe der Schachtel. Die Grundseite schrumpft auf beiden Seiten um $x$.')),
      (O + '02-mit-parametern', 1, plot('-1, 11, -5, 40', ['f(x) = x*(a - x) | a = 10'], 'Der Parameter $a$ ist eine feste, aber beliebige Zahl. Das Maximum wandert mit ihm.', 'f')),
      (O + '02-mit-parametern', 2, plot('-3, 7, -6, 12', ['f(x) = x^2 - t*x | t = 2'], 'Eine Schar: für jeden Wert von $t$ eine eigene Parabel.', 'f'))]

# ---- K12 Steckbrief ----
S = 'klasse-12/02-steckbrief/'
f3 = lambda x: (x ** 3 - 6 * x ** 2 + 9 * x) / 2
a = Achsen(-.7, 5, -1.3, 4.2).graph(f3, -.12, 4.3).punkt(1, 2).punkt(2, 1).punkt(3, 0)
a.out.append(line(a.p(.4, 2), a.p(1.6, 2), OR, 2.5, '6 4'))
a.txt(1.1, 2.55, "H: f'(x) = 0", OR, 13).txt(2.95, 1.25, "W: f''(x) = 0", GR, 13).txt(3.9, -.6, 'berührt: f = 0, f\' = 0', TX, 12)
L += [(S + '01-bedingungen', 2, fig(a.svg('Graph dritten Grades mit Hochpunkt, Wendepunkt und Berührpunkt an der x-Achse'), 'Jede Eigenschaft des Graphen wird zu einer oder zwei Gleichungen.')),
      (S + '01-bedingungen', 1, plot('-4, 4, -8, 8', ['f(x) = a*x^3 + b*x^2 + c*x + d | a = 0.5, b = 0, c = -2, d = 1'], 'Vier Unbekannte $a, b, c, d$ bestimmen die Form. Du brauchst also vier Bedingungen.', 'f')),
      (S + '03-steckbrief', 1, fig(reihe(['Ansatz', 'Bedingungen', 'LGS lösen', 'Probe'], 'Ablauf: Ansatz, Bedingungen, Gleichungssystem, Probe'),
        'Diese vier Schritte passen auf jede Steckbriefaufgabe.')),
      (S + '04-scharen', 1, plot('-4, 6, -8, 8', ['f(x) = a*x*(x - 4) | a = 1'], 'Zwei Nullstellen sind vorgegeben, eine Bedingung fehlt: Es bleibt eine ganze Schar mit dem Parameter $a$.', 'f')),
      (S + '04-scharen', 2, plot('-5, 5, -8, 8', ['f(x) = x^2 - 2*t*x | t = 1', 'g(x) = -x^2'], 'Die Tiefpunkte aller Kurven der Schar liegen auf einer gemeinsamen Kurve, der **Ortskurve** $g$.', 'f'))]

# ---- K12 Bestand ----
g = lambda x: -.25 * (x - 3) ** 2 + 3.5
a = Achsen(-.6, 6.4, -.6, 4.4)
for i in range(6):
    p, q = a.p(i, g(i)), a.p(i + 1, g(i + 1))
    a.out.append(poly([a.p(i, 0), p, q, a.p(i + 1, 0)], OR, OR_H, 1.6))
a.graph(g, 0, 6)
L += [('klasse-12/03-bestand/02-aufsummieren', 1, fig(a.svg('Fläche unter einer Kurve, angenähert durch sechs Trapeze'), 'Trapeze folgen der Kurve viel besser als Rechtecke. Je schmaler, desto genauer.')),
      ('klasse-12/03-bestand/03-integralfunktion', 1, plot('-1, 7, -5, 9', ['f(x) = 2 - 0,5x', 'g(x) = 2x - 0,25x^2'], 'Blau die Änderungsrate $f$, orange die Integralfunktion $g$ ab $0$: $g$ steigt, solange $f$ positiv ist.'))]

# ---- K12 Skalarprodukt ----
Sk = 'klasse-12/05-skalarprodukt/'
s1 = [pfeil((100, 150), (290, 120), BL, 3), pfeil((100, 150), (80, 25), OR, 3), right((100, 150), 9, 18), text((200, 120), 'a', 16, BL, italic=True, bold=True), text((72, 90), 'b', 16, OR, italic=True, bold=True), text((230, 60), 'a · b = 0', 17, bold=True)]
L += [(Sk + '01-orthogonalitaet', 2, fig(bild(380, 170, 'Zwei senkrecht stehende Vektoren', s1), 'Stehen zwei Vektoren senkrecht aufeinander, ist ihr Skalarprodukt null, und umgekehrt.')),
      (Sk + '01-orthogonalitaet', 1, fig(bild(380, 150, 'Zwei Vektoren; die Projektion von b auf a ist markiert',
        [pfeil((50, 120), (330, 120), BL, 3), pfeil((50, 120), (210, 30), OR, 3), line((210, 30), (210, 120), GY, 1.5, '5 4'), line((50, 120), (210, 120), GR, 6), right((210, 120), 90, 12),
         text((320, 137), 'a', 16, BL, italic=True, bold=True), text((120, 62), 'b', 16, OR, italic=True, bold=True), text((130, 137), 'Schatten von b', 13, GR)]),
        'Anschaulich: Länge von $\\vec a$ mal Länge des Schattens, den $\\vec b$ auf $\\vec a$ wirft.')),
      (Sk + '02-winkel', 1, fig(bild(380, 160, 'Zwei Vektoren mit dem eingeschlossenen Winkel phi',
        [pfeil((80, 135), (320, 135), BL, 3), pfeil((80, 135), (230, 30), OR, 3), pfad('M135 135A55 55 0 0 0 125 103.5', stroke=GR, sw=2.5), text((150, 112), 'φ', 17, GR, italic=True, bold=True),
         text((310, 150), 'a', 16, BL, italic=True, bold=True), text((150, 62), 'b', 16, OR, italic=True, bold=True)]),
        'Aus $\\cos\\varphi = \\dfrac{\\vec a \\cdot \\vec b}{|\\vec a| \\cdot |\\vec b|}$ bekommst du den Winkel zwischen beiden.'))]

# ---- K12 Ebenen und Abstände ----
E = 'klasse-12/06-ebenen/'
def eb(h=240):
    r = Raum((150, 175), 36, (4, 6, 4), h)
    return r.flaeche([(3.5, .5, .5), (3.5, 5.5, 1), (0, 5, 3), (0, 0, 2.5)])
def Ep(s, t):
    A0, A1, B1, B0 = (3.5, .5, .5), (3.5, 5.5, 1), (0, 5, 3), (0, 0, 2.5)
    u = [A0[i] + (A1[i] - A0[i]) * s for i in range(3)]
    o = [B0[i] + (B1[i] - B0[i]) * s for i in range(3)]
    return tuple(u[i] + (o[i] - u[i]) * t for i in range(3))
r = eb().vektor(Ep(.2, .25), Ep(.75, .25), OR, 'u', 0, 14).vektor(Ep(.2, .25), Ep(.25, .85), GR, 'v', -12, 0).punkt(Ep(.2, .25), 'P', dx=-12, dy=8)
L += [(E + '01-ebenengleichungen', 1, fig(r.bild('Ebene mit Stützpunkt P und zwei Richtungsvektoren u und v'), 'Ein Punkt und **zwei** Richtungen, die nicht parallel sind, spannen die Ebene auf.'))]
q = Ep(.6, .5)
r = eb().punkt(Ep(.3, .5), 'A', GR).strecke(q, (q[0], q[1], q[2] + 1.6), GY, 1.5, '5 4').punkt((q[0], q[1], q[2] + 1.6), 'B', RD)
L += [(E + '01-ebenengleichungen', 2, fig(r.bild('Ebene mit einem Punkt A darin und einem Punkt B darüber'), 'Punktprobe: Liegt der Punkt in der Ebene, lassen sich beide Parameter passend finden.'))]
def normale(P, l=1.7):
    return (P[0] + .45 * l, P[1] + 0 * l, P[2] + .9 * l)
P0 = Ep(.5, .5)
r = eb().vektor(P0, normale(P0), RD, 'n', 12, 0).punkt(P0)
L += [(E + '02-koordinatenform', 1, fig(r.bild('Ebene mit senkrecht stehendem Normalenvektor'), 'Der Normalenvektor $\\vec n$ steht senkrecht auf der Ebene, also auf **beiden** Richtungsvektoren.'))]
r = Raum((150, 165), 38, (4, 6, 4), 240).flaeche([(3, 0, 0), (0, 4, 0), (0, 0, 3)]).punkt((3, 0, 0), 'S₁', OR, -14).punkt((0, 4, 0), 'S₂', OR, 8, 14).punkt((0, 0, 3), 'S₃', OR, 14)
L += [(E + '02-koordinatenform', 3, fig(r.bild('Dreieck zwischen den drei Spurpunkten einer Ebene'), 'Die drei Spurpunkte zeigen auf einen Blick, wie die Ebene im Koordinatensystem liegt.'))]
P0 = Ep(.5, .5)
r = eb(250).strecke((P0[0], P0[1] - 1.2, P0[2] + 2), P0, OR).strecke(P0, (P0[0], P0[1] + .7, P0[2] - 1.2), OR, 2, '5 4').punkt(P0, 'S', TX)
L += [(E + '03-schnitt', 1, fig(r.bild('Eine Gerade durchstößt eine Ebene im Punkt S'), 'Gerade in die Ebenengleichung einsetzen, nach $t$ auflösen: Das liefert den **Durchstoßpunkt** $S$.'))]
sw = [poly([(40, 130), (270, 130), (340, 90), (110, 90)], BL, LIGHT), line((190, 110), (290, 25), OR, 3), line((190, 110), (290, 110), GY, 2, '6 4'), line((290, 25), (290, 110), GY, 1.5, '4 4'),
      right((290, 110), 90, 12), dot((190, 110)), pfad('M235 110A45 45 0 0 0 224 81', stroke=GR, sw=2.5), text((250, 93), 'α', 17, GR, italic=True, bold=True), text((298, 20), 'g', 16, OR, italic=True, bold=True), text((70, 122), 'E', 16, BL, italic=True, bold=True)]
L += [(E + '03-schnitt', 2, fig(bild(380, 145, 'Schnittwinkel zwischen Gerade und Ebene, gemessen zum Schatten der Geraden', sw), 'Gemessen wird zwischen Gerade und ihrem Schatten in der Ebene. Deshalb steht in der Formel der **Sinus**.'))]
ze = [poly([(40, 120), (260, 120), (340, 75), (120, 75)], BL, LIGHT), poly([(120, 155), (250, 40), (330, 0), (200, 115)], OR, OR_H, op=.7),
      line((160, 120), (240, 75), RD, 4), text((70, 112), 'E₁', 15, BL, bold=True), text((305, 25), 'E₂', 15, OR, bold=True), text((252, 90), 'Schnittgerade', 13, RD, 'start', bold=True)]
L += [(E + '04-ebenen-lk', 2, fig(bild(380, 165, 'Zwei Ebenen, die sich in einer Geraden schneiden', ze), 'Zwei Ebenen sind identisch, echt parallel oder sie schneiden sich in einer Geraden.'))]

def lot(label, extra=()):
    return bild(380, 165, label, [poly([(40, 140), (270, 140), (340, 95), (110, 95)], BL, LIGHT), line((200, 120), (200, 25), OR, 3, '7 4'), right((200, 120), 0, 14),
                                  dot((200, 25), 5), dot((200, 120), 5, RD), text((215, 22), 'P', italic=True, bold=True), text((188, 130), 'F', 15, RD, italic=True, bold=True),
                                  text((218, 72), 'd', 17, OR, italic=True, bold=True), text((70, 132), 'E', 16, BL, italic=True, bold=True)] + list(extra))
Ab = 'klasse-12/07-abstaende/'
L += [(Ab + '01-punkt-ebene', 1, fig(lot('Lot vom Punkt P auf die Ebene E mit Fußpunkt F'), 'Der Abstand ist immer der **kürzeste** Weg, also die Länge des Lots.')),
      (Ab + '01-punkt-ebene', 2, fig(lot('Lot auf die Ebene und eine parallele Ebene durch P', [poly([(60, 45), (270, 45), (320, 8), (110, 8)], GR, 'none', 2, '6 4')]),
        'Alle Punkte mit diesem Abstand auf derselben Seite bilden die parallele Ebene durch $P$.')),
      (Ab + '02-punkt-gerade', 1, fig(bild(380, 160, 'Lot vom Punkt P auf die Gerade g', [line((30, 135), (350, 75), BL, 3), line((165, 25), (182, 115), OR, 3, '7 4'), right((182, 109.7), 10.6, 14),
        dot((165, 25), 5), dot((182, 108), 5, RD), text((180, 22), 'P', italic=True, bold=True), text((188, 128), 'F', 15, RD, italic=True, bold=True), text((340, 62), 'g', 16, BL, italic=True, bold=True)]),
        'Im Fußpunkt $F$ steht $\\overrightarrow{PF}$ senkrecht auf der Richtung der Geraden.')),
      (Ab + '02-punkt-gerade', 2, plot('-3, 7, -1, 10', ['f(x) = sqrt((x - 2)^2 + 9)'], 'Der Abstand von $P$ zu den Geradenpunkten als Funktion des Parameters. Das Minimum ist der gesuchte Abstand (Beispielwerte).')),
      (Ab + '03-windschief', 1, fig(bild(380, 175, 'Zwei windschiefe Geraden mit der kürzesten Verbindungsstrecke', [line((40, 45), (340, 45), BL, 3), line((90, 165), (290, 100), OR, 3),
        line((190, 45), (190, 132.5), RD, 3, '7 4'), right((190, 45), 0, 13), right((190, 132.5), 18, 13), dot((190, 45), 5), dot((190, 132.5), 5),
        text((330, 30), 'g', 16, BL, italic=True, bold=True), text((297, 93), 'h', 16, OR, italic=True, bold=True), text((204, 85), 'd', 17, RD, italic=True, bold=True)]),
        'Die kürzeste Verbindung steht auf **beiden** Geraden senkrecht.'))]

# ---- K13 ----
r13 = 'klasse-13/05-ableitungsregeln/'
pr = [rect(70, 40, 190, 100, LIGHT), rect(260, 40, 35, 100, OR_H, OR), rect(70, 15, 190, 25, GR_H, GR), rect(260, 15, 35, 25, '#f3d9fa', PU),
      text((165, 90), 'u · v', 18, bold=True), text((278, 90), 'du·v', 12, OR), text((165, 27), 'u·dv', 13, GR), text((165, 156), 'u', italic=True), text((55, 90), 'v', italic=True),
      text((278, 156), 'du', 14, OR), text((48, 27), 'dv', 14, GR)]
L += [(r13 + '01-produkt-kette', 2, fig(bild(380, 170, 'Rechteck mit den Seiten u und v, das in beide Richtungen ein wenig wächst', pr),
        'Wachsen beide Seiten ein wenig, kommen zwei Streifen dazu: $u\' v + u v\'$. Die winzige Ecke fällt im Grenzwert weg.')),
      (r13 + '01-produkt-kette', 1, fig(bild(380, 80, 'x wird erst von der inneren und dann von der äußeren Funktion verarbeitet',
        [text((25, 40), 'x', 18, italic=True), pfeil((42, 40), (90, 40)), rect(95, 20, 80, 40, LIGHT), text((135, 40), 'innen', 14, BL, bold=True), pfeil((180, 40), (228, 40)),
         rect(233, 20, 80, 40, OR_H, OR), text((273, 40), 'außen', 14, OR, bold=True), pfeil((318, 40), (355, 40)), text((368, 40), 'y', 18, italic=True)]),
        'Kettenregel: Ableitung außen (an der Stelle „innen“) **mal** Ableitung innen.')),
      (r13 + '02-ln-potenzen', 1, plot('-1, 8, -4, 5', ['f(x) = ln(x)', 'g(x) = 1/x'], 'Je größer $x$, desto flacher verläuft $\\ln x$. Genau das beschreibt die Ableitung $\\frac1x$ (orange; blau ist $\\ln x$).')),
      (r13 + '02-ln-potenzen', 2, plot('-1, 9, -1, 4', ['f(x) = sqrt(x)', 'g(x) = 0,5x^(-0,5)'], '$\\sqrt x = x^{1/2}$: Die Potenzregel gilt auch hier (blau: $\sqrt x$, orange: die Ableitung). Bei $0$ wird die Steigung unendlich groß.')),
      ('klasse-13/06-umkehrfunktionen/02-ableitung', 1, plot('-5, 6, -4, 6', ['f(x) = exp(x)', 'g(x) = ln(x)', 'h(x) = x'], 'Spiegeln an $y = x$ vertauscht $\\Delta x$ und $\\Delta y$. Aus der Steigung $m$ wird $\\frac1m$.'))]
M = 'klasse-13/07-modellieren/01-begrenztes-wachstum'
L += [(M, 1, plot('-1, 12, -10, 120', ['f(x) = 20 + 8x', 'g(x) = 20*1,2^x', 'h(x) = 100 - 80*exp(-0,3x)'], 'Gleicher Start, drei Verläufe: gleichmäßig, immer schneller, immer langsamer bis zur Schranke.')),
      (M, 2, plot('-1, 14, -10, 130', ['f(x) = S - (S - a)*exp(-k*x) | S = 100, a = 20, k = 0.3'], '$S$ ist die Schranke, $a$ der Startwert, $k$ das Tempo. Probiere aus, was welcher Regler bewirkt.', 'f'))]
pyr = [pyramide(110, 160, 150, 110), line((210, 133.5), (210, 23.5), OR, 2.5, '7 4'), right((210, 133.5), 0, 12), dot((210, 23.5), 5), dot((210, 133.5), 5, OR),
       text((224, 20), 'S', italic=True, bold=True), text((224, 80), 'h', 17, OR, italic=True, bold=True)]
L += [('klasse-13/08-koerper/02-spiegelung', 1, fig(bild(380, 175, 'Pyramide mit dem Lot von der Spitze auf die Grundfläche', pyr), 'Die Höhe eines Körpers ist der Abstand der Spitze von der Ebene der Grundfläche.')),
      ('klasse-13/08-koerper/02-spiegelung', 2, fig(bild(380, 165, 'Punkt P wird an der Ebene E zum Bildpunkt P Strich gespiegelt',
        [poly([(40, 108), (270, 108), (340, 63), (110, 63)], BL, LIGHT), line((200, 85), (200, 15), OR, 3), line((200, 85), (200, 155), OR, 3, '7 4'), right((200, 85), 0, 13),
         dot((200, 15), 5), dot((200, 155), 5, RD), dot((200, 85), 5), text((216, 14), 'P', italic=True, bold=True), text((218, 154), "P'", 15, RD, italic=True, bold=True),
         text((187, 96), 'F', 14, italic=True), text((70, 100), 'E', 16, BL, italic=True, bold=True)]),
        'Spiegeln heißt: das Lot auf die Ebene fällen und um dieselbe Strecke weitergehen.'))]

# ---- Grundlagen der Oberstufe ----
L += [('klasse-11/00-grundlagen/01-funktionen-gleichungen', 1, plot('-5, 5, -6, 6', ['f(x) = m*x + b | m = 1, b = -1'], '$m$ ist die Steigung, $b$ der $y$-Achsenabschnitt.', 'f')),
      ('klasse-11/00-grundlagen/01-funktionen-gleichungen', 2, plot('-6, 6, -6, 9', ['f(x) = a*(x - d)^2 + e | a = 1, d = 1, e = -2'], 'Scheitelpunktform: $d$ und $e$ verschieben, $a$ streckt und spiegelt.', 'f')),
      ('klasse-11/00-grundlagen/02-potenzen-exponential', 3, plot('-4, 5, -2, 20', ['f(x) = a*q^x | a = 2, q = 1.5'], '$a$ ist der Startwert, $q$ der Wachstumsfaktor. Für $q < 1$ fällt der Graph.', 'f'))]
import geo_svgs, geo2_svgs
L += [('klasse-11/00-grundlagen/03-pythagoras-koordinaten', 1, fig(*geo2_svgs.B['pyth'])), ('klasse-11/00-grundlagen/03-pythagoras-koordinaten', 2, fig(*geo2_svgs.B['abstand']))]
r = Raum((150, 165), 36, (4, 6, 4), 240)
r.vektor((0, 0, 0), (2, 3, 2), OR, 'a', -6, -12).strecke((0, 0, 0), (2, 0, 0), GR, 2, '6 4').strecke((2, 0, 0), (2, 3, 0), GR, 2, '6 4').strecke((2, 3, 0), (2, 3, 2), GR, 2, '6 4').punkt((2, 3, 2), 'P')
L += [('klasse-12/00-grundlagen/02-vektoren-geraden', 1, fig(r.bild('Ortsvektor zum Punkt P mit dem Weg entlang der drei Achsenrichtungen'), 'Die drei Koordinaten sind der Weg zum Punkt: erst in $x_1$-, dann in $x_2$-, dann in $x_3$-Richtung.'))]
a = Achsen(-.6, 4.6, -.6, 5).flaeche(lambda x: .25 * x * x + 1, lambda x: 0, 1, 3, BL).graph(lambda x: .25 * x * x + 1, -.4, 3.9).rand(1, 1.25).rand(3, 3.25)
a.txt(1, -.35, 'a', OR).txt(3, -.35, 'b', OR)
L += [('klasse-13/00-grundlagen/01-integral-vektoren', 1, fig(a.svg('Fläche unter einem Graphen zwischen den Grenzen a und b'), '$\\int_a^b f(x)\\,dx = F(b) - F(a)$: die Fläche zwischen Graph und Achse, solange $f$ positiv ist.')),
      ('klasse-13/00-grundlagen/01-integral-vektoren', 3, next(x[2] for x in L if x[0] == E + '02-koordinatenform')),
      ]

if __name__ == '__main__':
    schreiben(L)
