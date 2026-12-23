# Bilder für klasse-12/04-integral. Aufruf im Projektordner: PYTHONPATH=scripts python scripts/k12_integral_svgs.py
# Setzt jedes Bild zwischen Markierungen <!-- bild:name --> … <!-- /bild:name -->; erneuter Aufruf ersetzt es.
import re
from svgkit import svg, line, text, dot, f, BL, OR, RD, GR, TX, GY


class Achsen:
    def __init__(s, x0, x1, y0, y1, w=380, h=250, xt=1, yt=1):
        s.x0, s.x1, s.y0, s.y1, s.w, s.h = x0, x1, y0, y1, w, h
        s.out = []
        for k in range(int(x0 // xt), int(x1 // xt) + 1):
            x = k * xt
            if x and x0 < x < x1 - .25 * xt:
                s.out += [line(s.p(x, y0), s.p(x, y1), '#e3e8f2', 1), text((s.p(x, 0)[0], s.p(0, 0)[1] + 13), str(x).replace('-', '−'), 12, GY)]
        for k in range(int(y0 // yt), int(y1 // yt) + 1):
            y = k * yt
            if y and y0 < y < y1 - .25 * yt:
                s.out += [line(s.p(x0, y), s.p(x1, y), '#e3e8f2', 1), text((s.p(0, 0)[0] - 7, s.p(0, y)[1]), str(y).replace('-', '−'), 12, GY, 'end')]
        a, b, c, d = s.p(x0, 0), s.p(x1, 0), s.p(0, y0), s.p(0, y1)
        s.out += [line(a, b, TX, 1.6), line(c, d, TX, 1.6),
                  f'<path d="M{f(b[0])} {f(b[1])}l-8 -4v8z" fill="{TX}"/>', f'<path d="M{f(d[0])} {f(d[1])}l-4 8h8z" fill="{TX}"/>',
                  text((b[0] - 6, b[1] - 13), 'x', 14, italic=True), text((d[0] + 13, d[1] + 7), 'y', 14, italic=True)]

    def p(s, x, y):
        r = 12
        return (r + (x - s.x0) / (s.x1 - s.x0) * (s.w - 2 * r), s.h - r - (y - s.y0) / (s.y1 - s.y0) * (s.h - 2 * r))

    def pts(s, g, a, b, n=60):
        return [s.p(a + (b - a) * i / n, g(a + (b - a) * i / n)) for i in range(n + 1)]

    def graph(s, g, a, b, farbe=BL, w=2.8):
        s.out.append('<path d="M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in s.pts(g, a, b)) + f'" fill="none" stroke="{farbe}" stroke-width="{w}" stroke-linejoin="round"/>')
        return s

    def flaeche(s, o, u, a, b, farbe):
        q = s.pts(o, a, b) + s.pts(u, a, b)[::-1]
        s.out.append('<path d="M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in q) + f'Z" fill="{farbe}" fill-opacity=".25"/>')
        return s

    def rand(s, x, y, farbe=BL):
        s.out.append(line(s.p(x, 0), s.p(x, y), farbe, 1.8, '5 4')); return s

    def txt(s, x, y, t, farbe=TX, size=15):
        s.out.append(text(s.p(x, y), t, size, farbe, bold=True)); return s

    def punkt(s, x, y):
        s.out.append(dot(s.p(x, y), 4)); return s

    def svg(s, label):
        return svg(s.w, s.h, label, s.out)


null = lambda x: 0
B = {}

a = Achsen(-3, 3, -2, 5)
for c, farbe in [(-1, GR), (0, BL), (2, OR)]:
    m = min(2.9, (2 * (4.8 - c)) ** .5)
    a.graph(lambda x, c=c: x * x / 2 + c, -m, m, farbe)
a.txt(1.1, 3.4, 'c = 2', OR).txt(2.35, 1.6, 'c = 0', BL).txt(1.75, -.75, 'c = −1', GR)
B['stamm'] = (a.svg('Drei gleiche Parabeln, senkrecht gegeneinander verschoben'),
              'Lauter Stammfunktionen von $f(x) = x$: Der Graph von $F(x) = \\frac12 x^2 + c$ rutscht mit $c$ nur nach oben oder unten.')

g = lambda x: x * x - 2 * x + 3
a = Achsen(-.6, 4, -1, 7).flaeche(g, null, 1, 3, BL).graph(g, -.6, 3.2).rand(1, 2).rand(3, 6)
a.txt(2.05, 1.3, 'F(3) − F(1)', BL).txt(3.45, 6.1, 'f', BL)
B['haupt'] = (a.svg('Fläche unter einer Parabel von x = 1 bis x = 3'), 'Der Hauptsatz liefert den Inhalt der blauen Fläche aus nur zwei Werten von $F$.')

g = lambda x: x * x - 2 * x
a = Achsen(-.8, 3.6, -1.7, 3.6).flaeche(g, null, 0, 2, RD).flaeche(g, null, 2, 3, BL).graph(g, -.8, 3.12).rand(3, 3)
a.txt(1, -.68, '−', RD, 22).txt(2.72, .65, '+', BL, 20).txt(3.3, 3, 'f', BL)
B['vorzeichen'] = (a.svg('Parabel mit roter Fläche unter und blauer Fläche über der x-Achse'),
                   'Die rote Fläche zählt im Integral negativ, die blaue positiv. Für den Flächeninhalt brauchst du beide mit Pluszeichen.')

g = lambda x: .5 * x * x - 2
a = Achsen(-3.4, 3.4, -2.6, 1.6).flaeche(null, g, -2, 2, BL).graph(g, -2.65, 2.65, '#8a5a00', 3.4)
a.txt(.75, -.8, 'Wasser', BL).txt(2.95, .85, 'f', '#8a5a00')
B['graben'] = (a.svg('Querschnitt eines Grabens, bis zur x-Achse mit Wasser gefüllt'), 'Querschnitt des Grabens, randvoll')

u = lambda x: x * x
o = lambda x: 2 * x + 3
a = Achsen(-2.8, 4, -1.5, 10.5, h=280, yt=2).flaeche(o, u, -1, 3, OR).graph(u, -2.8, 3.2).graph(o, -2.2, 3.7, GR).punkt(-1, 1).punkt(3, 9)
a.txt(-2, 6, 'f', BL).txt(3.6, 8.8, 'g', GR).txt(1.05, 3, 'd = g − f', OR)
B['zwischen'] = (a.svg('Fläche zwischen der Parabel und der Geraden, begrenzt durch zwei Schnittpunkte'),
                 'Zwischen den Schnittstellen liegt $g$ oben. Integriert wird der Abstand $d = g - f$.')

o = lambda x: -x * x + 4 * x
u = lambda x: x
a = Achsen(-.7, 4.6, -.8, 5).flaeche(o, u, 0, 3, BL).graph(o, -.15, 4.1).graph(u, -.6, 4.3, GR)
a.txt(1.35, 2.5, 'Glas', BL).txt(3.6, 2.2, 'f', BL).txt(4.25, 3.6, 'g', GR)
B['glas'] = (a.svg('Glasscheibe zwischen einer Parabel oben und einer Geraden unten'), 'Die Scheibe, Maße in Metern')

g = lambda x: 3 / (x * x)
a = Achsen(-.6, 8.4, -.6, 3.8).flaeche(g, null, 1, 8.2, BL).graph(g, .9, 8.2).rand(1, 3)
a.txt(6.4, .85, 'immer weiter →', GY, 13)
B['unendlich'] = (a.svg('Graph von 3 durch x Quadrat, die Fläche rechts von 1 läuft ohne Ende weiter'),
                  'Die Fläche hört nie auf, wird aber sehr schnell schmal. Kann ihr Inhalt trotzdem endlich sein?')

g = lambda x: .5 * x + 1
a = Achsen(-.9, 5.2, -3.6, 3.8, h=270)
for i in range(8):
    m = .25 + i * .5
    t, q = a.p(m - .25, 0), a.p(m + .25, 0)
    ry = q[1] - a.p(0, g(m))[1]
    a.out.append(f'<path d="M{f(t[0])} {f(t[1] - ry)}H{f(q[0])}A9 {f(ry)} 0 0 1 {f(q[0])} {f(q[1] + ry)}H{f(t[0])}A9 {f(ry)} 0 0 1 {f(t[0])} {f(t[1] - ry)}Z" '
                 f'fill="#dbe4ff" stroke="{BL}" stroke-width="1.3"/>')
a.out.append(line(a.p(-.9, 0), a.p(5.2, 0), TX, 1.6, '6 4'))
a.graph(g, 0, 4, OR, 3.2).txt(2, 2.75, 'f', OR)
B['scheiben'] = (a.svg('Drehkörper aus acht Scheiben, deren Radius nach rechts wächst'),
                 'Jede Scheibe ist fast ein Zylinder mit Radius $f(x)$. Je dünner die Scheiben, desto genauer das Volumen.')

ORT = {  # Name: (Datei, Textstelle, vor der das Bild steht)
    'stamm': ('01-stammfunktion', '### Vorgemacht\n\nGesucht ist'),
    'haupt': ('01-stammfunktion', '### Vorgemacht\n\nBerechne $\\displaystyle\\int_1^3'),
    'vorzeichen': ('02-flaechen', '### Vorgemacht\n\nWie groß ist die Fläche zwischen $f(x) = x^2 - 2x$'),
    'graben': ('02-flaechen', '```{math-exercise}\n#| label: k12-int-3e\n'),
    'zwischen': ('02-flaechen', ':::\n\n::: {.schritt frage="Was ergibt das Integral?"}\n$\\left[x^2 + 3x'),
    'glas': ('02-flaechen', '```{math-exercise}\n#| label: k12-int-4d\n'),
    'unendlich': ('03-lk-unendlich-rotation', '### Vorgemacht\n\nUntersuche'),
    'scheiben': ('03-lk-unendlich-rotation', '### Vorgemacht\n\nDer Graph von $f(x) = 0{,}5x + 1$'),
}
if __name__ == '__main__':
    for name, (datei, stelle) in ORT.items():
        p = f'klasse-12/04-integral/{datei}.qmd'
        t = open(p, encoding='utf8').read()
        t = re.sub(rf'<!-- bild:{name} -->.*?<!-- /bild:{name} -->\n\n', '', t, flags=re.S)
        assert t.count(stelle) == 1, (name, t.count(stelle))
        bild, unterschrift = B[name]
        t = t.replace(stelle, f'<!-- bild:{name} -->\n\n::: {{.lp-bild}}\n```{{=html}}\n{bild}\n```\n\n{unterschrift}\n:::\n\n<!-- /bild:{name} -->\n\n{stelle}')
        open(p, 'w', encoding='utf8', newline='\n').write(t)
        print('ok', name)
