# Skizzen für klasse-9/03-kreis (Aufgaben-Figuren und "Im Bild"-Beispiele, nicht maßstabsgetreu).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k9_kreis_svgs.py .
# Schreibt klasse-9/03-kreis/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
# Alle Skizzen sind höchstens 340 Einheiten breit und skalieren per max-width:100% (kein Überlaufen bei 400 px).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-9', '03-kreis', '_svg')
os.makedirs(OUT, exist_ok=True)


def S(w, h, label, inner):
    s = svg(w, h, label, inner, w / 1.3)
    return s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def circ(c, r, color=GY, w=2, dash=None, fill='none', op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' fill-opacity="{op}"' if op is not None else ''
    return f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" fill="{fill}"{o} stroke="{color}" stroke-width="{w}"{d}/>'


def arc(c, a1, a2, r, color=OR, w=4):
    """Kreisbogen von a1 bis a2 (gegen den Uhrzeigersinn, Grad)."""
    p1, p2 = pt(c, a1, r), pt(c, a2, r)
    large = 1 if (a2 - a1) % 360 > 180 else 0
    return (f'<path d="M{f(p1[0])} {f(p1[1])} A{r} {r} 0 {large} 0 {f(p2[0])} {f(p2[1])}" fill="none" '
            f'stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')


C = (160, 118)
R = 85


def kreisteil(alpha, a0=25, mode='bogen', beschr=('r', 'b', 'α')):
    """mode: 'bogen' (Bogen betont), 'sektor' (Sektor gefüllt), 'anteil' (Sektor gefüllt, Bruch im Sektor)."""
    a1, a2 = a0, a0 + alpha
    inner = [circ(C, R, GY, 2, '5 4')]
    fill = mode in ('sektor', 'anteil')
    if fill:
        inner.append(wedge(C, a1, a2, R, BL, op=.25))
    inner += [line(C, pt(C, a1, R), TX, 2.5), line(C, pt(C, a2, R), TX, 2.5)]
    if mode == 'bogen':
        inner.append(arc(C, a1, a2, R, OR, 5))
    else:
        inner.append(arc(C, a1, a2, R, BL, 3.5))
    inner.append(dot(C, 4))
    rl, bl, al = beschr
    if mode == 'anteil':
        inner.append(text(pt(C, a1 + alpha / 2, R * .6), rl, 20, BL, bold=True))
    else:
        if rl:
            m = pt(C, a1, R * .55)
            inner.append(text((m[0] + 4, m[1] + 15), rl, 16, TX, italic=True))
        if al:
            inner.append(wedge(C, a1, a2, 26, PU, op=.35, label=al, lr=40 if alpha < 80 else 36, lsize=16))
        if bl:
            inner.append(text(pt(C, a1 + alpha / 2, R + 20), bl, 17, OR if mode == 'bogen' else BL, italic=True, bold=True))
    inner.append(text((C[0] - 5, C[1] + 16), 'M', 15, TX, italic=True))
    return S(320, 236, f'Kreis mit Mittelpunkt M, Radius und einem Winkel von {alpha} Grad', inner)


save('bogen', kreisteil(70, 30, 'bogen'))
save('sektor', kreisteil(70, 30, 'sektor', ('r', '', 'α')))
save('sektor_ub', kreisteil(70, 30, 'sektor', ('r', 'b', 'α')))

# ---------- Im Bild ----------
bsp_anteil = []
for alpha, bruch, cap in ((90, '1/4', '$\\alpha = 90^\\circ$: $\\frac{90^\\circ}{360^\\circ} = \\frac14$ des ganzen Kreises.'),
                          (60, '1/6', '$\\alpha = 60^\\circ$: $\\frac{60^\\circ}{360^\\circ} = \\frac16$ des ganzen Kreises.'),
                          (120, '1/3', '$\\alpha = 120^\\circ$: $\\frac{120^\\circ}{360^\\circ} = \\frac13$ des ganzen Kreises.')):
    bsp_anteil.append((kreisteil(alpha, 20, 'anteil', (bruch, '', '')), cap))

bsp_bogen = [
    (kreisteil(90, 20, 'bogen', ('5 cm', 'b', '90°')),
     '$r = 5\\,\\text{cm}$, $\\alpha = 90^\\circ$: $b = \\frac14 \\cdot 2\\pi \\cdot 5 \\approx 7{,}9\\,\\text{cm}$.'),
    (kreisteil(60, 20, 'bogen', ('3 cm', 'b', '60°')),
     '$r = 3\\,\\text{cm}$, $\\alpha = 60^\\circ$: $b = \\frac16 \\cdot 2\\pi \\cdot 3 \\approx 3{,}1\\,\\text{cm}$.'),
    (kreisteil(120, 20, 'bogen', ('6 cm', 'b', '120°')),
     '$r = 6\\,\\text{cm}$, $\\alpha = 120^\\circ$: $b = \\frac13 \\cdot 2\\pi \\cdot 6 \\approx 12{,}6\\,\\text{cm}$.')]

bsp_sektor = [
    (kreisteil(90, 20, 'sektor', ('4 cm', '', '90°')),
     '$r = 4\\,\\text{cm}$, $\\alpha = 90^\\circ$: $A = \\frac14 \\cdot \\pi \\cdot 4^2 \\approx 12{,}6\\,\\text{cm}^2$.'),
    (kreisteil(60, 20, 'sektor', ('6 cm', '', '60°')),
     '$r = 6\\,\\text{cm}$, $\\alpha = 60^\\circ$: $A = \\frac16 \\cdot \\pi \\cdot 6^2 \\approx 18{,}8\\,\\text{cm}^2$.'),
    (kreisteil(180, 0, 'sektor', ('3 cm', '', '180°')),
     '$r = 3\\,\\text{cm}$, $\\alpha = 180^\\circ$ (Halbkreis): $A = \\frac12 \\cdot \\pi \\cdot 3^2 \\approx 14{,}1\\,\\text{cm}^2$.')]

imbild = section(
    'Ein Stück vom Kreis ist immer ein **Bruchteil** des ganzen Kreises. Wie groß der Bruchteil ist, sagt der Winkel $\\alpha$ am Mittelpunkt.',
    tabset(
        tab('Anteil', bsp_anteil,
            '- Der Vollwinkel ist $360^\\circ$.\n- Ein Stück mit dem Winkel $\\alpha$ ist $\\dfrac{\\alpha}{360^\\circ}$ des Kreises.\n'
            '- Diesen Bruchteil nimmst du dann vom Umfang (Bogen) oder von der Fläche (Sektor).'),
        tab('Kreisbogen', bsp_bogen,
            'Der **Kreisbogen** $b$ ist ein Stück der Kreislinie.\n\n$$b = \\frac{\\alpha}{360^\\circ} \\cdot 2\\pi r$$\n\n'
            'Das ist der Bruchteil $\\frac{\\alpha}{360^\\circ}$ vom Umfang $2\\pi r$.'),
        tab('Kreissektor', bsp_sektor,
            'Der **Kreissektor** ist ein „Tortenstück“ – begrenzt von zwei Radien und dem Bogen.\n\n$$A = \\frac{\\alpha}{360^\\circ} \\cdot \\pi r^2$$\n\n'
            'Das ist der Bruchteil $\\frac{\\alpha}{360^\\circ}$ von der Kreisfläche $\\pi r^2$.')))
with open(os.path.join(OUT, 'imbild.html'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write(imbild)

# ---------- Aufgabenfiguren ----------
def kreisring():
    c = (160, 115)
    inner = [circ(c, 90, BL, 3, fill=LIGHT, op=.8), circ(c, 52, BL, 3, fill='#ffffff'), dot(c, 3.5),
             line(c, pt(c, 40, 52), OR, 3), line(pt(c, 40, 52), pt(c, 40, 90), GR, 3),
             line(c, pt(c, 200, 90), GY, 2, '5 4'),
             text(pt(c, 40, 30), 'r', 16, OR, italic=True, bold=True),
             text((pt(c, 200, 62)[0], pt(c, 200, 62)[1] - 12), 'R', 16, GY, italic=True, bold=True),
             text((c[0] + 80, c[1] + 55), 'Ringbreite', 13, GR)]
    return S(320, 230, 'Kreisring mit dem äußeren Radius R und dem inneren Radius r', inner)


save('kreisring', kreisring())


def halbkreis():
    y0 = 140
    inner = [f'<path d="M50 {y0} A110 110 0 0 1 270 {y0} Z" fill="{LIGHT}" fill-opacity=".8" stroke="{BL}" stroke-width="3" stroke-linejoin="round"/>',
             line((50, y0 + 22), (270, y0 + 22), GR, 2.5), line((50, y0 + 15), (50, y0 + 29), GR, 2), line((270, y0 + 15), (270, y0 + 29), GR, 2),
             text((160, y0 + 42), 'd', 16, GR, italic=True, bold=True), dot((160, y0), 3.5),
             text((160, y0 - 14), 'M', 15, TX, italic=True)]
    return S(320, 195, 'Halbkreis mit dem Durchmesser d', inner)


save('halbkreis', halbkreis())


def fenster():
    inner = [f'<path d="M80 200 L80 100 A80 80 0 0 1 240 100 L240 200 Z" fill="{LIGHT}" fill-opacity=".8" stroke="{BL}" stroke-width="3" stroke-linejoin="round"/>',
             line((80, 100), (240, 100), GY, 2, '5 4'),
             line((80, 218), (240, 218), GR, 2.5), text((160, 236), 'b', 16, GR, italic=True, bold=True),
             line((262, 100), (262, 200), OR, 2.5), text((279, 150), 'h', 16, OR, italic=True, bold=True),
             text((160, 60), 'Halbkreis', 13, BL)]
    return S(320, 250, 'Fenster: Rechteck mit der Breite b und der Höhe h, darauf ein Halbkreis', inner)


save('fenster', fenster())


def bahn():
    inner = [f'<path d="M95 40 L225 40 A55 55 0 0 1 225 150 L95 150 A55 55 0 0 1 95 40 Z" fill="{LIGHT}" fill-opacity=".8" stroke="{BL}" stroke-width="3" stroke-linejoin="round"/>',
             line((95, 40), (225, 40), GY, 2, '5 4'), line((95, 150), (225, 150), GY, 2, '5 4'),
             line((95, 28), (225, 28), GR, 2.5), text((160, 12), 'g', 16, GR, italic=True, bold=True),
             line((225, 95), (280, 95), OR, 3), dot((225, 95), 3.5), text((252, 83), 'r', 16, OR, italic=True, bold=True),
             text((160, 95), 'Rasen', 14, BL)]
    return S(320, 175, 'Laufbahn: zwei gerade Stücke der Länge g und an den Enden zwei Halbkreise mit dem Radius r', inner)


save('bahn', bahn())


def quadrat_kreis():
    c = (160, 115)
    inner = [f'<rect x="60" y="15" width="200" height="200" fill="#ffe8cc" stroke="{OR}" stroke-width="3" stroke-linejoin="round"/>',
             circ(c, 100, BL, 3, fill='#ffffff'), dot(c, 3.5),
             line(c, (c[0] + 100, c[1]), BL, 2.5), text((c[0] + 50, c[1] - 12), 'r', 16, BL, italic=True, bold=True),
             text((160, 233), 'a', 16, OR, italic=True, bold=True)]
    return S(320, 245, 'Quadrat mit der Seitenlänge a, darin ein Kreis, der alle vier Seiten berührt', inner)


save('quadrat_kreis', quadrat_kreis())

print('ok', len(os.listdir(OUT)), 'Skizzen in', OUT)
