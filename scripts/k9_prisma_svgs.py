# Skizzen für klasse-9/06-prisma-zylinder (Aufgaben-Figuren, nicht maßstabsgetreu).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k9_prisma_svgs.py .
# Schreibt klasse-9/06-prisma-zylinder/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
# Alle Skizzen sind höchstens 340 Einheiten breit und skalieren per max-width:100%.
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-9', '06-prisma-zylinder', '_svg')
os.makedirs(OUT, exist_ok=True)
SIDE = '#d0d8f5'
SUB = '<tspan font-size="11" dy="4">{}</tspan>'


def S(w, h, label, inner):
    s = svg(w, h, label, [x for x in inner if x], w / 1.3)
    return s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def add(p, o, k=1.0):
    return (p[0] + o[0] * k, p[1] + o[1] * k)


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def lbl(p, s, color=GR, size=17):
    return text(p, s, size, color, italic=True, bold=True)


def prism(base, off, front_label=None, labels=(), fill=LIGHT):
    """Prisma mit beliebiger konvexer Grundfläche vorn (SVG-Koordinaten), Schrägbild-Versatz off."""
    n = len(base)
    area = sum(base[i][0] * base[(i + 1) % n][1] - base[(i + 1) % n][0] * base[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    vis = []
    for i in range(n):
        p, q = base[i], base[(i + 1) % n]
        ex, ey = q[0] - p[0], q[1] - p[1]
        nx, ny = sgn * ey, -sgn * ex
        vis.append(nx * off[0] + ny * off[1] > 0)
    back = [add(p, off) for p in base]
    out = []
    for i in range(n):
        if vis[i]:
            j = (i + 1) % n
            out.append(poly([base[i], base[j], back[j], back[i]], BL, SIDE, 2.2))
    out.append(poly(base, BL, fill, 2.5))
    for i in range(n):
        if not (vis[i] or vis[(i - 1) % n]):
            out.append(line(base[i], back[i], BL, 1.8, '5 4'))
    for i in range(n):
        j = (i + 1) % n
        if not vis[i]:
            out.append(line(back[i], back[j], BL, 1.8, '5 4'))
    if front_label:
        cx = sum(p[0] for p in base) / n
        cy = sum(p[1] for p in base) / n
        out.append(text((cx, cy), front_label, 20, BL, italic=True, bold=True))
    out += list(labels)
    return out


def prisma_dreieck():
    base = [(40, 165), (150, 165), (40, 85)]
    off = (110, -50)
    lab = [lbl((22, 125), 'a'), lbl((95, 184), 'b'),
           line(add(base[1], off, .08), add(base[1], off, .92), OR, 3),
           lbl((base[1][0] + 70, base[1][1] - 38), 'h', OR, 19)]
    return S(300, 200, 'Dreiecksprisma: vorn die Grundfläche G, nach hinten die Höhe h', prism(base, off, 'G', lab))


save('prisma_dreieck', prisma_dreieck())


def prisma_trapez():
    base = [(35, 150), (165, 150), (140, 90), (60, 90)]
    off = (110, -46)
    lab = [lbl((100, 168), 'a'), lbl((100, 78), 'c'),
           line((60, 90), (60, 150), GR, 2, '4 3'), lbl((44, 120), 'h' + SUB.format('T'), GR, 16),
           line(add((165, 150), off, .08), add((165, 150), off, .92), OR, 3),
           lbl((165 + 70, 150 - 36), 'h', OR, 19)]
    return S(300, 190, 'Prisma mit Trapez als Grundfläche', prism(base, off, 'G', lab))


save('prisma_trapez', prisma_trapez())


def haus():
    base = [(40, 175), (170, 175), (170, 110), (105, 62), (40, 110)]
    off = (110, -44)
    lab = [lbl((105, 193), 'b'), lbl((24, 142), 'w'),
           line((105, 62), (105, 110), GR, 2, '4 3'), lbl((118, 90), 'd'),
           line(add((170, 175), off, .08), add((170, 175), off, .92), OR, 3),
           lbl((170 + 70, 175 - 30), 'l', OR, 19)]
    return S(320, 210, 'Haus: Quader mit Dachprisma, vorn das Fünfeck als Grundfläche', prism(base, off, '', lab))


save('haus', haus())


def zyl_parts(cx, top, bot, rx, ry, color=BL, fill=LIGHT):
    out = [f'<path d="M{f(cx - rx)} {f(top)} L{f(cx - rx)} {f(bot)} A{f(rx)} {f(ry)} 0 0 0 {f(cx + rx)} {f(bot)} L{f(cx + rx)} {f(top)} Z" fill="{fill}" stroke="none"/>',
           f'<path d="M{f(cx - rx)} {f(bot)} A{f(rx)} {f(ry)} 0 0 1 {f(cx + rx)} {f(bot)}" fill="none" stroke="{color}" stroke-width="1.8" stroke-dasharray="5 4"/>',
           f'<path d="M{f(cx - rx)} {f(bot)} A{f(rx)} {f(ry)} 0 0 0 {f(cx + rx)} {f(bot)}" fill="none" stroke="{color}" stroke-width="2.5"/>',
           line((cx - rx, top), (cx - rx, bot), color, 2.5), line((cx + rx, top), (cx + rx, bot), color, 2.5),
           f'<ellipse cx="{f(cx)}" cy="{f(top)}" rx="{f(rx)}" ry="{f(ry)}" fill="#f1f4fd" stroke="{color}" stroke-width="2.5"/>']
    return out


def hmass(x, top, bot):
    return [line((x, top), (x, bot), GR, 2.5), line((x - 6, top), (x + 6, top), GR, 2), line((x - 6, bot), (x + 6, bot), GR, 2),
            lbl((x + 16, (top + bot) / 2), 'h', GR, 19)]


def zylinder():
    cx, top, bot, rx, ry = 120, 50, 170, 70, 20
    inner = zyl_parts(cx, top, bot, rx, ry)
    inner += [line((cx, top), (cx + rx, top), OR, 3), dot((cx, top), 3.5), lbl((cx + rx / 2, top - 11), 'r', OR, 18)]
    inner += hmass(cx + rx + 22, top, bot)
    return S(260, 215, 'Zylinder mit Radius r und Höhe h', inner)


save('zylinder', zylinder())


def rohr():
    cx, top, bot, rx, ry = 120, 50, 160, 80, 24
    ri, ryi = 46, 14
    inner = zyl_parts(cx, top, bot, rx, ry)
    inner.append(f'<ellipse cx="{cx}" cy="{top}" rx="{ri}" ry="{ryi}" fill="#ffffff" stroke="{BL}" stroke-width="2.5"/>')
    inner += [line((cx, top), (cx + ri, top), OR, 3), dot((cx, top), 3.5), lbl((cx + ri / 2, top - 4), 'r', OR, 16),
              line((cx + ri, top), (cx + rx, top), GR, 3), lbl((cx + (ri + rx) / 2 + 2, top - 11), 'R', GR, 17)]
    inner += hmass(cx + rx + 22, top, bot)
    return S(290, 205, 'Rohr (Hohlzylinder) mit äußerem Radius R, innerem Radius r und Länge h', inner)


save('rohr', rohr())


def zyl_netz():
    x0, y0, w, h = 40, 85, 240, 80
    r = 38
    cxm = x0 + 80
    inner = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{SIDE}" stroke="{BL}" stroke-width="2.5"/>',
             f'<circle cx="{cxm}" cy="{y0 - r}" r="{r}" fill="{LIGHT}" stroke="{BL}" stroke-width="2.5"/>',
             f'<circle cx="{cxm}" cy="{y0 + h + r}" r="{r}" fill="{LIGHT}" stroke="{BL}" stroke-width="2.5"/>',
             text((cxm, y0 - r), 'G', 17, BL, italic=True, bold=True), text((cxm, y0 + h + r), 'G', 17, BL, italic=True, bold=True),
             text((x0 + w / 2, y0 + h / 2 + 18), 'Mantel M', 17, BL, bold=True),
             line((x0 + 8, y0 + 14), (x0 + w - 8, y0 + 14), GR, 2.2),
             text((x0 + w / 2, y0 + 30), 'Länge = Umfang 2πr', 14, GR, bold=True),
             line((x0 + w + 14, y0), (x0 + w + 14, y0 + h), OR, 2.5),
             lbl((x0 + w + 28, y0 + h / 2), 'h', OR, 18)]
    return S(320, 250, 'Netz eines Zylinders: zwei Kreise und ein Rechteck, dessen Länge der Kreisumfang ist', inner)


save('zylinder_netz', zyl_netz())


def prisma_netz():
    x0, y0, h = 30, 85, 75
    ws = [60, 80, 100]
    inner = []
    x = x0
    for w in ws:
        inner.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="{SIDE}" stroke="{BL}" stroke-width="2.5"/>')
        x += w
    inner.append(poly([(x0, y0), (x0 + 60, y0), (x0 + 30, y0 - 55)], BL, LIGHT, 2.5))
    inner.append(poly([(x0 + 60, y0 + h), (x0 + 140, y0 + h), (x0 + 100, y0 + h + 55)], BL, LIGHT, 2.5))
    inner += [text((x0 + 30, y0 - 18), 'G', 17, BL, italic=True, bold=True), text((x0 + 100, y0 + h + 24), 'G', 17, BL, italic=True, bold=True),
              text((x0 + 120, y0 + h / 2), 'Mantel M', 16, BL, bold=True),
              line((x0 + 254, y0), (x0 + 254, y0 + h), OR, 2.5), lbl((x0 + 268, y0 + h / 2), 'h', OR, 18),
              line((x0 + 100, y0 - 12), (x0 + 240, y0 - 12), GR, 2.2),
              text((x0 + 170, y0 - 26), 'Breite = Umfang u', 14, GR, bold=True)]
    return S(320, 270, 'Netz eines Dreiecksprismas: drei Rechtecke nebeneinander (Mantel) und zwei Dreiecke', inner)


save('prisma_netz', prisma_netz())


def pyr(mode='hoehe'):
    F1, F2, B2, B1 = (50, 185), (190, 185), (250, 150), (110, 150)
    ctr = ((F1[0] + F2[0] + B1[0] + B2[0]) / 4, (F1[1] + F2[1] + B1[1] + B2[1]) / 4)
    P = (ctr[0], 40)
    M = mid(F1, F2)
    inner = [poly([F1, F2, B2, B1], BL, '#f1f4fd', 2, op=.9),
             line(B1, B2, BL, 1.8, '5 4'), line(F1, B1, BL, 1.8, '5 4'), line(P, B1, BL, 1.8, '5 4'),
             poly([F1, F2, P], BL, LIGHT, 2.5, op=.85), poly([F2, B2, P], BL, SIDE, 2.5, op=.85),
             line(F2, B2, BL, 2.5), line(F1, F2, BL, 2.5)]
    if mode == 'hoehe':
        inner += [poly([P, M, ctr], OR, '#fff3e0', 2, op=.9),
                  line(P, ctr, OR, 3, '6 4'), line(M, ctr, GR, 2.5, '6 4'), line(P, M, GR, 3.2),
                  dot(ctr, 3), lbl((ctr[0] + 12, 105), 'h', OR, 19),
                  lbl((M[0] - 20, 112), 'h' + SUB.format('s'), GR, 18),
                  lbl((M[0] + 38, M[1] + 14), 'a/2', GR, 13), lbl((120, 203), 'a', BL)]
    elif mode == 'kante':
        e = F2
        inner += [poly([P, ctr, e], OR, '#fff3e0', 2, op=.9),
                  line(P, ctr, OR, 3, '6 4'), line(ctr, e, GR, 2.5, '6 4'), line(P, e, RD, 3.2),
                  dot(ctr, 3), lbl((ctr[0] - 12, 100), 'h', OR, 19), lbl((e[0] + 14, 100), 's', RD, 19),
                  lbl((ctr[0] + 30, ctr[1] + 14), 'e/2', GR, 13)]
    else:
        inner += [lbl((120, 203), 'a', BL), lbl((P[0] + 2, 27), 'S', TX, 15)]
    return S(300, 215, 'Pyramide mit quadratischer Grundfläche', inner)


save('pyramide', pyr('hoehe'))
save('pyramide_kante', pyr('kante'))
save('pyramide_roh', pyr('roh'))


def pyr_netz():
    a = 80
    hs = 70
    x0, y0 = 120, 95
    inner = [poly([(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)], BL, LIGHT, 2.5),
             poly([(x0, y0), (x0 + a, y0), (x0 + a / 2, y0 - hs)], BL, SIDE, 2.5),
             poly([(x0, y0 + a), (x0 + a, y0 + a), (x0 + a / 2, y0 + a + hs)], BL, SIDE, 2.5),
             poly([(x0, y0), (x0, y0 + a), (x0 - hs, y0 + a / 2)], BL, SIDE, 2.5),
             poly([(x0 + a, y0), (x0 + a, y0 + a), (x0 + a + hs, y0 + a / 2)], BL, SIDE, 2.5),
             text((x0 + a / 2, y0 + a / 2), 'G', 18, BL, italic=True, bold=True),
             line((x0 + a / 2, y0), (x0 + a / 2, y0 - hs), GR, 2.8),
             lbl((x0 + a / 2 + 14, y0 - hs / 2), 'h' + SUB.format('s'), GR, 16)]
    return S(320, 270, 'Netz einer Pyramide: Quadrat in der Mitte und vier gleiche Dreiecke', inner)


save('pyramide_netz', pyr_netz())


def turm():
    F1, F2, B1 = (60, 170), (170, 170), (110, 140)
    T1, T2, T3, T4 = (60, 95), (170, 95), (220, 65), (110, 65)
    B2 = (220, 140)
    ctr = ((T1[0] + T2[0] + T3[0] + T4[0]) / 4, (T1[1] + T2[1] + T3[1] + T4[1]) / 4)
    P = (ctr[0], 15)
    inner = [poly([F1, F2, T2, T1], BL, LIGHT, 2.5), poly([F2, B2, T3, T2], BL, SIDE, 2.5),
             line(F1, B1, BL, 1.8, '5 4'), line(B1, B2, BL, 1.8, '5 4'), line(B1, T4, BL, 1.8, '5 4'),
             poly([T1, T2, P], BL, LIGHT, 2.5, op=.9), poly([T2, T3, P], BL, SIDE, 2.5, op=.9),
             line(T1, T4, BL, 1.8, '5 4'), line(T4, T3, BL, 1.8, '5 4'), line(P, T4, BL, 1.8, '5 4'),
             lbl((115, 188), 'a'), lbl((42, 132), 'H'),
             line((ctr[0], P[1]), (ctr[0], ctr[1]), OR, 2.8, '6 4'), lbl((ctr[0] + 12, 52), 'h', OR, 17)]
    return S(280, 205, 'Turm: Quader mit aufgesetzter Pyramide als Dach', inner)


save('turm', turm())
print('fertig')
