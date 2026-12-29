-- check_comp.lua: read-only health check of a Fusion comp (run with fusion_run).
-- Reports, per Merge3D: what feeds each scene input; 3D nodes whose output goes nowhere (orphans);
-- per plane: Translate Z keys read as show/hide frames (Z < 0 = parked under the map, or Z >= hide_z = old
-- parking behind the camera: hidden).
-- Args (top-level fields of the fusion_run request): prefix = "S1Fa_" limits to node names starting with it;
-- hide_z = 10 (default). Safe: only Number inputs are read; scene inputs use GetConnectedOutput only.
function(ctx)
  local comp = ctx.comp
  local a = ctx.args or {}
  local prefix = a.prefix or ""
  local hide_z = a.hide_z or 10
  local function want(name) return prefix == "" or string.sub(name, 1, #prefix) == prefix end
  local out = { merges = {}, orphans = {}, planes = {}, comp_type = "2D", merges2d = {}, dangling = {} }
  local function safe(f, ...)
    local ok, value = pcall(f, ...)
    if ok then return value end
  end
  local tools = comp:GetToolList(false)
  for _, t in pairs(tools) do
    local name = t.Name
    local id = t:GetAttrs().TOOLS_RegID
    if id:find("3D", 1, true) then out.comp_type = "3D" end
    if want(name) then
      if id == "Merge" or id == "MultiMerge" then
        local missing, found = {}, {}
        for _, inp in pairs(safe(t.GetInputList, t) or {}) do
          local iid = (safe(inp.GetAttrs, inp) or {}).INPS_ID or ""
          if iid == "Background" or iid == "Foreground" or iid:match("^Layer%d+%.Foreground$") then
            found[iid] = true
            if not safe(inp.GetConnectedOutput, inp) then missing[#missing+1] = iid end
          end
        end
        for _, iid in ipairs(id == "Merge" and {"Background", "Foreground"} or {"Background"}) do
          if not found[iid] then missing[#missing+1] = iid end
        end
        table.sort(missing)
        out.merges2d[name] = missing
      end
      local outputs = safe(t.GetOutputList, t) or {}
      local hasOutput, used = false, false
      for _, output in pairs(outputs) do
        hasOutput = true
        local consumers = safe(output.GetConnectedInputs, output)
        if consumers and next(consumers) then used = true end
      end
      -- MediaOut/Saver are intentional endpoints, not dangling tools.
      if hasOutput and not used and id ~= "MediaOut" and id ~= "Saver" then out.dangling[#out.dangling+1] = name end
    end
    if id == "Merge3D" and want(name) then
      local feeds = {}
      for _, inp in pairs(t:GetInputList()) do
        local iid = inp:GetAttrs().INPS_ID
        if string.match(iid, "^SceneInput%d+$") then
          local src = inp:GetConnectedOutput()
          if src then feeds[#feeds + 1] = iid .. "=" .. src:GetTool().Name end
        end
      end
      table.sort(feeds)
      out.merges[name] = feeds
    end
    if want(name) and (id == "ImagePlane3D" or id == "Shape3D" or id == "Merge3D" or id == "Text3D") then
      local used = false
      for _, o in pairs(t:GetOutputList()) do
        local c = o:GetConnectedInputs()
        if c and next(c) then used = true end
      end
      if not used then out.orphans[#out.orphans + 1] = name end
    end
    if want(name) and (id == "ImagePlane3D" or id == "Shape3D" or id == "Text3D") then
      local zin = t["Transform3DOp.Translate.Z"]
      local src = zin and zin:GetConnectedOutput()
      if src then
        local sp = src:GetTool()
        if sp and sp:GetAttrs().TOOLS_RegID == "BezierSpline" then
          local keys = sp:GetKeyFrames()
          local fr = {}
          for f, _ in pairs(keys) do fr[#fr + 1] = f end
          table.sort(fr)
          local events, prev = {}, nil
          for _, f in ipairs(fr) do
            local k = keys[f]
            local v = type(k) == "table" and (k[1] or k.Value) or k
            local state = (v ~= nil and (v < 0 or v >= hide_z)) and "hide" or "show"
            if state ~= prev then events[#events + 1] = state .. "@" .. f; prev = state end
          end
          out.planes[name] = table.concat(events, " ")
        end
      end
    end
  end
  table.sort(out.dangling)
  table.sort(out.orphans)
  return out
end
