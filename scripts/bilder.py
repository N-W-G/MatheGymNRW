# Gemeinsames zum Einsetzen von Bildern und Plottern. Abschnitt = n-te „## “-Überschrift der Lektion
# (ohne „## TESTS ##“ in Python-Blöcken). Markierung <!-- bild:ab-n -->, erneuter Aufruf ersetzt.
import re


def fig(code, unterschrift):
    """Feste Zeichnung."""
    return f'::: {{.lp-bild}}\n```{{=html}}\n{code}\n```\n\n{unterschrift}\n:::'


def plot(bereich, funktionen, unterschrift, parameter=None, hoehe=340):
    """Interaktiver Plotter mit Satz darunter. funktionen: Liste von Zeilen wie 'f(x) = a*x | a = 2'."""
    kopf = [f'#| bereich: {bereich}', f'#| hoehe: {hoehe}', '#| skizze: false', '#| seitenleiste: {}'.format('offen' if parameter else 'zu')]
    if parameter:
        kopf.append(f'#| parameter: {parameter}')
    return '```{plotter}\n' + '\n'.join(kopf + funktionen) + '\n```\n\n::: {.lp-bild}\n' + unterschrift + '\n:::'


def einsetzen(t, abschnitt, inhalt):
    marke = f'ab-{abschnitt}'
    t = re.sub(rf'<!-- bild:{marke} -->.*?<!-- /bild:{marke} -->\n\n', '', t, flags=re.S)
    koepfe = [m for m in re.finditer(r'^## (?!TESTS).*$', t, re.M)]
    assert len(koepfe) >= abschnitt, ('Abschnitt fehlt', abschnitt, len(koepfe))
    a = koepfe[abschnitt - 1].end() + 1
    b = koepfe[abschnitt].start() if len(koepfe) > abschnitt else len(t)
    teil = t[a:b]
    for muster in (r'^### Vorgemacht', r'^::+ *\{\.schrittweise', r'^\*\*Aufgabe'):
        m = re.search(muster, teil, re.M)
        if m:
            i = a + m.start()
            break
    else:
        i = a
    return t[:i] + f'\n<!-- bild:{marke} -->\n\n{inhalt}\n\n<!-- /bild:{marke} -->\n\n'.lstrip('\n') + t[i:]


def schreiben(liste):
    """liste: (datei ohne .qmd, abschnitt, inhalt)"""
    for datei, abschnitt, inhalt in liste:
        p = f'{datei}.qmd'
        with open(p, encoding='utf8', newline='') as fh:
            t = fh.read()
        crlf = '\r\n' in t
        t = einsetzen(t.replace('\r\n', '\n'), abschnitt, inhalt)
        with open(p, 'w', encoding='utf8', newline='') as fh:
            fh.write(t.replace('\n', '\r\n') if crlf else t)
    print(len(liste), 'Bilder/Plotter eingesetzt')
