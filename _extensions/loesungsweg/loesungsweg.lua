-- loesungsweg.lua – Umschalter „von Hand / Taschenrechner / Python“.
--
--   ::: {.weg-hand}  …  :::        (Standard)
--   ::: {.weg-tr}    …  :::        Befehle nur über {{< tr … >}} (taschenrechner.yml)
--   ::: {.weg-python}
--   ::: {.py-aufgabe} {py-exercise} :::      Stil „Aufgaben mit Tests“
--   ::: {.py-frei}    {pyodide-python} :::   Stil „interaktiv“
--   :::
--
-- Direkt aufeinanderfolgende weg-Blöcke bilden eine Gruppe (data-weg-gruppe); weg.js zeigt je Gruppe
-- den gewählten Weg, sonst „Hand“. Aufgaben/Antwortfelder gehören NICHT in weg-Blöcke.
local daten = dofile(quarto.utils.resolve_path("daten.lua"))

local WEGE = { "hand", "tr", "python" }
local gruppe, gefunden = 0, false

local function wegVon(b)
  if b.t ~= "Div" then return nil end
  for _, w in ipairs(WEGE) do
    if b.classes:includes("weg-" .. w) then return w end
  end
end

local function markieren(blocks)
  local offen, gesehen = false, {}
  for _, b in ipairs(blocks) do
    local w = wegVon(b)
    if w then
      if not offen or gesehen[w] then
        gruppe, gesehen, offen = gruppe + 1, {}, true
      end
      gesehen[w] = true
      gefunden = true
      b.classes:insert("weg")
      b.attributes["data-weg"] = w
      b.attributes["data-weg-gruppe"] = tostring(gruppe)
      if w == "tr" then
        b.content:insert(1, pandoc.Div({ pandoc.Plain({ pandoc.Str("🖩 " .. (daten.laden().modell or "Taschenrechner")) }) },
          pandoc.Attr("", { "weg-modell" })))
      end
    else
      offen = false
    end
  end
  return blocks
end

return {
  { Blocks = function(blocks)
      if not quarto.doc.is_format("html") then return nil end
      return markieren(blocks)
    end },
  { Pandoc = function(doc)
      if not gefunden or not quarto.doc.is_format("html") then return doc end
      local lp = doc.meta.lernpfad
      local conf = {
        key = lp and lp.key and pandoc.utils.stringify(lp.key) or nil,
        hilfsmittel = doc.meta.hilfsmittel and pandoc.utils.stringify(doc.meta.hilfsmittel) or nil,
      }
      local json = pandoc.json.encode(conf):gsub("&", "&amp;"):gsub("'", "&#39;")
      quarto.doc.include_text("in-header", "<meta name=\"loesungsweg\" content='" .. json .. "'>")
      -- weg.js muss VOR py-exercise.js laufen (Lade-Tor lpPyGate): dieser Filter steht vor ctm-assessment
      quarto.doc.add_html_dependency({
        name = "loesungsweg",
        version = "0.1.0",
        scripts = { { path = "weg.js", afterBody = true } },
        stylesheets = { "weg.css" },
      })
      return doc
    end },
}
