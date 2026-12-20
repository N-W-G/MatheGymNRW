# Skizzen für klasse-10/01-kegel-kugel (Aufgaben-Figuren, nicht maßstabsgetreu).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k10_kk_svgs.py .
# Schreibt klasse-10/01-kegel-kugel/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-10', '01-kegel-kugel', '_svg')
os.makedirs(OUT, exist_ok=True)
SIDE = '#d0d8f5'


def S(w, h, label, inner):
    s = svg(w, h, label, [x for x in inner if x], w / 1.3)
    return s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def lbl(p, s, color=GR, size=18):
    # weißer Rand, damit die Beschriftung auch über Linien lesbar bleibt
    return text(p, s, size, color, italic=True, bold=True).replace(
        ' dominant-baseline', ' stroke="#fff" stroke-width="4" paint-order="stroke" dominant-baseline', 1)


def arc(x1, y1, x2, y2, rx, ry, sweep, color=BL, w=2.5, dash=None, fill='none'):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="M{f(x1)} {f(y1)} A{f(rx)} {f(ry)} 0 0 {sweep} {f(x2)} {f(y2)}" fill="{fill}" '
            f'stroke="{color}" stroke-width="{w}" stroke-linecap="round"{d}/>')


def ell_front(cx, cy, rx, ry, color=BL, w=2.5):
    return arc(cx - rx, cy, cx + rx, cy, rx, ry, 0, color, w)


def ell_back(cx, cy, rx, ry, color=BL, w=1.8):
    return arc(cx - rx, cy, cx + rx, cy, rx, ry, 1, color, w, '5 4')


def ell_full(cx, cy, rx, ry, fill=LIGHT, color=BL, w=2.5):
    return (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>')


def cone_up(cx, cy, rx, ry, H, r_lab='r', h_lab='h', s_lab='s'):
    ap = (cx, cy - H)
    out = [poly([(cx - rx, cy), ap, (cx + rx, cy)], 'none', SIDE, 0.1),
           ell_back(cx, cy, rx, ry), ell_front(cx, cy, rx, ry),
           line((cx - rx, cy), ap, BL, 2.5), line((cx + rx, cy), ap, BL, 2.5),
           line(ap, (cx, cy), OR, 2.2, '5 4'), line((cx, cy), (cx + rx, cy), GR, 2.5), dot((cx, cy), 3)]
    # rechter Winkel unten an der Höhe
    out.append(f'<path d="M{f(cx)} {f(cy-12)} L{f(cx+12)} {f(cy-12)} L{f(cx+12)} {f(cy)}" fill="none" stroke="{OR}" stroke-width="1.6"/>')
    if r_lab: out.append(lbl((cx + rx / 2, cy + 15), r_lab, GR))
    if h_lab: out.append(lbl((cx - 14, cy - H / 2), h_lab, OR, 19))
    if s_lab: out.append(lbl((cx + rx / 2 + 14, cy - H / 2 - 8), s_lab, BL, 19))
    return out


def kegel():
    return S(260, 230, 'Kegel mit Radius r, Höhe h und Mantellinie s', cone_up(130, 175, 90, 24, 150))


def kegel_netz():
    # Mantel: Kreisausschnitt mit Radius s, Bogenlänge = Umfang des Grundkreises (r = 3, s = 5 -> 216 Grad)
    s, r = 100, 60
    alpha = 360 * r / s
    ox, oy = 120, 130
    half = alpha / 2
    a1 = 90 + half; a2 = 90 - half
    p1 = pt((ox, oy), a1, s); p2 = pt((ox, oy), a2, s)
    large = 1 if alpha > 180 else 0
    path = (f'<path d="M{f(ox)} {f(oy)} L{f(p1[0])} {f(p1[1])} A{s} {s} 0 {large} 1 {f(p2[0])} {f(p2[1])} Z" '
            f'fill="{SIDE}" stroke="{BL}" stroke-width="2.5" stroke-linejoin="round"/>')
    cx, cy = 300, 140
    out = [path, f'<circle cx="{cx}" cy="{cy}" r="{r*0.55:.0f}" fill="{LIGHT}" stroke="{BL}" stroke-width="2.5"/>',
           text((ox, oy - 25), 'Mantel M', 16, BL, bold=True),
           line((ox, oy), pt((ox, oy), 90 - half + 8, s), OR, 2.2, '5 4'),
           lbl(pt((ox, oy), 90 - half + 10, s * .55), 's', OR, 19),
           text((cx, cy + 45), 'Grundkreis G', 14, BL, bold=True),
           line((cx, cy), (cx + r * .55, cy), GR, 2.2), lbl((cx + r * .27, cy - 11), 'r', GR),
           text((190, 255), 'Bogenlänge des Mantels = Umfang 2πr des Grundkreises', 13, GR, bold=True)]
    return S(400, 270, 'Netz eines Kegels: Kreisausschnitt (Mantel) mit Radius s und ein Grundkreis mit Radius r', out)


def kugel():
    cx, cy, R = 120, 105, 80
    out = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{LIGHT}" stroke="{BL}" stroke-width="2.5"/>',
           ell_back(cx, cy, R, 24), ell_front(cx, cy, R, 24),
           line((cx, cy), (cx + R, cy), GR, 2.6), dot((cx, cy), 3.5),
           lbl((cx + R / 2, cy - 14), 'r', GR, 19)]
    return S(240, 210, 'Kugel mit Radius r', out)


def eistuete():
    cx, base, rx, ry, H = 110, 120, 60, 16, 140
    ap = (cx, base + H)
    out = [poly([(cx - rx, base), ap, (cx + rx, base)], BL, SIDE, 2.5),
           arc(cx - rx, base, cx + rx, base, rx, rx, 1, BL, 2.5, None, LIGHT),
           ell_back(cx, base, rx, ry, BL, 1.6), ell_front(cx, base, rx, ry),
           line((cx, base), (cx + rx, base), GR, 2.5), dot((cx, base), 3),
           lbl((cx + rx / 2, base - 10), 'r', GR),
           line((cx + rx + 24, base), (cx + rx + 24, base + H), OR, 2.5),
           lbl((cx + rx + 38, base + H / 2), 'h', OR, 19),
           text((cx, base - 22), 'Kugel', 14, BL, bold=True)]
    return S(240, 290, 'Eistüte: Kegel mit einer Halbkugel obendrauf, gleicher Radius r', out)


def silo():
    cx, rx, ry = 120, 60, 16
    yb, yt, ya = 230, 140, 70
    out = [f'<path d="M{cx-rx} {yt} L{cx-rx} {yb} A{rx} {ry} 0 0 0 {cx+rx} {yb} L{cx+rx} {yt} Z" fill="{LIGHT}" stroke="{BL}" stroke-width="2.5" stroke-linejoin="round"/>',
           poly([(cx - rx, yt), (cx, ya), (cx + rx, yt)], BL, SIDE, 2.5),
           ell_back(cx, yt, rx, ry, BL, 1.6), ell_front(cx, yt, rx, ry),
           line((cx + rx + 22, yt), (cx + rx + 22, yb), OR, 2.5), lbl((cx + rx + 40, (yt + yb) / 2), 'h₁', OR, 19),
           line((cx - rx - 22, ya), (cx - rx - 22, yt), PU, 2.5), lbl((cx - rx - 40, (ya + yt) / 2), 'h₂', PU, 19),
           line((cx, yb), (cx + rx, yb), GR, 2.5), dot((cx, yb), 3), lbl((cx + rx / 2, yb + 16), 'r', GR)]
    return S(240, 270, 'Silo: Zylinder (Höhe h1) mit Kegel als Dach (Höhe h2), gleicher Radius r', out)


def kapsel():
    cx, rx, ry = 130, 45, 14
    yt, yb = 85, 175
    out = [f'<rect x="{cx-rx}" y="{yt}" width="{2*rx}" height="{yb-yt}" fill="{LIGHT}" stroke="none"/>',
           arc(cx - rx, yt, cx + rx, yt, rx, rx, 1, BL, 2.5, None, LIGHT),
           arc(cx - rx, yb, cx + rx, yb, rx, rx, 0, BL, 2.5, None, LIGHT),
           line((cx - rx, yt), (cx - rx, yb), BL, 2.5), line((cx + rx, yt), (cx + rx, yb), BL, 2.5),
           ell_back(cx, yt, rx, ry, BL, 1.6), ell_front(cx, yt, rx, ry, BL, 1.6),
           ell_back(cx, yb, rx, ry, BL, 1.6), ell_front(cx, yb, rx, ry, BL, 1.6),
           line((cx + rx + 22, yt), (cx + rx + 22, yb), OR, 2.5), lbl((cx + rx + 38, (yt + yb) / 2), 'h', OR, 19),
           line((cx, (yt + yb) / 2), (cx + rx, (yt + yb) / 2), GR, 2.5), dot((cx, (yt + yb) / 2), 3), lbl((cx + rx / 2, (yt + yb) / 2 - 11), 'r', GR)]
    return S(240, 260, 'Kapsel: Zylinder mit je einer Halbkugel oben und unten', out)


def kegelstumpf():
    cx, yb, rx, ry = 120, 230, 85, 22
    H, k = 170, 0.5
    ya = yb - H
    ys = yb - H * (1 - k)
    ax, ay = cx, ya
    rs = rx * k
    out = [poly([(cx - rx, yb), (cx - rs, ys), (cx + rs, ys), (cx + rx, yb)], 'none', SIDE, 0.1),
           poly([(cx - rs, ys), (ax, ay), (cx + rs, ys)], GY, 'none', 1.8, '6 5'),
           ell_back(cx, yb, rx, ry), ell_front(cx, yb, rx, ry),
           ell_full(cx, ys, rs, ry * k, LIGHT),
           line((cx - rx, yb), (cx - rs, ys), BL, 2.5), line((cx + rx, yb), (cx + rs, ys), BL, 2.5),
           line((cx, yb), (cx + rx, yb), GR, 2.5), dot((cx, yb), 3), lbl((cx + rx / 2, yb - 10), 'R', GR),
           line((cx, ys), (cx + rs, ys), PU, 2.5), lbl((cx + rs / 2, ys - 9), 'r', PU),
           line((cx + rx + 22, yb), (cx + rx + 22, ys), OR, 2.5), lbl((cx + rx + 38, (yb + ys) / 2), 'h', OR, 19),
           text((cx, ay - 8), 'abgeschnittene Spitze', 12, GY, bold=True)]
    return S(260, 270, 'Kegelstumpf: Kegel, dem die Spitze abgeschnitten wurde, mit unterem Radius R, oberem Radius r und Höhe h', out)


def sphere_in_cyl():
    cx, cy, R = 110, 100, 60
    ry = 18
    out = [f'<rect x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}" fill="none" stroke="{GY}" stroke-width="1.8" stroke-dasharray="6 5"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{LIGHT}" stroke="{BL}" stroke-width="2.5"/>',
           ell_back(cx, cy, R, ry), ell_front(cx, cy, R, ry),
           line((cx, cy), (cx + R, cy), GR, 2.6), dot((cx, cy), 3), lbl((cx + R / 2, cy - 12), 'r', GR),
           line((cx + R + 18, cy - R), (cx + R + 18, cy + R), OR, 2.5), lbl((cx + R + 36, cy), '2r', OR, 18)]
    return S(240, 210, 'Kugel, die genau in einen Zylinder mit Höhe 2r passt', out)


for name, fn in [('kegel', kegel), ('kegel_netz', kegel_netz), ('kugel', kugel), ('eistuete', eistuete),
                 ('silo', silo), ('kapsel', kapsel), ('kegelstumpf', kegelstumpf), ('kugel_zylinder', sphere_in_cyl)]:
    save(name, fn())
