# Skizzen für klasse-10/03-trigonometrie (Aufgaben-Figuren, nicht maßstabsgetreu, nur Buchstaben – Zahlen stehen im Text).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k10_trig_svgs.py .
# Schreibt klasse-10/03-trigonometrie/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-10', '03-trigonometrie', '_svg')
os.makedirs(OUT, exist_ok=True)


def S(w, h, label, inner):
    s = svg(w, h, label, inner, w / 1.3)
    return s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def lab(s, p, color=TX, size=16):
    return text(p, s, size, color, italic=True)


def rtri(A, B, C, nA, nB, nC, sides=None, angles=('α', 'β'), arc=34):
    """Rechtwinkliges Dreieck, rechter Winkel bei C, Winkel α bei A und β bei B (angles=None: ohne Bögen).
    sides = (a, b, c) beschriftet BC, AC, AB."""
    c0 = centroid([A, B, C])
    out = [poly([A, B, C], BL, LIGHT, 2.5, op=1)]
    dC1, dC2 = angle_of(C, A), angle_of(C, B)
    out.append(right(C, dC1 if (dC2 - dC1) % 360 == 90 else dC2, 12, PU))
    if angles:
        for V, P, Q, nm, col in ((A, B, C, angles[0], OR), (B, C, A, angles[1], GR)):
            a1, a2 = angle_of(V, P), angle_of(V, Q)
            if (a2 - a1) % 360 > 180:
                a1, a2 = a2, a1
            out.append(wedge(V, a1, a2, arc, col, label=nm, lr=arc * 1.6, lsize=16))
    for V, n in ((A, nA), (B, nB), (C, nC)):
        out.append(lab(n, (V[0] + (V[0] - c0[0]) * .2, V[1] + (V[1] - c0[1]) * .2)))
    if sides:
        a, b, c = sides
        if a: out.append(lab(a, outward(B, C, A, 15), RD))
        if b: out.append(lab(b, outward(A, C, B, 15), GR))
        if c: out.append(lab(c, outward(A, B, C, 15), BL))
    return out


def moved(pts, w, h, rot_deg=0):
    c = centroid(pts)
    pr = rot(pts, c, rot_deg)
    m = fit(pr, w, h, 34)
    return [m(p) for p in pr]


# 1 Ähnliche Dreiecke mit gleichem Winkel
A = (40, 150); C1 = (130, 150); B1 = (130, 100); C2 = (270, 150); B2 = (270, 52)
inner = [poly([A, C2, B2], BL, '#f1f3fb', 2, op=1), poly([A, C1, B1], BL, LIGHT, 2.5, op=1),
         right(C1, 90, 11, PU), right(C2, 90, 11, PU),
         wedge(A, 0, angle_of(A, B1), 42, OR, label='α', lr=62, lsize=16),
         lab('A', (A[0] - 14, 158)), lab('C', (C1[0] - 6, 168)), lab('B', (C1[0] + 8, 88)),
         lab('C′', (C2[0] + 4, 168)), lab('B′', (C2[0] + 12, 46))]
save('aehnlich', S(320, 185, 'Zwei ineinanderliegende rechtwinklige Dreiecke mit demselben Winkel alpha bei A', inner))

# 2 Standarddreieck ABC
A, B, C = (40, 150), (250, 40), (250, 150)
save('abc', S(320, 185, 'Rechtwinkliges Dreieck ABC, rechter Winkel bei C, Winkel alpha bei A und beta bei B',
              rtri(A, B, C, 'A', 'B', 'C', sides=('a', 'b', 'c'))))

# 3 gedrehtes Dreieck PQR (rechter Winkel bei Q)
P, R, Q = moved([(40, 150), (250, 40), (250, 150)], 320, 185, 205)
save('gedreht', S(320, 185, 'Gedrehtes rechtwinkliges Dreieck PQR, rechter Winkel bei Q, Winkel alpha bei P und beta bei R',
                  rtri(P, R, Q, 'P', 'R', 'Q', sides=('p', 'r', 'q'))))

# 4 Dreieck KLM (rechter Winkel bei L)
K, M, L = moved([(250, 150), (40, 150), (40, 45)], 320, 185, -20)
save('klm', S(320, 185, 'Rechtwinkliges Dreieck KLM, rechter Winkel bei L, Winkel alpha bei K und beta bei M',
              rtri(K, M, L, 'K', 'M', 'L', sides=('k', 'm', 'l'))))

# 5 Rampe / Straße
A, B, C = (40, 150), (270, 70), (270, 150)
inner = [line((20, 150), (310, 150), GY, 3), poly([A, B, C], BL, LIGHT, 2.5, op=1),
         line(A, B, BL, 5), right(C, 90, 12, PU),
         wedge(A, 0, angle_of(A, B), 44, OR, label='α', lr=64, lsize=16),
         lab('b', (155, 168), GR), lab('h', (290, 110), RD), lab('s', (140, 92), BL)]
save('rampe', S(320, 185, 'Rampe oder Straße mit Steigungswinkel alpha, Länge s, Höhenunterschied h und waagerechter Strecke b', inner))

# 6 Turm: Beobachter, Augenhöhe e, Entfernung d, Höhe h über Augenhöhe
G = 170
inner = [line((10, G), (310, G), GY, 3),
         poly([(250, G), (250, 20), (276, 20), (276, G)], GY, '#e9ecef', 2, op=1),
         line((60, 128), (250, 128), GY, 1.5, '6 4'), line((60, 128), (250, 52), BL, 2.5),
         line((60, 128), (60, G), TX, 4), dot((60, 128), 5, TX),
         line((250, 128), (250, 52), RD, 4),
         wedge((60, 128), 0, angle_of((60, 128), (250, 52)), 52, OR, label='α', lr=76, lsize=16),
         lab('d', (155, 146), GR), lab('e', (46, 150), TX), lab('h', (236, 92), RD)]
save('turm', S(320, 190, 'Beobachter mit Augenhöhe e im Abstand d vor einem Turm, Blickwinkel alpha zur Turmspitze', inner))

# 7 Leiter an der Wand
V = (240, 165)
inner = [line((40, 20), (40, 165), GY, 3), line((10, 165), (310, 165), GY, 3),
         line(V, (40, 40), BL, 5), right((40, 165), 0, 13, PU),
         wedge(V, angle_of(V, (40, 40)), 180, 40, OR, label='α', lr=62, lsize=16),
         lab('Wand', (22, 95), GY, 13), lab('l', (150, 92), BL), lab('h', (24, 52), RD), lab('a', (140, 182), GR)]
save('leiter', S(320, 195, 'Leiter der Länge l, die an einer senkrechten Wand lehnt und mit dem Boden den Winkel alpha bildet', inner))

# 8 Dachquerschnitt
A, B, Sp, F = (40, 150), (280, 150), (160, 52), (160, 150)
inner = [poly([A, B, Sp], BL, LIGHT, 2.5, op=1), line(Sp, F, OR, 2.5, '6 4'), right(F, 90, 11, PU),
         wedge(A, 0, angle_of(A, Sp), 40, OR, label='α', lr=60, lsize=16),
         line((40, 166), (280, 166), GY, 1.5), lab('b', (160, 180), GR), lab('h', (174, 108), RD), lab('s', (86, 88), BL)]
save('dach', S(320, 195, 'Querschnitt eines Satteldachs mit Spannweite b, Höhe h, Sparrenlänge s und Dachneigung alpha', inner))

# 9 Steigflug
A, B, C = (40, 160), (270, 60), (270, 160)
inner = [line((20, 160), (310, 160), GY, 3), line(A, B, BL, 3, '8 5'), dot(B, 6, BL),
         line(B, C, RD, 2, '5 4'), right(C, 90, 12, PU),
         wedge(A, 0, angle_of(A, B), 46, OR, label='α', lr=68, lsize=16),
         lab('s', (140, 94), BL), lab('h', (288, 112), RD), lab('d', (155, 178), GR), lab('Start', (40, 180), GY, 12)]
save('flug', S(320, 195, 'Steigflug eines Flugzeugs mit Steigwinkel alpha, Flugstrecke s, Höhe h und Bodenstrecke d', inner))

# 10 Dreieck ABC ohne Winkelbögen (Winkel aus zwei Seiten)
A, B, C = (40, 150), (270, 60), (270, 150)
save('abc-ohne', S(320, 185, 'Rechtwinkliges Dreieck ABC, rechter Winkel bei C, ohne Winkelbögen',
                   rtri(A, B, C, 'A', 'B', 'C', sides=('a', 'b', 'c'), angles=None)))
print('ok')
