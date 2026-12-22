# Skizzen für klasse-10/04-kosinussatz (Aufgaben-Figuren, nicht maßstabsgetreu, nur Buchstaben).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k10_kos_svgs.py .
# Schreibt klasse-10/04-kosinussatz/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
import math, os, sys
from svgkit import *

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-10', '04-kosinussatz', '_svg')
os.makedirs(OUT, exist_ok=True)
W, H = 340, 215


def save(name, s):
    s = s.replace('<svg ', '<svg style="max-width:100%;height:auto" ', 1)
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


def lbl(p, s, color=TX, size=17, italic=True):
    return text(p, s, size, color, italic=italic, bold=True).replace(
        ' dominant-baseline', ' stroke="#fff" stroke-width="4" paint-order="stroke" dominant-baseline', 1)


def wedge_at(V, N1, N2, r, color, label=None, lr=None):
    a1, a2 = angle_of(V, N1), angle_of(V, N2)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    return wedge(V, a1, a2, r, color, .25, label, lr or r * .68, 16)


def tri(name, aria, P, names, sides=(None, None, None), scol=(GR, GR, GR), angs=(None, None, None),
        acol=(OR, OR, OR), rt=None, extra=(), w=W, h=H, dashed=()):
    """Dreieck P=(A,B,C); sides[i]: Beschriftung der Seite gegenüber Ecke i; angs[i]: Winkelbeschriftung bei Ecke i."""
    A, B, C = P
    c = centroid(P)
    out = [poly(P, BL, LIGHT, 2.5, op=.55)]
    # Winkel
    for i in range(3):
        V, N1, N2 = P[i], P[(i + 1) % 3], P[(i + 2) % 3]
        if rt == i:
            u1 = pt(V, angle_of(V, N1), 15); u2 = pt(V, angle_of(V, N2), 15)
            cc = (u1[0] + u2[0] - V[0], u1[1] + u2[1] - V[1])
            out.append(f'<path d="M{f(u1[0])} {f(u1[1])} L{f(cc[0])} {f(cc[1])} L{f(u2[0])} {f(u2[1])}" fill="none" stroke="{PU}" stroke-width="2"/>')
        elif angs[i]:
            out.append(wedge_at(V, N1, N2, 30 if angs[i] != '?' else 30, acol[i], angs[i], 44))
    # Seiten
    for i in range(3):
        p, q = P[(i + 1) % 3], P[(i + 2) % 3]
        d = '6 5' if i in dashed else None
        out.append(line(p, q, scol[i] if sides[i] else BL, 4.5 if sides[i] else 2.5, d))
        if sides[i]:
            out.append(lbl(label_out(p, q, c, sides[i], 17, 9), sides[i], scol[i], 16))
    for i in range(3):
        v = P[i]
        ux, uy = v[0] - c[0], v[1] - c[1]
        L = math.hypot(ux, uy)
        out.append(lbl((v[0] + ux / L * 16, v[1] + uy / L * 16), names[i], TX, 17, False))
        out.append(dot(v, 4, BL))
    out += list(extra)
    save(name, svg(w, h, aria, out, w / 1.3))


# Standard-Dreieck: A links unten, B rechts unten, C oben
A0, B0, C0 = (50, 175), (290, 175), (205, 45)
ABC = (A0, B0, C0)
LET = ('A', 'B', 'C')

tri('dreieck', 'Allgemeines Dreieck ABC mit Seiten a, b, c und Winkeln alpha, beta, gamma', ABC, LET,
    ('a', 'b', 'c'), (BL, BL, BL), ('α', 'β', 'γ'), (OR, OR, OR))
tri('sws', 'Dreieck ABC: a, b und der eingeschlossene Winkel gamma sind gegeben, c ist gesucht', ABC, LET,
    ('a', 'b', 'c = ?'), (GR, GR, RD), (None, None, 'γ'), (OR, OR, OR), dashed=(2,))
tri('sss', 'Dreieck ABC: a, b und c sind gegeben, der Winkel gamma ist gesucht', ABC, LET,
    ('a', 'b', 'c'), (GR, GR, GR), (None, None, 'γ'), (OR, OR, RD))
tri('sws-ab', 'Dreieck ABC: b, c und der Winkel alpha sind gegeben, a ist gesucht', ((50, 175), (290, 175), (120, 45)), LET,
    ('a = ?', 'b', 'c'), (RD, GR, GR), ('α', None, None), (OR, OR, OR), dashed=(0,))
tri('pyth', 'Rechtwinkliges Dreieck ABC mit rechtem Winkel bei C', ((50, 175), (290, 55), (290, 175)), LET,
    ('a', 'b', 'c'), (BL, BL, BL), (None, None, None), rt=2)
# Stumpfer Winkel bei C
tri('stumpf', 'Dreieck ABC mit stumpfem Winkel gamma bei C', ((40, 175), (300, 175), (95, 75)), LET,
    ('a', 'b', 'c'), (BL, BL, BL), (None, None, 'γ'), (OR, OR, OR))

# Herleitung: Höhe von A auf die Seite a
Ch, Bh, Ah = (50, 180), (300, 180), (140, 50)
D = (Ah[0], Bh[1])
ex = [line(Ah, D, OR, 2.5, '6 5'),
      f'<path d="M{f(D[0])} {f(D[1]-12)} L{f(D[0]+12)} {f(D[1]-12)} L{f(D[0]+12)} {f(D[1])}" fill="none" stroke="{OR}" stroke-width="2"/>',
      lbl((D[0] - 12, 115), 'h', OR, 17),
      lbl(((Ch[0] + D[0]) / 2, 198), 'q', GR, 16), lbl(((D[0] + Bh[0]) / 2 + 20, 198), 'a − q', GR, 16),
      dot(D, 3.5, OR), lbl((D[0] + 12, 194), 'D', TX, 15, False)]
tri('herleitung', 'Dreieck ABC mit Höhe h von A auf die Seite a, Höhenfußpunkt D teilt a in q und a minus q',
    (Ah, Bh, Ch), ('A', 'B', 'C'), ('a', 'b', 'c'), (BL, BL, BL), (None, None, 'γ'), (OR, OR, OR), extra=ex, h=215)
# Hilfszeichnung: Ecken müssen (A,B,C) = (Ah,Bh,Ch) bleiben; C links unten, B rechts unten, A oben.

# Beet / Garten (zwei Kanten und eingeschlossener Winkel)
tri('beet', 'Dreieckiges Beet mit zwei Kanten p und q und dem eingeschlossenen Winkel, dritte Kante r gesucht',
    ((50, 175), (290, 175), (115, 55)), ('P', 'Q', 'R'), ('p', 'q', 'r = ?'), (GR, GR, RD),
    (None, None, 'ρ'), (OR, OR, OR), dashed=(2,))
# Wanderer: P liegt 3 km nördlich von S, Q 4 km in Richtung 120° zu SP
Sw = (110, 95)
Pw = (Sw, (110, 20), (110 + 100 * math.sin(math.radians(120)), 95 - 100 * math.cos(math.radians(120))))
tri('wanderer', 'Zwei Wanderer starten bei S, einer geht nach Norden zu P, der andere zu Q; die beiden Wege schließen 120 Grad ein, PQ gesucht',
    Pw, ('S', 'P', 'Q'), ('PQ = ?', '4 km', '3 km'), (RD, GR, GR), ('120°', None, None), (OR, OR, OR), dashed=(0,),
    extra=[text((135, 14), 'N ↑', 14, GY, bold=True)])
# Beet 2 (andere Lage, R rechts oben)
tri('beet2', 'Dreieckiges Beet mit Ecken P, Q, R, Kanten p und q an der Ecke R und dem eingeschlossenen Winkel',
    ((50, 175), (290, 175), (235, 50)), ('P', 'Q', 'R'), ('p', 'q', 'r = ?'), (GR, GR, RD),
    (None, None, 'ρ'), (OR, OR, OR), dashed=(2,))
# See
tri('see', 'Messpunkt P am Ufer, zwei Bojen A und B im See; Entfernung AB gesucht', ((70, 60), (275, 100), (150, 190)),
    ('A', 'B', 'P'), ('PA', 'PB', 'AB = ?'), (GR, GR, RD), (None, None, 'φ'), (OR, OR, OR), dashed=(2,))
# Flug
tri('flug', 'Flugzeug fliegt von A nach B, dreht und fliegt nach C; Abstand AC gesucht', ((40, 150), (180, 60), (300, 130)),
    ('A', 'B', 'C'), ('BC', 'AC = ?', 'AB'), (GR, RD, GR), (None, 'β', None), (OR, OR, OR), dashed=(1,))
# Seilbahn mit Knick
tri('seilbahn', 'Seilbahn von T über die Mittelstation M zur Bergstation G; direkte Strecke TG gesucht',
    ((40, 180), (300, 70), (170, 70)), ('T', 'G', 'M'), ('MG', 'TM', 'TG = ?'), (GR, GR, RD), (None, None, None),
    (OR, OR, OR), dashed=(2,),
    extra=[wedge_at((170, 70), (40, 180), (300, 70), 22, OR), lbl((170, 98), 'μ', OR, 16)])
# Regatta
tri('regatta', 'Regattadreieck mit den Bojen A, B und C; Winkel bei B gesucht', ((45, 160), (290, 120), (170, 40)),
    ('A', 'B', 'C'), ('BC', 'AC', 'AB'), (GR, GR, GR), (None, 'β', None), (OR, RD, OR))
# Dachgiebel gleichschenklig
tri('giebel', 'Gleichschenkliges Dreieck S U V (Giebel) mit Spitze S, Schenkeln s und Öffnungswinkel',
    ((50, 175), (290, 175), (170, 45)), ('U', 'V', 'S'), ('s', 's', 'w'), (GR, GR, RD), (None, None, 'σ'), (OR, OR, OR), dashed=(2,))
# Parallelogramm
Pa = [(40, 170), (230, 170), (310, 60), (120, 60)]
cp = centroid(Pa)
o = [poly(Pa, BL, LIGHT, 2.5, op=.55), line(Pa[0], Pa[2], RD, 2.5, '6 5'), line(Pa[1], Pa[3], RD, 2.5, '6 5'),
     wedge_at(Pa[0], Pa[1], Pa[3], 30, OR, 'α', 46),
     lbl(label_out(Pa[0], Pa[1], cp, 'a', 17, 9), 'a', GR, 16), lbl(label_out(Pa[1], Pa[2], cp, 'b', 17, 9), 'b', GR, 16),
     lbl((cp[0] - 22, cp[1] + 24), 'e', RD, 16), lbl((cp[0] + 22, cp[1] + 24), 'f', RD, 16)]
for q, nme in zip(Pa, 'ABCD'):
    ux, uy = q[0] - cp[0], q[1] - cp[1]; L = math.hypot(ux, uy)
    o.append(lbl((q[0] + ux / L * 16, q[1] + uy / L * 16), nme, TX, 17, False)); o.append(dot(q, 4, BL))
save('parallelogramm', svg(W, H, 'Parallelogramm ABCD mit Seiten a und b, Winkel alpha und Diagonalen e und f', o, W / 1.3))
print('ok', OUT)
