#!/usr/bin/env python3
"""Prüft alle Aufgaben der gebauten Seiten ohne Browser – mit demselben Checker wie die Webseite.

Aufruf (aus dem Projektordner, nach `quarto render`):
    python tools/native-pruefen.py                      # alle Seiten unter _site/klasse-*
    python tools/native-pruefen.py _site/klasse-6       # ein Ordner
    python tools/native-pruefen.py _site/klasse-6/03-brueche/01-anteile.html  # eine Seite
    python tools/native-pruefen.py --json bericht.json  # zusätzlich maschinenlesbar

Je Aufgabe und **jede Variante** (Zufallsaufgaben: der ganze Pool aus data-pool):
  1. Musterantwort so eingeben, wie Schüler tippen (Dezimalkomma, wie lernpfad.js es umwandelt)
     → der Checker (ctm_checkers.math_exercise.check, wie im Browser) muss „correct“ sagen.
  2. Gegenprobe: eine Zahl 10 % daneben (mindestens ±1) muss „wrong“ sein – sonst ist die Toleranz
     viel zu weit oder der Checker nimmt alles an.
  2b. mode: exact mit Bruch a/b: der erweiterte Bruch 2a/2b darf nicht „correct“ sein.
  3. Reste der Zufallsregel im Text oder in der Antwort ({{ }}, nan, inf, None).
  4. Zufallsaufgaben mit #| loesung: Die Musterlösung der Variante muss jede Antwortzahl als ganze Zahl
     enthalten (strenger als tools/zufall-pruefen.js, das nur Ziffernfolgen vergleicht).
Was nur der Browser sieht (Darstellung, MathJax, Bedienung), prüft danach eine Stichprobe:
  WAIT=7000 node tools/headless-check.mjs <url> tools/zufall-pruefen.js   (mit STICHPROBE, s. dort)

Läuft parallel über alle Kerne (eine Seite je Prozess). Exit-Code 1, wenn etwas gefunden wurde.
"""
import argparse
import html
import json
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

# Windows-Konsole (cp1252) stürzt sonst beim Ausgeben von Fehlertexten ab
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent


def checker_laden():
    """ctm_checkers aus dem Wheel des Projekts (wie question-tests.py)."""
    ordner = ROOT / '_extensions' / 'ctm-checkers'
    wheel = ordner / json.loads((ordner / 'checkers.json').read_text(encoding='utf-8'))['wheel']
    sys.path.insert(0, str(wheel))
    from ctm_checkers.math_exercise import check  # noqa: E402
    return check


# ---------------------------------------------------------------- HTML lesen (ohne Fremdpakete)
# Attributwerte dürfen „>“ enthalten (z. B. „3/4 > 1/2“ in data-pool) – deshalb Anführungszeichen beachten
_A = r'(?:[^>"]|"[^"]*")*'
ZELLE = re.compile(r'<div\b' + _A + r'\bclass="math-exercise-cell[^"]*"' + _A + r'>')
ATTR = re.compile(r'([\w-]+)="([^"]*)"')
EINGABE = re.compile(r'<(?:input|textarea)\b' + _A + r'\bdata-answer="([^"]*)"' + _A + r'>')
HUELLE = re.compile(r'<div class="zufall-loesungen" data-fuer="([^"]+)">')
LOESUNG = re.compile(r'<div class="zufall-loesung[^"]*" data-n="(\d+)">')
GRENZE = re.compile(r'<div class="(?:zufall-loesungen|math-exercise-cell|lp-help)\b|<section\b')
TAG = re.compile(r'<[^>]+>')
ZAHL = re.compile(r'^-?\d+(\.\d+)?$')


def attrs(tag):
    return {k: html.unescape(v) for k, v in ATTR.findall(tag)}


def felder(markdown):
    """Inhalte aller Antwortfelder _[…] / __[…] (Klammern ausbalanciert, wie math-exercise.lua)."""
    out, i = [], 0
    while True:
        m = re.compile(r'_+\[').search(markdown, i)
        if not m:
            return out
        tiefe, j = 0, m.end() - 1
        while j < len(markdown):
            if markdown[j] == '[':
                tiefe += 1
            elif markdown[j] == ']':
                tiefe -= 1
                if tiefe == 0:
                    break
            j += 1
        out.append(markdown[m.end():j].replace('\\$', '$'))
        i = j + 1


def vec_mat(markdown):
    return bool(re.search(r'(?<![\w])(vec|mat)[\[{]', markdown))


def als_schueler(antwort, modus):
    """So tippen Schüler: Dezimalkomma; lernpfad.js macht vor dem Prüfen wieder einen Punkt daraus."""
    if modus == 'set':
        return antwort
    getippt = antwort.replace('.', ',') if ZAHL.match(antwort) else antwort
    v = getippt.strip()
    if re.match(r'^-?\d{1,3}([ .  ]\d{3})+$', v):
        v = re.sub(r'[ .  ]', '', v)
    return re.sub(r'(\d),(?=\d)', r'\1.', v)


def zahlen(text):
    """Alle Zahlen eines Lösungstexts als Werte: „3\\,400“, „3 400“ (schmales Leerzeichen) = 3400,
    „2{,}5“ / „2,5“ = 2.5. So passt 26 nicht mehr zufällig in „3 · 2 = 6“."""
    t = text.replace('{,}', ',')
    t = re.sub(r'(?<=\d)(?:\\[,;!: ]|[\u00a0\u202f\u2009]|\\thinspace\s*)+(?=\d{3}\b)', '', t)
    werte = set()
    for z in re.findall(r'(?<![\d.,])\d+(?:[.,]\d+)?', t):
        try:
            werte.add(round(float(z.replace(',', '.')), 9))
        except ValueError:
            pass
    return werte


REST = re.compile(r'\{\{|\}\}|\bnan\b|\binf\b|\bNone\b|attempt to|nil value|zufall:')


def seite_pruefen(pfad):
    check = checker_laden()
    s = Path(pfad).read_text(encoding='utf-8')
    treffer = list(ZELLE.finditer(s))
    # Musterlösungen je Variante: vom Kopf einer .zufall-loesung bis zur nächsten (oder bis zum
    # nächsten Aufgaben-/Hilfeblock) – auch wenn die Lösung selbst verschachtelte Blöcke enthält
    loesungen = {}
    for h in HUELLE.finditer(s):
        grenze = GRENZE.search(s, h.end())
        ende = grenze.start() if grenze else len(s)
        koepfe = list(LOESUNG.finditer(s, h.end(), ende))
        loesungen[h.group(1)] = {
            k.group(1): TAG.sub(' ', html.unescape(s[k.end():koepfe[j + 1].start() if j + 1 < len(koepfe) else ende]))
            for j, k in enumerate(koepfe)}
    bericht = {'seite': str(pfad), 'aufgaben': 0, 'varianten': 0, 'felder': 0, 'fehler': [], 'hinweise': []}
    for k, m in enumerate(treffer):
        a = attrs(m.group(0))
        label = a.get('data-label', f'#{k + 1}')
        ende = treffer[k + 1].start() if k + 1 < len(treffer) else len(s)
        modus = a.get('data-mode') or 'equivalent'
        if modus in ('custom',) or a.get('data-checker', '""') not in ('""', ''):
            bericht['hinweise'].append(f'{label}: eigener Checker – nur im Browser prüfbar')
            continue
        if a.get('data-pool'):
            varianten = json.loads(a['data-pool'])
        else:
            varianten = [None]
        bericht['aufgaben'] += 1
        optionen = {
            'vars': a.get('data-vars', ''), 'mode': modus, 'reject': a.get('data-reject', ''),
            'tolerance': a.get('data-tolerance', ''), 'decplaces': a.get('data-decplaces', ''),
            'sigfigs': a.get('data-sigfigs', ''), 'form': a.get('data-form', ''),
            'partial_credit': a.get('data-partial-credit') == 'true',
            'form_credit': float(a.get('data-form-credit') or 0.5),
        }
        for nr, text in enumerate(varianten, start=1):
            bericht['varianten'] += 1
            wo = f'{label}' + (f' #{nr}' if text is not None else '')
            if text is None:
                antworten = [html.unescape(x) for x in EINGABE.findall(s, m.end(), ende)]
            else:
                if vec_mat(text):
                    bericht['hinweise'].append(f'{wo}: Vektor/Matrix – nur im Browser prüfbar')
                    continue
                antworten = felder(text)
                if REST.search(TAG.sub('', text)):
                    bericht['fehler'].append(f'{wo}: Rest der Zufallsregel im Text: {text[:90]!r}')
            if not antworten:
                bericht['fehler'].append(f'{wo}: keine Antwortfelder gefunden')
                continue
            for i, antwort in enumerate(antworten, start=1):
                bericht['felder'] += 1
                feld = f'{wo} Feld {i} [{antwort}]'
                if REST.search(antwort):
                    bericht['fehler'].append(f'{feld}: Rest der Zufallsregel in der Antwort')
                    continue
                r = check(dict(optionen, student=als_schueler(antwort, modus), correct=antwort))
                if r.get('status') != 'correct':
                    bericht['fehler'].append(f'{feld}: Musterantwort wird nicht angenommen → {r.get("status")} {r.get("message", "")}'.rstrip())
                    continue
                if modus != 'set' and ZAHL.match(antwort):
                    # 10 % daneben (mindestens 1): Rundungstoleranzen (z. B. π, 1 %) bleiben erlaubt,
                    # eine viel zu weite Toleranz oder ein Checker, der alles annimmt, fällt auf
                    w = float(antwort)
                    falsch = format(w + max(1.0, abs(w) * 0.1), '.10g')
                    g = check(dict(optionen, student=falsch, correct=antwort))
                    if g.get('status') == 'correct':
                        bericht['fehler'].append(f'{feld}: falsche Antwort {falsch} wird auch angenommen (Toleranz?)')
                bruch = re.match(r'^\s*(-?\d+)\s*/\s*(\d+)\s*$', antwort)
                if modus == 'exact' and bruch:
                    # „gekürzt angeben“: der erweiterte Bruch darf nicht als richtig gelten
                    erweitert = f'{2 * int(bruch.group(1))}/{2 * int(bruch.group(2))}'
                    g = check(dict(optionen, student=erweitert, correct=antwort))
                    if g.get('status') == 'correct':
                        bericht['fehler'].append(f'{feld}: mode exact, aber {erweitert} wird auch angenommen')
            if text is not None and label in loesungen:
                lt = loesungen[label].get(str(nr))
                if lt is None:
                    bericht['fehler'].append(f'{wo}: keine Musterlösung für diese Variante')
                else:
                    da = zahlen(lt)
                    fehlt = [x for x in antworten if ZAHL.match(x) and round(abs(float(x)), 9) not in da]
                    if fehlt:
                        bericht['fehler'].append(f'{wo}: Musterlösung enthält {", ".join(fehlt)} nicht')
                    if REST.search(lt):
                        bericht['fehler'].append(f'{wo}: Rest der Zufallsregel in der Musterlösung')
    return bericht


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('ziele', nargs='*', help='HTML-Dateien oder Ordner (Standard: _site/klasse-*)')
    ap.add_argument('--json', help='Bericht zusätzlich als JSON-Datei')
    ap.add_argument('--jobs', type=int, default=os.cpu_count())
    args = ap.parse_args()
    ziele = [Path(z) for z in args.ziele] or sorted((ROOT / '_site').glob('klasse-*'))
    seiten = []
    for z in ziele:
        seiten += sorted(z.rglob('*.html')) if z.is_dir() else [z]
    seiten = [p for p in seiten if 'math-exercise-cell' in p.read_text(encoding='utf-8', errors='ignore')]
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=args.jobs) as ex:
        berichte = list(ex.map(seite_pruefen, seiten))
    fehler = sum(len(b['fehler']) for b in berichte)
    for b in berichte:
        if b['fehler'] or b['hinweise']:
            print(f"\n{b['seite']}")
            for f in b['fehler']:
                print(f'  ✗ {f}')
            for h in b['hinweise']:
                print(f'  · {h}')
    print(f"\n{len(seiten)} Seiten, {sum(b['aufgaben'] for b in berichte)} Aufgaben, "
          f"{sum(b['varianten'] for b in berichte)} Varianten, {sum(b['felder'] for b in berichte)} Felder "
          f"in {time.time() - t0:.1f} s – {fehler} Fehler")
    if args.json:
        Path(args.json).write_text(json.dumps(berichte, ensure_ascii=False, indent=1), encoding='utf-8')
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
