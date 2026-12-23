# Nächste Schritte (nur Offenes)

Stand 23.12.2026. Klasse 5–13 ist komplett (inkl. GK-/LK-Probeklausuren), K11–K13 mit Lösungswegen Hand/Taschenrechner/Python.
Gestaltungsrunde erledigt (`CLAUDE.md`, „Gestaltung“). Ältere Übergaben stehen in der Git-Historie dieser Datei.

## Als Nächstes: Bilder in Wellen

Pilot `klasse-12/04-integral` von Noah für gut befunden. Muster: `scripts/k12_integral_svgs.py`, `CLAUDE.md` („Bilder“).
Fertig: Geometrie Klasse 5–10 (`scripts/geo_svgs.py`, `geo2_svgs.py`).
Fertig auch: Funktionen (`welle_funktionen.py`), Analysis/Oberstufen-Geometrie (`welle_oberstufe.py`), übrige Themen
(`welle_rest.py`), Einsetz-Logik in `scripts/bilder.py`. Offen nur noch Lektionen, bei denen ein Bild nichts erklärt
(Päckchen, gemischte Sachaufgaben, reine Rechenverfahren). Noah schaut die neuen Bilder durch.

## Aus der Vorschlagsliste (PLANUNG.md §6c) noch offen

- K11 Extrempunkte: Graph von f′ unter dem von f, damit man den Vorzeichenwechsel sieht (nächster kleiner Schritt).
- Nur falls Noah das Format will: K5 Körperformen und K6 Abbildungen als „Im Bild“-Reiter mit je 3 Beispielen.
- K10/K12: Noah liest die Vergleichstabelle Baum/Vierfeldertafel gegen (Texte von Claude, `scripts/baum_tafel.py`).
- Die Häkchen in PLANUNG.md §7 sind veraltet (Klassen stehen als offen, obwohl ausgebaut).

## Offen, nicht dringend

- „unsicher“-Befehle in `taschenrechner.yml` am Gerät (TI-Nspire CX II-T CAS) prüfen.
- Seitenleiste bei echtem Browser-Zoom gegenprüfen (Noah).
- Tastaturbedienung prüfen: Abgabe mit Rückfragen, Hinweis/Lösung, „Neue Zahlen“, Nachschlagen, Zeitgeber, Seitenleiste,
  Fokus-Rahmen, Shift+Tab, Mehrfeld-Aufgaben.
- Checker: keine Mengen-Antwort („Reihenfolge egal“); `form: simplified` lässt `x^7/x^3` durch; `factored` lehnt
  Zahlenfaktoren ab (deshalb `k7-terme-test-5`, `-kla-6`, `-bin-25` teils vorgegeben). Änderungen am Checker sind noch
  nicht in `../python/_extensions` übernommen.
- Auswahlfeld für feste Wortlisten statt 1/0-Codes (Idee).
- `scripts/im_bild_b.py` patcht noch den alten Pfad `klasse-9/08-aehnlichkeit/01-strahlensatz.qmd` (jetzt `03-`).
- SVG-Generatoren einiger früher Wellen (K5, K6) sind nicht im Repo.
- Ideen: Plotter statt fester SVGs bei Schrägbildern und „Punkte eintragen“.
- Kleinere C-Befunde der Prüfer: `berichte/w4/` bis `berichte/w13/`.

## Praktisches

- Node liegt unter `C:\Program Files\nodejs`, evtl. nicht im PATH. Prüfungen im Browser brauchen Internet (Pyodide).
- Erst rendern, dann prüfen (sonst halb geschriebene Seiten).
