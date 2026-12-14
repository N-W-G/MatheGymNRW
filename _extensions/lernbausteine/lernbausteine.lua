-- lernbausteine.lua – fachunabhängige Bausteine für Lern-Webseiten.
--
-- Schritt für Schritt (Lösungsbeispiele aufdecken):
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
-- - Ohne .schritt-Blöcke wird jeder Absatz nach dem ersten zu einem Schritt.
-- - .schritt-Blöcke funktionieren auch direkt in ::: {.solution} (ohne .schrittweise).
-- - frage="…" (optional): Denkfrage, die vor dem Aufdecken des Schritts erscheint.
-- - ::: {.warum} (optional): aufklappbare Begründung innerhalb eines Schritts.
--
-- Die Skripte werden nur auf Seiten geladen, die einen Baustein benutzen.

local geladen = false

local function laden()
  if geladen or not quarto.doc.is_format("html") then return end
  geladen = true
  quarto.doc.add_html_dependency({
    name = "lernbausteine",
    version = "0.1.0",
    scripts = { { path = "schrittweise.js", afterBody = true } },
    stylesheets = { "lernbausteine.css" },
  })
end

return {
  {
    Div = function(div)
      if div.classes:includes("schrittweise") or div.classes:includes("schritt") then laden() end
    end,
  },
}
