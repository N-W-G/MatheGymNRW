-- zufall.lua – Zufallsaufgaben für math-exercise, schnell beim Rendern erzeugt.
--
-- Aus einer Regel werden beim Rendern N Varianten ausgewürfelt (deterministisch je
-- Label) und als handgeschriebener Pool (`#| pool: true`) an math-exercise
-- weitergegeben. Optional bekommt jede Variante ihre eigene Musterlösung.
--
--   ```{math-exercise}
--   #| label: k5-rechnen-div-3
--   #| field-labels: Ergebnis, Rest
--   #| varianten: 30                  ← optional, Standard 30
--   #| zufall: |
--   #|   b = 3..9                       ← ganze Zahl von 3 bis 9
--   #|   q = 102..199
--   #|   r = 1..8
--   #|   x = 0.5..4.5 schritt 0.5       ← mit Schrittweite
--   #|   n = {12, 15, 20}               ← Auswahl aus einer Liste (auch Texte: {"Lena", "Tom"})
--   #|   a = b*q + r                    ← abgeleiteter Wert (Lua-Ausdruck, // = ganzzahlig teilen)
--   #|   bedingung: r < b               ← sonst neu würfeln (mehrere erlaubt)
--   Berechne $ {{a}} : {{b}} $.  Ergebnis: _[{{q}}] Rest _[{{r}}]
--   #| loesung
--   $ {{a}} : {{b}} = {{q}} $ Rest $ {{r}} $, Probe: …
--   ```
--
-- `{{ausdruck}}` wird je nach Stelle formatiert: in $…$ mit `\,` als Tausender-
-- trennung und `{,}` als Komma, im Text mit schmalem Leerzeichen und Komma, in
-- Antwortfeldern `_[…]` roh (Punkt als Dezimaltrenner). `{{ausdruck|2}}` = genau
-- 2 Nachkommastellen. Funktionen: floor, ceil, abs, min, max, sqrt, round(x, n),
-- ggT, kgV (auch klein: ggt, kgv). Steht nach der Aufgabe ein `.hint`, kommt die Lösung dahinter.

local STANDARD_VARIANTEN = 30
local NBSP = "\u{202F}"   -- schmales geschütztes Leerzeichen

local function fail(msg) error("zufall: " .. msg, 0) end

-- ---------------------------------------------------------------- Zufall
-- xorshift64* – deterministisch, unabhängig von math.random anderer Filter
local function rng(seedText)
  local s = 0x9E3779B97F4A7C15
  for i = 1, #seedText do s = (s ~ seedText:byte(i)) * 0x100000001B3 end
  if s == 0 then s = 1 end
  return function(n)        -- ganze Zahl 0 … n-1
    s = s ~ (s >> 12); s = s ~ (s << 25); s = s ~ (s >> 27)
    local v = (s * 0x2545F4914F6CDD1D) >> 11   -- 53 Bit, nicht negativ
    return v % n
  end
end

-- ---------------------------------------------------------------- Ausdrücke
local function ggt(a, b) a, b = math.abs(a), math.abs(b); while b ~= 0 do a, b = b, a % b end; return a end
local ENV_BASIS = {
  floor = math.floor, ceil = math.ceil, abs = math.abs, min = math.min, max = math.max,
  sqrt = math.sqrt, pi = math.pi,
  -- round(x, n): n Nachkommastellen; n < 0 rundet auf Zehner (−1), Hunderter (−2) …
  round = function(x, n)
    n = n or 0
    if n <= 0 then local f = math.tointeger(10 ^ -n); return math.floor(x / f + 0.5) * f end
    local f = 10 ^ n; return math.floor(x * f + 0.5) / f
  end,
  ggt = ggt, kgv = function(a, b) return math.abs(a * b) // ggt(a, b) end,
  ggT = ggt, kgV = function(a, b) return math.abs(a * b) // ggt(a, b) end,   -- Schreibweise wie im Unterricht
  tostring = tostring,
}

-- Ausdruck → Code; Syntax wird sofort geprüft, ausgewertet wird je Variante
local function compile(expr, where)
  local code = "return " .. expr:gsub("!=", "~=")
  local _, err = load(code, "=" .. where, "t", {})
  if err then fail(where .. ": " .. err) end
  return code
end

local function eval(code, env, where)
  local fn = load(code, "=" .. where, "t", env)
  local ok, v = pcall(fn)
  if not ok then fail(where .. ": " .. tostring(v)) end
  if v == nil then fail(where .. ": ergibt keinen Wert (Tippfehler im Namen?)") end
  return v
end

-- ---------------------------------------------------------------- Regel lesen
local function trimmed(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end

local function parseRegel(lines, label)
  local regel = {}
  for _, line in ipairs(lines) do
    local l = trimmed(line)
    if l ~= "" and not l:match("^%-%-") then
      local cond = l:match("^bedingung:%s*(.+)$")
      if cond then
        regel[#regel + 1] = { art = "bedingung", fn = compile(cond, label .. " bedingung"), text = cond }
      else
        local name, rest = l:match("^([%a_][%w_]*)%s*=%s*(.+)$")
        if not name then fail(label .. ": Zeile nicht verstanden: " .. l) end
        local a, b, s = rest:match("^(%-?%d+%.?%d*)%s*%.%.%s*(%-?%d+%.?%d*)%s*schritt%s*(%d+%.?%d*)$")
        if not a then a, b = rest:match("^(%-?%d+%.?%d*)%s*%.%.%s*(%-?%d+%.?%d*)$") end
        if a then
          a, b, s = tonumber(a), tonumber(b), tonumber(s or 1)
          local n = math.floor((b - a) / s + 1e-9) + 1
          if n < 1 then fail(label .. ": leerer Bereich bei " .. name) end
          local ganz = math.type(a) == "integer" and math.type(s) == "integer"
          regel[#regel + 1] = { art = "bereich", name = name, a = a, s = s, n = n, ganz = ganz }
        elseif rest:match("^{.*}$") then
          local fn = compile(rest, label .. " " .. name)
          regel[#regel + 1] = { art = "liste", name = name, fn = fn }
        else
          regel[#regel + 1] = { art = "wert", name = name, fn = compile(rest, label .. " " .. name) }
        end
      end
    end
  end
  return regel
end

local function wuerfle(regel, zufall, label)
  local env = setmetatable({}, { __index = ENV_BASIS })
  for _, r in ipairs(regel) do
    if r.art == "bereich" then
      local k = zufall(r.n)
      local v = r.a + k * r.s
      if r.ganz then v = math.tointeger(v) else v = math.floor(v * 1e9 + 0.5) / 1e9 end
      env[r.name] = v
    elseif r.art == "liste" then
      local liste = eval(r.fn, env, label .. " " .. r.name)
      if type(liste) ~= "table" or #liste == 0 then fail(label .. ": leere Liste bei " .. r.name) end
      env[r.name] = liste[zufall(#liste) + 1]
    elseif r.art == "wert" then
      env[r.name] = eval(r.fn, env, label .. " " .. r.name)
    else
      if not eval(r.fn, env, label .. " bedingung " .. r.text) then return nil end
    end
  end
  return env
end

-- ---------------------------------------------------------------- Formatieren
local function zahlText(v, stellen)
  if type(v) ~= "number" then return nil end
  if stellen then return string.format("%." .. stellen .. "f", v) end
  if math.type(v) == "integer" then return string.format("%d", v) end
  if v == math.floor(v) and math.abs(v) < 2^53 then return string.format("%d", math.tointeger(v)) end
  local t = string.format("%.10f", v):gsub("0+$", ""):gsub("%.$", "")
  return t
end

local function gruppiere(ganz, trenner)
  local neg = ganz:sub(1, 1) == "-"
  if neg then ganz = ganz:sub(2) end
  if #ganz >= 4 then
    ganz = ganz:reverse():gsub("(%d%d%d)", "%1\0"):reverse():gsub("^%z", ""):gsub("%z", trenner)
  end
  return (neg and "-" or "") .. ganz
end

-- art: "antwort" | "mathe" | "text"
local function formatiere(v, art, stellen)
  if type(v) == "boolean" then return v and "ja" or "nein" end
  local t = zahlText(v, stellen)
  if not t then return tostring(v) end
  if art == "antwort" then return t end
  local ganz, rest = t:match("^(%-?%d+)%.?(%d*)$")
  if not ganz then return t end
  if art == "mathe" then
    return gruppiere(ganz, "\\,") .. (rest ~= "" and ("{,}" .. rest) or "")
  end
  local s = gruppiere(ganz, NBSP) .. (rest ~= "" and ("," .. rest) or "")
  return (s:gsub("^%-", "−"))
end

-- Ersetzt {{…}} in einer Vorlage; erkennt dabei $…$ und Antwortfelder _[…].
local function fuelle(vorlage, env, label)
  local out, i, n = {}, 1, #vorlage
  local inMathe, tiefe = false, 0      -- tiefe > 0: innerhalb eines Antwortfelds
  while i <= n do
    local c = vorlage:sub(i, i)
    if vorlage:sub(i, i + 1) == "{{" then
      local j = vorlage:find("}}", i + 2, true)
      if not j then fail(label .. ": '{{' ohne '}}'") end
      local inhalt = vorlage:sub(i + 2, j - 1)
      local expr, stellen = inhalt:match("^(.-)|%s*(%d+)%s*$")
      expr = expr or inhalt
      local v = eval(compile(expr, label .. " {{" .. expr .. "}}"), env, label .. " {{" .. expr .. "}}")
      local art = tiefe > 0 and "antwort" or (inMathe and "mathe" or "text")
      local text = formatiere(v, art, tonumber(stellen))
      -- „1x“ schreibt niemand: Vorfaktor 1 bzw. −1 direkt vor einer Variablen weglassen (nur in Formeln)
      if art == "mathe" and not stellen and (v == 1 or v == -1) then
        local danach = vorlage:sub(j + 2)
        if danach:match("^%s*[xyabt]%f[%A]") or danach:match("^%(x") then text = v == 1 and "" or "-" end
      end
      out[#out + 1] = text
      i = j + 2
    else
      if c == "\\" then
        out[#out + 1] = vorlage:sub(i, i + 1); i = i + 2
      else
        if tiefe == 0 and c == "$" then inMathe = not inMathe
        elseif tiefe == 0 and not inMathe and c == "[" and (vorlage:sub(i - 1, i - 1) == "_"
            or vorlage:sub(i - 3, i - 1) == "vec" or vorlage:sub(i - 3, i - 1) == "mat") then tiefe = 1
        elseif tiefe > 0 and c == "[" then tiefe = tiefe + 1
        elseif tiefe > 0 and c == "]" then tiefe = tiefe - 1 end
        out[#out + 1] = c; i = i + 1
      end
    end
  end
  return table.concat(out)
end

-- ---------------------------------------------------------------- Block umbauen
local function zerlege(text)
  local lines = {}
  for line in (text:gsub("\r\n", "\n") .. "\n"):gmatch("([^\n]*)\n") do lines[#lines + 1] = line end
  local opts, regelZeilen, hatZufall, label, anzahl = {}, {}, false, nil, STANDARD_VARIANTEN
  local i = 1
  while i <= #lines and lines[i]:match("^#|") do
    local key, value = lines[i]:match("^#|%s?([%w%-]+):%s*(.-)%s*$")
    if key == "zufall" then
      hatZufall = true
      i = i + 1
      while i <= #lines and lines[i]:match("^#|%s%s+%S") do
        regelZeilen[#regelZeilen + 1] = lines[i]:gsub("^#|", ""); i = i + 1
      end
    else
      if key == "varianten" then anzahl = tonumber(value) or anzahl
      else
        if key == "label" then label = value end
        opts[#opts + 1] = lines[i]
      end
      i = i + 1
    end
  end
  if not hatZufall then return nil end
  local frage, loesung, ziel = {}, {}, nil
  ziel = frage
  for k = i, #lines do
    if lines[k]:match("^#|%s*loesung%s*$") then ziel = loesung else ziel[#ziel + 1] = lines[k] end
  end
  return {
    opts = opts, regel = regelZeilen, label = label or "?", anzahl = anzahl,
    frage = trimmed(table.concat(frage, "\n")), loesung = trimmed(table.concat(loesung, "\n")),
  }
end

local function baue(block)
  local d = zerlege(block.text)
  if not d then return nil end
  if d.label == "?" then fail("Zufallsaufgabe ohne #| label:") end
  local regel = parseRegel(d.regel, d.label)
  local zufall = rng(d.label)
  local aufgaben, loesungen, gesehen = {}, {}, {}
  local versuche = 0
  while #aufgaben < d.anzahl and versuche < d.anzahl * 400 do
    versuche = versuche + 1
    local env = wuerfle(regel, zufall, d.label)
    if env then
      local frage = fuelle(d.frage, env, d.label)
      if not gesehen[frage] then
        gesehen[frage] = true
        if frage:match("\n%-%-%-%s*\n") then fail(d.label .. ": Aufgabentext darf keine Zeile '---' enthalten") end
        aufgaben[#aufgaben + 1] = frage
        if d.loesung ~= "" then loesungen[#loesungen + 1] = fuelle(d.loesung, env, d.label) end
      end
    end
  end
  if #aufgaben == 0 then fail(d.label .. ": keine Variante erfüllt die Bedingungen") end
  if #aufgaben < d.anzahl then
    io.stderr:write("zufall: " .. d.label .. ": nur " .. #aufgaben .. " von " .. d.anzahl .. " Varianten gefunden\n")
  end
  local opts = {}
  for _, o in ipairs(d.opts) do opts[#opts + 1] = o end
  opts[#opts + 1] = "#| pool: true"
  local text = table.concat(opts, "\n") .. "\n" .. table.concat(aufgaben, "\n---\n")
  local neu = pandoc.CodeBlock(text, block.attr)
  if #loesungen == 0 then return neu, nil end
  local kinder = {}
  for k, l in ipairs(loesungen) do
    kinder[#kinder + 1] = pandoc.Div(pandoc.read(l, "markdown").blocks,
      pandoc.Attr("", { "zufall-loesung", k == 1 and "aktiv" or nil }, { { "data-n", tostring(k) } }))
  end
  local huelle = pandoc.Div(kinder, pandoc.Attr("", { "zufall-loesungen" }, { { "data-fuer", d.label } }))
  return neu, pandoc.Div({ huelle }, pandoc.Attr("", { "solution" }))
end

local benutzt = false

local function istAufgabe(b)
  return b.t == "CodeBlock" and b.classes:includes("{math-exercise}") and b.text:find("#|%s?zufall:")
end

-- „#| loesung“ geht auch ohne #| zufall: – sonst stünde die Lösung offen in der Aufgabe
local function baueFest(block)
  local frage, loesung, ziel = {}, {}, nil
  ziel = frage
  for line in (block.text:gsub("\r\n", "\n") .. "\n"):gmatch("([^\n]*)\n") do
    if line:match("^#|%s*loesung%s*$") then ziel = loesung else ziel[#ziel + 1] = line end
  end
  local text = trimmed(table.concat(loesung, "\n"))
  return pandoc.CodeBlock(trimmed(table.concat(frage, "\n")), block.attr),
    text ~= "" and pandoc.Div(pandoc.read(text, "markdown").blocks, pandoc.Attr("", { "solution" })) or nil
end

local function istFest(b)
  if b.t ~= "CodeBlock" or not b.classes:includes("{math-exercise}") then return false end
  return ("\n" .. b.text):find("\n#|%s*loesung%s*\r?\n") ~= nil
end

return {
  {
    Blocks = function(blocks)
      local out, i, geaendert = {}, 1, false
      while i <= #blocks do
        local b = blocks[i]
        local zufaellig = istAufgabe(b)
        if zufaellig or istFest(b) then
          local neu, loesung
          if zufaellig then neu, loesung = baue(b) else neu, loesung = baueFest(b) end
          out[#out + 1] = neu
          i = i + 1
          benutzt, geaendert = benutzt or zufaellig, true
          -- Hinweise direkt nach der Aufgabe bleiben davor, die Lösung kommt dahinter
          while i <= #blocks and blocks[i].t == "Div" and blocks[i].classes:includes("hint") do
            out[#out + 1] = blocks[i]; i = i + 1
          end
          if loesung then out[#out + 1] = loesung end
        else
          out[#out + 1] = b; i = i + 1
        end
      end
      if geaendert then return out end
    end,
    Pandoc = function(doc)
      if benutzt and quarto.doc.is_format("html") then
        quarto.doc.add_html_dependency({
          name = "zufall", version = "0.1.0",
          scripts = { { path = "zufall.js" } }, stylesheets = { "zufall.css" },
        })
      end
      return doc
    end,
  },
}
