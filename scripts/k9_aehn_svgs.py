# Skizzen für klasse-9/08-aehnlichkeit (Aufgaben-Figuren, nicht maßstabsgetreu, nur Buchstaben – Zahlen stehen im Text).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k9_aehn_svgs.py .
# Schreibt klasse-9/08-aehnlichkeit/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
# Alle Skizzen sind höchstens 340 Einheiten breit und skalieren per max-width:100%.
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-9', '08-aehnlichkeit', '_svg')
os.makedirs(OUT, exist_ok=True)
WATER = '#d0ebff'


def S(w, h, label, inner):
    s = svg(w, h, label, [x for x in inner if x], w / 1.3)
    return s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def lbl(p, s, color=TX, size=17):
    return text(p, s, size, color, italic=True, bold=True)


def lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def add(p, d, k=1.0):
    return (p[0] + d[0] * k, p[1] + d[1] * k)


def off(p, dx, dy):
    return (p[0] + dx, p[1] + dy)


def stretch(z, p, k):
    return (z[0] + k * (p[0] - z[0]), z[1] + k * (p[1] - z[1]))


# ---------- Lektion 1: Zentrische Streckung ----------

def streckung(k, name, label, z, tri, names, w, h, fills=True):
    """Dreieck tri (3 Punkte) und sein Bild unter der Streckung mit Zentrum z und Faktor k."""
    img = [stretch(z, p, k) for p in tri]
    out = []
    for p, q in zip(tri, img):
        far = q if abs(k) > 1 else p
        out.append(line(z, far if k > 0 else q, GY, 1.6, '5 4'))
    if k < 0:
        for p in tri:
            out.append(line(z, p, GY, 1.6, '5 4'))
    out.append(poly(tri, BL, LIGHT, 2.5))
    out.append(poly(img, OR, '#fff0e6', 2.5))
    cen1 = (sum(p[0] for p in tri) / 3, sum(p[1] for p in tri) / 3)
    cen2 = (sum(p[0] for p in img) / 3, sum(p[1] for p in img) / 3)
    for p, n in zip(tri, names):
        out.append(lbl(outward_pt(p, cen1, 14), n, BL))
    for p, n in zip(img, names):
        out.append(lbl(outward_pt(p, cen2, 14), n + "'", OR))
    out.append(dot(z, 4))
    out.append(lbl(off(z, -4, 16) if k > 0 else off(z, 0, 17), 'Z', TX))
    return S(w, h, label, out)


def outward_pt(p, c, d):
    dx, dy = p[0] - c[0], p[1] - c[1]
    L = math.hypot(dx, dy) or 1
    return (p[0] + dx / L * d, p[1] + dy / L * d)


Z1 = (25, 165)
T1 = [(85, 150), (122, 153), (103, 120)]
save('streckung_k2', streckung(2, 'k2', 'Zentrische Streckung des Dreiecks ABC mit Zentrum Z: Bild A\'B\'C\'', Z1, T1, 'ABC', 270, 185))

Z2 = (28, 165)
T2 = [(190, 152), (255, 142), (222, 90)]
save('streckung_klein', streckung(0.5, 'k05', 'Verkleinerung des Dreiecks ABC mit Zentrum Z', Z2, T2, 'ABC', 290, 185))

Z3 = (165, 100)
T3 = [(205, 75), (250, 85), (225, 40)]
save('streckung_negativ', streckung(-1.5, 'kneg', 'Streckung mit negativem Faktor: Das Bild liegt auf der anderen Seite von Z', Z3, T3, 'ABC', 290, 215))


def gitter():
    u = 34; x0, y0 = 34, 244

    def P(x, y):
        return (x0 + u * x, y0 - u * y)
    out = []
    for i in range(0, 8):
        out.append(line(P(i, 0), P(i, 7), '#dee2e6', 1.2))
        out.append(line(P(0, i), P(7, i), '#dee2e6', 1.2))
    out.append(line(P(0, 0), P(7.3, 0), TX, 2))
    out.append(line(P(0, 0), P(0, 7.3), TX, 2))
    for i in range(1, 8):
        out.append(text(P(i, -0.45), str(i), 13, TX))
        out.append(text(P(-0.45, i), str(i), 13, TX))
    out.append(text(P(7.3, -0.5), 'x', 14, TX, italic=True))
    out.append(text(P(0.5, 7.5), 'y', 14, TX, italic=True))
    tri = [(1, 1), (3, 1), (2, 3)]
    img = [(2, 2), (6, 2), (4, 6)]
    for p in img:
        out.append(line(P(0, 0), P(*p), GY, 1.6, '5 4'))
    out.append(poly([P(*p) for p in tri], BL, LIGHT, 2.5))
    out.append(poly([P(*p) for p in img], OR, '#fff0e6', 2.5))
    for p, n, d in zip(tri, 'ABC', [(10, 12), (12, 12), (-14, -6)]):
        out.append(lbl(off(P(*p), *d), n, BL))
    for p, n, d in zip(img, 'ABC', [(16, -12), (14, -10), (-2, -14)]):
        out.append(lbl(off(P(*p), *d), n + "'", OR))
    out.append(dot(P(0, 0), 4))
    out.append(lbl(off(P(0, 0), -10, 12), 'Z', TX))
    return S(300, 270, 'Koordinatengitter: Dreieck ABC und sein Bild bei der Streckung vom Ursprung Z aus', out)


save('streckung_gitter', gitter())


def lochkamera():
    K = (40, 40); L = (160, 100); B = (220, 130); F = (40, 100)
    out = [
        line((20, 100), (285, 100), '#ced4da', 1.5, '4 4'),
        line((160, 10), (160, 92), TX, 5, None, 'butt'), line((160, 108), (160, 190), TX, 5, None, 'butt'),
        line((220, 60), (220, 150), GY, 4, None, 'butt'),
        line(F, K, GR, 4),
        line(K, B, OR, 2, '6 4'),
        line((220, 100), B, GR, 4),
        dot(K, 4, GR), dot(B, 4, GR), dot(L, 3.5),
        lbl((28, 36), 'K', GR), lbl((176, 82), 'L', TX), lbl((238, 135), 'B', GR),
        lbl((40, 118), 'Kerze', TX, 14), lbl((160, 204), 'Lochblende', TX, 14), lbl((222, 168), 'Schirm', TX, 14),
    ]
    return S(290, 215, 'Lochkamera: Kerzenflamme K, Loch L, Bildpunkt B auf dem Schirm (Bild steht auf dem Kopf)', out)


save('lochkamera', lochkamera())

# ---------- Lektion 2: Ähnliche Figuren ----------


def dreiecke():
    A, B, C = (20, 160), (120, 160), (70, 80)
    A2, B2, C2 = (170, 175), (325, 175), (247, 47)
    out = []
    for tri, ns, col, fill in ((( A, B, C), "", BL, LIGHT), ((A2, B2, C2), "'", OR, '#fff0e6')):
        a, b, c = tri
        out.append(poly(tri, col, fill, 2.5))
        cen = ((a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3)
        for p, n in zip(tri, 'ABC'):
            out.append(lbl(outward_pt(p, cen, 15), n + ns, col))
        for p, q, n in ((b, c, 'a'), (c, a, 'b'), (a, b, 'c')):
            out.append(lbl(label_out(p, q, cen, n + ns, 15, 8), n + ns, col, 16))
    return S(365, 200, 'Zwei ähnliche Dreiecke ABC und A\'B\'C\' mit den Seiten a, b, c und a\', b\', c\'', out)


save('dreiecke_aehnlich', dreiecke())

# ---------- Lektion 3: Strahlensätze ----------


def v_figur(name='v_figur', letters=('S', 'A', "A'", 'B', "B'"), label='V-Figur'):
    Sx = (25, 115)
    d1 = (math.cos(math.radians(20)), -math.sin(math.radians(20)))
    d2 = (math.cos(math.radians(20)), math.sin(math.radians(20)))
    L = 290
    p1, p2 = add(Sx, d1, L), add(Sx, d2, L)
    A, A2 = add(Sx, d1, L * .40), add(Sx, d1, L * .88)
    B, B2 = add(Sx, d2, L * .40), add(Sx, d2, L * .88)
    s, a, a2, b, b2 = letters
    out = [line(Sx, p1, GY, 2), line(Sx, p2, GY, 2),
           line(A, B, BL, 3), line(A2, B2, BL, 3),
           chevrons(A, B, 1, BL, .5), chevrons(A2, B2, 1, BL, .5)]
    for p in (Sx, A, A2, B, B2):
        out.append(dot(p, 4))
    out += [lbl(off(Sx, -14, 0), s), lbl(off(A, -6, -14), a), lbl(off(A2, -6, -14), a2),
            lbl(off(B, -6, 15), b), lbl(off(B2, -6, 15), b2)]
    return S(320, 228, 'V-Figur: zwei Strahlen von S aus, von den Parallelen AB und A\'B\' geschnitten', out)


save('v_figur', v_figur())


def x_figur():
    Sx = (120, 105)
    d1 = (-math.cos(math.radians(32)), -math.sin(math.radians(32)))   # nach links oben
    d2 = (-math.cos(math.radians(32)), math.sin(math.radians(32)))    # nach links unten
    A = add(Sx, d1, 95); A2 = add(Sx, d1, -152)
    B = add(Sx, d2, 95); B2 = add(Sx, d2, -152)
    out = [line(add(Sx, d1, 120), add(Sx, d1, -180), GY, 2), line(add(Sx, d2, 120), add(Sx, d2, -180), GY, 2),
           line(A, B, BL, 3), line(A2, B2, BL, 3),
           chevrons(A, B, 1, BL, .5), chevrons(A2, B2, 1, BL, .5)]
    for p in (Sx, A, A2, B, B2):
        out.append(dot(p, 4))
    out += [lbl(off(Sx, 2, -16), 'S'), lbl(off(A, -4, -14), 'A'), lbl(off(B, -4, 15), 'B'),
            lbl(off(A2, 14, 6), "A'"), lbl(off(B2, 14, -6), "B'")]
    return S(330, 210, 'X-Figur: zwei Geraden schneiden sich in S, die Parallelen AB und A\'B\' liegen auf verschiedenen Seiten von S', out)


save('x_figur', x_figur())


def schatten():
    g = 150
    out = [line((10, g), (330, g), TX, 2.5)]
    K, F, E = (40, 100), (40, g), (100, g)
    T, G, H = (190, 30), (190, g), (334 - 0, g)
    H = (190 + 144, g)
    out += [line(F, K, GR, 4), line(F, E, GY, 4),
            line(G, T, GR, 4), line(G, H, GY, 4),
            line(K, E, OR, 2, '6 4'), line(T, H, OR, 2, '6 4')]
    for p in (K, F, E, T, G, H):
        out.append(dot(p, 3.5))
    out += [lbl((28, 96), 'K'), lbl((28, 165), 'F'), lbl((108, 165), 'E'),
            lbl((178, 26), 'T'), lbl((178, 165), 'G'), lbl((H[0] - 2, 165), 'H')]
    return S(340, 180, 'Mensch (Kopf K, Fuß F, Schattenende E) und Baum (Spitze T, Fuß G, Schattenende H) im selben Sonnenlicht', out)


save('schatten', schatten())


def fluss():
    yf, yn = 55, 115
    out = [f'<rect x="10" y="{yf}" width="320" height="{yn - yf}" fill="{WATER}"/>',
           line((10, yf), (330, yf), GR, 3), line((10, yn), (330, yn), GR, 3)]
    T = (70, yf); P = (70, yn); Z = (150, yn); Q = (190, yn)
    R = (190, yn + 30)
    out += [line(T, P, BL, 3), line(Q, R, BL, 3), line(T, add(Z, (80, 60), .5), OR, 2, '6 4'),
            right(P, 0, 12), right(Q, 270, 12)]
    out.append(text((200, 85), 'Fluss', 15, '#1c7ed6', italic=True))
    for p in (T, P, Z, Q, R):
        out.append(dot(p, 4))
    out += [lbl(off(T, -2, -14), 'T'), lbl(off(P, -2, 15), 'P'), lbl(off(Z, 0, 15), 'Z'),
            lbl(off(Q, 16, -12), 'Q'), lbl(off(R, 13, 6), 'R')]
    return S(340, 170, 'Flussbreite: Baum T am anderen Ufer, Punkte P, Z, Q am diesseitigen Ufer, R hinter Q', out)


save('fluss', fluss())


def laterne():
    g = 170
    L = (60, 30); F = (60, g); Sx = (300, g)
    t = (120 - 30) / 140
    Pp = (60 + 240 * t, g); K = (Pp[0], 120)
    out = [line((10, g), (330, g), TX, 2.5), line(F, L, GY, 5),
           line(L, Sx, OR, 2, '6 4'), line(Pp, K, GR, 4), line(Pp, Sx, '#adb5bd', 4),
           right(F, 0, 12), right(Pp, 0, 12)]
    out.append(f'<circle cx="{f(L[0])}" cy="{f(L[1])}" r="7" fill="#ffe066" stroke="{OR}" stroke-width="2"/>')
    for p in (F, K, Pp, Sx):
        out.append(dot(p, 3.5))
    out += [lbl(off(L, -14, -6), 'L'), lbl(off(F, -2, 16), 'F'), lbl(off(K, 12, -8), 'K'),
            lbl(off(Pp, -2, 16), 'P'), lbl(off(Sx, 0, 16), 'S')]
    return S(330, 195, 'Laterne L mit Fußpunkt F, Person (Kopf K, Fuß P) und Schattenspitze S', out)


save('laterne', laterne())


def dach():
    Sx = (170, 22); A2 = (30, 150); B2 = (310, 150)
    A = lerp(Sx, A2, .38); B = lerp(Sx, B2, .38)
    out = [line(Sx, A2, '#8a6d3b', 4), line(Sx, B2, '#8a6d3b', 4), line(A2, B2, TX, 3),
           line(A, B, BL, 4)]
    for p in (Sx, A, B, A2, B2):
        out.append(dot(p, 4))
    out += [lbl(off(Sx, 0, -13), 'S'), lbl(off(A, -14, -4), 'A'), lbl(off(B, 14, -4), 'B'),
            lbl(off(A2, -4, 16), "A'"), lbl(off(B2, 4, 16), "B'")]
    return S(340, 180, 'Dachstuhl: Spitze S, Querbalken AB, Dachbreite A\'B\' (parallel)', out)


save('dach', dach())

def rampe():
    g = 150
    S0 = (30, g); T = (300, g - 62); F = (300, g)
    t = .55
    P = lerp(S0, T, t); Q = (P[0], g)
    out = [line((10, g), (330, g), TX, 2.5), line(S0, T, '#8a6d3b', 5),
           line(T, F, GY, 3, '6 4'), line(P, Q, BL, 4),
           right(Q, 0, 12), right(F, 90, 12)]
    for p in (S0, T, F, P, Q):
        out.append(dot(p, 3.5))
    out += [lbl(off(S0, -2, 16), 'S'), lbl(off(T, 0, -14), 'T'), lbl(off(F, 12, 14), 'F'),
            lbl(off(P, -14, -8), 'P'), lbl(off(Q, 0, 16), 'Q')]
    return S(340, 185, 'Rampe von S (unten) nach T (oben), senkrechte Stuetze PQ, Hoehe TF am oberen Ende', out)


save('rampe', rampe())

def quadrat_dreieck():
    A, B, C = (25, 175), (315, 175), (110, 30)
    g, h = 290, 145
    x = g * h / (g + h)
    G = lerp(A, C, x / h); F = lerp(B, C, x / h)
    D = (G[0], 175); E = (F[0], 175)
    out = [poly([A, B, C], BL, LIGHT, 2.5), poly([D, E, F, G], OR, '#fff0e6', 2.5)]
    for p in (A, B, C, D, E, F, G):
        out.append(dot(p, 3.5))
    out += [lbl(off(A, -12, 6), 'A'), lbl(off(B, 12, 6), 'B'), lbl(off(C, 0, -14), 'C'),
            lbl(off(D, 0, 16), 'D'), lbl(off(E, 0, 16), 'E'), lbl(off(F, 13, -6), 'F'), lbl(off(G, -13, -6), 'G')]
    return S(340, 200, 'Dreieck ABC mit einbeschriebenem Quadrat DEFG: D und E auf AB, G auf AC, F auf BC', out)


save('quadrat_dreieck', quadrat_dreieck())
print('ok')
