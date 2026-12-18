# Skizzen für klasse-8/02-dreiecke-vierecke (Aufgaben-Figuren und "Im Bild"-Beispiele, nicht maßstabsgetreu).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k8_geo_svgs.py .
# Schreibt klasse-8/02-dreiecke-vierecke/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
# Alle Skizzen sind höchstens 340 Einheiten breit und skalieren per max-width:100% (kein Überlaufen bei 400 px).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-8', '02-dreiecke-vierecke', '_svg')
os.makedirs(OUT, exist_ok=True)


def S(w, h, label, inner):
    s = svg(w, h, label, inner, w / 1.3)
    return s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def vw(V, P, Q, r, color, label, lr=None, size=15):
    a1, a2 = angle_of(V, P), angle_of(V, Q)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    return wedge(V, a1, a2, r, color, label=label, lr=lr or r * .66, lsize=size)


def rwin(V, P, Q, s=12, color=TX):
    a1, a2 = angle_of(V, P), angle_of(V, Q)
    if (a2 - a1) % 360 > 180:
        a1 = a2
    return right(V, a1, s, color)


def vlabel(V, c, s, d=16):
    dx, dy = V[0] - c[0], V[1] - c[1]
    L = math.hypot(dx, dy)
    return text((V[0] + dx / L * d, V[1] + dy / L * d), s, 16, TX, italic=True)


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def circumcenter(A, B, C):
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    return (ux, uy)


def incenter(A, B, C):
    a, b, c = dist(B, C), dist(A, C), dist(A, B)
    p = a + b + c
    I = ((a * A[0] + b * B[0] + c * C[0]) / p, (a * A[1] + b * B[1] + c * C[1]) / p)
    area = abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])) / 2
    return I, 2 * area / p


def foot(P, A, B):
    dx, dy = B[0] - A[0], B[1] - A[1]
    t = ((P[0] - A[0]) * dx + (P[1] - A[1]) * dy) / (dx * dx + dy * dy)
    return (A[0] + t * dx, A[1] + t * dy)


def place(pts, w, h, pad=20):
    """Skaliert und zentriert die Punkte in w x h (Skala <= 1). Gibt (Abbildung, Skala) zurück."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    bw, bh = max(xs) - min(xs), max(ys) - min(ys)
    s = min(1, (w - 2 * pad) / bw, (h - 2 * pad) / bh)
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return (lambda p: (w / 2 + (p[0] - cx) * s, h / 2 + (p[1] - cy) * s)), s


def circ(c, r, color=GY, w=2, dash=None, fill='none', op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' fill-opacity="{op}"' if op is not None else ''
    return f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" fill="{fill}"{o} stroke="{color}" stroke-width="{w}"{d}/>'


def sub(s, t):
    return f'{s}<tspan font-size="10" dy="3">{t}</tspan>'


# ---------- Parallelogramm mit Höhe (Aufgabe k8-flaeche-dvt-4) ----------
def para_a():
    A, B, D, C = (30, 118), (230, 118), (102, 22), (302, 22)
    inner = [poly([A, B, C, D], fill=LIGHT, op=.5), line(D, (102, 118), PU, 2.5, '6 4'), rwin((102, 118), D, B, 11, PU),
             text((130, 136), 'a = 10 cm', 14, BL), text((60, 62), 'b = 6 cm', 14, BL, 'end'),
             text((110, 76), sub('h', 'a') + ' = 4,8 cm', 14, PU, 'start'),
             vlabel(A, (166, 70), 'A'), vlabel(B, (166, 70), 'B'), vlabel(C, (166, 70), 'C'), vlabel(D, (166, 70), 'D')]
    return S(340, 150, 'Parallelogramm ABCD mit a gleich 10 cm, b gleich 6 cm und der Höhe 4,8 cm auf a', inner)


save('para_a', para_a())


# ---------- Haus (Rechteck + Dreieck), nur Buchstaben ----------
def haus_b():
    R = [(40, 190), (200, 190), (200, 110), (40, 110)]
    apex = (120, 50)
    inner = [poly(R, fill=LIGHT, op=.5), poly([(40, 110), (200, 110), apex], fill=LIGHT, op=.9),
             line(apex, (120, 110), PU, 2.5, '6 4'), rwin((120, 110), apex, (200, 110), 10, PU),
             text((120, 208), 'b', 15, BL, italic=True), text((216, 150), sub('h', '1'), 15, BL, italic=True),
             text((133, 80), sub('h', '2'), 15, PU, 'start', True)]
    return S(260, 225, 'Haus: Rechteck der Breite b und Höhe h1 mit einem Dreieck der Höhe h2 darauf', inner)


save('haus_b', haus_b())


# ---------- L-Form, nur Buchstaben ----------
def lform_b():
    L = [(40, 30), (220, 30), (220, 90), (140, 90), (140, 170), (40, 170)]
    inner = [poly(L, fill=LIGHT, op=.5),
             poly([(140, 90), (220, 90), (220, 170), (140, 170)], stroke=GY, w=2, dash='5 4', fill='#fff', op=.6),
             text((130, 14), 'a', 15, BL, italic=True), text((22, 100), 'h', 15, BL, italic=True),
             text((180, 188), 'c', 15, OR, italic=True), text((236, 130), 'd', 15, OR, italic=True),
             text((180, 130), 'fehlt', 12, GY, italic=True)]
    return S(270, 200, 'L-förmige Figur: großes Rechteck a mal h, aus dem rechts unten ein Rechteck c mal d fehlt', inner)


save('lform_b', lform_b())


# ---------- Kongruenzsätze ----------
def kong_saetze():
    out = []
    names = ['SSS', 'SWS', 'WSW', 'SsW']
    for i, nm in enumerate(names):
        ox, oy = (i % 2) * 170, (i // 2) * 135
        A, B, C = (ox + 14, oy + 118), (ox + 148, oy + 118), (ox + 100, oy + 38)
        out.append(poly([A, B, C], fill=LIGHT, op=.35, stroke=GY, w=2))
        out.append(text((ox + 80, oy + 12), nm, 15, TX, bold=True))
        sides = {'c': (A, B), 'a': (B, C), 'b': (A, C)}
        if nm == 'SSS':
            for k, n in (('c', 1), ('a', 2), ('b', 3)):
                out += [line(*sides[k], BL, 3), ticks(*sides[k], n, BL)]
        elif nm == 'SWS':
            for k, n in (('b', 1), ('c', 2)):
                out += [line(*sides[k], BL, 3), ticks(*sides[k], n, BL)]
            out.append(vw(A, B, C, 26, OR, 'α', 17, 13))
        elif nm == 'WSW':
            out += [line(*sides['c'], BL, 3), ticks(*sides['c'], 1, BL), vw(A, B, C, 26, OR, 'α', 17, 13), vw(B, A, C, 26, GR, 'β', 17, 13)]
        else:
            for k, n in (('c', 1), ('b', 2)):
                out += [line(*sides[k], BL, 3), ticks(*sides[k], n, BL)]
            out.append(vw(C, A, B, 22, OR, 'γ', 14, 13))
    return S(340, 270, 'Die vier Kongruenzsätze SSS, SWS, WSW und SsW mit den jeweils gegebenen Stücken', out)


save('kong_saetze', kong_saetze())


# ---------- zwei Dreiecke bei SsW ----------
def ssw_zwei():
    A = (30, 150); al = math.radians(35)
    C = (A[0] + 200 * math.cos(al), A[1] - 200 * math.sin(al))
    F = (C[0], 150); dx = math.sqrt(135 ** 2 - (150 - C[1]) ** 2)
    B1, B2 = (F[0] - dx, 150), (F[0] + dx, 150)
    inner = [line(A, (310, 150), GY, 2), poly([A, B2, C], stroke=OR, fill=OR, op=.1, w=2.5, dash='6 4'),
             poly([A, B1, C], stroke=BL, fill=LIGHT, op=.6, w=2.5), wedge(A, 0, 35, 34, PU, label='α', lr=48, lsize=14),
             vlabel(A, (120, 100), 'A'),
             vlabel(C, (190, 120), 'C'), text((B1[0] - 6, 169), sub('B', '1'), 16, TX, italic=True),
             text((B2[0] + 6, 169), sub('B', '2'), 16, TX, italic=True),
             text(((A[0] + C[0]) / 2 - 10, (A[1] + C[1]) / 2 - 12), 'b', 15, BL, italic=True),
             text(((C[0] + B1[0]) / 2 - 12, (C[1] + B1[1]) / 2 + 6), 'a', 15, BL, italic=True),
             text(((C[0] + B2[0]) / 2 + 12, (C[1] + B2[1]) / 2 + 2), 'a', 15, OR, italic=True),
             dot(B1, 3, BL), dot(B2, 3, OR)]
    return S(330, 185, 'Zwei verschiedene Dreiecke AB1C und AB2C mit gleichem b, a und alpha', inner)


save('ssw_zwei', ssw_zwei())


# ---------- Flussbreite ----------
def fluss():
    T, A, M, B, C = (90, 50), (90, 130), (170, 130), (250, 130), (250, 210)
    inner = ['<rect x="12" y="50" width="296" height="80" fill="#d0ebff" fill-opacity=".7"/>',
             line((12, 50), (308, 50), GY, 2), line((12, 130), (308, 130), GY, 2),
             text((258, 90), 'Fluss', 14, BL, italic=True),
             line(T, A, BL, 2.5), line(A, B, BL, 2.5), line(B, C, BL, 2.5), line(T, C, OR, 2.5, '6 4'),
             ticks(A, M, 1, TX), ticks(M, B, 1, TX), rwin(A, B, T, 11), rwin(B, A, C, 11),
             dot(T), dot(M), text((74, 50), 'T', 16, TX, 'end', True), text((74, 138), 'A', 16, TX, 'end', True),
             text((170, 150), 'M', 16, TX, italic=True), text((266, 124), 'B', 16, TX, italic=True),
             text((266, 212), 'C', 16, TX, italic=True), text((60, 92), 'Breite?', 13, PU, 'end'),
             text((268, 170), 'BC', 13, BL, 'start')]
    return S(320, 230, 'Flussbreite: Baum T am anderen Ufer, Punkte A, M, B am Ufer und C auf der Linie T, M, C', inner)


save('fluss', fluss())


# ---------- zwei kongruente Dreiecke ----------
def kong_paar():
    A, B, C = (20, 120), (130, 120), (60, 50)
    c1 = centroid([A, B, C])
    P = rot([A, B, C], c1, 150)
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    dxs, dys = 195 - min(xs), 85 - (min(ys) + max(ys)) / 2
    D, E, F = [(x + dxs, y + dys) for x, y in P]
    cc1 = centroid([A, B, C]); cc2 = centroid([D, E, F])
    inner = [poly([A, B, C], fill=LIGHT, op=.5), poly([D, E, F], fill='#fff4e6', op=.9, stroke=OR)]
    for (p, q), n in [((A, B), 1), ((B, C), 2), ((C, A), 3)]:
        inner.append(ticks(p, q, n, BL))
    for (p, q), n in [((D, E), 1), ((E, F), 2), ((F, D), 3)]:
        inner.append(ticks(p, q, n, OR))
    inner += [vlabel(A, cc1, 'A'), vlabel(B, cc1, 'B'), vlabel(C, cc1, 'C'),
              vlabel(D, cc2, 'D'), vlabel(E, cc2, 'E'), vlabel(F, cc2, 'F')]
    return S(330, 170, 'Zwei kongruente Dreiecke ABC und DEF, gleiche Seiten mit gleich vielen Strichen', inner)


save('kong_paar', kong_paar())


# ---------- Im Bild: Mittelsenkrechte ----------
def ms(pm, s, label, ab_cm):
    cx, y0 = 150, 172
    half = ab_cm / 2 * s
    A, B, M = (cx - half, y0), (cx + half, y0), (cx, y0)
    P = (cx, y0 - pm * s)
    inner = [line((cx, 8), (cx, 198), PU, 2.5, '7 5'), line(A, B, BL, 3), line(P, A, OR, 2.5), line(P, B, OR, 2.5),
             rwin(M, B, P, 11, PU), ticks(A, M, 1, TX), ticks(M, B, 1, TX), ticks(P, A, 2, OR, .45), ticks(P, B, 2, OR, .45),
             dot(A), dot(B), dot(P), dot(M),
             text((A[0] - 12, y0 + 2), 'A', 16, TX, 'end', True), text((B[0] + 12, y0 + 2), 'B', 16, TX, 'start', True),
             text((cx + 12, P[1] - 8), 'P', 16, TX, 'start', True), text((cx - 10, 194), 'm', 15, PU, 'end', True),
             text((cx + 10, y0 + 15), 'M', 14, TX, 'start', True)]
    return S(300, 205, label, inner)


save('ms_1', ms(3, 22, 'Strecke AB mit Mittelsenkrechte m und Punkt P darauf', 8))
save('ms_2', ms(4, 24, 'Strecke AB mit Mittelsenkrechte m und Punkt P darauf', 6))
save('ms_3', ms(12, 13, 'Strecke AB mit Mittelsenkrechte m und Punkt P darauf', 10))


# ---------- Im Bild: Umkreis ----------
def umkreis(A, B, C, label, mit_m=True, w=300, h=265):
    M = circumcenter(A, B, C); R = dist(M, A)
    ext = [(M[0] - R, M[1] - R), (M[0] + R, M[1] + R), A, B, C]
    mp, s = place(ext, w, h, 30)
    A2, B2, C2, M2 = mp(A), mp(B), mp(C), mp(M); R2 = R * s
    cen = centroid([A2, B2, C2])
    inner = [circ(M2, R2, GY, 2, fill=LIGHT, op=.35), poly([A2, B2, C2], fill='#fff', op=.5)]
    for p, q, r in [(A2, B2, C2), (B2, C2, A2), (C2, A2, B2)]:
        m = mid(p, q); d = (M2[0] - m[0], M2[1] - m[1]); L = math.hypot(*d)
        if L < 1:  # M liegt auf der Seite (rechter Winkel): senkrecht zur Seite von r weg
            ux, uy = (q[1] - p[1]), -(q[0] - p[0]); n = math.hypot(ux, uy)
            d = (ux / n, uy / n)
            if (r[0] - m[0]) * d[0] + (r[1] - m[1]) * d[1] < 0:
                d = (-d[0], -d[1])
            L = 1
            e = (m[0] + d[0] * 38, m[1] + d[1] * 38)
            inner.append(line(m, e, PU, 2, '6 4'))
        else:
            ux, uy = d[0] / L, d[1] / L
            e = (m[0] + ux * min(L + 30, 140), m[1] + uy * min(L + 30, 140))
            inner.append(line((m[0] - ux * 1, m[1] - uy * 1), e, PU, 2, '6 4'))
        inner.append(ticks(p, q, 1, TX))
    for P_ in (A2, B2, C2):
        inner.append(line(M2, P_, OR, 2, '5 4'))
    inner += [poly([A2, B2, C2], fill='none'), dot(M2, 4, RD), text((M2[0] + 13, M2[1] + 2), 'M', 15, RD, 'start', True),
              vlabel(A2, cen, 'A'), vlabel(B2, cen, 'B'), vlabel(C2, cen, 'C')]
    return S(w, h, label, inner)


save('uk_1', umkreis((70, 190), (260, 200), (140, 50), 'Spitzwinkliges Dreieck mit Umkreis, Mittelpunkt innerhalb'))
_M = (160, 170); _R = 110
save('uk_2', umkreis((_M[0] - _R, _M[1]), (_M[0] + _R, _M[1]), pt(_M, 118, _R)[:2], 'Rechtwinkliges Dreieck mit Umkreis, Mittelpunkt in der Mitte der Hypotenuse'))
save('uk_3', umkreis((70, 60), (230, 60), (150, 25), 'Stumpfwinkliges Dreieck mit Umkreis, Mittelpunkt außerhalb', h=265))


# ---------- Im Bild: Winkelhalbierende ----------
def wh(theta, label, L=165, dpos=120):
    h = round(2 * L * math.sin(math.radians(theta / 2)) + 34)
    S0 = (24, h / 2)
    e1, e2 = pt(S0, theta / 2, L), pt(S0, -theta / 2, L)
    P = pt(S0, 0, dpos)
    F1, F2 = foot(P, S0, e1), foot(P, S0, e2)
    inner = [wedge(S0, -theta / 2, 0, 38, GR, label=f'{theta // 2}°', lr=60, lsize=13, italic=False),
             wedge(S0, 0, theta / 2, 38, OR, label=f'{theta // 2}°', lr=60, lsize=13, italic=False),
             line(S0, e1, BL, 3), line(S0, e2, BL, 3), line(S0, pt(S0, 0, L + 10), PU, 2.5, '7 5'),
             line(P, F1, GY, 2, '5 4'), line(P, F2, GY, 2, '5 4'), rwin(F1, S0, P, 10), rwin(F2, P, S0, 10),
             ticks(P, F1, 1, RD), ticks(P, F2, 1, RD), dot(P), dot(S0),
             text((P[0] + 12, P[1] + 2), 'P', 16, TX, 'start', True), text((S0[0] - 6, S0[1] - 14), 'S', 16, TX, 'end', True),
             text((S0[0] + L + 12, S0[1]), 'w', 15, PU, 'start', True)]
    return S(300, h, label, inner)


save('wh_1', wh(60, 'Winkel von 60 Grad mit Winkelhalbierender w und Punkt P darauf'))
save('wh_2', wh(90, 'Winkel von 90 Grad mit Winkelhalbierender w und Punkt P darauf', 150, 110))
save('wh_3', wh(120, 'Winkel von 120 Grad mit Winkelhalbierender w und Punkt P darauf', 140, 115))


# ---------- Im Bild: Inkreis ----------
def inkreis(A, B, C, label, w=300, h=230, spokes=False, rho_label=False):
    I, rho = incenter(A, B, C)
    mp, s = place([A, B, C], w, h, 24)
    A2, B2, C2, I2 = mp(A), mp(B), mp(C), mp(I); r2 = rho * s
    cen = centroid([A2, B2, C2])
    inner = [poly([A2, B2, C2], fill=LIGHT, op=.45), circ(I2, r2, OR, 2.5, fill='#fff4e6', op=.6)]
    for V in (A2, B2, C2):
        inner.append(line(V, I2, PU, 2, '6 4'))
    for p, q in ((A2, B2), (B2, C2), (C2, A2)):
        T = foot(I2, p, q)
        inner += [line(I2, T, RD, 2), ticks(I2, T, 1, RD, .5), dot(T, 3, RD)]
        if spokes:
            pass
    inner += [dot(I2, 4, RD), text((I2[0] + 10, I2[1] + 14), 'I', 15, RD, 'start', True),
              vlabel(A2, cen, 'A'), vlabel(B2, cen, 'B'), vlabel(C2, cen, 'C')]
    return S(w, h, label, inner)


save('ik_1', inkreis((60, 190), (260, 200), (140, 40), 'Spitzwinkliges Dreieck mit Inkreis'))
save('ik_2', inkreis((60, 190), (240, 190), (60, 60), 'Rechtwinkliges Dreieck mit Inkreis'))
save('ik_3', inkreis((40, 175), (270, 175), (90, 95), 'Stumpfwinkliges Dreieck mit Inkreis'))


# ---------- Aufgabenfigur: Umkreis mit Mittelpunktswinkeln ----------
def umkreis_winkel():
    A, B, C = (60, 185), (250, 185), (165, 40)
    M = circumcenter(A, B, C); R = dist(M, A)
    mp, s = place([(M[0] - R, M[1] - R), (M[0] + R, M[1] + R)], 300, 250, 30)
    A2, B2, C2, M2 = mp(A), mp(B), mp(C), mp(M); R2 = R * s
    cen = M2
    inner = [circ(M2, R2, GY, 2, fill=LIGHT, op=.3), poly([A2, B2, C2], fill='#fff', op=.5)]
    inner += [line(M2, A2, OR, 2.5), line(M2, B2, OR, 2.5), line(M2, C2, OR, 2.5),
              vw(M2, A2, B2, 30, OR, 'μ₁', 20, 13), vw(M2, B2, C2, 30, GR, 'μ₂', 20, 13), vw(M2, C2, A2, 30, PU, 'μ₃', 20, 13),
              dot(M2, 4, RD), text(pt(M2, 135, 40), 'M', 15, RD, 'middle', True),
              vlabel(A2, M2, 'A'), vlabel(B2, M2, 'B'), vlabel(C2, M2, 'C')]
    return S(300, 250, 'Dreieck ABC mit Umkreismittelpunkt M und den Winkeln my1 bei AB, my2 bei BC und my3 bei CA', inner)


save('umkreis_winkel', umkreis_winkel())


# ---------- Aufgabenfigur: Winkelhalbierende im Dreieck ----------
def inkreis_winkel():
    A, B, C = (50, 190), (270, 190), (120, 45)
    I, rho = incenter(A, B, C)
    cen = centroid([A, B, C])
    inner = [poly([A, B, C], fill=LIGHT, op=.45), line(A, I, PU, 2, '6 4'), line(B, I, PU, 2, '6 4'),
             vw(A, B, I, 40, OR, 'α/2', 27, 12), vw(B, A, I, 40, GR, 'β/2', 27, 12), vw(I, A, B, 26, RD, 'φ', 17, 14),
             dot(I, 4, RD), text((I[0] + 5, I[1] - 13), 'I', 15, RD, 'start', True),
             vlabel(A, cen, 'A'), vlabel(B, cen, 'B'), vlabel(C, cen, 'C')]
    return S(320, 230, 'Dreieck ABC mit den Winkelhalbierenden von alpha und beta, die sich im Punkt I schneiden', inner)


save('inkreis_winkel', inkreis_winkel())


# ---------- Aufgabenfigur: Dreieck in drei Teildreiecke zerlegt ----------
def ik_zerlegt():
    A, B, C = (50, 190), (270, 190), (120, 45)
    I, rho = incenter(A, B, C)
    cen = centroid([A, B, C])
    inner = [poly([A, B, C], fill=LIGHT, op=.45), circ(I, rho, OR, 2, fill='#fff4e6', op=.6)]
    for V in (A, B, C):
        inner.append(line(V, I, PU, 2, '6 4'))
    for p, q in ((A, B), (B, C), (C, A)):
        T = foot(I, p, q)
        inner += [line(I, T, RD, 2.5), rwin(T, I, q if dist(T, q) > 1 else p, 9, RD)]
    T = foot(I, A, B)
    inner += [text((I[0] + 10, (I[1] + T[1]) / 2 + 2), 'ρ', 16, RD, 'start', True), dot(I, 4, RD),
              text((mid(A, B)[0], 212), 'c', 15, BL, italic=True),
              text(((B[0] + C[0]) / 2 + 12, (B[1] + C[1]) / 2 - 2), 'a', 15, BL, 'start', True),
              text(((A[0] + C[0]) / 2 - 12, (A[1] + C[1]) / 2 - 2), 'b', 15, BL, 'end', True),
              vlabel(A, cen, 'A'), vlabel(B, cen, 'B'), vlabel(C, cen, 'C')]
    return S(320, 230, 'Dreieck ABC, durch den Inkreismittelpunkt I in drei Teildreiecke mit der Höhe rho zerlegt', inner)


save('ik_zerlegt', ik_zerlegt())

print('ok', len(os.listdir(OUT)), 'Skizzen in', OUT)
