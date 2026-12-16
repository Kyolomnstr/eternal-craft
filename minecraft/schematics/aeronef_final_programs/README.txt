Steampunk airship - computer programs (final version)

On the Eternal Craft server the programs are built into every computer
(datapack "eternal_airship"): airship-pilot, airship-dashboard, airship-music.
After placing the ship (aeronef_steampunk_final.nbt), open each computer and type ONE line:

  pilot computer (touching the helm):      edit startup.lua  ->  shell.run("airship-pilot")
  dashboard computer:                      edit startup.lua  ->  shell.run("airship-dashboard")
  music computer (next to the speaker):    edit startup.lua  ->  shell.run("airship-music")

(or drag & drop the matching startup.lua from this folder), then hold Ctrl+R.

Pilot: destinations are in "destinations.txt" on the pilot computer (one per line: Name x z),
or manage them from the game chat when you are near the ship (max 8):
  $airship help | list | add <name> [x z] | set <name> <x> <z>
  $airship rename <old> = <new> | del <name> | go <name> | stop
  ("add <name>" without coordinates saves the ship's current position;
   messages starting with $ are hidden from the other players' chat.)
It calibrates once on its first trip (4 s forward, 3 s turning) and saves "pilot.cal";
delete that file to calibrate again.

The full source of the pilot program is in programs/pilot/airship-pilot.lua (same file as the one
built into the computers).
