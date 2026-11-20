# Sylva Paperboard Tie-In

Source: https://github.com/jamesplotts/sylvatie
Download: https://www.nexusmods.com/railroader/mods/2048 (or the GitHub releases)

A small track mod for Railroader 0.6 (Maintenance of Way). The short paperboard stub east of the Sylva depot used to end beside the main-line switch. This mod extends it west along the inside of the main's curve and ties it into the main with a new switch, about 40 m before the bridge by Sylva Coal & Lumber. Trains from the paperboard tracks can then head west toward Dillsboro and Whittier without running around through the depot switch.

- The new track runs about 5.8 m (track centers) from the main, curves no tighter than about 200 m, and drops the 1.7 m from the old end of the stub to the main at the switch, at no more than 0.87%. Through the switch it follows the main's own grade. The game only builds a switch (points, frog and switch stand) if the inner rails of the two legs meet within 2 cm, height included. Version 0.1.0 missed that by about 3 cm, so the switch worked but was drawn as plain track with no stand.
- The main isn't moved. Its segment between the coal-track bridge and the depot-east switch is split in two around the new switch. The east half keeps the original segment id, S377, so the scene's marker on it still resolves. The other marker, M9i8, sat 7.5 m from the bridge end, which is now on the west half. Railroader logs a warning about it at startup ("Track marker M9i8 is not on the track"). It's a generic marker, which Railroader's AI engineer doesn't use, so the warning is harmless.
- The old end of the stub is turned 8° toward the main so the extension keeps its spacing.
- The road to the chip mill, which ran along the north side right where the extension goes, is moved about 15 m north of it and lowered to track height, far enough to clear the Sylva milepost (46), which stands about 10 m north of the new track. The milepost is part of the game scene, so a data mod can't move it. Version 0.1.1 ran the road 9 m out, straight through the post. Its short crossing to West Main Street is lengthened to meet it. The game shapes the ground under roads and track from their heights, so the terrain follows.

## Install

Copy this folder (`Info.json`, `Data/`, `Scripts/`) to `Documents\Railroader\Mods\SylvaTie\`, then enable it under **Mods** on the main menu. It's a data mod, so it doesn't need "Allow Unsafe DLL Mods".

Before loading an existing save with it for the first time, move any cars off the main between the coal-track bridge and the depot-east switch. That piece of main is replaced, so cars sitting on it can't be placed.

## How it works

`Scripts/Data.rl` merges `Data/Map.json` into the base map when it loads. The new nodes and segments use `jamesplotts/sylvatie/...` ids so they can't clash with other mods. `tools/` has the Python used to compute the curve (`design.py`) the road move (`roadfix.py`) and the frog check (`frogcheck.py`) from the base map. It rebuilds the game's Bézier track and road curves to check the radius, the spacing to the main and the grade.
