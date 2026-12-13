# Mathe NRW – Lern-Webseite (Repo MatheGymNRW)

Quarto-**Website** (GitHub Pages) zum Mathe-Üben für das Gymnasium NRW (G9), Klasse 5–13, auf Deutsch.
**Planung, Inhaltsplan und Stand: `PLANUNG.md` – vor jeder Arbeitssitzung lesen und den Stand dort pflegen.**

## Aufbau

| Pfad | Inhalt |
|---|---|
| `index.qmd` | Startseite = Klassenwahl (`#lp-tracks`); leitet zur gespeicherten Klasse weiter, außer mit `#wahl` |
| `klasse-N/index.qmd` | Klassen-Übersicht (`#lp-dashboard`); Front-Matter `stufe`, `phase`, `order`, `kurse: true` (Q1/Q2) |
| `klasse-N/NN-modul/index.qmd` | Themenfeld: `title`, `short-title`, `icon`, `description`, `inhaltsfeld`, `grundlagen: true` (Modul 00), `niveau: lk` |
| `klasse-N/NN-modul/NN-lektion.qmd` | Lektion mit `{math-exercise}`-Aufgaben, braucht `engine: markdown` |
| `scripts/build_course.py` | pre-render: `course.json` mit `tracks` (Klassen → Module → Lektionen → Aufgaben, LK-Merker) |
| `scripts/sidebar.py` | schreibt die Seitenleisten in `_quarto.yml` neu – **nach jedem neuen Modul/jeder neuen Lektion ausführen** |
| `_extensions/lernpfad/` | Fortschritt/XP/Erfolge. **Abweichend** von `python/`/`latex/`: Bereiche (`tracks`), Klassenwahl, GK/LK, `.lk-blick`, `.math-exercise-cell`, Option `progress:`. Dateien hier mit LF. Änderungen sind abwärtskompatibel und können zurückportiert werden. |
| `_extensions/ctm-*`, `math-exercise`, … | CTM-Assessment-Paket, kopiert aus `../python/_extensions` (inkl. dortiger lokaler Patches) |
| `feedback.yml` | KI-Policy `mathe-schule` (deutsch, du, kein Chat, Klassenstufe beachten) |

## Wichtige Fakten

- Aufgaben-`label` kursweit eindeutig, Schema `k<Klasse>-<modul>-<lektion>-<n>`, z. B. `k5-daten-strich-1`.
- Auswahl: `localStorage['lernpfad:mathe-nrw:auswahl'] = {track, kurs}`; Fortschritt: `lernpfad:mathe-nrw:v1`.
  XP/Rang/Erfolge seitenweit, Fortschrittsring und „Weitermachen“ je Klasse.
- GK/LK: `niveau: lk` an Modul oder Lektion, oder einzelne Aufgaben in `::: {.lk-blick}` direkt nach der GK-Aufgabe.
  Im GK: Knopf „So sähe das im LK aus“ → Pop-up, lösbar, zählt nicht. Im LK: normal sichtbar, zählt.
- Bausteine in Lektionen: `::: {.merke}`, `::: {.beispiel}`, `::: {.hint}`, `::: {.solution}` (nach der Aufgabe).
- Keine API-Schlüssel ins Projekt; Lernende tragen ihren eigenen im Zahnrad ein.
- Headless-Test: `python -m http.server 8771 -d _site`, dann
  `WAIT=7000 node tools/headless-check.mjs <url> <skript.js> [bild.png] [breite]` (der coi-Service-Worker lädt die Seite einmal neu).

## LK-Blick (`::: {.lk-blick}`)

Der Block steht im GK in einem Pop-up, also **ohne** den umgebenden Text: Er muss die **vollständige**
Aufgabenstellung enthalten (Kontext, alle Angaben, Frage), danach optional ein Satz „Unterschied zum GK: …“.
