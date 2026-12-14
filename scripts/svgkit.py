# Helfer für die "Im Bild"-Skizzen (Winkelbögen, Markierungen, Reiter mit Beispielen).
# Aufruf der Generatoren aus dem Projektordner: PYTHONPATH=scripts python scripts/im_bild_a.py .
import math

BL = '#3b5bdb'; OR = '#e8590c'; GR = '#2b8a3e'; PU = '#ae3ec9'; RD = '#e03131'; TX = '#2b3648'; GY = '#868e96'
LIGHT = '#e7ecfb'


def f(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s


def pt(v, ang, r):
    a = math.radians(ang)
    return (v[0] + r * math.cos(a), v[1] - r * math.sin(a))


def angle_of(v, p):
    return math.degrees(math.atan2(-(p[1] - v[1]), p[0] - v[0])) % 360


def svg(w, h, label, inner, width=None):
    return (f'<svg viewBox="0 0 {w} {h}" width="{round((width or w) * 1.3)}" role="img" aria-label="{label}">'
            f'<g font-family="inherit" font-size="15" fill="{TX}">' + ''.join(inner) + '</g></svg>')


def line(p, q, color=BL, w=2.5, dash=None, cap='round'):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{f(p[0])}" y1="{f(p[1])}" x2="{f(q[0])}" y2="{f(q[1])}" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}"{d}/>'


def poly(pts, stroke=BL, fill='none', w=2.5, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' fill-opacity="{op}"' if op is not None else ''
    return (f'<polygon points="{" ".join(f(x) + "," + f(y) for x, y in pts)}" fill="{fill}"{o} stroke="{stroke}" '
            f'stroke-width="{w}" stroke-linejoin="round"{d}/>')


def text(p, s, size=15, color=TX, anchor='middle', italic=False, bold=False):
    st = ' font-style="italic"' if italic else ''
    b = ' font-weight="600"' if bold else ''
    return f'<text x="{f(p[0])}" y="{f(p[1])}" font-size="{size}" fill="{color}" text-anchor="{anchor}" dominant-baseline="middle"{st}{b}>{s}</text>'


def dot(p, r=3.5, color=TX):
    return f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="{r}" fill="{color}"/>'


def wedge(v, a1, a2, r, color, op=.28, label=None, lr=None, lsize=15, italic=True):
    """Winkel von Richtung a1 gegen den Uhrzeigersinn bis a2 (Grad, mathematisch)."""
    span = (a2 - a1) % 360
    if span == 0:
        span = 360
    out = []
    if span >= 359.9:
        out.append(f'<circle cx="{f(v[0])}" cy="{f(v[1])}" r="{r}" fill="{color}" fill-opacity="{op}" stroke="{color}" stroke-width="2"/>')
    else:
        p1 = pt(v, a1, r); p2 = pt(v, a1 + span, r)
        large = 1 if span > 180 else 0
        out.append(f'<path d="M{f(v[0])} {f(v[1])} L{f(p1[0])} {f(p1[1])} A{r} {r} 0 {large} 0 {f(p2[0])} {f(p2[1])} Z" '
                   f'fill="{color}" fill-opacity="{op}" stroke="none"/>')
        out.append(f'<path d="M{f(p1[0])} {f(p1[1])} A{r} {r} 0 {large} 0 {f(p2[0])} {f(p2[1])}" fill="none" stroke="{color}" stroke-width="2"/>')
    if label:
        out.append(text(pt(v, a1 + span / 2, lr or r * .62), label, lsize, color, italic=italic, bold=True))
    return ''.join(out)


def right(v, a1, s=16, color=OR):
    p1 = pt(v, a1, s); p2 = pt(v, a1 + 90, s); c = pt(p1, a1 + 90, s)
    m = pt(v, a1 + 45, s * .72)
    return (f'<path d="M{f(p1[0])} {f(p1[1])} L{f(c[0])} {f(c[1])} L{f(p2[0])} {f(p2[1])}" fill="none" stroke="{color}" stroke-width="2"/>'
            + dot(m, 2.2, color))


def _dir(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
    return dx / L, dy / L


def ticks(p, q, n=1, color=TX, at=.5):
    ux, uy = _dir(p, q); nx, ny = -uy, ux
    m = (p[0] + (q[0] - p[0]) * at, p[1] + (q[1] - p[1]) * at)
    out = []
    for i in range(n):
        o = (i - (n - 1) / 2) * 5
        c = (m[0] + ux * o, m[1] + uy * o)
        out.append(line((c[0] - nx * 6, c[1] - ny * 6), (c[0] + nx * 6, c[1] + ny * 6), color, 2))
    return ''.join(out)


def chevrons(p, q, n=1, color=TX, at=.3):
    ux, uy = _dir(p, q); nx, ny = -uy, ux
    m = (p[0] + (q[0] - p[0]) * at, p[1] + (q[1] - p[1]) * at)
    out = []
    for i in range(n):
        o = (i - (n - 1) / 2) * 7
        tip = (m[0] + ux * (o + 4), m[1] + uy * (o + 4))
        a = (tip[0] - ux * 7 + nx * 5, tip[1] - uy * 7 + ny * 5)
        b = (tip[0] - ux * 7 - nx * 5, tip[1] - uy * 7 - ny * 5)
        out.append(f'<path d="M{f(a[0])} {f(a[1])} L{f(tip[0])} {f(tip[1])} L{f(b[0])} {f(b[1])}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
    return ''.join(out)


def html(s):
    return '```{=html}\n' + s + '\n```'


def tab(title, examples, md):
    """Ein Reiter: links Beispiele (SVG + Unterschrift) zum Durchblättern, rechts Erklärung.
    examples: SVG-String oder Liste von (svg, unterschrift_markdown)."""
    if isinstance(examples, str):
        examples = [(examples, '')]
    bsp = ''.join(f'\n:::: {{.ib-bsp}}\n{html(s)}\n\n::: {{.bsp-cap}}\n{c.strip()}\n:::\n::::\n' for s, c in examples)
    return (f'### {title}\n\n:::::: {{.bild-erklaerung}}\n\n::::: {{.ib-beispiele}}\n{bsp}\n:::::\n\n'
            f'::: {{.be-text}}\n{md.strip()}\n:::\n::::::\n')


def tabset(*tabs):
    return ':::::::: {.panel-tabset}\n\n' + '\n'.join(tabs) + '\n::::::::\n'


def section(intro, body, heading='## Im Bild'):
    return f'{heading}\n\n{intro.strip()}\n\n{body}\n'


def rot(pts, c, deg):
    a = math.radians(deg); co, si = math.cos(a), math.sin(a)
    return [(c[0] + (x - c[0]) * co + (y - c[1]) * si, c[1] - (x - c[0]) * si + (y - c[1]) * co) for x, y in pts]


def centroid(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def fit(pts, w, h, pad=22):
    """Abbildung, die die Punkte mittig (und bei Bedarf verkleinert) in w x h legt."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    bw, bh = max(xs) - min(xs), max(ys) - min(ys)
    s = min(1, (w - 2 * pad) / bw if bw else 1, (h - 2 * pad) / bh if bh else 1)
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return lambda p: (w / 2 + (p[0] - cx) * s, h / 2 + (p[1] - cy) * s)


def outward(p, q, c, d=14):
    """Punkt neben der Strecke pq, von c weg."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ux, uy = _dir(p, q); nx, ny = -uy, ux
    if (m[0] - c[0]) * nx + (m[1] - c[1]) * ny < 0:
        nx, ny = -nx, -ny
    return (m[0] + nx * d, m[1] + ny * d)


def dez(v, n=1):
    s = f'{v:.{n}f}'.rstrip('0').rstrip('.') if '.' in f'{v:.{n}f}' else f'{v:.{n}f}'
    return s.replace('.', '{,}')


def patch_section(root, rel, block, before='::: {.merke}'):
    import re
    p = f'{root}/{rel}'
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'## Im Bild\n.*?(?=::: \{\.merke\})', '', t, flags=re.S)
    i = t.index(before)
    t = t[:i] + block + '\n' + t[i:]
    t = re.sub(r'\n{3,}', '\n\n', t)
    open(p, 'w', encoding='utf-8', newline='\n').write(t)
    print('ok', rel)


def label_out(p, q, c, s, size=14, gap=10):
    """Beschriftung neben der Strecke pq (von c weg), Textbreite berücksichtigt."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ux, uy = _dir(p, q); nx, ny = -uy, ux
    if (m[0] - c[0]) * nx + (m[1] - c[1]) * ny < 0:
        nx, ny = -nx, -ny
    half_w = len(s) * size * .29; half_h = size * .6
    d = gap + abs(nx) * half_w + abs(ny) * half_h
    return (m[0] + nx * d, m[1] + ny * d)
