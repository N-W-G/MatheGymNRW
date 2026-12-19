# Skizzen für klasse-9/01-pythagoras (Aufgaben-Figuren, nicht maßstabsgetreu).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k9_pyth_svgs.py .
# Schreibt klasse-9/01-pythagoras/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
# Alle Skizzen sind höchstens 340 Einheiten breit und skalieren per max-width:100% (kein Überlaufen bei 400 px).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-9', '01-pythagoras', '_svg')
os.makedirs(OUT, exist_ok=True)


def S(w, h, label, inner):
    s = svg(w, h, label, inner, w / 1.3)
    return s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def lab(s, p, color=TX, size=16):
    return text(p, s, size, color, italic=True)


# 1 Drei Dreiecke, Hypotenuse erkennen
def tri(cx, cy, ang, l1, l2, names, num):
    V = (0, 0)
    P = pt(V, ang, l1); Q = pt(V, ang + 90, l2)
    pts = [V, P, Q]
    c = centroid(pts)
    sh = lambda p: (p[0] - c[0] + cx, p[1] - c[1] + cy)
    V, P, Q = map(sh, pts)
    c = (cx, cy)
    out = [poly([V, P, Q], BL, LIGHT, 2, op=1), right(V, ang, 11, PU)]
    out.append(lab(names[0], label_out(V, P, c, names[0], 16, 8)))
    out.append(lab(names[1], label_out(V, Q, c, names[1], 16, 8)))
    out.append(lab(names[2], label_out(P, Q, c, names[2], 16, 8)))
    out.append(text((cx, 112), num, 14, GY))
    return out


inner = []
inner += tri(57, 62, 0, 70, 48, ('p', 'q', 'r'), 'Dreieck 1')
inner += tri(170, 62, 205, 60, 52, ('u', 'w', 'v'), 'Dreieck 2')
inner += tri(285, 62, 115, 56, 66, ('m', 'k', 'l'), 'Dreieck 3')
save('erkennen', S(340, 125, 'Drei rechtwinklige Dreiecke mit Seitenbezeichnungen', inner))

# 2 Raute mit Diagonalen
A, B, C, D = (60, 90), (170, 20), (280, 90), (170, 160)
M = (170, 90)
inner = [poly([A, B, C, D], BL, LIGHT, 2.5, op=1),
         line(A, C, OR, 2, '6 4'), line(B, D, GR, 2, '6 4'),
         right(M, 0, 12, PU),
         lab('e', (115, 78), OR), lab('f', (183, 55), GR), lab('a', (104, 42), BL)]
inner += [lab('A', (44, 90)), lab('B', (170, 6)), lab('C', (296, 90)), lab('D', (170, 174))]
save('raute', S(340, 185, 'Raute mit den beiden Diagonalen e und f und der Seite a', inner))

# 3 Gleichschenkliges Dreieck mit Höhe
A, B, Cc = (50, 150), (270, 150), (160, 30)
H = (160, 150)
inner = [poly([A, B, Cc], BL, LIGHT, 2.5, op=1), line(Cc, H, OR, 2.5, '6 4'),
         right(H, 90, 12, PU), right(H, 180, 12, PU) if False else '',
         lab('g', (160, 168)), lab('s', (92, 82), BL), lab('s', (228, 82), BL), lab('h', (174, 92), OR)]
save('gleichschenklig', S(340, 180, 'Gleichschenkliges Dreieck mit Basis g, Schenkeln s und Höhe h', inner))

# 4 Gleichseitiges Dreieck
A, B, Cc = (60, 150), (260, 150), (160, 150 - 100 * math.sqrt(3))
H = (160, 150)
inner = [poly([A, B, Cc], BL, LIGHT, 2.5, op=1), line(Cc, H, OR, 2.5, '6 4'), right(H, 90, 12, PU),
         lab('a', (160, 168)), lab('a', (98, 80)), lab('a', (224, 80)), lab('h', (174, 100), OR)]
save('gleichseitig', S(340, 180, 'Gleichseitiges Dreieck mit Seitenlänge a und Höhe h', inner))

# 5 Quader mit Flächen- und Raumdiagonale
W, Hh, dx, dy = 150, 80, 70, 45
x0, y0 = 60, 150
Af, Bf, Cf, Df = (x0, y0), (x0 + W, y0), (x0 + W, y0 - Hh), (x0, y0 - Hh)
sh = lambda p: (p[0] + dx, p[1] - dy)
Ab, Bb, Cb, Db = map(sh, (Af, Bf, Cf, Df))
inner = [poly([Af, Bf, Cf, Df], BL, LIGHT, 2.2, op=1),
         poly([Df, Cf, Cb, Db], BL, '#d0d9f7', 2.2, op=1),
         poly([Bf, Bb, Cb, Cf], BL, '#c2cdf2', 2.2, op=1),
         line(Af, Ab, BL, 1.5, '4 4'), line(Ab, Bb, BL, 1.5, '4 4'), line(Ab, Db, BL, 1.5, '4 4'),
         line(Af, Bb, OR, 2.5, '6 4'), line(Af, Cb, GR, 2.8),
         lab('a', mid(Af, Bf)[0:1] + (y0 + 14,)), lab('b', (Bf[0] + dx / 2 + 12, Bf[1] - dy / 2 + 12)),
         lab('c', (x0 - 14, y0 - Hh / 2)),
         lab('e', (x0 + 108, y0 - 8), OR), lab('d', (x0 + 100, y0 - 60), GR)]
save('quader', S(340, 185, 'Quader mit Kanten a, b, c, Flächendiagonale e und Raumdiagonale d', inner))

# 6 Quadratische Pyramide
A, B, Cp, Dp = (60, 160), (200, 160), (260, 120), (120, 120)
M = ((A[0] + Cp[0]) / 2, (A[1] + Cp[1]) / 2)
Sp = (M[0], 30)
F = mid(A, B)
inner = [poly([A, B, Cp, Dp], BL, LIGHT, 2.2, op=.8),
         line(Sp, A, BL, 2.5), line(Sp, B, BL, 2.5), line(Sp, Cp, BL, 2.5), line(Sp, Dp, BL, 1.5, '4 4'),
         line(Sp, M, OR, 2.5, '6 4'), line(Sp, F, GR, 2.5, '6 4'), line(M, F, GY, 2, '3 3'),
         lab('h', (M[0] + 10, 85), OR), lab('h', (M[0] - 40, 118), GR) if False else '',
         lab('h<tspan font-size="11" dy="4">s</tspan>', (F[0] - 22, 108), GR), lab('a', (F[0], 177)), lab('s', (222, 85), BL)]
save('pyramide', S(340, 190, 'Quadratische Pyramide mit Höhe h, Seitenhöhe hs, Grundkante a und Seitenkante s', inner))

# 7 Leiter an der Wand
inner = [line((60, 25), (60, 165), GY, 3), line((20, 165), (300, 165), GY, 3),
         line((235, 165), (60, 40), BL, 5), right((60, 165), 0, 13, PU),
         lab('Wand', (36, 95), GY, 13), lab('Leiter', (162, 92), BL, 15), lab('Boden', (150, 182), GY, 13)]
save('leiter', S(340, 195, 'Leiter, die an einer senkrechten Wand lehnt', inner))

# 8 Rechtwinkliges Trapez
A, B, Cc, Dd = (40, 150), (290, 150), (190, 50), (40, 50)
inner = [poly([A, B, Cc, Dd], BL, LIGHT, 2.5, op=1), line(Cc, (190, 150), OR, 2, '6 4'),
         right(A, 0, 12, PU), right(Dd, 270, 12, PU), right((190, 150), 90, 12, PU),
         lab('14', (165, 168)), lab('8', (115, 36)), lab('h', (24, 100)), lab('s', (250, 92), BL)]
save('trapez', S(340, 180, 'Rechtwinkliges Trapez mit parallelen Seiten, Höhe h und Schenkel s', inner))
print('ok')
