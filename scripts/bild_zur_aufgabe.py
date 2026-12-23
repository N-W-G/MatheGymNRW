# Holt Bilder, die abgelesen werden, direkt zur Aufgabe (sonst muss man weit hochscrollen).
# Die erste Aufgabe zeigt das Bild offen, Folgeaufgaben zum selben Bild in einem Aufklapper.
# Aufruf aus dem Projektordner: python scripts/bild_zur_aufgabe.py   (erneutes Ausführen ersetzt die Kopien)
import glob, re

# (Datei, Muster fürs Bild, [(Abschnitt, Aufgabe, offen?)], [(alter Text, neuer Text)])
SVG = lambda label: r'<svg[^\n]*aria-label="' + label + r'.*?</svg>'
PLAN = [
    ('klasse-5/01-daten/01-strichlisten', r'\| Verkehrsmittel .*?(?=\n\n)', [(1, 1, True)],
     [('Lies die Tabelle oben.', 'Lies die Tabelle ab.')]),
    ('klasse-5/01-daten/02-diagramme', SVG('Säulendiagramm Lieblingssport'), [(1, 1, True), (1, 2, False), (1, 3, False)],
     [('Lies das Diagramm oben ab.', 'Lies das Diagramm ab.')]),
    ('klasse-5/01-daten/02-diagramme', SVG('Säulendiagramm Regentage'), [(1, 5, False), (1, 6, False)], []),
    ('klasse-5/01-daten/02-diagramme', SVG('Säulendiagramm Eis verkauft'), [(3, 15, True), (3, 16, False)],
     [('Eisstand-Diagramm oben ab.', 'Eisstand-Diagramm ab.')]),
    ('klasse-5/06-umfang-flaeche/03-*', SVG('L-förmige Figur'), [(2, 1, True), (2, 2, False)],
     [('der L-förmigen Figur oben.', 'der L-förmigen Figur.')]),
    ('klasse-5/08-brueche/01-anteile', SVG('Kreis in 8 gleiche'), [(1, 1, True)],
     [('der Pizza oben ist', 'dieser Pizza ist')]),
    ('klasse-6/08-daten/03-kreisdiagramme', SVG('Kreisdiagramm Lieblingseis'), [(2, 1, True), (2, 2, False)],
     [('„Lieblingseis“ oben ab.', '„Lieblingseis“ ab.')]),
    ('klasse-5/09-koerper/02-netze', SVG('Würfelnetz in Kreuzform'), [(1, 1, True), (1, 2, False), (1, 3, False)],
     [('Falte das Netz oben', 'Falte dieses Netz'), ('Im Netz oben tragen', 'Im Netz tragen')]),
    ('klasse-5/09-koerper/02-netze', SVG('Quadernetz'), [(2, 3, True), (2, 5, False)],
     [('wie im Bild oben gelegt', 'wie im Bild gelegt'), ('(wie im Bild oben)', '(wie im Bild)')]),
]


def kopie(bild, offen):
    if bild.startswith('<svg'):
        bild = f'```{{=html}}\n<div class="skizze" style="text-align:center;margin:.6em 0">\n{bild}\n</div>\n```'
    if not offen:
        bild = f'::: {{.callout-note collapse="true" appearance="minimal" icon="false" title="Bild noch einmal zeigen"}}\n{bild}\n:::'
    return f'<!-- zur-aufgabe -->\n{bild}\n<!-- /zur-aufgabe -->\n\n'


texte = {}
for muster_datei, bildmuster, ziele, ersetzen in PLAN:
    datei, = glob.glob(muster_datei + '.qmd')
    if datei not in texte:
        roh = open(datei, encoding='utf-8', newline='').read()
        texte[datei] = ('\r\n' in roh, re.sub(r'<!-- zur-aufgabe -->.*?<!-- /zur-aufgabe -->\n\n', '', roh.replace('\r\n', '\n'), flags=re.S))
    crlf, t = texte[datei]
    treffer = re.search(bildmuster, t, re.S)
    assert treffer, (datei, bildmuster)
    bild = treffer[0]
    for abschnitt, aufgabe, offen in ziele:
        teile = [m.start() for m in re.finditer(r'^## (?!TESTS)', t, re.M)]
        ab = teile[abschnitt - 1]
        kopf = re.compile(r'^\*\*Aufgabe %d\*\*' % aufgabe, re.M).search(t, ab)
        assert kopf, (datei, abschnitt, aufgabe)
        stelle = t.index('\n```{math-exercise}', kopf.start()) + 1
        t = t[:stelle] + kopie(bild, offen) + t[stelle:]
    for alt, neu in ersetzen:
        t = t.replace(alt, neu)
    texte[datei] = (crlf, t)

for datei, (crlf, t) in texte.items():
    open(datei, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if crlf else t)
print(len(texte), 'Lektionen angepasst')
