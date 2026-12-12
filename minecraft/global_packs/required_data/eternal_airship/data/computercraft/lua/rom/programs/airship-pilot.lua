-- Airship autopilot (final version) (CC:Tweaked + CC Eureka + CC:VS + Advanced Peripherals)
-- Advanced computer touching the ship helm, advanced monitor connected (directly or through a wired modem).
-- Install: save this file as "startup.lua" on the pilot computer.
-- v2: heading read from the ship's real orientation (no zigzag), damped turning.
-- v3: chat announcements (Chat Box) and stop when nobody is aboard (Player Detector).
-- v4: everything in English; chat messages only go to players near the airship.
-- final: no self-assembly; the heading is read from "pilot.cal" (written once, delete it to recalibrate).

-- Destinations: edit the file "destinations.txt" on this computer, one per line: Name x z
-- (created with examples on first start; type "edit destinations.txt" to change it).
-- Or from the game chat (players near the ship only), with the Chat Box:
--   $airship help | list | add <name> [x z] | set <name> <x> <z> | rename <old> = <new>
--   $airship del <name> | go <name> | stop
--   "add <name>" without coordinates saves the ship's current position.
local DEST_FILE = "destinations.txt"
if not fs.exists(DEST_FILE) then
  local h = fs.open(DEST_FILE, "w")
  h.writeLine("Home 0 0")
  h.writeLine("Mine 500 -300")
  h.writeLine("Farm -400 250")
  h.close()
end
local DESTINATIONS = {}
do
  local h = fs.open(DEST_FILE, "r")
  for line in h.readLine do
    local name, x, z = line:match("^%s*(.-)%s+(-?%d+%.?%d*)%s+(-?%d+%.?%d*)%s*$")
    if name and name ~= "" then DESTINATIONS[#DESTINATIONS+1] = { name = name, x = tonumber(x), z = tonumber(z) } end
  end
  h.close()
end
if #DESTINATIONS == 0 then DESTINATIONS = { { name = "Spawn", x = 0, z = 0 } } end

local CRUISE_ALTITUDE = 180   -- cruising altitude (y)
local ARRIVAL_RADIUS  = 25    -- arrival radius (blocks)
local TURN_GAIN       = 0.9   -- turning strength (smaller = smoother)
local TURN_DAMPING    = 0.6   -- turning brake (bigger = less zigzag)
local TOLERANCE       = math.rad(4) -- heading error ignored
local ALLOW_EMPTY     = false -- true = the ship may fly with nobody aboard
local ABOARD_RADIUS   = 40    -- distance (blocks) from the ship centre to count as "aboard"
local CHAT_RADIUS     = 64    -- only players closer than this get the airship's chat messages
local CHAT_PREFIX     = "Airship"

local helm  = peripheral.find("vs_eureka:ship_helm") or peripheral.find("ship_helm")
local mon   = peripheral.find("monitor")
local chat  = peripheral.find("chatBox")
local radar = peripheral.find("playerDetector")
assert(helm, "Ship helm not found: the computer must touch the helm.")

-- Wait until the ship is assembled (helm > Assemble).
while not (ship and pcall(ship.getId)) do
  if mon then mon.setTextScale(0.5); mon.clear(); mon.setCursorPos(2, 2); mon.setTextColor(colors.orange); mon.write("Waiting for assembly...") end
  sleep(2)
end

local function clamp(v, a, b) return math.max(a, math.min(b, v)) end
local function wrap(a) while a > math.pi do a = a - 2*math.pi end while a < -math.pi do a = a + 2*math.pi end return a end
local function pos() local p = ship.getWorldspacePosition(); return p.x, p.y, p.z end

-- Players closer than "radius" to the ship (nil if there is no player detector).
local function playersNear(radius)
  if not radar then return nil end
  local ok, players = pcall(radar.getOnlinePlayers)
  if not ok or not players then return nil end
  local x, y, z = pos()
  local near = {}
  for _, name in ipairs(players) do
    local ok2, p = pcall(radar.getPlayerPos, name)
    if ok2 and p and p.x then
      local d = math.sqrt((p.x-x)^2 + (p.y-y)^2 + (p.z-z)^2)
      if d < radius then near[#near+1] = name end
    end
  end
  return near
end

-- Chat messages are queued and sent one by one (the Chat Box has a short cooldown).
local outbox = {}
local function announce(text) if chat then outbox[#outbox+1] = { text = text } end end
local function reply(player, text) if chat then outbox[#outbox+1] = { text = text, to = player } end end
local function chatSender()
  while true do
    local msg = table.remove(outbox, 1)
    if msg then
      local text = msg.text
      local targets = msg.to and { msg.to } or (playersNear(CHAT_RADIUS) or {})
      for _, name in ipairs(targets) do
        for _ = 1, 5 do
          local ok, sent = pcall(chat.sendMessageToPlayer, text, name, CHAT_PREFIX)
          if ok and sent then break end
          sleep(0.5)   -- cooldown: try again
        end
        sleep(1.05)
      end
    else
      sleep(0.25)
    end
  end
end

-- The 4 possible horizontal axes of the ship, read from its matrix (row or column).
local function axes()
  local m = ship.getTransformationMatrix()
  return {
    { m[1][1], m[3][1] }, { -m[1][1], -m[3][1] },   -- x column
    { m[1][3], m[3][3] }, { -m[1][3], -m[3][3] },   -- z column
    { m[1][1], m[1][3] }, { -m[1][1], -m[1][3] },   -- x row
    { m[3][1], m[3][3] }, { -m[3][1], -m[3][3] },   -- z row
  }
end

local CAL = "pilot.cal"
local forwardAxis, turnSign = nil, nil

local function heading()
  local a = axes()[forwardAxis]
  return math.atan2(a[2], a[1])
end

local target, status = nil, "Idle"

local function someoneAboard()
  if ALLOW_EMPTY then return true end
  local near = playersNear(ABOARD_RADIUS)
  if near == nil then return true end   -- no detector: never stop for that
  return #near > 0
end

local function draw()
  if not mon then return end
  mon.setTextScale(0.5); mon.setBackgroundColor(colors.black); mon.clear()
  mon.setCursorPos(2, 1); mon.setTextColor(colors.orange); mon.write("AUTOPILOT")
  mon.setCursorPos(2, 2); mon.setTextColor(colors.lightGray); mon.write(status)
  local _, h = mon.getSize()
  for i, d in ipairs(DESTINATIONS) do
    if 3 + i < h then
      mon.setCursorPos(2, 3 + i)
      mon.setTextColor(target == d and colors.yellow or colors.white)
      mon.write("> " .. d.name)
    end
  end
  mon.setCursorPos(2, h); mon.setTextColor(colors.red); mon.write("[ STOP ]")
end

-- Calibration: only if "pilot.cal" is missing (forward 4 s, then turn 3 s), then saved for good.
local function calibrate()
  if fs.exists(CAL) then
    local h = fs.open(CAL, "r"); forwardAxis = tonumber(h.readLine()); turnSign = tonumber(h.readLine()); h.close()
    if forwardAxis and turnSign then return end
  end
  status = "Calibrating..."; draw()
  local x0, _, z0 = pos(); helm.move(1, 0, 0); sleep(4)
  local x1, _, z1 = pos()
  local dx, dz = x1 - x0, z1 - z0
  local n = math.sqrt(dx*dx + dz*dz); if n < 0.5 then error("The ship does not move: engines out of fuel?") end
  local best, bi = -2, 1
  for i, a in ipairs(axes()) do
    local la = math.sqrt(a[1]^2 + a[2]^2)
    if la > 0.01 then local d = (a[1]*dx + a[2]*dz) / (la*n); if d > best then best, bi = d, i end end
  end
  forwardAxis = bi
  local c0 = heading(); helm.move(0.5, 1, 0); sleep(3); local c1 = heading()
  turnSign = (wrap(c1 - c0) > 0) and 1 or -1
  helm.move(0, 0, 0)
  local h = fs.open(CAL, "w"); h.writeLine(tostring(forwardAxis)); h.writeLine(tostring(turnSign)); h.close()
end

local function fly()
  local lastHeading = heading()
  announce("Departing for " .. target.name)
  local tick = 0
  while target do
    sleep(0.25)
    local dest = target
    if not dest then break end   -- STOP pressed while waiting
    tick = tick + 1
    if tick % 8 == 0 and not someoneAboard() then
      pcall(helm.move, 0, 0, 0); target = nil
      status = "Stopped: nobody aboard"; draw()
      announce("Nobody aboard: stopping here")
      break
    end
    local x, y, z = pos()
    local dx, dz = dest.x - x, dest.z - z
    local dist = math.sqrt(dx*dx + dz*dz)
    local up = clamp((CRUISE_ALTITUDE - y) / 8, -1, 1)
    if dist < ARRIVAL_RADIUS then
      helm.move(0, 0, up); status = "Arrived: " .. dest.name; target = nil; draw()
      announce("Arrived at " .. dest.name); break
    end
    local c = heading()
    local turnRate = wrap(c - lastHeading) / 0.25   -- rad/s
    lastHeading = c
    local err = wrap(math.atan2(dz, dx) - c)
    local turn = 0
    if math.abs(err) > TOLERANCE or math.abs(turnRate) > 0.05 then
      turn = clamp(err * TURN_GAIN - turnRate * TURN_DAMPING, -1, 1) * turnSign
    end
    local forward = 1
    if math.abs(err) > 0.8 then forward = 0.2 elseif math.abs(err) > 0.3 then forward = 0.6 end
    if dist < 80 then forward = forward * math.max(0.3, dist / 80) end
    if target ~= dest then break end
    helm.move(forward, turn, up)
    status = string.format("%s: %d blocks, alt %d", dest.name, math.floor(dist), math.floor(y))
    draw()
  end
end

local function saveDestinations()
  local h = fs.open(DEST_FILE, "w")
  for _, d in ipairs(DESTINATIONS) do h.writeLine(string.format("%s %d %d", d.name, math.floor(d.x), math.floor(d.z))) end
  h.close()
end

local function findDest(name)
  name = (name or ""):lower()
  for i, d in ipairs(DESTINATIONS) do if d.name:lower() == name then return d, i end end
end

local MAX_SHOWN = 8
local HELP = {
  "$airship list - show destinations",
  "$airship add <name> [x z] - add (no x z = ship position)",
  "$airship set <name> <x> <z> - move a destination",
  "$airship rename <old> = <new>",
  "$airship del <name> - delete",
  "$airship go <name> / $airship stop",
}

local function command(player, text)
  local cmd, rest = text:match("^%$airship%s*(%S*)%s*(.-)%s*$")
  if not cmd then return end
  cmd = cmd:lower()
  local near = playersNear(CHAT_RADIUS)
  if near then
    local ok = false
    for _, n in ipairs(near) do if n == player then ok = true end end
    if not ok then reply(player, "You must be near the airship to command it."); return end
  end
  if cmd == "" or cmd == "help" then
    for _, l in ipairs(HELP) do reply(player, l) end
  elseif cmd == "list" then
    if #DESTINATIONS == 0 then reply(player, "No destinations.") end
    for i, d in ipairs(DESTINATIONS) do reply(player, string.format("%d. %s (%d, %d)", i, d.name, math.floor(d.x), math.floor(d.z))) end
  elseif cmd == "add" or cmd == "set" then
    local name, x, z = rest:match("^(.-)%s+(-?%d+%.?%d*)%s+(-?%d+%.?%d*)$")
    if not name and cmd == "add" and rest ~= "" then
      local px, _, pz = pos(); name, x, z = rest, px, pz
    end
    x, z = tonumber(x), tonumber(z)
    if not name or name == "" or not x then reply(player, "Usage: $airship " .. cmd .. " <name> <x> <z>"); return end
    local d = findDest(name)
    if cmd == "add" and d then reply(player, name .. " already exists: use $airship set"); return end
    if cmd == "set" and not d then reply(player, "Unknown destination: " .. name); return end
    if cmd == "add" and #DESTINATIONS >= MAX_SHOWN then reply(player, "The screen holds " .. MAX_SHOWN .. " destinations: delete one first."); return end
    if d then d.x, d.z = x, z else DESTINATIONS[#DESTINATIONS+1] = { name = name, x = x, z = z } end
    saveDestinations(); draw()
    reply(player, string.format("%s %s (%d, %d)", cmd == "add" and "Added" or "Moved", name, math.floor(x), math.floor(z)))
  elseif cmd == "rename" then
    local old, new = rest:match("^(.-)%s*=%s*(.+)$")
    local d = old and findDest(old)
    if not d then reply(player, "Usage: $airship rename <old> = <new>"); return end
    if findDest(new) then reply(player, new .. " already exists."); return end
    d.name = new; saveDestinations(); draw(); reply(player, "Renamed to " .. new)
  elseif cmd == "del" or cmd == "delete" or cmd == "remove" then
    local d, i = findDest(rest)
    if not d then reply(player, "Unknown destination: " .. rest); return end
    if target == d then target = nil; pcall(helm.move, 0, 0, 0); status = "Stopped"; end
    table.remove(DESTINATIONS, i); saveDestinations(); draw(); reply(player, "Deleted " .. d.name)
  elseif cmd == "go" then
    local d = findDest(rest)
    if not d then reply(player, "Unknown destination: " .. rest); return end
    target = d; draw()
  elseif cmd == "stop" then
    target = nil; pcall(helm.move, 0, 0, 0); status = "Stopped"; draw(); announce("Stop requested by " .. player)
  else
    reply(player, "Unknown command. Type $airship help")
  end
end

local function chatCommands()
  while true do
    local _, player, text = os.pullEvent("chat")
    if type(text) == "string" and text:sub(1, 8):lower() == "$airship" then
      local ok, err = pcall(command, player, text)
      if not ok then reply(player, "Error: " .. tostring(err)) end
    end
  end
end

local function listen()
  while true do
    local _, _, tx, ty = os.pullEvent("monitor_touch")
    local _, h = mon.getSize()
    if ty == h then target = nil; pcall(helm.move, 0, 0, 0); status = "Stopped"; draw(); announce("Stop requested")
    else
      local d = (ty - 3 <= MAX_SHOWN) and DESTINATIONS[ty - 3] or nil
      if d then target = d; draw() end
    end
  end
end

draw()
parallel.waitForAny(listen, chatSender, chatCommands, function()
  while true do
    if target then
      if not forwardAxis then calibrate() end
      fly()
    end
    sleep(0.5)
  end
end)
