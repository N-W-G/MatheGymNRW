-- daten.lua – liest taschenrechner.yml (im Projektordner): EINZIGE Stelle für Modell und Befehle.
-- Bewusst kein YAML über Pandoc: Pandoc würde die Befehle als Markdown deuten (^, *, _ …).
-- Erlaubt ist nur:  feld: wert  |  befehle:  |  "  kuerzel:"  |  "    feld: 'wert'"  |  # Kommentar
local M = {}

local function wert(v)
  v = v:gsub("%s+$", "")
  local q = v:match("^'(.*)'$")
  if q then return (q:gsub("''", "'")) end
  return v:match('^"(.*)"$') or v
end

function M.laden()
  if M.daten then return M.daten end
  local pfad = (quarto.project.directory or ".") .. "/taschenrechner.yml"
  local f = io.open(pfad, "r")
  if not f then error("taschenrechner.yml fehlt (" .. pfad .. ")") end
  local d, befehl, nr = { befehle = {} }, nil, 0
  for zeile in f:lines() do
    nr = nr + 1
    zeile = zeile:gsub("\r$", "")
    if not zeile:match("^%s*#") and not zeile:match("^%s*$") then
      local k, v = zeile:match("^    ([%w_-]+):%s*(.*)$")
      if k and befehl then
        befehl[k] = wert(v)
      else
        local name = zeile:match("^  ([%w_-]+):%s*$")
        if name then
          befehl = {}
          d.befehle[name:lower()] = befehl
        else
          k, v = zeile:match("^([%w_-]+):%s*(.*)$")
          if not k then error("taschenrechner.yml, Zeile " .. nr .. " nicht lesbar: " .. zeile) end
          befehl = nil
          if k ~= "befehle" then d[k] = wert(v) end
        end
      end
    end
  end
  f:close()
  M.daten = d
  return d
end

return M
