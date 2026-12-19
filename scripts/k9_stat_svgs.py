# Diagramme für klasse-9/09-statistik (Boxplots, ehrliche und irreführende Diagramme, Streudiagramme).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k9_stat_svgs.py .
# Schreibt klasse-9/09-statistik/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
# Alle Bilder sind 340 Einheiten breit und skalieren per max-width:100% (lesbar bei 400 px).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-9', '09-statistik', '_svg')
os.makedirs(OUT, exist_ok=True)
W = 340
GRID = '#d0d7e2'
BAR = '#3b5bdb'
BAR2 = '#e8590c'


def de(v, nd=0):
    return f'{v:.{nd}f}'.replace('.', ',')


def S(w, h, label, inner):
    return (f'<svg style="max-width:100%;height:auto" viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}">'
            f'<g font-family="inherit" font-size="13" fill="{TX}">' + ''.join(inner) + '</g></svg>')


def save(name, s):
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def T(x, y, s, size=13, color=TX, anchor='middle', bold=False):
    return text((x, y), s, size, color, anchor, bold=bold)


def rect(x, y, w, h, fill=BAR, stroke='none', sw=1):
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"/>')


# ---------- Boxplots ----------
def boxplots(rows, lo, hi, step, unit, name, label, labw=62, rowh=54):
    """rows: [(Name, min, q1, med, q3, max, [Ausreißer])]"""
    x0, x1 = labw + 8, W - 14
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    n = len(rows)
    top = 10
    h = top + n * rowh + 40
    el = []
    v = lo
    while v <= hi + 1e-9:
        el.append(line((sx(v), top), (sx(v), top + n * rowh), GRID, 1))
        el.append(T(sx(v), top + n * rowh + 14, de(v), 12))
        v += step
    el.append(line((x0, top + n * rowh), (x1, top + n * rowh), TX, 1.5))
    el.append(T((x0 + x1) / 2, top + n * rowh + 32, unit, 12, GY))
    for i, r in enumerate(rows):
        nm, mn, q1, md, q3, mx = r[:6]
        out = r[6] if len(r) > 6 else []
        cy = top + i * rowh + rowh / 2
        bh = 26
        el.append(T(labw, cy, nm, 13, TX, 'end', True))
        el.append(line((sx(mn), cy), (sx(q1), cy), BL, 2.5))
        el.append(line((sx(q3), cy), (sx(mx), cy), BL, 2.5))
        el.append(line((sx(mn), cy - 8), (sx(mn), cy + 8), BL, 2.5))
        el.append(line((sx(mx), cy - 8), (sx(mx), cy + 8), BL, 2.5))
        el.append(rect(sx(q1), cy - bh / 2, sx(q3) - sx(q1), bh, LIGHT, BL, 2.5))
        el.append(line((sx(md), cy - bh / 2), (sx(md), cy + bh / 2), OR, 3.5))
        for o in out:
            el.append(f'<path d="M{f(sx(o) - 5)} {f(cy - 5)} L{f(sx(o) + 5)} {f(cy + 5)} M{f(sx(o) + 5)} {f(cy - 5)} L{f(sx(o) - 5)} {f(cy + 5)}" stroke="{RD}" stroke-width="2.5" fill="none"/>')
    save(name, S(W, h, label, el))


# ---------- Balken / Linien ----------
def axes(x0, x1, ytop, ybot, vmin, vmax, step):
    sy = lambda v: ybot - (v - vmin) / (vmax - vmin) * (ybot - ytop)
    el = []
    v = vmin
    while v <= vmax + 1e-9:
        el.append(line((x0, sy(v)), (x1, sy(v)), GRID, 1))
        el.append(T(x0 - 5, sy(v), de(v), 12, TX, 'end'))
        v += step
    el.append(line((x0, ytop - 4), (x0, ybot), TX, 1.5))
    el.append(line((x0, ybot), (x1, ybot), TX, 1.5))
    return el, sy


def bar_panel(y0, h, title, cats, vals, vmin, vmax, step, colors=None, valfmt=None, x0=50, xr=W - 10):
    ytop, ybot = y0 + 30, y0 + h - 24
    el = [T(8, y0 + 12, title, 13, TX, 'start', True)]
    ax, sy = axes(x0, xr, ytop, ybot, vmin, vmax, step)
    el += ax
    slot = (xr - x0) / len(cats)
    bw = min(slot * .5, 70)
    for i, (c, v) in enumerate(zip(cats, vals)):
        cx = x0 + slot * (i + .5)
        col = colors[i] if colors else BAR
        el.append(rect(cx - bw / 2, sy(v), bw, ybot - sy(v), col))
        el.append(T(cx, sy(v) - 9, (valfmt or de)(v), 12, TX, 'middle', True))
        el.append(T(cx, ybot + 13, c, 12))
    return el


def line_panel(y0, h, title, cats, vals, vmin, vmax, step, labels=True, x0=50, xr=W - 14, color=BAR):
    ytop, ybot = y0 + 30, y0 + h - 24
    el = [T(8, y0 + 12, title, 13, TX, 'start', True)]
    ax, sy = axes(x0, xr, ytop, ybot, vmin, vmax, step)
    el += ax
    slot = (xr - x0) / len(cats)
    pts = [(x0 + slot * (i + .5), sy(v)) for i, v in enumerate(vals)]
    el.append(f'<polyline points="{" ".join(f(x) + "," + f(y) for x, y in pts)}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>')
    for (x, y), c, v in zip(pts, cats, vals):
        el.append(dot((x, y), 4, color))
        el.append(T(x, ybot + 13, c, 11 if len(cats) > 6 else 12))
        if labels:
            el.append(T(x, y - 11, de(v), 12, TX, 'middle', True))
    return el


def stack(panels, name, label, hs):
    el = []
    y = 0
    for p, h in zip(panels, hs):
        el.append(f'<g transform="translate(0,{y})">' + ''.join(p) + '</g>')
        y += h
    save(name, S(W, y, label, el))


def build_boxplots():
    boxplots([('Wartezeit', 1, 3, 5, 8, 14)], 0, 16, 2, 'Minuten', 'bp_lesen1', 'Boxplot der Wartezeiten an der Bushaltestelle in Minuten', rowh=60)
    boxplots([('Beispiel', 2, 4.5, 7.5, 10.5, 15)], 0, 16, 2, '', 'bp_beispiel', 'Boxplot zu den Daten 2, 4, 5, 7, 8, 9, 12, 15', rowh=60)
    boxplots([('Hausaufg.', 10, 25, 30, 40, 55, [95])], 0, 100, 10, 'Minuten pro Tag', 'bp_lesen2', 'Boxplot der Hausaufgabenzeit in Minuten mit einem Ausreißer bei 95', labw=70, rowh=60)
    boxplots([('9a', 18, 30, 38, 46, 56), ('9b', 8, 28, 38, 50, 60)], 0, 60, 10, 'Punkte im Mathetest', 'bp_vergleich', 'Zwei Boxplots der Testpunkte von 9a und 9b', labw=30)
    boxplots([('zu Fuß', 3, 8, 12, 15, 25), ('Bus', 10, 15, 20, 25, 32), ('Fahrrad', 5, 9, 12, 14, 20)], 0, 35, 5, 'Schulweg in Minuten', 'bp_schulweg', 'Boxplots der Schulwegdauer nach Verkehrsmittel', labw=58, rowh=50)
    boxplots([('Gruppe A', 5, 12, 15, 22, 28, [41]), ('Gruppe B', 9, 13, 16, 18, 24)], 0, 45, 5, 'Trainingszeit pro Woche (Minuten)', 'bp_test', 'Boxplots der Trainingszeiten von Gruppe A mit Ausreißer bei 41 und Gruppe B', labw=62)


def build_diagramme():
    eur = lambda x: de(x, 2) + ' €'
    c = ['Tarif A', 'Tarif B']
    v = [19.9, 21.9]
    p1 = bar_panel(0, 190, 'Diagramm 1: Monatspreis in €', c, v, 0, 25, 5, valfmt=eur)
    p2 = bar_panel(190, 190, 'Diagramm 2: Monatspreis in €', c, v, 19, 22, 1, valfmt=eur, colors=[BAR, BAR2])
    save('tarife', S(W, 380, 'Zwei Balkendiagramme mit den Monatspreisen 19,90 und 21,90 Euro, das erste mit Achse ab 0, das zweite mit Achse ab 19',
                     [''.join(p1), ''.join(p2)]))
    p = bar_panel(0, 200, 'Verkaufte Fahrräder pro Woche', ['Laden Nord', 'Laden Süd'], [124, 130], 120, 132, 2, colors=[BAR, BAR2])
    save('bar_test', S(W, 200, 'Balkendiagramm Fahrradverkäufe Laden Nord 124 und Laden Süd 130, Achse beginnt bei 120', p))
    yr = ['2022', '2023', '2024', '2025', '2026']
    vv = [52, 55, 54, 58, 60]
    a = line_panel(0, 200, 'Diagramm 1: Anmeldungen für Schul-AGs', yr, vv, 0, 70, 10)
    b = line_panel(200, 200, 'Diagramm 2: Anmeldungen für Schul-AGs', yr, vv, 50, 62, 2, color=BAR2)
    save('ags', S(W, 400, 'Zwei Liniendiagramme mit denselben Anmeldezahlen 52, 55, 54, 58, 60, das erste ab 0, das zweite ab 50', a + b))
    a = bar_panel(0, 190, 'Verein Nord: Mitglieder', ['2026'], [420], 0, 500, 100)
    b = bar_panel(190, 190, 'Verein Süd: Mitglieder', ['2026'], [840], 0, 1000, 200, colors=[BAR2])
    save('vereine', S(W, 380, 'Zwei Balkendiagramme: Verein Nord 420 Mitglieder mit Achse bis 500, Verein Süd 840 Mitglieder mit Achse bis 1000', a + b))
    cats = ['2016', '2021', '2024', '2025', '2026']
    vals = [40, 60, 72, 81, 90]
    p = line_panel(0, 220, 'Fanclub-Mitglieder (in Tausend)', cats, vals, 0, 100, 20)
    save('zeitabstand', S(W, 220, 'Liniendiagramm der Fanclub-Mitglieder in Tausend für die Jahre 2016, 2021, 2024, 2025, 2026 mit gleichen Abständen auf der Achse', p))
    m = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez']
    nv = [80, 86, 92, 98, 96, 90, 84, 78, 72, 68, 64, 60]
    a = line_panel(0, 200, 'Diagramm 1: Nutzer des Dienstes (Tausend)', m[:4], nv[:4], 70, 100, 10)
    b = line_panel(200, 200, 'Diagramm 2: Nutzer des Dienstes (Tausend)', m, nv, 50, 110, 10, labels=False, color=BAR2)
    save('zeitraum', S(W, 400, 'Zwei Liniendiagramme der Nutzerzahl: Diagramm 1 nur Januar bis April, Diagramm 2 das ganze Jahr', a + b))
    a = bar_panel(0, 190, 'Diagramm 1: Fahrraddiebstähle (Anzahl)', ['Stadt A', 'Stadt B'], [180, 90], 0, 200, 50)
    b = bar_panel(190, 190, 'Diagramm 2: Diebstähle je 100 000 Einwohner', ['Stadt A', 'Stadt B'], [30, 45], 0, 50, 10, colors=[BAR2, BAR2])
    save('abs_rel', S(W, 380, 'Zwei Balkendiagramme: absolute Anzahl der Diebstähle und Diebstähle je 100000 Einwohner für Stadt A und Stadt B', a + b))


def build_flaechen():
    el = [T(8, 14, 'Umsatz des Kiosks', 13, TX, 'start', True)]
    s1, s2, b = 50, 100, 150
    el.append(rect(50, b - s1, s1, s1, BAR))
    el.append(rect(190, b - s2, s2, s2, BAR))
    el.append(T(50 + s1 / 2, b + 14, '2025', 12)); el.append(T(50 + s1 / 2, b + 30, '100 000 €', 12, TX, 'middle', True))
    el.append(T(190 + s2 / 2, b + 14, '2026', 12)); el.append(T(190 + s2 / 2, b + 30, '200 000 €', 12, TX, 'middle', True))
    el.append(T(50 + s1 / 2, b - s1 / 2, '50', 12, '#ffffff')); el.append(T(190 + s2 / 2, b - s2 / 2, '100', 12, '#ffffff'))
    save('quadrate', S(W, 190, 'Zwei Quadrate: 2025 mit Seitenlänge 50 für 100000 Euro Umsatz und 2026 mit Seitenlänge 100 für 200000 Euro Umsatz', el))

    el = [T(8, 14, 'Darstellung 1: gleiche Symbole, mehr davon', 13, TX, 'start', True)]
    for i in range(2):
        el.append(rect(30 + i * 30, 36, 24, 24, BAR))
    for i in range(4):
        el.append(rect(30 + i * 30, 70, 24, 24, BAR2))
    el.append(T(170, 48, '2025: 2 Symbole', 12, TX, 'start')); el.append(T(170, 82, '2026: 4 Symbole', 12, TX, 'start'))
    el.append(T(8, 124, 'Darstellung 2: ein Symbol, größer gezeichnet', 13, TX, 'start', True))
    el.append(rect(30, 190 - 24, 24, 24, BAR))
    el.append(rect(110, 190 - 48, 48, 48, BAR2))
    el.append(T(42, 206, '2025', 12)); el.append(T(134, 206, '2026', 12))
    el.append(T(180, 160, '2026: doppelte Seitenlänge', 12, TX, 'start'))
    save('pikto', S(W, 220, 'Zwei Piktogramme für eine Verdopplung: links doppelt so viele gleich große Symbole, rechts ein Symbol mit doppelter Seitenlänge', el))

    cx, cy, rx, ry, d = 170, 100, 105, 52, 26
    ell = lambda a: (cx + rx * math.cos(math.radians(a)), cy - ry * math.sin(math.radians(a)))

    def slice_path(a1, a2, dy=0):
        p1, p2 = ell(a1), ell(a2)
        large = 1 if (a2 - a1) % 360 > 180 else 0
        return f'M{f(cx)} {f(cy + dy)} L{f(p1[0])} {f(p1[1] + dy)} A{rx} {ry} 0 {large} 0 {f(p2[0])} {f(p2[1] + dy)} Z'

    def wall(a1, a2, col, dy=0):
        p1, p2 = ell(a1), ell(a2)
        return (f'<path d="M{f(p1[0])} {f(p1[1] + dy)} A{rx} {ry} 0 0 0 {f(p2[0])} {f(p2[1] + dy)} L{f(p2[0])} {f(p2[1] + dy + d)} '
                f'A{rx} {ry} 0 0 1 {f(p1[0])} {f(p1[1] + dy + d)} Z" fill="{col}" stroke="#ffffff" stroke-width="1"/>')
    el = [T(8, 14, 'Beliebteste Freizeitaktivität', 13, TX, 'start', True)]
    el.append(wall(180, 234, '#868e96'))
    el.append(wall(306, 360, '#868e96'))
    el.append(wall(234, 306, '#a0451a', 14))
    el.append(f'<path d="{slice_path(306, 414)}" fill="#adb5bd" stroke="#fff" stroke-width="1.5"/>')
    el.append(f'<path d="{slice_path(162, 234)}" fill="#adb5bd" stroke="#fff" stroke-width="1.5"/>')
    el.append(f'<path d="{slice_path(54, 162)}" fill="#2b8a3e" stroke="#fff" stroke-width="1.5"/>')
    el.append(f'<path d="{slice_path(234, 306, 14)}" fill="{OR}" stroke="#fff" stroke-width="1.5"/>')
    el.append(T(cx - 30, cy - 22, 'B: 30 %', 13, '#ffffff', 'middle', True))
    el.append(T(cx, cy + 44, 'A: 20 %', 13, '#ffffff', 'middle', True))
    el.append(T(cx + 62, cy + 8, 'C: 50 %', 13, TX, 'middle', True))
    save('torte3d', S(W, 200, 'Dreidimensionales Tortendiagramm: Stück A vorne mit 20 Prozent, Stück B hinten mit 30 Prozent, Stück C mit 50 Prozent', el))


def scatter_panel(x0, y0, w, h, pts, title, xl, yl, xr=(0, 10), yr=(0, 10)):
    sx = lambda v: x0 + (v - xr[0]) / (xr[1] - xr[0]) * w
    sy = lambda v: y0 + h - (v - yr[0]) / (yr[1] - yr[0]) * h
    el = [T(x0 - 30 if yl else x0, y0 - 28 if yl else y0 - 14, title, 13, TX, 'start', True)]
    el.append(line((x0, y0), (x0, y0 + h), TX, 1.5)); el.append(line((x0, y0 + h), (x0 + w, y0 + h), TX, 1.5))
    for p in pts:
        el.append(dot((sx(p[0]), sy(p[1])), 4, BAR))
    if xl:
        el.append(T(x0 + w / 2, y0 + h + 15, xl, 12, GY))
    if yl:
        el.append(T(x0 + 4, y0 - 8, yl, 12, GY, 'start'))
    return el


def build_streu():
    pos = [(1, 1.5), (2, 2), (3, 3.5), (4, 3), (5, 5), (6, 5.5), (7, 7), (8, 7.5), (9, 9)]
    neg = [(1, 9), (2, 8), (3, 8.5), (4, 6.5), (5, 6), (6, 4), (7, 4.5), (8, 2.5), (9, 1.5)]
    non = [(1, 5), (2, 8.5), (3, 2), (4, 6), (5, 9), (6, 3.5), (7, 7), (8, 1.5), (9, 5.5)]
    el = []
    for i, (nm, d) in enumerate([('Bild A', pos), ('Bild B', neg), ('Bild C', non)]):
        el += scatter_panel(18 + i * 108, 34, 92, 90, d, nm, '', '')
    save('scatter_drei', S(W, 140, 'Drei Streudiagramme: Bild A steigend, Bild B fallend, Bild C ohne erkennbaren Zusammenhang', el))
    pts = [(1, 2), (2, 4), (3, 3), (4, 7), (5, 6), (6, 9), (7, 8), (8, 12), (9, 11), (10, 14)]
    el = scatter_panel(40, 50, 280, 150, pts, 'Eisverkauf und Sonnenbrände je Woche', 'verkaufte Eiskugeln (Tausend)', 'Sonnenbrand-Fälle', (0, 11), (0, 16))
    save('scatter_eis', S(W, 240, 'Streudiagramm: je mehr Eiskugeln pro Woche verkauft werden, desto mehr Sonnenbrand-Fälle werden gemeldet', el))


if __name__ == '__main__':
    build_boxplots(); build_diagramme(); build_flaechen(); build_streu()
    print('ok', len(os.listdir(OUT)))

