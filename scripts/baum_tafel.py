# Baumdiagramm, Vierfeldertafel und umgekehrter Baum nebeneinander (K10 und K12).
# PYTHONPATH=scripts python scripts/baum_tafel.py
from bilder import schreiben
from geo_svgs import bild, rect, LIGHT, WEISS
from svgkit import line, text, dot, BL, OR, GR, PU, TX, GY

NA, NB = 'A\u0304', 'B\u0304'
# Jedes der vier Ergebnisse hat in allen drei Darstellungen dieselbe Farbe.
AB, AnB, nAB, nAnB = ('#cfd9ff', BL), ('#d8f0dc', GR), ('#ffe3d3', OR), ('#f3d9fa', PU)


def baum(titel, stufe1, stufe2, label):
    """stufe1: [(name, p)], stufe2: je Ast [(name, p, wert, farbe)]"""
    out = [text((135, 14), titel, 15, bold=True), dot((14, 120))]
    for i, (name, p) in enumerate(stufe1):
        y1 = 72 + i * 96
        out += [line((14, 120), (84, y1), GY, 1.8), text((38, (120 + y1) / 2 + (-13 if i == 0 else 15)), p, 15.5, bold=True),
                text((96, y1), name, 16, bold=True)]
        for j, (n2, p2, wert, farbe) in enumerate(stufe2[i]):
            y2 = y1 - 24 + j * 48
            out += [line((108, y1), (170, y2), GY, 1.8), text((135, (y1 + y2) / 2 + (-11 if j == 0 else 13)), p2, 15.5, bold=True),
                    text((182, y2), n2, 16, bold=True), rect(199, y2 - 14, 64, 28, farbe[0], farbe[1], 1.6), text((231, y2 + 1), wert, 16, bold=True)]
    return bild(270, 215, label, out)


def tafel():
    zeilen = [['', 'B', NB, 'Summe'], ['A', '0,30', '0,10', '0,40'], [NA, '0,15', '0,45', '0,60'], ['Summe', '0,45', '0,55', '1']]
    farben = {(1, 1): AB, (1, 2): AnB, (2, 1): nAB, (2, 2): nAnB}
    out = [text((135, 14), 'Vierfeldertafel', 15, bold=True)]
    for z, zeile in enumerate(zeilen):
        for s, v in enumerate(zeile):
            fuell, rand = farben.get((z, s), (LIGHT if z == 0 or s == 0 else WEISS, GY))
            x, y = 7 + s * 64, 45 + z * 38
            out += [rect(x, y, 64, 38, fuell, rand, 1.4), text((x + 32, y + 20), v, 16, bold=z == 0 or s == 0)]
    return bild(270, 215, 'Vierfeldertafel mit den vier Schnittwahrscheinlichkeiten und den Randsummen', out)


eins = baum('Erst A, dann B', [('A', '0,4'), (NA, '0,6')],
            [[('B', '0,75', '0,30', AB), (NB, '0,25', '0,10', AnB)], [('B', '0,25', '0,15', nAB), (NB, '0,75', '0,45', nAnB)]],
            'Baumdiagramm mit A auf der ersten und B auf der zweiten Stufe')
zwei = baum('Erst B, dann A', [('B', '0,45'), (NB, '0,55')],
            [[('A', '2/3', '0,30', AB), (NA, '1/3', '0,15', nAB)], [('A', '2/11', '0,10', AnB), (NA, '9/11', '0,45', nAnB)]],
            'Umgekehrtes Baumdiagramm mit B auf der ersten und A auf der zweiten Stufe')

FIGUR = f'```{{=html}}\n<div class="lp-dreier">\n{eins}\n{tafel()}\n{zwei}\n</div>\n```'
BEISPIEL = ('**Beispiel:** $A$ = „ist im Sportverein“, $B$ = „kommt mit dem Rad“. Alle drei Bilder zeigen **dieselbe Situation**, '
            'gleiche Farbe heißt gleiches Ergebnis.')
KURZ = '''::: {.lp-bild}
Die Tafel steht in der Mitte zwischen den beiden Bäumen: Von links füllst du sie durch **Multiplizieren**,
nach rechts liest du den umgekehrten Baum durch **Dividieren** ab, zum Beispiel $P_B(A) = \\frac{0{,}30}{0{,}45} = \\frac23$.
:::'''
VERGLEICH = '''| | Baumdiagramm | Vierfeldertafel |
|---|---|---|
| **Direkt ablesbar** | bedingte Wahrscheinlichkeiten, aber nur in **einer** Richtung | alle „und“-Wahrscheinlichkeiten und alle Randsummen |
| **Umkehren** | neuer Baum nötig | einmal teilen, in beide Richtungen |
| **Stärke** | zeigt die Reihenfolge; geht auch mit drei und mehr Stufen | Kontrolle: Zeilen und Spalten müssen aufgehen |
| **Schwäche** | $P(B)$ musst du erst aus zwei Pfaden addieren | keine Reihenfolge; nur zwei Merkmale mit je zwei Ausgängen |

**Faustregel:** Ist eine Folge nacheinander beschrieben („von den … sind …“), beginne mit dem Baum.
Sind Anzahlen oder „und“-Angaben gegeben oder wird „andersherum“ gefragt, nimm die Tafel.'''

INHALT = f'### Dieselben Zahlen, drei Darstellungen\n\n{BEISPIEL}\n\n::: {{.lp-bild}}\n{FIGUR}\n:::\n\n{KURZ}\n\n### Was kann welche Darstellung?\n\n{VERGLEICH}'

if __name__ == '__main__':
    schreiben([('klasse-10/05-bedingte-wahrscheinlichkeit/02-baum-und-tafel', 2, INHALT),
               ('klasse-12/08-wahrscheinlichkeit/02-vierfeldertafel', 2, INHALT)])
