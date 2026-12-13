--[[
Funktionsplotter: ```{plotter} … ``` wird zu einem Platzhalter, den funktionsplotter.js aufbaut.

  ```{plotter}
  #| bereich: -5, 5, -3, 7        (xmin, xmax, ymin, ymax)
  #| hoehe: 420                   (Pixel)
  #| skizze: true                 (Knopf „Skizzieren“ anbieten, Standard true)
  #| bearbeiten: true             (Funktionen ändern/hinzufügen, Standard true)
  #| seitenleiste: offen          (offen | zu)
  #| werte: f                     (bei dieser Funktion „Werte durchgehen“ gleich öffnen)
  #| parameter: f                 (bei dieser Funktion die Parameter gleich öffnen)
  f(x) = 2x + 1
  g(x) = m*x + b | m = 0.5, b = -1
  ```

Jede Zeile ohne #| ist eine Funktion; Parameter-Startwerte nach „|“.
JSXGraph (LGPL/MIT) liegt in lib/.
]]

local used = false

local function trim(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end

local function parse(text)
  local opts, funcs = {}, {}
  for line in (text .. "\n"):gmatch("([^\r\n]*)\n") do
    local k, v = line:match("^#|%s*([%w%-]+)%s*:%s*(.-)%s*$")
    if k then
      opts[k] = v
    elseif trim(line) ~= "" then
      table.insert(funcs, trim(line))
    end
  end
  return opts, funcs
end

local function dependencies()
  if used then return end
  used = true
  quarto.doc.add_html_dependency({
    name = "jsxgraphcore", version = "1.14.2",
    scripts = { "lib/jsxgraphcore.js" }, stylesheets = { "lib/jsxgraph.css" },
  })
  quarto.doc.add_html_dependency({
    name = "funktionsplotter", version = "0.1.0",
    scripts = { { path = "funktionsplotter.js", afterBody = true } },
    stylesheets = { "funktionsplotter.css" },
  })
end

return {
  {
    CodeBlock = function(el)
      if not (el.classes:includes("plotter") or el.classes:includes("{plotter}")) then return nil end
      if not quarto.doc.is_format("html") then
        return pandoc.Para({ pandoc.Emph({ pandoc.Str("[Interaktiver Funktionsplotter – nur in der HTML-Fassung]") }) })
      end
      dependencies()
      local opts, funcs = parse(el.text)
      local conf = { functions = funcs, options = opts }
      local json = pandoc.json.encode(conf):gsub("&", "&amp;"):gsub("'", "&#39;")
      return pandoc.RawBlock("html", "<div class=\"fp-plotter\" data-config='" .. json .. "'></div>")
    end,
  },
}
