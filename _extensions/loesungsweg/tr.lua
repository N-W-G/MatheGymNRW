-- tr.lua – Shortcode für Taschenrechner-Befehle aus taschenrechner.yml.
--   {{< tr modell >}}                         -> Modellname
--   {{< tr binomcdf >}}                       -> Befehl mit Platzhaltern
--   {{< tr binomcdf 20 0.3 0 8 >}}            -> Befehl mit eingesetzten Werten
--   {{< tr solve "x^2=4" x menue=true >}}     -> zusätzlich der Menüweg
-- Unbekanntes Kürzel oder zu viele Argumente brechen das Rendern mit Meldung ab.
local daten = dofile(quarto.utils.resolve_path("daten.lua"))

return {
  ["tr"] = function(args, kwargs)
    local d = daten.laden()
    if #args == 0 then error("{{< tr >}}: Kürzel fehlt") end
    local key = pandoc.utils.stringify(args[1])
    if key == "modell" then return pandoc.Str(d.modell or "?") end
    local b = d.befehle[key:lower()]
    if not b then
      error("{{< tr " .. key .. " >}}: unbekanntes Kürzel (nicht in taschenrechner.yml)")
    end
    local namen = {}
    for n in (b.argumente or ""):gmatch("[^;]+") do namen[#namen + 1] = (n:gsub("^%s+", ""):gsub("%s+$", "")) end
    if #args - 1 > #namen then
      error("{{< tr " .. key .. " >}}: zu viele Argumente (höchstens " .. #namen .. ")")
    end
    local befehl = (b.befehl or ""):gsub("{(%d+)}", function(i)
      i = tonumber(i)
      if args[i + 1] then return pandoc.utils.stringify(args[i + 1]) end
      return "⟨" .. (namen[i] or "?") .. "⟩"
    end)
    local out = {}
    if befehl ~= "" then out[1] = pandoc.Code(befehl, pandoc.Attr("", { "tr-cmd" })) end
    local menue = kwargs["menue"] and pandoc.utils.stringify(kwargs["menue"]) or ""
    if (menue == "true" or befehl == "") and b.menue then
      if #out > 0 then out[#out + 1] = pandoc.Space() end
      out[#out + 1] = pandoc.Span({ pandoc.Str("(" .. b.menue .. ")") }, pandoc.Attr("", { "tr-menue" }))
    end
    return pandoc.Span(out, pandoc.Attr("", { "tr" }))
  end,
}
