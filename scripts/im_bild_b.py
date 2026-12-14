# Erzeugt die Abschnitte "## Im Bild" (K6 negative Zahlen + Kürzen, K8 Flächen, K9 Pythagoras/Kreis/Strahlensatz, K10 Trigonometrie).
# Ersetzt einen vorhandenen Abschnitt. Aufruf: PYTHONPATH=scripts python scripts/im_bild_b.py .
import math, sys
from svgkit import *

ROOT = sys.argv[1]
U = 22  # Pixel pro cm in den Flächenbildern


def cm(v):
    return dez(v).replace('{,}', ',') + ' cm'


def mk_arrow(mid):
    return (f'<defs><marker id="{mid}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">'
            f'<path d="M0 0 L8 4 L0 8 Z" fill="{OR}"/></marker></defs>')


# ======================= K8 Flächen =======================
def parallelogramm(g, h, s, k):
    x0, y0 = 30, 30 + h * U
    A = (x0, y0); B = (x0 + g * U, y0); D = (x0 + s * U, y0 - h * U); C = (B[0] + s * U, D[1]); H = (D[0], y0)
    mid = f'pf{k}'
    a1 = ((A[0] + H[0] * 2) / 3, y0 - h * U * .25); a2 = ((B[0] + C[0] * 2) / 3 - 4, y0 - h * U * .25)
    inner = [mk_arrow(mid),
             poly([A, H, D], OR, OR, 2, op=.25), poly([B, (C[0], y0), C], OR, OR, 2, '5 4', op=.12), poly([A, B, C, D], BL),
             line(D, H, PU, 2.5, '6 4'), right(H, 0, 11, PU),
             f'<path d="M{f(a1[0])} {f(a1[1])} Q{f((a1[0]+a2[0])/2)} {f(a1[1]-30)} {f(a2[0])} {f(a2[1])}" fill="none" stroke="{OR}" stroke-width="2" marker-end="url(#{mid})"/>',
             text(((A[0] + B[0]) / 2, y0 + 18), 'g = ' + cm(g), 14, BL), text((D[0] + 8, (D[1] + y0) / 2 - 10), 'h = ' + cm(h), 14, PU, 'start')]
    return svg(C[0] + 40, y0 + 35, 'Parallelogramm wird durch Verschieben eines Dreiecks zum Rechteck', inner)


def dreieck(g, h, s):
    x0, y0 = (95 if s == 0 else 30), 30 + h * U
    T1 = (x0, y0); T2 = (x0 + g * U, y0); T3 = (x0 + s * U, y0 - h * U); T4 = (T2[0] + T3[0] - T1[0], T3[1])
    F = (T3[0], y0)
    inner = [poly([T2, T4, T3], GY, '#dee2e6', 2, '5 4', op=.6), poly([T1, T2, T3], BL, LIGHT)]
    if s > 0:
        inner += [line(T3, F, PU, 2.5, '6 4')]
    inner += [right(F, 0, 11, PU), text(((T1[0] + T2[0]) / 2, y0 + 18), 'g = ' + cm(g), 14, BL),
              text((T3[0] + (8 if s > 0 else -8), (T3[1] + y0) / 2), 'h = ' + cm(h), 14, PU, 'start' if s > 0 else 'end'),
              text(centroid([T2, T4, T3]), 'Kopie', 12, GY)]
    return svg(max(T4[0], T2[0]) + 40, y0 + 35, 'Dreieck ist die Hälfte eines Parallelogramms', inner)


def trapez(a, c, h, s):
    x0, y0 = 30, 30 + h * U
    a0 = (x0, y0); a1 = (x0 + a * U, y0); c0 = (x0 + s * U, y0 - h * U); c1 = (c0[0] + c * U, c0[1])
    M = ((a1[0] + c1[0]) / 2, (a1[1] + c1[1]) / 2)
    r_ = lambda p: (2 * M[0] - p[0], 2 * M[1] - p[1])
    cp = [r_(a0), r_(a1), r_(c1), r_(c0)]
    inner = [poly(cp, GY, '#dee2e6', 2, '5 4', op=.6), poly([a0, a1, c1, c0], BL, LIGHT)]
    if s > 0:
        inner.append(line(c0, (c0[0], y0), PU, 2.5, '6 4'))
    inner += [right((c0[0], y0), 0, 11, PU),
              text(((a0[0] + a1[0]) / 2, y0 + 18), 'a = ' + cm(a), 14, BL), text(((c0[0] + c1[0]) / 2, c0[1] - 12), 'c = ' + cm(c), 14, BL),
              text((c0[0] + 8, (c0[1] + y0) / 2), 'h = ' + cm(h), 13, PU, 'start'),
              text(((cp[0][0] + cp[3][0]) / 2, c0[1] - 12), 'a', 14, GY, italic=True), text(((cp[1][0] + cp[2][0]) / 2, y0 + 18), 'c', 14, GY, italic=True)]
    W = max(p[0] for p in cp) + 30
    return svg(W, y0 + 35, 'Trapez und gedrehte Kopie ergeben ein Parallelogramm', inner)


def stumpf(g, h, e):
    x0, y0 = 95, 30 + h * U
    O3 = (x0, y0 - h * U); O1 = (x0 + e * U, y0); O2 = (O1[0] + g * U, y0)
    inner = [line((x0, y0), O1, GY, 2, '4 4'), poly([O1, O2, O3], BL, LIGHT), line(O3, (x0, y0), PU, 2.5, '6 4'), right((x0, y0), 0, 11, PU),
             text(((O1[0] + O2[0]) / 2, y0 + 18), 'g = ' + cm(g), 14, BL), text((x0 - 8, (O3[1] + y0) / 2), 'h = ' + cm(h), 14, PU, 'end')]
    return svg(O2[0] + 30, y0 + 35, 'Stumpfwinkliges Dreieck mit Höhe außerhalb', inner)


def fl(*xs):
    return [dez(x) for x in xs]


fa = section(
    """Die Flächenformeln musst du nicht auswendig lernen – man kann sie **herleiten**, indem man jede Figur in ein **Rechteck** verwandelt. Das Rechteck kennst du schon: $A = \\text{Länge} \\cdot \\text{Breite}$. Mit **‹ ›** siehst du jeweils weitere Beispiele mit Zahlen.""",
    tabset(
        tab('Parallelogramm', [
            (parallelogramm(6, 4, 2, 1), '$A = g \\cdot h = 6\\,\\text{cm} \\cdot 4\\,\\text{cm} = 24\\,\\text{cm}^2$'),
            (parallelogramm(5, 3, 3, 2), 'Stärker geneigt, gleiche Regel: $A = 5 \\cdot 3 = 15\\,\\text{cm}^2$'),
            (parallelogramm(7, 5, 1.5, 3), '$A = 7 \\cdot 5 = 35\\,\\text{cm}^2$ – die schräge Seite spielt keine Rolle.')], """
Schneide links das orange Dreieck ab und setze es rechts wieder an: Es entsteht ein **Rechteck** mit Länge $g$ und Breite $h$.

$$A = g \\cdot h$$

**Achtung:** $h$ ist die **senkrechte** Höhe, nicht die schräge Seite!
"""),
        tab('Dreieck', [
            (dreieck(6, 4, 2), '$A = \\tfrac12 \\cdot 6\\,\\text{cm} \\cdot 4\\,\\text{cm} = 12\\,\\text{cm}^2$'),
            (dreieck(5, 4, 0), 'Rechtwinklig: Eine Kathete **ist** die Höhe. $A = \\tfrac12 \\cdot 5 \\cdot 4 = 10\\,\\text{cm}^2$'),
            (dreieck(8, 3, 5.5), 'Flach und lang: $A = \\tfrac12 \\cdot 8 \\cdot 3 = 12\\,\\text{cm}^2$')], """
Nimm das Dreieck **zweimal**: Die gedrehte Kopie (grau) ergänzt es zu einem **Parallelogramm** mit Grundseite $g$ und Höhe $h$.

Das Dreieck ist genau die **Hälfte** davon:

$$A = \\tfrac12 \\cdot g \\cdot h$$
"""),
        tab('Trapez', [
            (trapez(7, 3, 4, 1.5), '$A = \\tfrac12 \\cdot (7 + 3) \\cdot 4 = 20\\,\\text{cm}^2$'),
            (trapez(6, 4, 3, 0), 'Rechtwinkliges Trapez: $A = \\tfrac12 \\cdot (6 + 4) \\cdot 3 = 15\\,\\text{cm}^2$'),
            (trapez(8, 2, 3, 3), '$A = \\tfrac12 \\cdot (8 + 2) \\cdot 3 = 15\\,\\text{cm}^2$')], """
Trapez + gedrehte Kopie ergeben ein **Parallelogramm** mit der Grundseite $a + c$ und der Höhe $h$. Das Trapez ist die Hälfte davon:

$$A = \\tfrac12 \\cdot (a + c) \\cdot h$$

Merkhilfe: **Mittelwert** der parallelen Seiten mal Höhe.
"""),
        tab('Höhe außerhalb', [
            (stumpf(4, 3, 3), '$A = \\tfrac12 \\cdot 4 \\cdot 3 = 6\\,\\text{cm}^2$ – die Verlängerung zählt **nicht** zu $g$.'),
            (stumpf(3, 4, 2), '$A = \\tfrac12 \\cdot 3 \\cdot 4 = 6\\,\\text{cm}^2$'),
            (stumpf(5, 2, 4), '$A = \\tfrac12 \\cdot 5 \\cdot 2 = 5\\,\\text{cm}^2$')], """
Bei einem **stumpfwinkligen** Dreieck kann die Höhe **außerhalb** liegen.

Dann verlängert man die Grundseite (gestrichelt grau) und fällt das Lot darauf. Die Formel $A = \\frac12 \\cdot g \\cdot h$ gilt trotzdem – mit $g$ = die **echte** Grundseite, **ohne** Verlängerung.
"""),
    ))
patch_section(ROOT, 'klasse-8/02-dreiecke-vierecke/01-flaechen.qmd', fa)

# ======================= K9 Pythagoras =======================


def seiten(deg, names, mirror=False):
    C = (0, 0); A = (200, 0); B = (0, -130)
    pts = [A, B, C]
    if mirror:
        pts = [(-x, y) for x, y in pts]
    pts = rot(pts, centroid(pts), deg)
    tr = fit(pts, 300, 210, 40); A, B, C = [tr(p) for p in pts]
    cen = centroid([A, B, C])
    na, nb, nc = names
    ca = angle_of(C, A); cb = angle_of(C, B)
    a1 = ca if (cb - ca) % 360 < 180 else cb
    return svg(300, 210, 'Rechtwinkliges Dreieck mit Katheten und Hypotenuse', [
        poly([A, B, C], BL, LIGHT, 1), right(C, a1, 16, PU),
        line(C, A, GR, 5), line(C, B, OR, 5), line(A, B, BL, 5),
        text(outward(C, A, cen, 16), nb, 16, GR, italic=True), text(outward(C, B, cen, 16), na, 16, OR, italic=True),
        text(outward(A, B, cen, 18), nc, 16, BL, italic=True)], 290)


def quadrate(a, b, u):
    C = (0, 0); A = (b * u, 0); B = (0, -a * u); n = (a * u, -b * u)
    Q1 = (B[0] + n[0], B[1] + n[1]); Q2 = (A[0] + n[0], A[1] + n[1])
    allp = [C, A, B, Q1, Q2, (-a * u, -a * u), (b * u, b * u)]
    tr = fit(allp, 300, 300, 18)
    T = lambda p: tr(p)
    g = [poly([T((-a * u, -a * u)), T((0, -a * u)), T((0, 0)), T((-a * u, 0))], OR, OR, 2, op=.2),
         poly([T((0, 0)), T((b * u, 0)), T((b * u, b * u)), T((0, b * u))], GR, GR, 2, op=.2),
         poly([T(A), T(B), T(Q1), T(Q2)], BL, BL, 2, op=.15)]
    w = .7 if max(a, b) > 6 else 1
    for i in range(1, a):
        g += [line(T((-a * u + i * u, -a * u)), T((-a * u + i * u, 0)), OR, w), line(T((-a * u, -a * u + i * u)), T((0, -a * u + i * u)), OR, w)]
    for i in range(1, b):
        g += [line(T((i * u, 0)), T((i * u, b * u)), GR, w), line(T((0, i * u)), T((b * u, i * u)), GR, w)]
    c = round(math.hypot(a, b))
    for i in range(1, c):
        t = i / c
        g += [line(T((A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t)), T((Q2[0] + (Q1[0] - Q2[0]) * t, Q2[1] + (Q1[1] - Q2[1]) * t)), BL, w),
              line(T((A[0] + n[0] * t, A[1] + n[1] * t)), T((B[0] + n[0] * t, B[1] + n[1] * t)), BL, w)]
    sq = lambda pts: centroid([T(p) for p in pts])
    g += [poly([T(C), T(A), T(B)], TX, '#fff', 2.5), right(T(C), 0, 10, PU),
          text(sq([(-a * u, -a * u), (0, 0)]), str(a * a), 17, OR, bold=True), text(sq([(0, 0), (b * u, b * u)]), str(b * b), 17, GR, bold=True),
          text(sq([A, B, Q1, Q2]), str(c * c), 17, BL, bold=True)]
    return svg(300, 300, f'Quadrate über den Seiten: {a*a}, {b*b} und {c*c} Kästchen', g, 280)


py = section(
    """Der Satz des Pythagoras verbindet die drei Seiten eines **rechtwinkligen** Dreiecks. Kennst du zwei Seiten, kannst du die dritte ausrechnen – ohne zu messen.""",
    tabset(
        tab('Seiten benennen', [
            (seiten(0, 'abc'), 'Rechter Winkel unten links – $c$ liegt ihm gegenüber: $a^2 + b^2 = c^2$.'),
            (seiten(140, 'xyz', True), 'Gedreht und mit anderen Buchstaben: Hypotenuse ist $z$, also $x^2 + y^2 = z^2$.'),
            (seiten(250, ('e', 'g', 'f')), 'Vorsicht: Hier ist $f$ die Hypotenuse! Es gilt $e^2 + g^2 = f^2$.')], """
- Die beiden Seiten **am rechten Winkel** heißen **Katheten**.
- Die Seite **gegenüber dem rechten Winkel** heißt **Hypotenuse**. Sie ist immer die **längste** Seite.

**Trick:** Finde zuerst den rechten Winkel – die Seite, die ihn **nicht** berührt, ist die Hypotenuse. Sie heißt nicht immer $c$!
"""),
        tab('Die Quadrate', [
            (quadrate(3, 4, 20), '$a = 3$, $b = 4$, $c = 5$: $\\;9 + 16 = 25$'),
            (quadrate(6, 8, 10), '$a = 6$, $b = 8$, $c = 10$: $\\;36 + 64 = 100$'),
            (quadrate(5, 12, 7), '$a = 5$, $b = 12$, $c = 13$: $\\;25 + 144 = 169$')], """
Zeichne über jede Seite ein Quadrat und zähle die Kästchen:

Die beiden **Kathetenquadrate** zusammen sind genauso groß wie das **Hypotenusenquadrat**:

$$a^2 + b^2 = c^2$$
"""),
    ))
patch_section(ROOT, 'klasse-9/01-pythagoras/01-satz.qmd', py)

# ======================= K9 Kreis =======================


def begriffe(r, ar, ad, lr, ld):
    Mk = (115, 100)
    return svg(240, 235, 'Kreis mit Mittelpunkt, Radius und Durchmesser', [
        f'<circle cx="{Mk[0]}" cy="{Mk[1]}" r="{r}" fill="{LIGHT}" stroke="{PU}" stroke-width="3.5"/>',
        line(pt(Mk, ad + 180, r), pt(Mk, ad, r), GR, 3), line(Mk, pt(Mk, ar, r), OR, 3), dot(Mk),
        text(pt(Mk, (ad + ar) / 2 + 180 if abs(ad - ar) < 180 else (ad + ar) / 2, 17), 'M', 15, TX, italic=True),
        text(pt(pt(Mk, ad, r * .7), ad + 90, 12), 'd', 15, GR, italic=True),
        text(pt(pt(Mk, ar, r * .55), ar + 90, 12), 'r', 15, OR, italic=True), text(pt(Mk, 300, r + 14), 'u', 16, PU, italic=True),
        text((70, 218), lr, 14, OR, bold=True), text((170, 218), ld, 14, GR, bold=True)], 230)


def umfang(dlab):
    d = 50; x0 = 115; y = 120
    um = [f'<circle cx="55" cy="95" r="25" fill="{LIGHT}" stroke="{PU}" stroke-width="3"/>', line((30, 95), (80, 95), GR, 2.5),
          text((55, 82), 'd', 14, GR, italic=True)]
    for k in range(3):
        um += [line((x0 + k * d, y), (x0 + (k + 1) * d, y), [GR, '#51cf66', GR][k], 6, cap='butt'), text((x0 + k * d + d / 2, y + 18), 'd', 14, GR, italic=True)]
    um += [line((x0 + 3 * d, y), (x0 + math.pi * d, y), RD, 6, cap='butt'), text((x0 + 3 * d + 4, y - 16), '0,14 d', 12, RD),
           line((x0, y - 30), (x0 + math.pi * d, y - 30), PU, 2.5), text((x0 + 80, y - 42), 'Umfang u ≈ 3,14 · d', 13, PU),
           f'<path d="M60 70 Q90 30 {x0} {y - 30}" fill="none" stroke="{GY}" stroke-width="1.5" stroke-dasharray="4 4"/>',
           text((55, 140), dlab, 13, GR)]
    return svg(300, 155, 'Abgerollter Kreisumfang ist etwas mehr als drei Durchmesser', um, 300)


def flaeche(n):
    R = 42; th = 360 / n; w = 2 * R * math.sin(math.radians(th / 2)); cc = (52, 80)
    out = []
    for i in range(n):
        out.append(wedge(cc, i * th, (i + 1) * th, R, OR if i % 2 == 0 else BL, op=.35))
    x0 = 112
    for i in range(n):
        col = OR if i % 2 == 0 else BL
        if i % 2 == 0:
            out.append(wedge((x0 + (i // 2) * w + w / 2, 115), 90 - th / 2, 90 + th / 2, R, col, op=.35))
        else:
            out.append(wedge((x0 + (i // 2) * w + w, 115 - R * math.cos(math.radians(th / 2))), 270 - th / 2, 270 + th / 2, R, col, op=.35))
    out += [text((x0 + math.pi * R / 2, 138), '≈ π · r  (halber Umfang)', 12, TX), text((x0 - 10, 95), 'r', 14, TX, italic=True),
            text((52, 138), f'{n} Stücke', 13, TX)]
    return svg(300, 150, f'Kreis in {n} Sektoren zerschnitten und umgelegt', out, 300)


kr = section(
    """Beim Kreis gibt es keine geraden Seiten – trotzdem kann man Umfang und Fläche berechnen. Der Schlüssel ist die Kreiszahl $\\pi \\approx 3{,}14$.""",
    tabset(
        tab('Begriffe', [
            (begriffe(70, 115, 20, 'r = 3 cm', 'd = 6 cm'), '$r = 3\\,\\text{cm}$, also $d = 2 \\cdot 3\\,\\text{cm} = 6\\,\\text{cm}$.'),
            (begriffe(58, 60, 160, 'r = 2,5 cm', 'd = 5 cm'), '$r = 2{,}5\\,\\text{cm}$, also $d = 5\\,\\text{cm}$.'),
            (begriffe(80, 200, 100, 'r = 4 cm', 'd = 8 cm'), 'Gegeben $d = 8\\,\\text{cm}$: Der Radius ist die Hälfte, $r = 4\\,\\text{cm}$.')], """
- $M$: der **Mittelpunkt**
- $r$: der **Radius** – von $M$ bis zum Rand
- $d$: der **Durchmesser** – einmal ganz durch $M$ hindurch, also $d = 2r$
- $u$: der **Umfang** – die Länge der Kreislinie
"""),
        tab('Umfang', [
            (umfang('d = 2 cm'), 'Münze mit $d = 2\\,\\text{cm}$: $u = \\pi \\cdot 2\\,\\text{cm} \\approx 6{,}3\\,\\text{cm}$.'),
            (umfang('d = 5 cm'), 'Glas mit $d = 5\\,\\text{cm}$: $u \\approx 3{,}14 \\cdot 5\\,\\text{cm} \\approx 15{,}7\\,\\text{cm}$.'),
            (umfang('d = 70 cm'), 'Fahrradreifen, $d = 70\\,\\text{cm}$: $u \\approx 219{,}9\\,\\text{cm}$ – pro Umdrehung rollt das Rad gut $2{,}2\\,\\text{m}$.')], """
Rollst du den Kreis einmal ab, ist die Strecke **etwas mehr als 3 Durchmesser** lang – genauer $\\pi \\approx 3{,}14$ Durchmesser.

$$u = \\pi \\cdot d = 2\\pi r$$

Das gilt für **jeden** Kreis, ob Münze oder Riesenrad.
"""),
        tab('Fläche', [
            (flaeche(8), '8 Stücke: noch sehr wellig.'),
            (flaeche(12), '12 Stücke: schon fast ein Rechteck.'),
            (flaeche(24), '24 Stücke: kaum noch vom Rechteck $\\pi r \\times r$ zu unterscheiden.')], """
Schneide den Kreis in Tortenstücke und lege sie abwechselnd nebeneinander. Es entsteht fast ein **Rechteck**:

- Höhe: der Radius $r$
- Länge: der halbe Umfang, also $\\pi r$

$$A = \\pi r \\cdot r = \\pi r^2$$

Beispiel: $r = 3\\,\\text{cm}$ $\\Rightarrow$ $A = \\pi \\cdot 9 \\approx 28{,}3\\,\\text{cm}^2$.
"""),
    ))
patch_section(ROOT, 'klasse-9/03-kreis/01-umfang-flaeche.qmd', kr)

# ======================= K9 Strahlensatz =======================


def strahl(la, lb, k, a1=33, a2=0, marks=(), vals=(), bad=None, ok_mark=None):
    """la, lb: SA und SB in Einheiten; k: SA'/SA (negativ = X-Figur)."""
    u = 45
    S0 = (0, 0)
    A1 = pt(S0, a1, la * u); B1 = pt(S0, a2, lb * u); A2 = pt(S0, a1, k * la * u); B2 = pt(S0, a2, k * lb * u)
    ext = lambda ang, L: pt(S0, ang, L)
    lo = (min(0, k) * max(la, lb) * 1.15 - (.3 if k < 0 else 0)) * u; hi = max(1, k) * max(la, lb) * 1.15 * u
    allp = [S0, A1, B1, A2, B2, ext(a1, hi), ext(a2, hi), ext(a1, lo), ext(a2, lo)]
    tr = fit(allp, 370, 200, 26)
    T = lambda p: tr(p)
    S, A1, B1, A2, B2 = map(T, (S0, A1, B1, A2, B2))
    out = [line(T(ext(a1, lo)), T(ext(a1, hi)), GY, 2), line(T(ext(a2, lo)), T(ext(a2, hi)), GY, 2)]
    if bad:
        out += [line(A1, B1, BL, 2.5), line(A2, (B2[0] + 25, B2[1]), BL, 2.5)]
    else:
        out += [line(A1, B1, BL, 2.5), line(A2, B2, BL, 2.5), chevrons(B1, A1, 1, BL, .5), chevrons(B2, A2, 1, BL, .5)]
    for m in marks:
        p, q, col, w = m
        P = {'S': S, 'A': A1, 'B': B1, "A'": A2, "B'": B2}
        out.append(line(P[p], P[q], col, w, cap='butt').replace(f'stroke-width="{w}"', f'stroke-width="{w}" stroke-opacity="{.35 if w > 6 else 1}"'))
    cen = centroid([S, A1, B1, A2, B2])
    P = {'S': S, 'A': A1, 'B': B1, "A'": A2, "B'": B2}
    for p, q, s, col in vals:
        out.append(text(label_out(P[p], P[q], cen, s, 13, 22 if 'B' in p + q and 'A' not in p + q else 6), s, 13, col, bold=True))
    out += [dot(p) for p in (S, A1, A2, B1, B2)]
    out += [text((S[0] - 8, S[1] + 16), 'S', 15, italic=True)]
    for name, p, ang in (('A', A1, a1), ("A′", A2, a1), ('B', B1, a2), ("B′", B2, a2)):
        out.append(text(pt(p, ang + 90, 16) if name[0] == 'A' else (p[0], p[1] + 18), name, 15, italic=True))
    if bad:
        out.append(text((14, 22), '✗ A′B′ ist nicht parallel zu AB', 13, RD, 'start'))
    if ok_mark:
        out.append(text((330, 30), ok_mark, 14, GR))
    return svg(370, 240, 'Strahlensatzfigur mit Zentrum S', out, 360)


THICK = 9
st = section(
    """Zwei Strahlen gehen vom selben Punkt $S$ aus und werden von zwei **parallelen** Geraden geschnitten. Dann ist die große Figur eine **Vergrößerung** der kleinen – alle Strecken wachsen mit demselben Faktor. Damit kann man Längen berechnen, die man nicht messen kann (Baumhöhe, Flussbreite …).""",
    tabset(
        tab('Die Figur', [
            (strahl(2, 2.3, 2.4), "**V-Figur:** $A'B'$ ist $2{,}4$-mal so weit von $S$ entfernt wie $AB$."),
            (strahl(2.5, 2, 1.6, 45, 5), 'Andere Strahlen, Faktor $1{,}6$ – die Parallelen sind entscheidend.'),
            (strahl(2, 2.4, -1.4, 30, -5), '**X-Figur:** Die Parallelen liegen auf verschiedenen Seiten von $S$. Die Strahlensätze gelten genauso.')], """
- $S$ heißt **Zentrum** (Scheitel).
- Auf dem einen Strahl liegen $A$ und $A'$, auf dem anderen $B$ und $B'$.
- **Voraussetzung:** $AB \\parallel A'B'$ (die Pfeile).
"""),
        tab('1. Strahlensatz', [
            (strahl(2, 3, 2.5, marks=[('S', "A'", OR, THICK), ('S', 'A', OR, 4), ('S', "B'", GR, THICK), ('S', 'B', GR, 4)],
                    vals=[('S', 'A', '2', OR), ('A', "A'", "SA′ = 5", OR), ('S', 'B', '3', GR), ('B', "B'", "SB′ = ?", GR)]),
             "$\\frac{2}{5} = \\frac{3}{SB'}$ $\\Rightarrow$ $SB' = 3 \\cdot \\frac52 = 7{,}5$"),
            (strahl(4, 2, 1.5, 40, 0, marks=[('S', "A'", OR, THICK), ('S', 'A', OR, 4), ('S', "B'", GR, THICK), ('S', 'B', GR, 4)],
                    vals=[('S', 'A', '4', OR), ('A', "A'", "SA′ = 6", OR), ('S', 'B', '2', GR), ('B', "B'", "SB′ = ?", GR)]),
             "$\\frac{4}{6} = \\frac{2}{SB'}$ $\\Rightarrow$ $SB' = 3$"),
            (strahl(3, 2, -1.5, 30, -5, marks=[('S', "A'", OR, THICK), ('S', 'A', OR, 4), ('S', "B'", GR, THICK), ('S', 'B', GR, 4)],
                    vals=[('S', 'A', '3', OR), ('S', "A'", '4,5', OR), ('S', 'B', '2', GR), ('S', "B'", '?', GR)]),
             "X-Figur: $\\frac{3}{4{,}5} = \\frac{2}{SB'}$ $\\Rightarrow$ $SB' = 3$")], """
Vergleiche Abschnitte **auf den Strahlen**, jeweils von $S$ aus:

$$\\frac{\\color{#e8590c}{SA}}{\\color{#e8590c}{SA'}} = \\frac{\\color{#2b8a3e}{SB}}{\\color{#2b8a3e}{SB'}}$$

„Kurz zu lang auf dem einen Strahl = kurz zu lang auf dem anderen.“
"""),
        tab('2. Strahlensatz', [
            (strahl(3, 2.6, 2, marks=[('S', "A'", OR, THICK), ('S', 'A', OR, 4), ('A', 'B', PU, 4), ("A'", "B'", PU, THICK)],
                    vals=[('S', 'A', '3', OR), ('A', "A'", "SA′ = 6", OR), ('A', 'B', '2', PU), ("A'", "B'", '?', PU)]),
             "$\\frac{A'B'}{2} = \\frac{6}{3}$ $\\Rightarrow$ $A'B' = 4$"),
            (strahl(2, 2.4, 2.5, 38, 0, marks=[('S', "A'", OR, THICK), ('S', 'A', OR, 4), ('A', 'B', PU, 4), ("A'", "B'", PU, THICK)],
                    vals=[('S', 'A', '2', OR), ('A', "A'", "SA′ = 5", OR), ('A', 'B', '1,5', PU), ("A'", "B'", '?', PU)]),
             "$A'B' = 1{,}5 \\cdot \\frac52 = 3{,}75$"),
            (strahl(2, 2.4, -1.5, 30, -5, marks=[('S', "A'", OR, THICK), ('S', 'A', OR, 4), ('A', 'B', PU, 4), ("A'", "B'", PU, THICK)],
                    vals=[('S', 'A', '2', OR), ('S', "A'", '3', OR), ('A', 'B', '2,4', PU), ("A'", "B'", '?', PU)]),
             "X-Figur: $A'B' = 2{,}4 \\cdot \\frac32 = 3{,}6$")], """
Jetzt kommen die **parallelen Strecken** dazu:

$$\\frac{\\color{#ae3ec9}{AB}}{\\color{#ae3ec9}{A'B'}} = \\frac{\\color{#e8590c}{SA}}{\\color{#e8590c}{SA'}}$$

Wichtig: Die Strahlenabschnitte müssen hier **bei $S$ beginnen**.
"""),
        tab('Typische Fehler', [
            (strahl(2, 2.3, 2.4, marks=[('A', "A'", RD, 5), ('A', 'B', PU, 4), ("A'", "B'", PU, 4)]),
             "**Falsch:** $\\frac{AB}{A'B'} = \\frac{SA}{\\color{#e03131}{AA'}}$ – beim 2. Strahlensatz nur ganze Strecken ab $S$!"),
            (strahl(2, 2.3, 2.4, bad=True), "**Falsch:** Sind $AB$ und $A'B'$ **nicht parallel**, gilt kein Strahlensatz."),
            (strahl(2, 2.3, 2.4, marks=[('S', 'A', OR, 4), ('A', "A'", OR, THICK), ('S', 'B', GR, 4), ('B', "B'", GR, THICK)]),
             "**Richtig:** Beim **1.** Strahlensatz dürfen Teilstrecken verglichen werden: $\\frac{SA}{AA'} = \\frac{SB}{BB'}$.")], """
Die drei häufigsten Stolperfallen:

1. Beim **2. Strahlensatz** Teilstrecken wie $AA'$ verwenden.
2. Den Strahlensatz benutzen, obwohl die Geraden **nicht parallel** sind.
3. Unsicherheit, ob Teilstrecken erlaubt sind: beim **1.** Strahlensatz ja, beim **2.** nein.
"""),
    ))
patch_section(ROOT, 'klasse-9/08-aehnlichkeit/01-strahlensatz.qmd', st)

# ======================= K10 Trigonometrie =======================


def trig(at_alpha, deg=0, mirror=False, alpha=26.6, labels=None):
    H = 270
    A = (0, 0); C = (H * math.cos(math.radians(alpha)), 0); B = (C[0], -H * math.sin(math.radians(alpha)))
    pts = [A, B, C]
    if mirror:
        pts = [(-x, y) for x, y in pts]
    pts = rot(pts, centroid(pts), deg)
    tr = fit(pts, 330, 210, 44); A, B, C = [tr(p) for p in pts]
    cen = centroid([A, B, C])
    v = A if at_alpha else B
    gk = (B, C) if at_alpha else (A, C)
    ak = (A, C) if at_alpha else (B, C)

    def wd(V, P, Q, name):
        a, b = angle_of(V, P), angle_of(V, Q)
        if (b - a) % 360 > 180:
            a, b = b, a
        return wedge(V, a, b, 42, OR, label=name, lr=60)
    w = wd(A, B, C, 'α') if at_alpha else wd(B, A, C, 'β')
    ca = angle_of(C, A); cb = angle_of(C, B)
    r1 = ca if (cb - ca) % 360 < 180 else cb
    L = labels or {}
    inner = [poly([A, C, B], BL, LIGHT, 1), w, right(C, r1, 14, PU),
             line(*gk, RD, 5), line(*ak, GR, 5), line(A, B, BL, 5),
             text(label_out(gk[0], gk[1], cen, L.get('GK', 'GK')), L.get('GK', 'GK'), 14, RD, bold=True),
             text(label_out(ak[0], ak[1], cen, L.get('AK', 'AK')), L.get('AK', 'AK'), 14, GR, bold=True),
             text(label_out(A, B, cen, L.get('H', 'H')), L.get('H', 'H'), 14, BL, bold=True), dot(v, 5, OR)]
    return svg(330, 210, 'Rechtwinkliges Dreieck mit Gegenkathete, Ankathete und Hypotenuse', inner, 320)


tg = section(
    """Im rechtwinkligen Dreieck hängen **Winkel** und **Seitenverhältnisse** fest zusammen: Ist der Winkel gleich, sind auch die Verhältnisse gleich – egal wie groß das Dreieck ist. Damit das klappt, muss man die Seiten **aus Sicht des Winkels** benennen – und das Dreieck kann beliebig gedreht sein.""",
    tabset(
        tab('aus Sicht von α', [
            (trig(True), 'Die Gegenkathete liegt $\\alpha$ **gegenüber**, die Ankathete liegt **an** $\\alpha$.'),
            (trig(True, 0, True), 'Gespiegelt: $\\alpha$ ist jetzt rechts – die Gegenkathete ist wieder die Seite, die $\\alpha$ nicht berührt.'),
            (trig(True, 120), 'Gedreht: Erst den rechten Winkel suchen (Hypotenuse gegenüber), dann von $\\alpha$ aus benennen.')], """
- **Hypotenuse** $H$: gegenüber vom rechten Winkel, die längste Seite.
- **Gegenkathete** $GK$: liegt dem Winkel **gegenüber** – sie berührt ihn nicht.
- **Ankathete** $AK$: liegt **an** dem Winkel an (und ist nicht die Hypotenuse).
"""),
        tab('aus Sicht von β', [
            (trig(False), 'Dasselbe Dreieck, aber von $\\beta$ aus: Gegen- und Ankathete **tauschen**.'),
            (trig(False, 0, True), 'Gespiegelt, von $\\beta$ aus gesehen.'),
            (trig(False, 120), 'Gedreht, von $\\beta$ aus gesehen – die Hypotenuse bleibt immer gleich.')], """
Gegenkathete und Ankathete **tauschen die Rollen**, wenn du vom anderen Winkel aus schaust! Die Hypotenuse bleibt gleich.

**Darum immer zuerst fragen:** Von welchem Winkel aus schaue ich?
"""),
        tab('Rechnen', [
            (trig(True, alpha=30, labels={'H': 'H = 10 cm', 'GK': 'GK = ?', 'AK': 'AK'}), '$\\alpha = 30°$, $H = 10\\,\\text{cm}$: $\\;GK = 10 \\cdot \\sin 30° = 5\\,\\text{cm}$'),
            (trig(True, alpha=40, labels={'H': 'H', 'GK': 'GK = ?', 'AK': 'AK = 4 cm'}), '$\\alpha = 40°$, $AK = 4\\,\\text{cm}$: $\\;GK = 4 \\cdot \\tan 40° \\approx 3{,}36\\,\\text{cm}$'),
            (trig(True, alpha=36.87, labels={'H': 'H = 5 cm', 'GK': 'GK = 3 cm', 'AK': 'AK'}), '$\\sin\\alpha = \\frac35 = 0{,}6$ $\\Rightarrow$ $\\alpha = \\sin^{-1}(0{,}6) \\approx 36{,}9°$')], """
$$\\sin\\alpha = \\frac{GK}{H} \\qquad \\cos\\alpha = \\frac{AK}{H} \\qquad \\tan\\alpha = \\frac{GK}{AK}$$

Eselsbrücke **„GAGA – HummelHummel – AnHalter“**: oben $G, A, G$, unten $H, H, A$ – in der Reihenfolge sin, cos, tan.

**Vorgehen:** Welche Seiten sind gegeben bzw. gesucht? → passende Funktion wählen.
"""),
    ))
patch_section(ROOT, 'klasse-10/03-trigonometrie/01-sin-cos-tan.qmd', tg)

# ======================= K6 negative Zahlen =======================


def thermo(t1, t2, n1, n2):
    yv = lambda t: 175 - 6 * t
    th = []
    for xo, temp, name in ((60, t1, n1), (175, t2, n2)):
        th += [f'<rect x="{xo - 7}" y="{yv(21)}" width="14" height="{yv(-11) - yv(21)}" rx="7" fill="#fff" stroke="{GY}" stroke-width="2"/>',
               f'<circle cx="{xo}" cy="{yv(-11) + 12}" r="13" fill="{RD}"/>',
               f'<rect x="{xo - 4}" y="{yv(temp)}" width="8" height="{yv(-11) + 6 - yv(temp)}" fill="{RD}"/>']
        for t in range(-10, 21, 5):
            th += [line((xo + 8, yv(t)), (xo + 16, yv(t)), GY, 1.5), text((xo + 20, yv(t)), str(t).replace('-', '−'), 11, BL if t < 0 else TX, 'start')]
        th.append(text((xo + 10, 292), f'{name}: {str(temp).replace("-", "−")} °C', 13))
    th.append(line((40, 175), (255, 175), BL, 1.5, '5 4'))
    return svg(275, 305, 'Zwei Thermometer', th, 240)


X0 = 190; s = 21


def zahlgerade(a, b):
    zg = [line((10, 80), (370, 80), TX, 2)]
    for n in range(-8, 9):
        zg += [line((X0 + n * s, 74), (X0 + n * s, 86), TX, 1.5), text((X0 + n * s, 102), str(n).replace('-', '−'), 12, BL if n < 0 else TX)]
    lo, hi = min(a, b), max(a, b)
    zg += [f'<path d="M365 74 L375 80 L365 86" fill="none" stroke="{TX}" stroke-width="2"/>',
           text((X0 - 4 * s, 40), '← kleiner', 13, BL), text((X0 + 4 * s, 40), 'größer →', 13, TX),
           dot((X0 + lo * s, 80), 6, RD), dot((X0 + hi * s, 80), 6, RD),
           text((X0 + (lo + hi) / 2 * s, 125), f'{lo} < {hi}'.replace('-', '−'), 15, RD, bold=True)]
    return svg(380, 140, 'Zahlengerade von minus 8 bis 8', zg, 380)


def gegenzahl(k):
    gz = [line((10, 90), (370, 90), TX, 2)]
    for n in range(-8, 9):
        gz += [line((X0 + n * s, 84), (X0 + n * s, 96), TX, 1.5), text((X0 + n * s, 112), str(n).replace('-', '−'), 12, BL if n < 0 else TX)]
    gz += [dot((X0 - k * s, 90), 6, OR), dot((X0 + k * s, 90), 6, OR),
           f'<path d="M{X0} 80 Q{X0 - k / 2 * s} {80 - 6 * k} {X0 - k * s} 80" fill="none" stroke="{OR}" stroke-width="2"/>',
           f'<path d="M{X0} 80 Q{X0 + k / 2 * s} {80 - 6 * k} {X0 + k * s} 80" fill="none" stroke="{OR}" stroke-width="2"/>',
           text((X0 - k / 2 * s, 74 - 3 * k), f'{k} Schritte', 12, OR), text((X0 + k / 2 * s, 74 - 3 * k), f'{k} Schritte', 12, OR),
           line((X0, 25), (X0, 130), GY, 1.5, '4 4'), text((X0, 140), 'Spiegel bei 0', 12, GY)]
    return svg(380, 150, f'Gegenzahlen minus {k} und {k}', gz, 380)


ng = section('', tabset(
    tab('Thermometer', [
        (thermo(-5, 12, 'morgens', 'mittags'), 'Von $-5\\,°\\text{C}$ auf $12\\,°\\text{C}$: $5$ Grad bis zur $0$, dann noch $12$ – zusammen **17 Grad** wärmer.'),
        (thermo(-8, -2, 'nachts', 'morgens'), 'Von $-8\\,°\\text{C}$ auf $-2\\,°\\text{C}$: **6 Grad** wärmer – beide Werte sind unter null.'),
        (thermo(3, -6, 'abends', 'nachts'), 'Von $3\\,°\\text{C}$ auf $-6\\,°\\text{C}$: **9 Grad** kälter.')], """
Das Thermometer ist eine **senkrechte Zahlengerade**:

- über der 0 (gestrichelt): **positive** Temperaturen,
- unter der 0: **negative** Temperaturen.

Den Unterschied zählst du in Schritten – über die 0 hinweg.
"""),
    tab('Zahlengerade', [
        (zahlgerade(-7, -2), '$-2$ liegt weiter rechts als $-7$, also $-7 < -2$.'),
        (zahlgerade(-4, 0), 'Jede negative Zahl ist kleiner als $0$: $-4 < 0$.'),
        (zahlgerade(-3, 2), 'Jede negative Zahl ist kleiner als jede positive: $-3 < 2$.')], """
Die Zahlengerade geht über die 0 hinaus nach **links** weiter.

- **Je weiter rechts, desto größer.**
- Darum ist $-2$ **größer** als $-7$, obwohl $7$ größer als $2$ ist!

Denk ans Thermometer: $-2\\,°\\text{C}$ ist wärmer als $-7\\,°\\text{C}$.
"""),
    tab('Gegenzahl und Betrag', [
        (gegenzahl(5), '$5$ und $-5$ sind Gegenzahlen. $|-5| = |5| = 5$.'),
        (gegenzahl(3), '$3$ und $-3$: je 3 Schritte von der 0 entfernt, $|-3| = 3$.'),
        (gegenzahl(7), '$7$ und $-7$: $|-7| = 7$. Die Gegenzahl von $-7$ ist $7$.')], """
Zwei Zahlen, die **gleich weit** von der 0 entfernt sind, aber auf verschiedenen Seiten liegen, sind **Gegenzahlen**. Die 0 ist wie ein Spiegel.

Der **Betrag** ist dieser Abstand zur 0, ohne Richtung: $|-5| = 5$.
"""),
)).replace('## Im Bild\n\n\n\n', '## Im Bild\n\n')
patch_section(ROOT, 'klasse-6/02-ganze-zahlen/01-negative-zahlen.qmd', ng)

# ======================= K6 Kürzen / Erweitern =======================


def streifen(rows, ops):
    kb = []
    W = 240
    for row, (z, n) in enumerate(rows):
        y0 = 20 + row * 55
        for i in range(n):
            kb.append(f'<rect x="{60 + i * W / n:.1f}" y="{y0}" width="{W / n:.1f}" height="30" fill="{OR if i < z else "#fff"}" fill-opacity="{.55 if i < z else 1}" stroke="{TX}" stroke-width="1.5"/>')
        kb += [text((30, y0 + 8), str(z), 14, bold=True), line((20, y0 + 16), (40, y0 + 16), TX, 1.5), text((30, y0 + 25), str(n), 14, bold=True)]
    for k, op in enumerate(ops, start=1):
        yb = 20 + k * 55 + 15
        kb += [f'<path d="M318 35 Q{332 + 12 * k} {(35 + yb) / 2} 318 {yb}" fill="none" stroke="{GR}" stroke-width="2"/>',
               text((336 + 12 * k, (35 + yb) / 2 + (k - 1) * 14), op, 14, GR, 'start')]
    return svg(390, 20 + len(rows) * 55, 'Gleich lange Streifen mit gleich viel gefärbter Fläche', kb, 360)


kz = section('', tabset(
    tab('Erweitern', [
        (streifen([(3, 4), (6, 8), (9, 12)], ['· 2', '· 3']), '$\\frac34 = \\frac{3 \\cdot 2}{4 \\cdot 2} = \\frac68 = \\frac{3 \\cdot 3}{4 \\cdot 3} = \\frac{9}{12}$'),
        (streifen([(2, 3), (4, 6), (8, 12)], ['· 2', '· 4']), '$\\frac23 = \\frac46 = \\frac{8}{12}$ – immer gleich viel gefärbt.'),
        (streifen([(1, 2), (2, 4), (5, 10)], ['· 2', '· 5']), '$\\frac12 = \\frac24 = \\frac{5}{10}$')], """
Alle Streifen sind **gleich stark gefärbt** – die Brüche haben denselben Wert.

**Erweitern** heißt: Jedes Stück wird noch einmal **zerteilt**. Mit 2 erweitert: jedes Stück wird halbiert – doppelt so viele Stücke **und** doppelt so viele gefärbte.
"""),
    tab('Kürzen', [
        (streifen([(9, 12), (3, 4)], [': 3']), '$\\frac{9}{12} = \\frac{9 : 3}{12 : 3} = \\frac34$ – je 3 Stücke werden zu einem zusammengefasst.'),
        (streifen([(8, 12), (4, 6), (2, 3)], [': 2', ': 4']), '$\\frac{8}{12} = \\frac46 = \\frac23$ – am schnellsten gleich durch $4$ kürzen.'),
        (streifen([(6, 10), (3, 5)], [': 2']), '$\\frac{6}{10} = \\frac35$ – weiter geht es nicht, $3$ und $5$ haben keinen gemeinsamen Teiler.')], """
**Kürzen** ist der umgekehrte Weg: Man **fasst Stücke zusammen**.

Zähler **und** Nenner werden durch dieselbe Zahl geteilt. Das geht nur, wenn beide durch diese Zahl teilbar sind.
"""),
)).replace('## Im Bild\n\n\n\n', '## Im Bild\n\n')
patch_section(ROOT, 'klasse-6/04-bruchdarstellungen/01-kuerzen-erweitern.qmd', kz)
