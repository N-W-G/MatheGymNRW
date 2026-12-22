# Baumdiagramme für klasse-10/05-bedingte-wahrscheinlichkeit (Aufgaben-Figuren).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k10_vft_svgs.py .
# Schreibt klasse-10/05-bedingte-wahrscheinlichkeit/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
import os, sys
from svgkit import BL, OR, GR, PU, RD, TX, GY, LIGHT, f

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-10', '05-bedingte-wahrscheinlichkeit', '_svg')
os.makedirs(OUT, exist_ok=True)

N = '\u0304'  # kombinierender Überstrich: B̄ = Gegenereignis
COL = {'B': BL, 'Z': OR, 'R': BL, 'H': GR, 'X': OR, '+': RD, '\u2212': GR, 'A': BL, 'C': PU}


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


# ---- Bus / Verspätung: P(B)=0,6; P_B(Z)=0,25; P_nB(Z)=0,1 ----
def bus(res):
    r = (lambda s: s) if res else (lambda s: None)
    return [
        L('B', '0,6', [L('Z', '0,25', None, r('0,15')), L('Z' + N, '0,75', None, r('0,45'))]),
        L('B' + N, '0,4', [L('Z', '0,1', None, r('0,04')), L('Z' + N, '0,9', None, r('0,36'))])]


save('bus_voll', baum(bus(True), 'Baumdiagramm: Bus (B), zu spät (Z) mit Pfadwahrscheinlichkeiten', dx=96, dy=40, res_w=60, width=240))
save('bus_leer', baum(bus(False), 'Baumdiagramm: Bus (B), zu spät (Z), Pfadwahrscheinlichkeiten fehlen', dx=96, dy=40, res_w=30, width=210))

# ---- Rad / Helm (200 Schüler): P(R)=0,6; P_R(H)=0,75; P_nR(H)=0,125 ----
save('rad_leer', baum([
    L('R', '0,6', [L('H', '0,75'), L('H' + N, '0,25')]),
    L('R' + N, '0,4', [L('H', '0,125'), L('H' + N, '0,875')])],
    'Baumdiagramm: Radfahrer (R) und Helm (H), Pfadwahrscheinlichkeiten fehlen', dx=96, dy=40, res_w=30, width=210))

# ---- Test auf Merkmal X: P(X)=0,05; Treffer 0,8; falscher Alarm 0,1 ----
M = '\u2212'
save('test_voll', baum([
    L('X', '0,05', [L('+', '0,8', None, '0,04'), L(M, '0,2', None, '0,01')]),
    L('X' + N, '0,95', [L('+', '0,1', None, '0,095'), L(M, '0,9', None, '0,855')])],
    'Baumdiagramm: Merkmal X, Test positiv oder negativ', dx=96, dy=40, res_w=60, width=240))
save('test_umgekehrt', baum([
    L('+', '0,135', [L('X', '0,296', None, '0,04'), L('X' + N, '0,704', None, '0,095')]),
    L(M, '0,865', [L('X', '0,012', None, '0,01'), L('X' + N, '0,988', None, '0,855')])],
    'Umgekehrter Baum: erst Testergebnis, dann Merkmal X', dx=96, dy=40, res_w=60, width=240))

# ---- Drei Personen anordnen ----
save('perm3', baum([
    L('A', None, [L('B', None, [L('C', None, None, 'ABC')]), L('C', None, [L('B', None, None, 'ACB')])]),
    L('B', None, [L('A', None, [L('C', None, None, 'BAC')]), L('C', None, [L('A', None, None, 'BCA')])]),
    L('C', None, [L('A', None, [L('B', None, None, 'CAB')]), L('B', None, [L('A', None, None, 'CBA')])])],
    'Baumdiagramm: drei Personen A, B, C auf drei Plätze, sechs Pfade', dx=60, dy=26, res_w=60, width=240))
print('ok', len(os.listdir(OUT)), 'Skizzen in', OUT)
