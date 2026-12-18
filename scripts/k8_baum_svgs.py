# Baumdiagramme für klasse-8/01-mehrstufig (Aufgaben-Figuren).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k8_baum_svgs.py .
# Schreibt klasse-8/01-mehrstufig/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
import os, sys
from svgkit import BL, OR, GR, PU, RD, TX, GY, LIGHT, f

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-8', '01-mehrstufig', '_svg')
os.makedirs(OUT, exist_ok=True)

COL = {'r': RD, 'b': BL, 'g': GR, 'y': '#f08c00', 'K': OR, 'Z': PU, 'T': GR, 'N': RD, 'S': TX}


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def baum(spec, label, dx=88, dy=30, res_w=70, width=None, rootlabel=''):
    """spec: Liste von Ästen (Knotenname, Kantenbeschriftung, Kinder|None, Ergebnistext|None)."""
    leaves = []

    def count(ch):
        return sum(count(c[2]) if c[2] else 1 for c in ch)
    nleaf = count(spec)
    depth = [0]

    def walk(ch, d):
        depth[0] = max(depth[0], d)
        for c in ch:
            if c[2]:
                walk(c[2], d + 1)
    walk(spec, 1)
    D = depth[0]
    x0 = 16
    H = nleaf * dy + 10
    W = x0 + D * dx + res_w
    edges, nodes, texts = [], [], []
    idx = [0]

    def place(ch, px, py, d, path):
        """Gibt die y-Positionen der Kinder zurück, zeichnet Kanten/Knoten."""
        for c in ch:
            name, ed, kids, res = c
            x = x0 + d * dx
            if kids:
                ys = place(kids, x, None, d + 1, path + name)
                y = sum(ys) / len(ys)
            else:
                y = 5 + dy * (idx[0] + .5)
                idx[0] += 1
            c_y[id(c)] = y
            if py is None:
                pass
        return [c_y[id(c)] for c in ch]

    c_y = {}
    ys = place(spec, None, None, 1, '')
    ry = sum(ys) / len(ys)
    rx = x0
    out = []
    lines = []

    def draw(ch, px, py, d):
        for c in ch:
            name, ed, kids, res = c
            x = x0 + d * dx
            y = c_y[id(c)]
            lines.append(f'<line x1="{f(px)}" y1="{f(py)}" x2="{f(x)}" y2="{f(y)}" stroke="{GY}" stroke-width="2"/>')
            if ed:
                mx, my = (px + x) / 2, (py + y) / 2
                dyl = -9 if y <= py else 9
                dxl = -3 if y <= py else -3
                if abs(y - py) < 1:
                    dyl = -9
                out.append(f'<text x="{f(mx + dxl)}" y="{f(my + dyl)}" font-size="13" fill="{TX}" text-anchor="middle" dominant-baseline="middle" font-weight="600">{ed}</text>')
            col = COL.get(name[0], BL)
            out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="11" fill="#fff" stroke="{col}" stroke-width="2.2"/>')
            out.append(f'<text x="{f(x)}" y="{f(y + .5)}" font-size="13" fill="{col}" text-anchor="middle" dominant-baseline="middle" font-weight="700">{name}</text>')
            if kids:
                draw(kids, x, y, d + 1)
            elif res:
                out.append(f'<text x="{f(x + 18)}" y="{f(y + .5)}" font-size="13" fill="{TX}" dominant-baseline="middle">{res}</text>')

    draw(spec, rx, ry, 1)
    out = lines + [f'<circle cx="{f(rx)}" cy="{f(ry)}" r="4.5" fill="{TX}"/>'] + out
    w = round((width or W) * 1.3)
    return (f'<svg viewBox="0 0 {W} {f(H)}" width="{w}" style="max-width:100%;height:auto" role="img" aria-label="{label}">'
            f'<g font-family="inherit">' + ''.join(out) + '</g></svg>')


def L(name, ed=None, kids=None, res=None):
    return (name, ed, kids, res)


# ---- Münze zweimal, ohne Wahrscheinlichkeiten ----
def muenze(n, probs=False, pk=None):
    def build(d, path):
        out = []
        for s in ('K', 'Z'):
            ed = ('1/2' if probs else None)
            if d == n:
                out.append(L(s, ed, None, path + s))
            else:
                out.append(L(s, ed, build(d + 1, path + s)))
        return out
    return build(1, '')


save('muenze2', baum(muenze(2), 'Baumdiagramm: Münze zweimal werfen', dx=80, res_w=50, width=190))
save('muenze3', baum(muenze(3), 'Baumdiagramm: Münze dreimal werfen', dx=72, dy=26, res_w=60, width=240))
save('rad_muenze', baum([L(c, None, [L('K', None, None, c + 'K'), L('Z', None, None, c + 'Z')]) for c in 'rbg'],
                        'Baumdiagramm: Glücksrad mit drei Farben, dann Münze', dx=80, dy=28, res_w=60, width=210))
# Urne 3 rote (r), 2 blaue (b)
save('urne_mz', baum([
    L('r', '3/5', [L('r', '3/5', None, 'rr: 9/25'), L('b', '2/5', None, 'rb: 6/25')]),
    L('b', '2/5', [L('r', '3/5', None, 'br: 6/25'), L('b', '2/5', None, 'bb: 4/25')])],
    'Baumdiagramm: zweimal Ziehen mit Zurücklegen, 3 rote und 2 blaue Kugeln', dx=96, dy=40, res_w=80, width=280))
save('urne_oz_vor', baum([
    L('y', '4/6', [L('y', '3/5', None, 'yy: 12/30'), L('g', '2/5', None, 'yg: 8/30')]),
    L('g', '2/6', [L('y', '4/5', None, 'gy: 8/30'), L('g', '1/5', None, 'gg: 2/30')])],
    'Baumdiagramm: zweimal Ziehen ohne Zurücklegen, 4 gelbe und 2 grüne Kugeln', dx=96, dy=40, res_w=80, width=280))
save('urne_oz', baum([
    L('r', None, [L('r', None, None, 'rr'), L('b', None, None, 'rb')]),
    L('b', None, [L('r', None, None, 'br'), L('b', None, None, 'bb')])],
    'Baumdiagramm: zweimal Ziehen ohne Zurücklegen, 3 rote und 2 blaue Kugeln', dx=96, dy=40, res_w=50, width=250))
save('urne3_oz', baum([
    L('r', None, [L('b', None, None, 'rb'), L('g', None, None, 'rg')]),
    L('b', None, [L('r', None, None, 'br'), L('g', None, None, 'bg')]),
    L('g', None, [L('r', None, None, 'gr'), L('b', None, None, 'gb')])],
    'Baumdiagramm: zweimal Ziehen ohne Zurücklegen aus Kugeln in drei Farben', dx=80, dy=28, res_w=50, width=210))
# Treffer / Fehlwurf mit p = 0,7 zweistufig, Beschriftung
save('treffer2', baum([
    L('T', '0,7', [L('T', '0,7', None, 'TT'), L('N', '0,3', None, 'TN')]),
    L('N', '0,3', [L('T', '0,7', None, 'NT'), L('N', '0,3', None, 'NN')])],
    'Baumdiagramm: zwei Würfe, Treffer mit 0,7', dx=90, dy=38, res_w=50, width=240))
print('ok', len(os.listdir(OUT)), 'Skizzen in', OUT)
