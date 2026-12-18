# Skizzen für die K6-Lücken (Welle 7): Geodreieck-Bilder (Winkel zeichnen) und Gitterbild zum Drehen.
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k6_luecken_svgs.py .
# Schreibt klasse-6/06-winkel-symmetrie/_svg/*.html und klasse-6/10-abbildungen/_svg/*.html
# (Einbinden: {{< include _svg/<name>.html >}}).
import os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'


def save(folder, name, s):
    out = os.path.join(ROOT, 'klasse-6', folder, '_svg')
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def geodreieck(label, first='right', second=None, marke=None, mark_text=None):
    """Halbkreis-Geodreieck, Scheitel (170|158). first = Richtung des ersten (blauen) Schenkels,
    second = Winkel des zweiten Schenkels in Grad vom ersten aus, marke = Winkel einer roten Marke."""
    C = (170, 158); R = 135
    out = [f'<path d="M{C[0]-R} {C[1]} A{R} {R} 0 0 1 {C[0]+R} {C[1]} Z" fill="#e7f5ff" fill-opacity="0.55" stroke="{TX}" stroke-width="1.5"/>']
    for k in range(0, 181, 5):
        long = k % 10 == 0
        # äußere Skala: k von rechts (0 rechts), innere Skala: 180-k
        p1 = pt(C, k, R); p2 = pt(C, k, R - (12 if long else 7))
        out.append(line(p1, p2, TX, 1.4 if long else 1, cap='butt'))
        if long:
            out.append(text(pt(C, k, R - 22), str(k), 10, TX))
            out.append(text(pt(C, k, R - 36), str(180 - k), 9, GY))
    d0 = 0 if first == 'right' else 180
    sgn = 1 if first == 'right' else -1
    ext = R + 10
    out.append(line(C, pt(C, d0, ext), BL, 2.5))
    if second is not None:
        out.append(line(C, pt(C, d0 + sgn * second, ext), GR, 2.5))
    if marke is not None:
        m = pt(C, marke, R - 2)
        out.append(f'<circle cx="{f(m[0])}" cy="{f(m[1])}" r="5" fill="none" stroke="{RD}" stroke-width="2.5"/>')
        if mark_text:
            out.append(text(pt(C, marke, R + 14), mark_text, 12, RD, bold=True))
    out.append(dot(C))
    return (f'<svg viewBox="0 0 340 172" width="380" style="max-width:100%;height:auto;" role="img" aria-label="{label}">'
            f'<g font-family="inherit" font-size="14" fill="{TX}">' + ''.join(out) + '</g></svg>')


def gitter(label, pts_orig, pts_bild, names_orig, names_bild, lim=6, u=24):
    """Koordinatengitter -lim..lim, Original (blau) und Bild (orange), Ecken mit Buchstaben."""
    O = (lim * u + 24, lim * u + 18)
    W, H = 2 * lim * u + 48, 2 * lim * u + 36
    P = lambda x, y: (O[0] + x * u, O[1] - y * u)
    out = []
    for i in range(-lim, lim + 1):
        out.append(line(P(i, -lim), P(i, lim), '#d0d7e5', 1, cap='butt'))
        out.append(line(P(-lim, i), P(lim, i), '#d0d7e5', 1, cap='butt'))
    out.append(line(P(-lim - .4, 0), P(lim + .4, 0), TX, 1.8, cap='butt'))
    out.append(line(P(0, -lim - .4), P(0, lim + .4), TX, 1.8, cap='butt'))
    for i in range(-lim, lim + 1, 2):
        if i:
            out.append(text((P(i, 0)[0], P(i, 0)[1] + 11), str(i), 10, GY))
            out.append(text((P(0, i)[0] - 11, P(0, i)[1]), str(i), 10, GY))
    out.append(text((P(lim + .4, 0)[0] + 8, P(lim + .4, 0)[1] - 8), 'x', 12, TX, italic=True))
    out.append(text((P(0, lim + .4)[0] + 9, P(0, lim + .4)[1] - 4), 'y', 12, TX, italic=True))
    for pts, names, col in ((pts_orig, names_orig, BL), (pts_bild, names_bild, OR)):
        q = [P(*p) for p in pts]
        out.append(poly(q, col, col, 2.5, op=.18))
        c = centroid(q)
        for p, n in zip(q, names):
            ux, uy = p[0] - c[0], p[1] - c[1]
            n_ = max((ux * ux + uy * uy) ** .5, 1)
            out.append(dot(p, 3.5, col))
            out.append(text((p[0] + ux / n_ * 13, p[1] + uy / n_ * 13), n, 14, col, italic=True, bold=True))
    out.append(dot(P(0, 0), 4, TX))
    return (f'<svg viewBox="0 0 {W} {H}" width="{W}" style="max-width:100%;height:auto;" role="img" aria-label="{label}">'
            f'<g font-family="inherit" font-size="14" fill="{TX}">' + ''.join(out) + '</g></svg>')


# --- Winkel zeichnen (K6 Winkel, 01) ---
save('06-winkel-symmetrie', 'zeichnen_marke',
     geodreieck('Geodreieck: erster Schenkel nach rechts, rote Marke an der Skala', 'right', None, 65, 'Marke'))
save('06-winkel-symmetrie', 'zeichnen_fehler',
     geodreieck('Geodreieck: erster Schenkel nach links, Marke auf der äußeren Skala bei 70', 'left', 110, 70, '70?'))
save('06-winkel-symmetrie', 'zeichnen_ergaenzen',
     geodreieck('Geodreieck mit gezeichnetem Winkel von 50 Grad und gerader Linie', 'right', 50))

# --- Drehen im Gitter (K6 Abbildungen, 02) ---
A, B, C = (1, 2), (4, 2), (1, 4)
rot90 = lambda p: (-p[1], p[0])
save('10-abbildungen', 'dreh_gitter',
     gitter('Dreieck ABC im Koordinatengitter und sein gedrehtes Bild A\' B\' C\' um den Ursprung',
            [A, B, C], [rot90(A), rot90(B), rot90(C)], 'ABC', ["A'", "B'", "C'"]))
print('ok')
