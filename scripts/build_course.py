"""Erzeugt course.json – die Kursstruktur für das Fortschritts-System (lernpfad.js).

Läuft automatisch vor jedem `quarto render` (pre-render in _quarto.yml).
Quelle der Wahrheit sind die .qmd-Dateien selbst:

  klasse-<N>/index.qmd                  -> Klasse (title, subtitle, stufe, phase, order, kurse)
  klasse-<N>/<NN-modul>/index.qmd       -> Modul/Themenfeld (title, short-title, icon, description,
                                           inhaltsfeld, grundlagen, niveau)
  klasse-<N>/<NN-modul>/<NN-lektion>.qmd -> Lektion mit {math-exercise}-Aufgaben (niveau: lk möglich)
  achievements.yml                       -> Erfolge

LK-Inhalte: `niveau: lk` an Modul oder Lektion, oder Aufgaben innerhalb von `::: {.lk-blick}`.
Sie zählen im Grundkurs nicht.

Tests: `test: klassenarbeit` oder `test: eingang` im Front-Matter einer Lektion; alle Aufgaben stehen in
`::: {.lp-test}`. Sie zählen nicht als normale Aufgaben (keine XP je Aufgabe), sondern als Test mit Note.
`#| thema: klasse-5/04-rechnen` (Modul) oder `#| thema: klasse-5/00-grundlagen/01-kopfrechnen` (Lektion)
ordnet eine Aufgabe einem Thema zu – im Eingangstest Pflicht, daraus entstehen die Wiederholungs-Tipps.

Erfolge: aus achievements.yml, dazu automatisch je Themenfeld mit Aufgaben „Einstieg“ und „gemeistert“.

Prüft außerdem: jede Aufgabe hat ein eindeutiges Label.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^```+\{(math-exercise|py-exercise)\}\s*$")
OPTION = re.compile(r"^#\|\s*([\w-]+)\s*:\s*(.*?)\s*$")
DIV_OPEN = re.compile(r"^(:{3,})\s*\{?([^}]*)\}?\s*$")
DIV_CLOSE = re.compile(r"^:{3,}\s*$")

XP = {"grundlagen": 8, "normal": 10, "lk": 15}

fehler: list[str] = []


def front_matter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    ende = text.find("\n---", 3)
    if ende < 0:
        return {}
    return yaml.safe_load(text[3:ende]) or {}


def exercises(text: str, datei: Path) -> list[tuple[str, bool, str | None]]:
    """Labels aller Aufgaben-Blöcke einer Seite, mit Merker 'steht in .lk-blick' und Option 'thema'."""
    ergebnis: list[tuple[str, bool, str | None]] = []
    stapel: list[str] = []           # offene Divs (Klassen/Attribute)
    zeilen = text.splitlines()
    i = 0
    in_code = False
    while i < len(zeilen):
        z = zeilen[i].strip()
        if FENCE.match(z):
            label = thema = None
            # Python-Aufgaben in einem Lösungsweg (::: {.weg-python}) sind freiwillig: kein XP, kein Ring
            freiwillig = "py-exercise" in z and any("weg-" in a for a in stapel)
            i += 1
            while i < len(zeilen) and zeilen[i].startswith("#|"):
                m = OPTION.match(zeilen[i])
                if m and m.group(1) == "label":
                    label = m.group(2).strip("'\"")
                if m and m.group(1) == "thema":
                    thema = m.group(2).strip("'\"")
                i += 1
            if freiwillig:
                pass
            elif not label:
                fehler.append(f"{datei.relative_to(ROOT)}: Aufgabe ohne '#| label:' (Zeile {i})")
            else:
                ergebnis.append((label, any("lk-blick" in a for a in stapel), thema))
            # bis zum Ende des Blocks springen
            while i < len(zeilen) and not zeilen[i].strip().startswith("```"):
                i += 1
            i += 1
            continue
        if z.startswith("```"):
            in_code = not in_code
        elif not in_code:
            if DIV_CLOSE.match(z):
                if stapel:
                    stapel.pop()
            else:
                m = DIV_OPEN.match(z)
                if m and m.group(2).strip():
                    stapel.append(m.group(2))
        i += 1
    return ergebnis


def html_pfad(datei: Path) -> str:
    return datei.relative_to(ROOT).with_suffix(".html").as_posix()


def seite(datei: Path, modul_meta: dict) -> dict:
    text = datei.read_text(encoding="utf-8")
    meta = front_matter(text)
    seite_lk = meta.get("niveau") == "lk" or modul_meta.get("niveau") == "lk"
    art = "grundlagen" if modul_meta.get("grundlagen") else "normal"
    aufgaben = []
    gefunden = exercises(text, datei)
    if gefunden and meta.get("engine") != "markdown":
        fehler.append(f"{datei.relative_to(ROOT)}: Seite mit Aufgaben braucht 'engine: markdown' im Front-Matter")
    test = meta.get("test")
    if test:
        if test not in ("klassenarbeit", "eingang"):
            fehler.append(f"{datei.relative_to(ROOT)}: test: muss 'klassenarbeit' oder 'eingang' sein")
        if not re.search(r"^:{3,}\s*\{[^}]*\.lp-test\b", text, re.M):
            fehler.append(f"{datei.relative_to(ROOT)}: Testseite braucht einen Block '::: {{.lp-test}}'")
        items = []
        for label, _, thema in gefunden:
            if test == "eingang" and not thema:
                fehler.append(f"{datei.relative_to(ROOT)}: Eingangstest-Aufgabe '{label}' ohne '#| thema:'")
            items.append({"id": label, **({"topic": thema} if thema else {})})
        return {"path": html_pfad(datei), "title": meta.get("title", datei.stem), "exercises": [],
                "test": {"kind": test, "items": items, **({"time": int(meta["zeit"])} if meta.get("zeit") else {})}}
    for label, im_blick, _ in gefunden:
        lk = seite_lk or im_blick
        xp = int(meta.get("xp", XP["lk"] if lk else XP[art]))
        eintrag = {"id": label, "xp": xp}
        if lk:
            eintrag["lk"] = True
        aufgaben.append(eintrag)
    s = {"path": html_pfad(datei), "title": meta.get("title", datei.stem), "exercises": aufgaben}
    if seite_lk:
        s["lk"] = True
    return s


def module(klasse: Path) -> list[dict]:
    ergebnis = []
    for ordner in sorted(p for p in klasse.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))):
        index = ordner / "index.qmd"
        meta = front_matter(index.read_text(encoding="utf-8")) if index.exists() else {}
        seiten = [seite(d, meta) for d in sorted(ordner.glob("*.qmd")) if d.name != "index.qmd"]
        m = {
            "id": f"{klasse.name}/{ordner.name}",
            "title": meta.get("title", ordner.name),
            "short": meta.get("short-title", meta.get("title", ordner.name)),
            "description": meta.get("description", ""),
            "icon": meta.get("icon", "📘"),
            "field": meta.get("inhaltsfeld", ""),
            "path": html_pfad(index) if index.exists() else None,
            "pages": seiten,
        }
        if meta.get("grundlagen"):
            m["basics"] = True
        if meta.get("niveau") == "lk":
            m["lk"] = True
        ergebnis.append(m)
    return ergebnis


def klassen() -> list[dict]:
    ergebnis = []
    for d in ROOT.glob("klasse-*"):
        index = d / "index.qmd"
        if not d.is_dir() or not index.exists():
            continue
        meta = front_matter(index.read_text(encoding="utf-8"))
        ergebnis.append({
            "id": d.name,
            "title": meta.get("title", d.name),
            "stage": meta.get("stufe", ""),
            "phase": meta.get("phase", ""),
            "order": int(meta.get("order", 0)),
            "courses": bool(meta.get("kurse", False)),
            "path": html_pfad(index),
            "modules": module(d),
        })
    return sorted(ergebnis, key=lambda k: k["order"])


def themen_erfolge(tracks: list[dict]) -> list[dict]:
    """Je Themenfeld mit Aufgaben zwei Erfolge: erste Aufgabe gelöst / alle gelöst."""
    erfolge = []
    for k in tracks:
        for m in k["modules"]:
            if not any(s["exercises"] for s in m["pages"]):
                continue
            name = f"Grundlagen {k['title']}" if m.get("basics") else m["short"]
            extra = {"group": k["id"], **({"lk": True} if m.get("lk") else {})}
            erfolge.append({"id": f"start:{m['id']}", "icon": m["icon"], "title": f"{name}: los geht's",
                            "description": f"Löse deine erste Aufgabe in „{m['title']}“.",
                            "rule": {"module-start": m["id"]}, **extra})
            erfolge.append({"id": f"fertig:{m['id']}", "icon": "🏅", "title": f"{name} gemeistert",
                            "description": f"Löse alle Aufgaben in „{m['title']}“.",
                            "rule": {"module": m["id"]}, **extra})
    return erfolge


def main() -> int:
    kurs = {
        "tracks": klassen(),
        "achievements": yaml.safe_load((ROOT / "achievements.yml").read_text(encoding="utf-8")) or [],
    }

    gesehen: dict[str, str] = {}
    for k in kurs["tracks"]:
        for m in k["modules"]:
            for s in m["pages"]:
                for e in s["exercises"]:
                    if e["id"] in gesehen:
                        fehler.append(f"Label '{e['id']}' doppelt: {gesehen[e['id']]} und {s['path']}")
                    gesehen[e["id"]] = s["path"]

    # Themen der Tests müssen existieren
    module_ids = {m["id"] for k in kurs["tracks"] for m in k["modules"]}
    seiten_ids = {s["path"][:-5] for k in kurs["tracks"] for m in k["modules"] for s in m["pages"]}
    for k in kurs["tracks"]:
        for m in k["modules"]:
            for s in m["pages"]:
                for it in s.get("test", {}).get("items", []):
                    if it.get("topic") and it["topic"] not in module_ids | seiten_ids:
                        fehler.append(f"{s['path']}: thema '{it['topic']}' gibt es nicht")

    kurs["achievements"] += themen_erfolge(kurs["tracks"])
    ach_ids = [a.get("id") for a in kurs["achievements"]]
    if len(ach_ids) != len(set(ach_ids)):
        fehler.append("achievements.yml: doppelte id")

    if fehler:
        print("build_course.py – Fehler:", *fehler, sep="\n  ", file=sys.stderr)
        return 1

    (ROOT / "course.json").write_text(json.dumps(kurs, ensure_ascii=False, indent=1), encoding="utf-8")
    module_n = sum(len(k["modules"]) for k in kurs["tracks"])
    print(f"course.json: {len(kurs['tracks'])} Klassen, {module_n} Module, {len(gesehen)} Aufgaben")
    return 0


if __name__ == "__main__":
    sys.exit(main())
