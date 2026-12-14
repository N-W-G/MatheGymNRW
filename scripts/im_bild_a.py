# Erzeugt die Abschnitte "## Im Bild" (K5 parallel/senkrecht + Vierecke, K6 Winkel, K7 Winkel an Geraden).
# Ersetzt einen vorhandenen Abschnitt. Aufruf: PYTHONPATH=scripts python scripts/im_bild_a.py .
import math, sys
from svgkit import *

ROOT = sys.argv[1]
G = '°'

# ======================= K6 Winkel =======================
S = (115, 110)


def winkel(a, start=0, lab=None, L=95, r=38, col=OR, w=230, h=220):
    lab = lab if lab is not None else f'{a}{G}'
    if a == 90:
        inner = [line(S, pt(S, start, L)), line(S, pt(S, start + 90, L)), right(S, start, 22, col), dot(S)]
    else:
        lr = r + 20 if a < 45 else (r * .62 if a < 300 else 22)
        inner = [wedge(S, start, start + a, r, col, label=lab, lr=lr, italic=False, lsize=14),
                 line(S, pt(S, start, L)), line(S, pt(S, start + a, L)), dot(S)]
    return svg(w, h, f'Winkel von {a} Grad', inner, 210)


def teile(start, a, name):
    V = (150, 115); L = 100
    p1 = pt(V, start, L); p2 = pt(V, start + a, L)
    return svg(300, 230, 'Teile eines Winkels: Scheitel und zwei Schenkel', [
        wedge(V, start, start + a, 42, OR, label=name, lr=28),
        line(V, p1, BL), line(V, p2, GR), dot(V),
        text(pt(pt(V, start, L + 8), start - 90, 16), '1. Schenkel', 13, BL),
        text(pt(pt(V, start + a, L + 8), start + a + 90, 16), '2. Schenkel', 13, GR),
        text(pt(V, start + a / 2 + 180, 24), 'S', 15, TX, italic=True)], 250)


def gestreckt(start):
    return svg(230, 220, 'Gestreckter Winkel', [wedge(S, start, start + 180, 38, OR, label='180°', lr=22, italic=False, lsize=13),
                                                line(pt(S, start + 180, 95), pt(S, start, 95)), dot(S)], 210)


def voll(parts):
    cols = [OR, BL, OR, BL]
    inner = []
    if parts == 1:
        inner.append(wedge(S, 0, 360, 45, OR, label='360°', lr=24, italic=False, lsize=13))
    else:
        step = 360 / parts
        for k in range(parts):
            inner.append(wedge(S, k * step, (k + 1) * step, 45, cols[k], label=f'{int(step)}°', lr=28, italic=False, lsize=12))
            inner.append(line(S, pt(S, k * step, 95)))
    inner += [line(S, pt(S, 0, 95)), dot(S)]
    return svg(230, 220, 'Vollwinkel', inner, 210)


def messen(a):
    M = (170, 175); R = 140
    sk = [f'<path d="M{f(M[0]-R)} {M[1]} A{R} {R} 0 0 1 {f(M[0]+R)} {M[1]} Z" fill="#f1f5fc" stroke="{GY}" stroke-width="1.5"/>']
    for g in range(0, 181, 5):
        l = 14 if g % 10 == 0 else 7
        sk.append(line(pt(M, g, R), pt(M, g, R - l), GY, 1.2))
        if g % 30 == 0 and 0 < g < 180:
            sk.append(text(pt(M, g, R - 28), str(g), 11, GY))
    sk += [wedge(M, 0, a, 50, OR), text(pt(M, a, R + 22), f'{a}', 14, GR, bold=True),
           line(M, pt(M, 0, R + 15), BL, 3), line(M, pt(M, a, R + 12), GR, 3),
           dot(M, 5, RD), text((M[0], M[1] + 16), 'Nullpunkt auf den Scheitel', 12, RD)]
    return svg(340, 205, f'Winkel von {a} Grad messen', sk, 330)


k6 = section(
    """Ein **Winkel** entsteht, wenn zwei Strahlen von einem gemeinsamen Punkt ausgehen. Wie groß er ist, sagt dir, **wie weit man den einen Schenkel drehen muss**, bis er auf dem anderen liegt – gemessen in Grad ($°$). Eine ganze Drehung sind $360°$. Klick dich durch die Reiter, mit **‹ ›** siehst du jeweils weitere Beispiele:""",
    tabset(
        tab('Teile eines Winkels', [
            (teile(0, 40, 'α'), 'Scheitel $S$, zwei Schenkel, dazwischen der Winkel $\\alpha$.'),
            (teile(110, 55, 'β'), 'Derselbe Aufbau, nur gedreht – dieser Winkel heißt $\\beta$.'),
            (teile(200, 75, 'γ'), 'Auch so herum: Scheitel, 1. und 2. Schenkel, Winkel $\\gamma$.')], """
- Der **Scheitel** $S$ ist der Punkt, an dem beide Strahlen beginnen.
- Die beiden Strahlen heißen **Schenkel**.
- Den Winkel markiert man mit einem **Bogen** und benennt ihn mit griechischen Buchstaben: $\\alpha$ (alpha), $\\beta$ (beta), $\\gamma$ (gamma), $\\delta$ (delta).
- Wie **lang** die Schenkel gezeichnet sind, ist egal – nur die **Öffnung** zählt.
"""),
        tab('spitz', [
            (winkel(35), '$35°$ – kleiner als $90°$: **spitz**.'),
            (winkel(70, 40), '$70°$ – gedreht, aber immer noch kleiner als $90°$: **spitz**.'),
            (winkel(15, 160), '$15°$ – ein sehr spitzer Winkel.')], """
**Spitzer Winkel:** zwischen $0°$ und $90°$.

**So erkennst du ihn:** Er ist enger als die Ecke eines Blatts Papier. Leg eine Papierecke hinein – sie passt **nicht** hinein.
"""),
        tab('recht', [
            (winkel(90), 'Genau $90°$ – eine Vierteldrehung.'),
            (winkel(90, 30), 'Gedreht – aber immer noch genau $90°$.'),
            (winkel(90, 135), 'Auch so herum zeigt das Quadrat mit Punkt: **rechter Winkel**.')], """
**Rechter Winkel:** genau $90°$.

**So erkennst du ihn:** Er passt genau in die Ecke eines Blatts Papier. Statt eines Bogens zeichnet man ein **kleines Quadrat mit Punkt**.

Die Schenkel stehen **senkrecht** aufeinander.
"""),
        tab('stumpf', [
            (winkel(130), '$130°$: größer als $90°$, kleiner als $180°$ – **stumpf**.'),
            (winkel(100, 60), '$100°$: nur knapp über $90°$ – aber schon **stumpf**.'),
            (winkel(165, 190), '$165°$: fast eine gerade Linie, aber noch **stumpf**.')], """
**Stumpfer Winkel:** zwischen $90°$ und $180°$.

**So erkennst du ihn:** Er ist weiter offen als eine Papierecke, aber die Schenkel bilden noch **keine gerade Linie**.
"""),
        tab('gestreckt', [
            (gestreckt(0), '$180°$: beide Schenkel liegen auf einer Linie.'),
            (gestreckt(30), 'Schräg – trotzdem eine gerade Linie, also $180°$.'),
            (gestreckt(90), 'Senkrecht: ebenfalls ein gestreckter Winkel.')], """
**Gestreckter Winkel:** genau $180°$ – eine halbe Drehung.

**So erkennst du ihn:** Beide Schenkel liegen auf **einer geraden Linie**, der Scheitel ist irgendwo dazwischen.

Zwei rechte Winkel ergeben zusammen einen gestreckten Winkel.
"""),
        tab('überstumpf', [
            (winkel(250), '$250°$: Innen sind es $110°$, also $360° - 110° = 250°$.'),
            (winkel(200, 30), '$200°$: nur knapp über $180°$ – der Bogen geht außen herum.'),
            (winkel(300, 90), '$300°$: Innen sind es $60°$, also $360° - 60° = 300°$.')], """
**Überstumpfer Winkel:** zwischen $180°$ und $360°$.

**So erkennst du ihn:** Der Bogen geht „**außen herum**“ – mehr als eine halbe Drehung.

**Messtrick:** Miss den kleinen Winkel innen und rechne $360°$ minus dieses Ergebnis.
"""),
        tab('Vollwinkel', [
            (voll(1), 'Eine ganze Drehung: $360°$.'),
            (voll(4), 'Vier rechte Winkel: $4 \\cdot 90° = 360°$.'),
            (voll(2), 'Zwei gestreckte Winkel: $2 \\cdot 180° = 360°$.')], """
**Vollwinkel:** genau $360°$ – eine ganze Drehung.

Der Schenkel dreht sich einmal komplett herum und landet wieder auf sich selbst.
"""),
        tab('Messen', [
            (messen(50), 'Der zweite Schenkel zeigt auf $50$: Der Winkel ist $50°$ groß.'),
            (messen(120), 'Hier zeigt er auf $120$ – der Winkel sieht stumpf aus, die Zahl passt.'),
            (messen(35), 'Abgelesen $35$: ein spitzer Winkel von $35°$.')], """
**So misst du mit dem Geodreieck:**

1. Lege den **Nullpunkt** (Mitte der langen Kante) genau auf den **Scheitel**.
2. Lege die lange Kante (die **Null-Linie**) auf einen Schenkel.
3. Lies am anderen Schenkel ab – auf der Skala, die bei deinem ersten Schenkel mit **0** beginnt.

**Kontrolle:** Sieht der Winkel spitz aus, muss die Zahl kleiner als $90$ sein!
"""),
    ))
patch_section(ROOT, 'klasse-6/06-winkel-symmetrie/01-winkel.qmd', k6)

# ======================= K7 Winkel an Geraden =======================
Z = (150, 110)


def kreuz(A, scheitel=False):
    lr = lambda a: 28 if a >= 45 else 56
    m = [wedge(Z, 0, A, 40, OR, label='α', lr=lr(A))]
    if scheitel:
        m += [wedge(Z, 180, 180 + A, 40, OR, label='α′', lr=lr(A)),
              wedge(Z, A, 180, 30, GR, op=.15), wedge(Z, 180 + A, 360, 30, GR, op=.15)]
    else:
        m += [wedge(Z, A, 180, 34, GR, label='β', lr=22)]
    m += [line(pt(Z, 180, 130), pt(Z, 0, 130)), line(pt(Z, A + 180, 115), pt(Z, A, 115)), dot(Z)]
    return svg(300, 220, 'Zwei sich schneidende Geraden', m, 290)


G1, G2 = 70, 170


def par_fig(T, marks_fn, foot):
    P1 = (215, G1); P2 = (215 - (G2 - G1) / math.tan(math.radians(T)), G2)
    marks = marks_fn(P1, P2)
    inner = list(marks) + [
        line((20, G1), (390, G1)), line((20, G2), (390, G2)),
        line(pt(P1, T, 55), pt(P2, T + 180, 55), PU),
        chevrons((20, G1), (390, G1), 1, BL, .06), chevrons((20, G2), (390, G2), 1, BL, .06),
        text((402, G1), 'g', 16, BL, italic=True), text((402, G2), 'h', 16, BL, italic=True),
        text(pt(P1, T, 66), 't', 16, PU, italic=True), dot(P1), dot(P2), text((210, 240), foot, 14)]
    return svg(420, 250, 'Zwei parallele Geraden g und h, geschnitten von t', inner, 400)


def hl(P1, P2, right1, right2):
    a = (P1[0] + (70 if right1 else -70), P1[1]); b = (P2[0] + (70 if right2 else -70), P2[1])
    return f'<path d="M{f(a[0])} {f(a[1])} L{f(P1[0])} {f(P1[1])} L{f(P2[0])} {f(P2[1])} L{f(b[0])} {f(b[1])}" fill="none" stroke="{OR}" stroke-width="7" stroke-opacity=".25" stroke-linejoin="round"/>'


def quad(T, q):
    """Winkelbereich des Quadranten q an einem Schnittpunkt: 0 rechts oben, 1 links oben, 2 links unten, 3 rechts unten."""
    return [(0, T), (T, 180), (180, 180 + T), (180 + T, 360)][q]


def stufen(T, q):
    a1, a2 = quad(T, q)
    return par_fig(T, lambda P1, P2: [wedge(P1, a1, a2, 34, OR, label='α', lr=20), wedge(P2, a1, a2, 34, OR, label='α′', lr=20),
                                      hl(P1, P2, q in (0, 3), q in (0, 3))], 'Stufenwinkel: α = α′  (F-Figur)'), a2 - a1


def wechsel(T, q1, q2):
    a1, a2 = quad(T, q1); b1, b2 = quad(T, q2)
    return par_fig(T, lambda P1, P2: [wedge(P1, a1, a2, 34, OR, label='α', lr=20), wedge(P2, b1, b2, 34, OR, label='α′', lr=20),
                                      hl(P1, P2, q1 in (0, 3), q2 in (0, 3))], 'Wechselwinkel: α = α′  (Z-Figur)'), a2 - a1


def acht(T):
    def m(P1, P2):
        out = []
        for P, s in ((P1, ''), (P2, '′')):
            out += [wedge(P, 0, T, 26, OR, label='1' + s, lr=38, italic=False, lsize=13),
                    wedge(P, T, 180, 22, GR, label='2' + s, lr=36, italic=False, lsize=13),
                    wedge(P, 180, 180 + T, 26, OR, label='3' + s, lr=38, italic=False, lsize=13),
                    wedge(P, 180 + T, 360, 22, GR, label='4' + s, lr=36, italic=False, lsize=13)]
        return out
    return par_fig(T, m, 'gleiche Farbe = gleich groß')


def dreieck_summe(al, be):
    base = 240
    h = base * math.tan(math.radians(al)) * math.tan(math.radians(be)) / (math.tan(math.radians(al)) + math.tan(math.radians(be)))
    A = (60, h + 45); B = (60 + base, h + 45); C = (60 + h / math.tan(math.radians(al)), 45)
    cA = angle_of(C, A); cB = angle_of(C, B)
    inner = [poly([A, B, C], BL, LIGHT, op=.5),
             wedge(A, 0, angle_of(A, C), 34, OR, label='α', lr=21), wedge(B, angle_of(B, C), 180, 34, GR, label='β', lr=21),
             wedge(C, cA, cB, 28, PU, label='γ', lr=18),
             line((15, C[1]), (345, C[1]), GY, 2, '6 5'),
             wedge(C, 180, cA, 40, OR, label='α', lr=54), wedge(C, cB, 360, 40, GR, label='β', lr=54),
             text((340, C[1] - 12), 'p', 15, GY, italic=True)]
    return svg(360, h + 75, 'Dreieck mit Parallele zur Grundseite durch C', inner, 350)


def nb(A):
    return f'$\\alpha = {A}°$, also $\\beta = 180° - {A}° = {180 - A}°$.'


def sw(A):
    return f'$\\alpha = {A}°$, also auch $\\alpha\' = {A}°$. Die beiden grünen Winkel sind je $180° - {A}° = {180 - A}°$.'


st = [stufen(62, 0), stufen(45, 2), stufen(115, 1)]
we = [wechsel(62, 3, 1), wechsel(45, 2, 0), wechsel(118, 3, 1)]
k7 = section(
    """Schneiden sich Geraden, entstehen an jedem Schnittpunkt **vier Winkel**. Viele davon sind gleich groß – und das kannst du ausnutzen: Kennst du **einen** Winkel, kennst du oft **alle**. Die Reiter zeigen, welche Winkel zusammengehören und woran du sie erkennst; mit **‹ ›** blätterst du durch Beispiele mit Zahlen.""",
    tabset(
        tab('Nebenwinkel', [(kreuz(55), nb(55)), (kreuz(30), nb(30)), (kreuz(75), nb(75))], """
**Nebenwinkel** liegen **direkt nebeneinander** an einem Schnittpunkt und teilen sich einen Schenkel.

**Erkennungszeichen:** Zusammen bilden sie eine **gerade Linie** – also einen gestreckten Winkel.

$$\\alpha + \\beta = 180°$$
"""),
        tab('Scheitelwinkel', [(kreuz(55, True), sw(55)), (kreuz(30, True), sw(30)), (kreuz(75, True), sw(75))], """
**Scheitelwinkel** liegen sich am Schnittpunkt **genau gegenüber** – sie berühren sich nur mit der Spitze.

**Erkennungszeichen:** Denk an ein **X**: oben und unten bzw. links und rechts.

$$\\alpha = \\alpha'$$

**Warum?** Beide sind Nebenwinkel desselben grünen Winkels.
"""),
        tab('Stufenwinkel', [
            (st[0][0], f'Beide **rechts oberhalb** ihres Schnittpunkts: $\\alpha = {st[0][1]}°$, also $\\alpha\' = {st[0][1]}°$.'),
            (st[1][0], f'Beide **links unterhalb**: $\\alpha = {st[1][1]}°$, also $\\alpha\' = {st[1][1]}°$.'),
            (st[2][0], f'Hier ist $t$ andersherum geneigt. Beide **links oberhalb**: $\\alpha = \\alpha\' = {st[2][1]}°$.')], """
Zwei **parallele** Geraden $g \\parallel h$ werden von einer dritten Geraden $t$ geschnitten.

**Stufenwinkel** liegen an den beiden Schnittpunkten **an der gleichen Stelle** – z. B. beide „rechts oberhalb“.

**Erkennungszeichen:** Die Schenkel bilden ein **F** (auch gespiegelt oder auf dem Kopf). Man kann den einen Winkel entlang von $t$ auf den anderen **schieben**.

$$\\alpha = \\alpha' \\quad (\\text{nur wenn } g \\parallel h)$$
"""),
        tab('Wechselwinkel', [
            (we[0][0], f'$\\alpha$ rechts **unter** $g$, $\\alpha\'$ links **über** $h$ – beide zwischen den Parallelen: je ${we[0][1]}°$.'),
            (we[1][0], f'$\\alpha$ links unter $g$, $\\alpha\'$ rechts über $h$: je ${we[1][1]}°$.'),
            (we[2][0], f'Andere Neigung, gleiche Regel: $\\alpha = \\alpha\' = {we[2][1]}°$.')], """
**Wechselwinkel** liegen **zwischen** den Parallelen, aber auf **verschiedenen Seiten** von $t$ – sie „wechseln“ die Seite.

**Erkennungszeichen:** Die Schenkel bilden ein **Z** (oder ein gespiegeltes Z).

$$\\alpha = \\alpha' \\quad (\\text{nur wenn } g \\parallel h)$$

**Warum?** $\\alpha'$ ist Stufenwinkel zum Scheitelwinkel von $\\alpha$.
"""),
        tab('Alle acht Winkel', [
            (acht(62), 'Winkel $1 = 62°$: Alle orangen sind $62°$, alle grünen $180° - 62° = 118°$.'),
            (acht(45), 'Winkel $1 = 45°$: orange je $45°$, grün je $135°$.'),
            (acht(120), 'Winkel $1 = 120°$: Jetzt sind die **orangen** die stumpfen (je $120°$), die grünen je $60°$.')], """
An zwei geschnittenen Parallelen gibt es **acht Winkel** – aber nur **zwei verschiedene Größen**:

- alle **orangen** Winkel sind gleich groß,
- alle **grünen** Winkel sind gleich groß,
- orange + grün $= 180°$.
"""),
        tab('Winkelsumme im Dreieck', [
            (dreieck_summe(50, 70), '$\\alpha = 50°$, $\\beta = 70°$, $\\gamma = 60°$: $\\;50° + 70° + 60° = 180°$.'),
            (dreieck_summe(30, 60), 'Rechtwinklig: $30° + 60° + 90° = 180°$.'),
            (dreieck_summe(35, 40), 'Stumpfwinklig: $35° + 40° + 105° = 180°$.')], """
**Warum ergeben die Winkel im Dreieck immer $180°$?**

Zeichne durch $C$ eine Parallele $p$ zur Grundseite.

- Links an $C$ taucht $\\alpha$ wieder auf (Wechselwinkel, Z-Figur).
- Rechts an $C$ taucht $\\beta$ wieder auf (Wechselwinkel).
- $\\alpha$, $\\gamma$ und $\\beta$ liegen an $C$ zusammen auf der **geraden Linie** $p$.

$$\\alpha + \\beta + \\gamma = 180°$$
"""),
    ))
patch_section(ROOT, 'klasse-7/03-winkel-dreiecke/01-winkelsumme.qmd', k7)

# ======================= K5 parallel / senkrecht =======================
X = (165, 105)


def senkrecht(ang):
    return svg(330, 215, 'Zwei senkrechte Geraden', [
        line(pt(X, ang + 180, 145), pt(X, ang, 145)), line(pt(X, ang + 90, 80), pt(X, ang - 90, 80), GR), right(X, ang, 18, OR), dot(X),
        text(pt(X, ang, 157), 'g', 16, BL, italic=True), text(pt(X, ang + 90, 92), 'h', 16, GR, italic=True)], 310)


def parallel(ang, d):
    n = ang + 90
    c1 = pt(X, n, d / 2); c2 = pt(X, n, -d / 2)
    L = 140 * abs(math.cos(math.radians(ang))) + 80 * abs(math.sin(math.radians(ang)))
    inner = [line(pt(c1, ang + 180, L), pt(c1, ang, L)), line(pt(c2, ang + 180, L), pt(c2, ang, L), GR),
             chevrons(pt(c1, ang + 180, L), pt(c1, ang, L), 1, BL, .12), chevrons(pt(c2, ang + 180, L), pt(c2, ang, L), 1, GR, .12),
             text(pt(pt(c1, ang, L), n, 12), 'g', 16, BL, italic=True), text(pt(pt(c2, ang, L), n, -12), 'h', 16, GR, italic=True)]
    for s in (-0.5 * L, 0.04 * L, 0.57 * L):
        a = pt(c1, ang, s); b = pt(c2, ang, s)
        inner += [line(a, b, OR, 2, '5 4'), right(b, ang, 9, OR)]
    return svg(330, 215, 'Zwei parallele Geraden mit gleichem Abstand', inner, 310)


def abstand(ang, dcm, s1, s2):
    Fp = (165, 150) if ang == 0 else (175, 120)
    u = 30
    P = pt(Fp, ang + 90, dcm * u)
    q1 = pt(Fp, ang, s1); q2 = pt(Fp, ang, s2)
    inner = [line(pt(Fp, ang + 180, 160), pt(Fp, ang, 160)), line(P, q1, GY, 2, '6 5'), line(P, q2, GY, 2, '6 5'),
             line(P, Fp, GR, 3.5), right(Fp, ang, 13, OR), dot(P), text(pt(P, ang + 90, 14), 'P', 16, TX, italic=True),
             text(pt(Fp, ang, 172), 'g', 16, BL, italic=True),
             text(pt(pt(P, ang + 270, dcm * u / 2), ang, 30), f'{dez(dcm)} cm'.replace('{,}', ','), 13, GR)]
    return svg(345, 230, 'Abstand eines Punktes von einer Geraden', inner, 320)


ps = section(
    """In deinem Heft, an Fenstern, auf Straßenkarten: Überall gibt es Linien, die sich **im rechten Winkel kreuzen** oder **nie treffen**. Für beides gibt es eigene Namen und Zeichen.""",
    tabset(
        tab('senkrecht', [(senkrecht(18), '$g$ und $h$ bilden einen rechten Winkel: $g \\perp h$.'),
                          (senkrecht(0), 'Waagerecht und senkrecht – das bekannteste Beispiel.'),
                          (senkrecht(-35), 'Auch schräg im Heft: Das Quadrat mit Punkt zeigt $g \\perp h$.')], """
Zwei Geraden sind **senkrecht** zueinander, wenn sie sich im **rechten Winkel** ($90°$) schneiden.

**Erkennungszeichen:** Das kleine Quadrat mit Punkt. Eine Papierecke passt genau hinein.

**Zeichen:** $g \\perp h$ („$g$ senkrecht zu $h$“). Andere Wörter dafür: **orthogonal**, **lotrecht**.
"""),
        tab('parallel', [(parallel(0, 90), 'Waagerechte Parallelen – wie die Linien im Heft.'),
                         (parallel(20, 60), 'Schräg und enger beieinander – trotzdem überall gleicher Abstand.'),
                         (parallel(90, 110), 'Senkrechte Parallelen – wie die Kanten einer Tür.')], """
Zwei Geraden sind **parallel**, wenn sie **überall denselben Abstand** haben – sie schneiden sich nie, egal wie weit man sie verlängert.

**Erkennungszeichen:** Gleiche Pfeilspitzen auf beiden Geraden. Jede Senkrechte von $g$ trifft $h$ ebenfalls senkrecht.

**Zeichen:** $g \\parallel h$.
"""),
        tab('Abstand', [(abstand(0, 3, -130, 120), 'Der Abstand von $P$ zu $g$ beträgt $3\\,\\text{cm}$ – senkrecht gemessen.'),
                        (abstand(20, 2, -120, 110), 'Auch bei schräger Geraden: immer **senkrecht** zu $g$ messen ($2\\,\\text{cm}$).'),
                        (abstand(0, 1.5, -60, 140), 'Liegt $P$ nicht in der Mitte, ändert das nichts: $1{,}5\\,\\text{cm}$.')], """
Der **Abstand** des Punktes $P$ von der Geraden $g$ ist die **kürzeste** Verbindung – und die ist immer **senkrecht** zu $g$.

Alle schrägen Wege (grau) sind länger.

**So misst du:** Geodreieck mit der Mittellinie auf $g$ legen, bis zur Kante an $P$ schieben, Länge ablesen.
"""),
    ))
patch_section(ROOT, 'klasse-5/05-geometrie-grundbegriffe/02-parallel-senkrecht.qmd', ps)

# ======================= K5 Vierecke =======================


def viereck(pts, tk=(), ch=(), rt=(), diag=False, deg=0, label='Viereck'):
    pts = rot(pts, centroid(pts), deg)
    tr = fit(pts, 220, 175)
    pts = [tr(p) for p in pts]
    inner = [poly(pts, BL, LIGHT)]
    if diag:
        inner += [line(pts[0], pts[2], GY, 1.5, '5 4'), line(pts[1], pts[3], GY, 1.5, '5 4')]
        # Schnittpunkt der Diagonalen
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pts[0], pts[2], pts[1], pts[3]
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        t_ = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        Xd = (x1 + t_ * (x2 - x1), y1 + t_ * (y2 - y1))
        angs = [angle_of(Xd, p) for p in pts]
        a1 = next(a for a in angs if any(abs((b - a) % 360 - 90) < 1 for b in angs))
        inner.append(right(Xd, a1, 10, PU))
    for (i, n) in tk:
        inner.append(ticks(pts[i], pts[(i + 1) % 4], n, OR))
    for (i, n, rev) in ch:
        p, q = pts[i], pts[(i + 1) % 4]
        inner.append(chevrons(q, p, n, GR, .75) if rev else chevrons(p, q, n, GR, .25))
    for i in rt:
        v = pts[i]; inner.append(right(v, angle_of(v, pts[(i + 1) % 4]), 13, PU))
    return svg(220, 175, label, inner, 210)


def rect(w, h):
    return [(0, h), (w, h), (w, 0), (0, 0)]


ALL4 = [(0, 1), (1, 1), (2, 1), (3, 1)]
OPP = [(0, 1), (2, 1), (1, 2), (3, 2)]
PAR2 = [(0, 1, False), (2, 1, True), (1, 2, False), (3, 2, True)]


def raute(e, fd, deg=0):
    return viereck([(0, fd), (e, 2 * fd), (2 * e, fd), (e, 0)], ALL4, PAR2, diag=True, deg=deg, label='Raute')


def para(g, s, h, deg=0):
    return viereck([(0, h), (g, h), (g + s, 0), (s, 0)], OPP, PAR2, deg=deg, label='Parallelogramm')


def drachen(w, top, bottom, deg=0):
    return viereck([(w, 0), (0, top), (w, top + bottom), (2 * w, top)], [(0, 1), (3, 1), (1, 2), (2, 2)], diag=True, deg=deg, label='Drachenviereck')


boxes = {'Viereck': (270, 25), 'Trapez': (150, 85), 'Drachen': (390, 85), 'Parallelogramm': (150, 145),
         'Rechteck': (90, 210), 'Raute': (300, 210), 'Quadrat': (195, 270)}
edges = [('Viereck', 'Trapez'), ('Viereck', 'Drachen'), ('Trapez', 'Parallelogramm'), ('Parallelogramm', 'Rechteck'),
         ('Parallelogramm', 'Raute'), ('Drachen', 'Raute'), ('Rechteck', 'Quadrat'), ('Raute', 'Quadrat')]
hi = [line(boxes[a], boxes[b], GY, 2) for a, b in edges]
for n, (x, y) in boxes.items():
    w = 132 if n == 'Parallelogramm' else 100
    hi += [f'<rect x="{x - w / 2}" y="{y - 15}" width="{w}" height="30" rx="8" fill="#fff" stroke="{BL}" stroke-width="2"/>', text((x, y + 1), n, 14)]
haus = svg(470, 295, 'Haus der Vierecke', hi, 440)

vk = section(
    """Jedes Viereck hat vier Ecken und vier Seiten – aber manche haben **besondere Eigenschaften**. In den Bildern bedeuten: **gleiche Striche** = gleich lange Seiten, **gleiche Pfeile** = parallele Seiten, **Quadrat mit Punkt** = rechter Winkel. Mit **‹ ›** siehst du jede Form auch gedreht und in anderen Maßen – erkennst du sie trotzdem?""",
    tabset(
        tab('Quadrat', [
            (viereck(rect(110, 110), ALL4, rt=[0, 1, 2, 3], label='Quadrat'), 'Das klassische Quadrat.'),
            (viereck(rect(95, 95), ALL4, rt=[0, 1, 2, 3], deg=25, label='Quadrat'), 'Gedreht – alle Seiten gleich, alle Winkel $90°$: immer noch ein Quadrat.'),
            (viereck(rect(85, 85), ALL4, rt=[0, 1, 2, 3], deg=45, label='Quadrat'), 'Auf der Spitze sieht es aus wie eine Raute – wegen der rechten Winkel ist es aber ein **Quadrat**.')], """
- **alle 4 Seiten** gleich lang
- **alle 4 Winkel** rechte Winkel
- gegenüberliegende Seiten parallel
- die Diagonalen sind gleich lang und stehen senkrecht aufeinander
"""),
        tab('Rechteck', [
            (viereck(rect(170, 85), OPP, rt=[0, 1, 2, 3], label='Rechteck'), 'Ein langes, flaches Rechteck.'),
            (viereck(rect(70, 130), OPP, rt=[0, 1, 2, 3], label='Rechteck'), 'Hochkant – wie eine Tür.'),
            (viereck(rect(130, 70), OPP, rt=[0, 1, 2, 3], deg=-20, label='Rechteck'), 'Schräg gelegt: Die rechten Winkel bleiben, also Rechteck.')], """
- **4 rechte Winkel**
- **gegenüberliegende** Seiten gleich lang (lang–lang, kurz–kurz)
- gegenüberliegende Seiten parallel

**Unterschied zum Quadrat:** Die Seiten müssen nicht alle gleich lang sein.
"""),
        tab('Raute', [
            (raute(90, 60), 'Breit liegende Raute.'),
            (raute(55, 80), 'Hochkant – wie ein Karo beim Kartenspiel.'),
            (raute(80, 40, 25), 'Schmal und gedreht – alle vier Seiten gleich lang.')], """
- **alle 4 Seiten** gleich lang
- gegenüberliegende Seiten parallel
- die Diagonalen stehen **senkrecht** aufeinander
- aber: **keine** rechten Winkel nötig
"""),
        tab('Parallelogramm', [
            (para(130, 50, 95), 'Nach rechts geneigt.'),
            (para(110, -45, 80), 'Nach links geneigt – auch ein Parallelogramm.'),
            (para(120, 35, 70, 30), 'Gedreht: Gegenüberliegende Seiten bleiben parallel und gleich lang.')], """
- **zwei Paare** paralleler Seiten
- gegenüberliegende Seiten gleich lang
- gegenüberliegende Winkel gleich groß

Wie ein Rechteck, das man zur Seite **geschoben** hat.
"""),
        tab('Trapez', [
            (viereck([(0, 90), (190, 90), (135, 0), (50, 0)], ch=[(0, 1, False), (2, 1, True)], label='Trapez'), 'Oben und unten parallel.'),
            (viereck([(0, 90), (170, 90), (90, 0), (0, 0)], ch=[(0, 1, False), (2, 1, True)], rt=[0, 3], label='Trapez'), 'Ein **rechtwinkliges** Trapez.'),
            (viereck([(0, 90), (180, 90), (120, 0), (40, 0)], ch=[(0, 1, False), (2, 1, True)], deg=90, label='Trapez'), 'Gekippt: Die parallelen Seiten liegen jetzt links und rechts.')], """
- (mindestens) **ein Paar** paralleler Seiten – die beiden Pfeil-Seiten
- die anderen beiden Seiten dürfen schräg und verschieden lang sein
"""),
        tab('Drachen', [
            (drachen(65, 55, 90), 'Der klassische Drachen.'),
            (drachen(80, 50, 70), 'Breiter und kürzer.'),
            (drachen(55, 45, 95, 90), 'Liegend: Die Symmetrieachse ist jetzt waagerecht.')], """
- **zwei Paare benachbarter** Seiten gleich lang (gleiche Striche)
- die Diagonalen stehen **senkrecht** aufeinander
- eine Diagonale ist **Symmetrieachse**
"""),
        tab('Haus der Vierecke', haus, """
Das **Haus der Vierecke** zeigt, wie die Vierecke zusammenhängen. Jedes Viereck hat alle Eigenschaften der Vierecke **darüber**, mit denen es verbunden ist.

- Ein **Quadrat** ist ein besonderes Rechteck **und** eine besondere Raute.
- Ein **Rechteck** ist ein besonderes Parallelogramm.
- Eine **Raute** ist ein besonderes Parallelogramm **und** ein besonderer Drachen.

Umgekehrt gilt das nicht: Nicht jedes Rechteck ist ein Quadrat!
"""),
    ))
patch_section(ROOT, 'klasse-5/05-geometrie-grundbegriffe/04-vierecke.qmd', vk)
