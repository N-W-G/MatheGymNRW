# Skizzen für klasse-7/03-winkel-dreiecke (Aufgaben-Figuren, nicht maßstabsgetreu).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k7_winkel_svgs.py .
# Schreibt klasse-7/03-winkel-dreiecke/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-7', '03-winkel-dreiecke', '_svg')
os.makedirs(OUT, exist_ok=True)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def vw(V, P, Q, r, color, label, lr=None, size=15):
    """Innenwinkel bei V zwischen den Strahlen nach P und Q."""
    a1, a2 = angle_of(V, P), angle_of(V, Q)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    return wedge(V, a1, a2, r, color, label=label, lr=lr or r * .66, lsize=size)


def rwin(V, P, Q, s=14):
    a1, a2 = angle_of(V, P), angle_of(V, Q)
    if (a2 - a1) % 360 > 180:
        a1 = a2
    return right(V, a1, s, TX)


def vlabel(V, c, s, d=17):
    dx, dy = V[0] - c[0], V[1] - c[1]
    L = math.hypot(dx, dy)
    return text((V[0] + dx / L * d, V[1] + dy / L * d), s, 16, TX, italic=True)


# ---------- Geradenkreuzung ----------
def kreuz(theta=64):
    O = (150, 105)
    sec = [(0, theta, 'α', OR), (theta, 180, 'β', GR), (180, 180 + theta, 'γ', PU), (180 + theta, 360, 'δ', RD)]
    inner = [wedge(O, a1, a2, 38, c, label=l, lr=25) for a1, a2, l, c in sec]
    inner += [line(pt(O, 0, 125), pt(O, 180, 125)), line(pt(O, theta, 98), pt(O, theta + 180, 98)), dot(O)]
    return svg(300, 210, 'Zwei sich schneidende Geraden mit den Winkeln alpha, beta, gamma und delta', inner, 250)


save('kreuz', kreuz())

# ---------- Parallelen mit Schnittgerade ----------
def par(theta, items, w=420, h=235):
    ys = (80, 180)
    P1 = (250, ys[0]); P2 = (P1[0] - (ys[1] - ys[0]) / math.tan(math.radians(theta)), ys[1])
    inner = []
    secs = [(0, theta), (theta, 180), (180, 180 + theta), (180 + theta, 360)]
    for idx, s, lab, col in items:
        V = (P1, P2)[idx]
        a1, a2 = secs[s]
        inner.append(wedge(V, a1, a2, 30, col, label=lab, lr=19, lsize=14))
    inner += [line((20, ys[0]), (390, ys[0])), line((20, ys[1]), (390, ys[1])),
              chevrons((20, ys[0]), (390, ys[0]), 1, BL, .12), chevrons((20, ys[1]), (390, ys[1]), 1, BL, .12),
              line(pt(P1, theta, 52), pt(P2, theta + 180, 52), PU),
              text((403, ys[0]), 'g', 16, BL, italic=True), text((403, ys[1]), 'h', 16, BL, italic=True),
              text(pt(P1, theta, 64), "t", 16, PU, italic=True), dot(P1), dot(P2)]
    return svg(w, h, 'Zwei parallele Geraden g und h, geschnitten von der Geraden t', inner, 400)


# par_a: α oben rechts an g; β gleiche Stelle an h; γ unten rechts an g; δ oben links an h
save('par_a', par(62, [(0, 0, 'α', OR), (1, 0, 'β', GR), (0, 3, 'γ', PU), (1, 1, 'δ', RD)]))
# par_b: α oben rechts an g; β oben links an h (gegeben); γ unten links an g
save('par_b', par(62, [(0, 0, 'α', OR), (1, 1, 'β', GR), (0, 2, 'γ', PU)]))
# par_c: α oben rechts an g; γ unten links an h (Stufe + Scheitel); ε unten rechts an h
save('par_c', par(62, [(0, 0, 'α', OR), (1, 2, 'γ', PU), (1, 3, 'ε', RD)]))


# ---------- Zickzack zwischen Parallelen ----------
def zick():
    A = (110, 55); P = (225, 115); B = (130, 175)
    aA = math.degrees(math.atan2(P[1] - A[1], P[0] - A[0]))
    aB = math.degrees(math.atan2(B[1] - P[1], P[0] - B[0]))
    inner = [wedge(A, 360 - aA, 360, 34, OR, label='α', lr=48, lsize=14),
             wedge(B, 0, aB, 34, GR, label='β', lr=48, lsize=14),
             vw(P, A, B, 30, PU, 'φ', 18, 14),
             line((20, 55), (390, 55)), line((20, 175), (390, 175)),
             chevrons((20, 55), (390, 55), 1, BL, .12), chevrons((20, 175), (390, 175), 1, BL, .12),
             line(A, P, PU), line(P, B, PU), dot(A), dot(B), dot(P),
             text((403, 55), 'g', 16, BL, italic=True), text((403, 175), 'h', 16, BL, italic=True),
             text((A[0] - 4, A[1] - 16), 'A', 15, TX, italic=True), text((B[0] - 4, B[1] + 17), 'B', 15, TX, italic=True),
             text((P[0] + 15, P[1]), 'P', 15, TX, italic=True)]
    return svg(420, 230, 'Zwei Parallelen g und h mit Knickstelle P', inner, 400)


save('zickzack', zick())


# ---------- Dreiecke ----------
def tri_base(A, B, C, names=True):
    c = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    out = [poly([A, B, C], fill=LIGHT, op=.5)]
    return out, c


def tri_abc():
    A, B, C = (45, 190), (285, 190), (215, 38)
    out, c = tri_base(A, B, C)
    out += [vw(A, B, C, 36, OR, 'α', 24), vw(B, A, C, 34, GR, 'β', 22), vw(C, A, B, 30, PU, 'γ', 21),
            vlabel(A, c, 'A'), vlabel(B, c, 'B'), vlabel(C, c, 'C')]
    return svg(330, 230, 'Dreieck ABC mit den Winkeln alpha, beta und gamma', out, 300)


def tri_gs():
    A, B, C = (50, 190), (270, 190), (160, 42)
    out, c = tri_base(A, B, C)
    out += [vw(A, B, C, 36, OR, 'α', 24), vw(B, A, C, 36, GR, 'β', 24), vw(C, A, B, 30, PU, 'γ', 20),
            ticks(A, C, 1), ticks(B, C, 1), vlabel(A, c, 'A'), vlabel(B, c, 'B'), vlabel(C, c, 'C')]
    return svg(320, 230, 'Gleichschenkliges Dreieck ABC mit gleich langen Seiten AC und BC', out, 290)


def tri_re():
    A, B, C = (60, 45), (285, 190), (60, 190)
    out, c = tri_base(A, B, C)
    out += [vw(A, B, C, 36, OR, 'α', 24), vw(B, A, C, 36, GR, 'β', 24), rwin(C, A, B),
            vlabel(A, c, 'A'), vlabel(B, c, 'B'), vlabel(C, c, 'C')]
    return svg(330, 230, 'Rechtwinkliges Dreieck ABC mit rechtem Winkel bei C', out, 300)


def tri_hoehe():
    A, B, C, D = (40, 190), (290, 190), (195, 38), (195, 190)
    out, c = tri_base(A, B, C)
    out += [line(C, D, GY, 2, '6 5'), rwin(D, C, B, 12), vw(A, B, C, 38, OR, 'α', 26), vw(B, A, C, 36, GR, 'β', 24),
            vw(C, A, D, 40, PU, 'φ', 27, 14), vw(C, D, B, 40, RD, 'ψ', 27, 14),
            vlabel(A, c, 'A'), vlabel(B, c, 'B'), vlabel(C, c, 'C'), text((D[0], D[1] + 17), 'D', 16, TX, italic=True)]
    return svg(330, 235, 'Dreieck ABC mit Höhe CD auf die Seite AB', out, 300)


save('tri_abc', tri_abc()); save('tri_gs', tri_gs()); save('tri_re', tri_re()); save('tri_hoehe', tri_hoehe())


# ---------- Thaleskreis ----------
def thales(mit_m=False):
    M = (160, 160); R = 120
    A, B = (40, 160), (280, 160)
    C = pt(M, 105, R)
    c = M
    out = [f'<path d="M{A[0]} {A[1]} A{R} {R} 0 0 1 {B[0]} {B[1]}" fill="{LIGHT}" fill-opacity=".45" stroke="{GY}" stroke-width="2"/>',
           poly([A, B, C], stroke=BL, w=2.5)]
    if mit_m:
        out += [line(M, C, RD, 2, '6 5'), vw(A, B, C, 38, OR, 'α', 25, 14), vw(C, A, M, 30, PU, 'ε', 20, 13),
                vw(C, M, B, 30, GR, 'ζ', 20, 13), vw(M, A, C, 28, RD, 'μ', 18, 13), dot(M),
                text((M[0], M[1] + 17), 'M', 15, TX, italic=True)]
    else:
        out += [vw(A, B, C, 38, OR, 'α', 25, 14), vw(B, A, C, 36, GR, 'β', 24, 14), vw(C, A, B, 30, PU, 'γ', 20, 14),
                dot(M), text((M[0], M[1] + 17), 'M', 15, TX, italic=True)]
    out += [vlabel(A, (A[0] + 60, A[1]), 'A'), vlabel(B, (B[0] - 60, B[1]), 'B'), vlabel(C, M, 'C')]
    return svg(320, 205, 'Halbkreis über der Strecke AB mit Punkt C auf dem Kreis', out, 300)


save('thales', thales()); save('thales_m', thales(True))

# ---------- Parallelogramm ----------
def parallelogramm():
    A, B, C, D = (40, 190), (230, 190), (310, 55), (120, 55)
    c = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    out = [poly([A, B, C, D], fill=LIGHT, op=.5),
           chevrons(A, B, 1), chevrons(D, C, 1), chevrons(A, D, 2), chevrons(B, C, 2),
           vw(A, B, D, 32, OR, 'α', 22, 14), vw(B, A, C, 30, GR, 'β', 21, 14),
           vw(C, B, D, 32, PU, 'γ', 22, 14), vw(D, A, C, 30, RD, 'δ', 21, 14),
           vlabel(A, c, 'A'), vlabel(B, c, 'B'), vlabel(C, c, 'C'), vlabel(D, c, 'D')]
    return svg(350, 230, 'Parallelogramm ABCD mit den Winkeln alpha, beta, gamma und delta', out, 320)


save('parallelogramm', parallelogramm())
print('ok', len(os.listdir(OUT)), 'Skizzen in', OUT)
