"""Schreibt die Seitenleisten (eine je Klasse) in _quarto.yml neu.

Aufruf nach dem Anlegen neuer Module oder Lektionen:  python scripts/sidebar.py
(Quartos `auto:` sortiert Module mit Lektionen ans Ende, deshalb explizit.)
Ersetzt alles zwischen den Markierungen `# SIDEBAR-START` und `# SIDEBAR-ENDE`.
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def titel(datei: Path) -> str:
    text = datei.read_text(encoding="utf-8")
    if text.startswith("---"):
        meta = yaml.safe_load(text[3:text.find("\n---", 3)]) or {}
        return str(meta.get("title", datei.stem))
    return datei.stem


def q(s: str) -> str:
    return '"' + s.replace('"', '\\"') + '"'


def main() -> None:
    zeilen = ["  sidebar:"]
    klassen = sorted((d for d in ROOT.glob("klasse-*") if d.is_dir()), key=lambda d: int(d.name.split("-")[1]))
    for k in klassen:
        zeilen += [f"    - id: {k.name}", f"      title: {q(titel(k / 'index.qmd'))}", "      style: docked",
                   "      collapse-level: 1", "      contents:", f"        - {k.name}/index.qmd"]
        for m in sorted(p for p in k.iterdir() if p.is_dir()):
            lektionen = sorted(d for d in m.glob("*.qmd") if d.name != "index.qmd")
            index = f"{k.name}/{m.name}/index.qmd"
            if not lektionen:
                zeilen.append(f"        - {index}")
                continue
            zeilen += [f"        - section: {q(titel(m / 'index.qmd'))}", f"          href: {index}", "          contents:"]
            zeilen += [f"            - {k.name}/{m.name}/{d.name}" for d in lektionen]
    datei = ROOT / "_quarto.yml"
    text = datei.read_text(encoding="utf-8")
    neu, n = re.subn(r"(  # SIDEBAR-START[^\n]*\n).*?(\n  # SIDEBAR-ENDE)", lambda mt: mt.group(1) + "\n".join(zeilen) + mt.group(2), text, flags=re.S)
    if n != 1:
        raise SystemExit("Markierungen SIDEBAR-START/SIDEBAR-ENDE in _quarto.yml fehlen")
    datei.write_text(neu, encoding="utf-8")
    print(f"Seitenleisten für {len(klassen)} Klassen geschrieben")


if __name__ == "__main__":
    main()
