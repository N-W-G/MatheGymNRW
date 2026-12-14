-- lernbausteine.lua – fachunabhängige Bausteine für Lern-Webseiten.
--
-- 1) Schritt für Schritt (Lösungsbeispiele aufdecken):
--
--   ::: {.schrittweise titel="Gleichung lösen"}
--   Löse $3(x - 2) = x + 8$.            <- alles außerhalb von .schritt ist immer sichtbar
--
--   ::: {.schritt frage="Wie wirst du die Klammer los?"}
--   Klammer auflösen: $3x - 6 = x + 8$
--
--   ::: {.warum}
--   Distributivgesetz: $3 \cdot x$ und $3 \cdot (-2)$.
--   :::
--   :::
--   :::
--
--   - Ohne .schritt-Blöcke wird jeder Absatz nach dem ersten zu einem Schritt.
--   - .schritt-Blöcke funktionieren auch direkt in ::: {.solution} (ohne .schrittweise).
--   - frage="…" (optional): Denkfrage, die vor dem Aufdecken des Schritts erscheint.
--   - ::: {.warum} (optional): aufklappbare Begründung innerhalb eines Schritts.
--
-- 2) Nachschlagen (Formelsammlung/Spickzettel + Glossar als Seitenleiste), Projekt-Einstellung:
--
--   lernbausteine:
--     nachschlagen:
--       seite: nachschlagen.html      # Quarto-Seite: ## = Reiter, ### = Eintrag, {ab="9"} = ab Stufe 9
--       stufe: klasse-                # optional: Pfad-Präfix vor der Stufe, z. B. klasse-9/… -> Stufe 9
--       titel: Nachschlagen           # optional: Text auf dem Knopf
--
--   Im Text: [Hypotenuse]{.begriff} zeigt die Erklärung des gleichnamigen Eintrags (oder ziel="…").
--   Front-Matter einer Seite: hilfsmittel: keine  -> Leiste bis zur Abgabe eines Tests gesperrt.
--
-- Schritt für Schritt wird nur auf Seiten geladen, die es benutzen; Nachschlagen auf allen Seiten.

local schritte_geladen = false

local function schritte_laden()
  if schritte_geladen or not quarto.doc.is_format("html") then return end
  schritte_geladen = true
  quarto.doc.add_html_dependency({
    name = "lernbausteine-schrittweise",
    version = "0.1.0",
    scripts = { { path = "schrittweise.js", afterBody = true } },
    stylesheets = { "lernbausteine.css" },
  })
end

local function attr_json(tbl)
  return pandoc.json.encode(tbl):gsub("&", "&amp;"):gsub("'", "&#39;")
end

return {
  {
    Meta = function(meta)
      if not quarto.doc.is_format("html") then return meta end
      local lb = meta["lernbausteine"]
      local ns = lb and lb["nachschlagen"]
      if ns then
        local conf = {
          seite = ns.seite and pandoc.utils.stringify(ns.seite) or "nachschlagen.html",
          stufe = ns.stufe and pandoc.utils.stringify(ns.stufe) or nil,
          titel = ns.titel and pandoc.utils.stringify(ns.titel) or nil,
          hilfsmittel = meta.hilfsmittel and pandoc.utils.stringify(meta.hilfsmittel) or nil,
        }
        quarto.doc.include_text("in-header", "<meta name=\"lb-nachschlagen\" content='" .. attr_json(conf) .. "'>")
        quarto.doc.add_html_dependency({
          name = "lernbausteine-nachschlagen",
          version = "0.1.0",
          scripts = { { path = "nachschlagen.js", afterBody = true } },
          stylesheets = { "lernbausteine.css", "nachschlagen.css" },
        })
      end
      return meta
    end,
  },
  {
    Div = function(div)
      if div.classes:includes("schrittweise") or div.classes:includes("schritt") then schritte_laden() end
    end,
  },
}
