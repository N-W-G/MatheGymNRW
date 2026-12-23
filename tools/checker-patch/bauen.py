#!/usr/bin/env python3
"""Schreibt checks.py ins Wheel und trägt die neue Prüfsumme in checkers.json und ctm-checkers.js ein.

Aufruf (aus dem Projektordner):  python tools/checker-patch/bauen.py
"""
import base64
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[2]
ORDNER = WURZEL / '_extensions' / 'ctm-checkers'
ZIEL = 'ctm_checkers/math_exercise/checks.py'


def b64(daten):
    return base64.urlsafe_b64encode(hashlib.sha256(daten).digest()).rstrip(b'=').decode()


def main():
    info = json.loads((ORDNER / 'checkers.json').read_text(encoding='utf-8'))
    wheel = ORDNER / info['wheel']
    neu = (Path(__file__).with_name('checks.py')).read_bytes().replace(b'\r\n', b'\n')

    puffer = io.BytesIO()
    with zipfile.ZipFile(wheel) as alt, zipfile.ZipFile(puffer, 'w') as raus:
        for eintrag in alt.infolist():
            daten = alt.read(eintrag)
            if eintrag.filename == ZIEL:
                daten = neu
            elif eintrag.filename.endswith('.dist-info/RECORD'):
                zeilen = daten.decode().split('\n')
                zeilen = [f'{ZIEL},sha256={b64(neu)},{len(neu)}' + ('\r' if z.endswith('\r') else '')
                          if z.startswith(ZIEL + ',') else z for z in zeilen]
                daten = '\n'.join(zeilen).encode()
            raus.writestr(eintrag, daten)
    inhalt = puffer.getvalue()
    wheel.write_bytes(inhalt)

    alt_sha, sha = info['sha256'], hashlib.sha256(inhalt).hexdigest()
    alt_dep, dep = info['dependency'], f"{info['version']}+{sha[:8]}"
    for pfad in (ORDNER / 'checkers.json', ORDNER / info['script']):
        text = pfad.read_bytes().decode('utf-8')
        text = text.replace(alt_sha, sha).replace(alt_dep, dep)
        if pfad.suffix == '.js':
            text, n = re.subn(r'UEsDB[A-Za-z0-9+/=]+', lambda m: base64.b64encode(inhalt).decode(), text)
            assert n == 1, f'Base64-Kopie nicht eindeutig gefunden ({n})'
        pfad.write_bytes(text.encode('utf-8'))
    print(f'Wheel neu: {dep}')


if __name__ == '__main__':
    main()
