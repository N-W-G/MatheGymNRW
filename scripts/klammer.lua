-- „a) …“ bleibt „a) …“: Pandoc macht daraus sonst eine Liste, die als „a.“ erscheint.
-- Jeder Teil steht auf einer eigenen Zeile, auch „a) … b) … c) …“ in einer Quellzeile.
local abc = "abcdefghijklmnopqrstuvwxyz"

-- ersetzt den Zwischenraum vor „b)“, „c)“ … (nur in dieser Reihenfolge) durch einen Zeilenumbruch
local function umbrechen(inlines, ab)
  local n = ab + 1
  for i = 2, #inlines do
    local x, v = inlines[i], inlines[i - 1]
    if x.t == "Str" and x.text == abc:sub(n, n) .. ")" and (v.t == "Space" or v.t == "SoftBreak") then
      inlines[i - 1] = pandoc.LineBreak()
      n = n + 1
    end
  end
  return n
end

function OrderedList(liste)
  if liste.delimiter ~= "OneParen" or liste.style ~= "LowerAlpha" then return nil end
  local bloecke, nr = {}, liste.start
  for _, eintrag in ipairs(liste.content) do
    local marke = abc:sub(nr, nr) .. ")"
    local erster = eintrag[1]
    if erster and (erster.t == "Plain" or erster.t == "Para") then
      local inl = erster.content
      inl:insert(1, pandoc.Space())
      inl:insert(1, pandoc.Str(marke))
      nr = umbrechen(inl, nr)
      eintrag[1] = pandoc.Para(inl)
    else
      table.insert(eintrag, 1, pandoc.Para({ pandoc.Str(marke) }))
      nr = nr + 1
    end
    for _, b in ipairs(eintrag) do bloecke[#bloecke + 1] = b end
  end
  return pandoc.Div(bloecke, pandoc.Attr("", { "klammer-liste" }))
end
