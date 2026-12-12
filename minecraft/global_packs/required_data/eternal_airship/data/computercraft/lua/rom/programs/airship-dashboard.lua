-- Airship dashboard v4 (3rd advanced computer "bord", 3x2 monitor above it)
-- Shows: position, speed, mass, weather and contacts from the two fixed Create Radars.
-- Install: save this file as "startup.lua" on the dashboard computer.

local mon = peripheral.find("monitor")
assert(mon, "Monitor not found")
while not (ship and pcall(ship.getId)) do
  mon.setTextScale(0.5); mon.clear(); mon.setCursorPos(2, 2); mon.setTextColor(colors.orange); mon.write("Waiting for assembly...")
  sleep(2)
end

local LABELS = { PLAYER = "Player", VS2 = "Ship" }

local function line(y, color, text)
  mon.setCursorPos(2, y); mon.setTextColor(color); mon.write(text)
end

local function contacts(px, py, pz)
  local radars = { peripheral.find("create_radar:plane_radar") }
  local list, seen = {}, {}
  for _, r in ipairs(radars) do
    local ok, tracks = pcall(r.getTracks)
    if ok and tracks then
      for _, t in ipairs(tracks) do
        local p = t.position or {}
        local key = tostring(t.id or "") .. tostring(t.entityType or "")
        if p.x and not seen[key] then
          seen[key] = true
          local d = math.sqrt((p.x-px)^2 + (p.y-py)^2 + (p.z-pz)^2)
          list[#list+1] = { d = d, cat = tostring(t.category or "?"), kind = tostring(t.entityType or "?") }
        end
      end
    end
  end
  table.sort(list, function(a, b) return a.d < b.d end)
  return list
end

while true do
  -- measure everything first (peripheral calls take time), then draw at once: no flicker
  local p = ship.getWorldspacePosition()
  local v = ship.getVelocity()
  local speed = math.sqrt(v.x^2 + v.z^2)
  local okm, m = pcall(ship.getMass)
  local env = peripheral.find("environmentDetector")
  local weather
  if env then
    weather = "Clear"
    if select(2, pcall(env.isThunder)) == true then weather = "Thunderstorm!"
    elseif select(2, pcall(env.isRaining)) == true then weather = "Rain" end
  end
  local c = contacts(p.x, p.y, p.z)

  mon.setTextScale(0.5); mon.setBackgroundColor(colors.black); mon.clear()
  line(1, colors.orange, "DASHBOARD")
  line(2, colors.white, string.format("Pos %d %d %d", math.floor(p.x), math.floor(p.y), math.floor(p.z)))
  line(3, colors.white, string.format("Speed %.1f b/s  Vert %.1f", speed, v.y))
  if okm and m then line(4, colors.white, string.format("Mass %d t", math.floor(m / 1000))) end
  if weather then line(5, weather == "Thunderstorm!" and colors.red or colors.lightBlue, "Weather: " .. weather) end
  line(7, colors.yellow, string.format("Radar: %d contact(s)", #c))
  local _, h = mon.getSize()
  for i = 1, math.min(#c, h - 8) do
    local t = c[i]
    local name = LABELS[t.cat] or (t.kind:gsub("^entity%.[^.]+%.", ""):gsub("^.*:", ""))
    line(7 + i, t.cat == "HOSTILE" and colors.red or colors.lightGray, string.format("%-12s %4d b", name:sub(1, 12), math.floor(t.d)))
  end
  sleep(1)
end
