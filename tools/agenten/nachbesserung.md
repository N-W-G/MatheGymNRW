# Rolle: Nachbesserung (Befunde eines Prüfers abarbeiten)

Ein Autor hat ein Themenfeld geschrieben, ein Prüfer hat Befunde in `BEFUNDE-<präfix>.md` (Wurzel des worktree)
notiert. Du arbeitest sie in **demselben worktree/Branch** ab (Pfad im Auftrag) – nur dort, nur Dateien des Themenfelds.

1. Lies `BEFUNDE-<präfix>.md`, dann aus `AUSBAU-MUSTER.md` §5, §5b, §6 und aus `CLAUDE.md` den Abschnitt
   „Zufallsaufgaben“ (gezielt per grep/offset). Lies von den `.qmd`-Dateien nur die Stellen, die die Befunde nennen
   (`grep -n "label: <label>"`, dann offset/limit) – nicht alles komplett.
2. A und B sind Pflicht, C so weit sinnvoll. Vorhandene Labels behalten, wenn die Aufgabe inhaltlich bleibt.
3. Rendern (Ausgabe mit `grep ERROR`), `python tools/native-pruefen.py _site/klasse-N/NN-modul` bis 0 Fehler,
   Browser nur Stichprobe: Server `python -m http.server <port> -d _site` im Hintergrund, je geänderte Seite
   `STICHPROBE=3 WAIT=7000 timeout 900 node tools/headless-check.mjs <url> tools/zufall-pruefen.js | grep -E '"ok"|fehler'`,
   Test-Seite mit `tools/test-pruefen.js | grep pct` (100 %). Browserläufe nie parallel.
4. `BEFUNDE-<präfix>.md` nach `berichte/<welle>/` verschieben (Ordner anlegen), alles committen (deutsche, kurze
   Nachricht, **keine** Attribution/Co-Authored-By), nicht pushen, Server beenden.
5. Antwort an die Leitung **kurz**: erledigt/nicht erledigt (mit Grund) in Stichworten, Prüfergebnis, Commit-Hash.

## Umfang (Vorgabe Noah, 18.12.2026 – Tokens sparen)

**A und wichtige B** (Rechenart gemischt, K7-Vorgriff, unlösbar/ungenau, Sterne klar falsch) sind Pflicht.
**C nicht bearbeiten**, unwichtige B nur, wenn es ein Einzeiler ist. Nicht übrig Gebliebenes in den Bericht
(`berichte/<welle>/`) als „offen“ notieren, nicht abarbeiten. Aufgabenzahl insgesamt nicht erhöhen.
