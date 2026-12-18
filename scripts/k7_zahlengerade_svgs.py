# Zahlengeraden für klasse-7/04-rationale-zahlen (Ordnen, Betrag, Sprünge beim Addieren/Subtrahieren).
# Aufruf aus dem Projektordner: PYTHONPATH=scripts python scripts/k7_zahlengerade_svgs.py .
# Schreibt klasse-7/04-rationale-zahlen/_svg/<name>.html (Einbinden: {{< include _svg/<name>.html >}}).
import os, sys
from svgkit import BL, OR, GR, RD, TX, GY, f

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(ROOT, 'klasse-7', '04-rationale-zahlen', '_svg')
os.makedirs(OUT, exist_ok=True)
MINUS = '−'
W, X0, DX, Y = 520, 30, 46, 80   # Breite, x von -5, Pixel je 1, Höhe der Achse


def X(v):
    return X0 + (v + 5) * DX


def num(v):
    s = ('%g' % abs(v)).replace('.', ',')
    return (MINUS if v < 0 else '') + s


def achse(halbe=False):
    o = [f'<line x1="10" y1="{Y}" x2="{W - 8}" y2="{Y}" stroke="{TX}" stroke-width="1.5"/>',
         f'<polygon points="{W - 4},{Y} {W - 14},{Y - 5} {W - 14},{Y + 5}" fill="{TX}"/>']
    for v in range(-5, 6):
        big = 'font-weight="700"' if v == 0 else ''
        o.append(f'<line x1="{f(X(v))}" y1="{Y - 6}" x2="{f(X(v))}" y2="{Y + 6}" stroke="{TX}" stroke-width="{2 if v == 0 else 1}"/>')
        o.append(f'<text x="{f(X(v))}" y="{Y + 24}" text-anchor="middle" font-size="13" {big}>{num(v)}</text>')
        if halbe and v < 5:
            o.append(f'<line x1="{f(X(v + .5))}" y1="{Y - 3}" x2="{f(X(v + .5))}" y2="{Y + 3}" stroke="{TX}" stroke-width="1"/>')
    return o


def punkt(v, name, color):
    return [f'<circle cx="{f(X(v))}" cy="{Y}" r="5.5" fill="{color}"/>',
            f'<text x="{f(X(v))}" y="{Y - 14}" text-anchor="middle" font-size="16" font-weight="700" fill="{color}">{name}</text>']


def bogen(a, b, label, color, h=46):
    y = Y - 8
    xa, xb = X(a), X(b)
    mid = (xa + xb) / 2
    s = 1 if b > a else -1
    return [f'<path d="M{f(xa)},{y} Q{f(mid)},{y - h * 1.6} {f(xb - s * 3)},{y - 2}" fill="none" stroke="{color}" stroke-width="2.2"/>',
            f'<polygon points="{f(xb)},{y} {f(xb - s * 10)},{y - 8} {f(xb - s * 4)},{y - 11}" fill="{color}"/>',
            f'<text x="{f(mid)}" y="{f(y - h * .8 - 8)}" text-anchor="middle" font-size="15" font-weight="700" fill="{color}">{label}</text>']


def save(name, label, inner, h=110):
    s = (f'<svg viewBox="0 0 {W} {h}" width="{round(W * 1.1)}" style="max-width:100%;height:auto" role="img" aria-label="{label}">'
         f'<g font-family="inherit" font-size="15" fill="{TX}">' + ''.join(inner) + '</g></svg>')
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('```{=html}\n<div class="skizze" style="text-align:center;margin:.6em 0">' + s + '</div>\n```\n')


# Ordnen: je weiter rechts, desto größer
save('ordnen', 'Zahlengerade von minus 5 bis 5 mit den Punkten minus 3, minus 1 und 2',
     achse() + punkt(-3, MINUS + '3', RD) + punkt(-1, MINUS + '1', RD) + punkt(2, '2', RD) +
     [f'<text x="14" y="20" font-size="13" fill="{GY}">← kleiner</text>',
      f'<text x="{W - 14}" y="20" font-size="13" fill="{GY}" text-anchor="end">größer →</text>'], h=100)

# Betrag: Abstand zur 0
save('betrag', 'Zahlengerade: minus 4 und 4 haben beide den Abstand 4 zur Null',
     achse() + punkt(-4, MINUS + '4', BL) + punkt(4, '4', BL) +
     [f'<line x1="{f(X(-4))}" y1="{Y - 40}" x2="{f(X(4))}" y2="{Y - 40}" stroke="{OR}" stroke-width="2"/>',
      f'<text x="{f(X(-2))}" y="{Y - 46}" text-anchor="middle" font-size="14" fill="{OR}">Abstand 4</text>',
      f'<text x="{f(X(2))}" y="{Y - 46}" text-anchor="middle" font-size="14" fill="{OR}">Abstand 4</text>'], h=100)

# Ablesen: Punkte A bis D
save('ablesen', 'Zahlengerade von minus 5 bis 5 mit den Punkten A, B, C und D',
     achse(halbe=True) + punkt(-3.5, 'A', RD) + punkt(-1, 'B', GR) + punkt(0.5, 'C', BL) + punkt(3.5, 'D', OR), h=100)

# Sprung nach rechts: -3 + 5 = 2
save('sprung-plus', 'Zahlengerade: Sprung von minus 3 um 5 nach rechts auf 2',
     achse() + [f'<circle cx="{f(X(-3))}" cy="{Y}" r="5.5" fill="{RD}"/>', f'<circle cx="{f(X(2))}" cy="{Y}" r="5.5" fill="{GR}"/>'] +
     bogen(-3, 2, '+ 5', BL), h=110)

# Sprung nach links: 2 - 5 = -3
save('sprung-minus', 'Zahlengerade: Sprung von 2 um 5 nach links auf minus 3',
     achse() + [f'<circle cx="{f(X(2))}" cy="{Y}" r="5.5" fill="{RD}"/>', f'<circle cx="{f(X(-3))}" cy="{Y}" r="5.5" fill="{GR}"/>'] +
     bogen(2, -3, MINUS + ' 5', OR), h=110)

# Brüche ordnen: Zahlengerade von -2 bis 2 mit Vierteln, Punkte -5/6 und -3/4 (als A, B)
BX0, BDX = 60, 100


def BXv(v):
    return BX0 + (v + 2) * BDX


def brueche_achse():
    o = [f'<line x1="14" y1="{Y}" x2="{W - 8}" y2="{Y}" stroke="{TX}" stroke-width="1.5"/>',
         f'<polygon points="{W - 4},{Y} {W - 14},{Y - 5} {W - 14},{Y + 5}" fill="{TX}"/>']
    for q in range(-8, 9):
        v = q / 4
        ganz = q % 4 == 0
        h = 6 if ganz else 4
        o.append(f'<line x1="{f(BXv(v))}" y1="{Y - h}" x2="{f(BXv(v))}" y2="{Y + h}" stroke="{TX}" stroke-width="{2 if q == 0 else 1}"/>')
        if ganz:
            o.append(f'<text x="{f(BXv(v))}" y="{Y + 24}" text-anchor="middle" font-size="13" {"font-weight=\"700\"" if q == 0 else ""}>{num(v)}</text>')
    return o


def bpunkt(v, name, color):
    return [f'<circle cx="{f(BXv(v))}" cy="{Y}" r="5.5" fill="{color}"/>',
            f'<text x="{f(BXv(v))}" y="{Y - 14}" text-anchor="middle" font-size="15" font-weight="700" fill="{color}">{name}</text>']


save('brueche', 'Zahlengerade von minus 2 bis 2 mit Vierteln: minus drei Viertel liegt rechts von minus fünf Sechsteln',
     brueche_achse() + bpunkt(-5 / 6, MINUS + '5/6', RD) + bpunkt(-0.75, MINUS + '3/4', BL) +
     [f'<text x="14" y="20" font-size="13" fill="{GY}">← kleiner</text>',
      f'<text x="{W - 14}" y="20" font-size="13" fill="{GY}" text-anchor="end">größer →</text>'], h=100)
