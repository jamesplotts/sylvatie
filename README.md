# Sylva Paperboard Tie-In

A small track mod for Railroader 0.6 (Maintenance of Way). The short paperboard stub east of the Sylva depot used to end beside the main-line switch. This mod extends it west along the inside of the main's curve and ties it into the main with a new switch, about 40 m before the bridge by Sylva Coal & Lumber. Trains from the paperboard tracks can then head west toward Dillsboro and Whittier without running around through the depot switch.

- The new track runs about 5.8 m (track centers) from the main, curves no tighter than about 200 m, and comes down a 0.74% grade. That grade drops the 1.7 m between the old end of the stub and the main at the switch.
- The main isn't moved. Its segment between the coal-track bridge and the depot-east switch is split in two around the new switch.
- The old end of the stub is turned 8° toward the main so the extension keeps its spacing.

## Install

Copy this folder (`Info.json`, `Data/`, `Scripts/`) to `Documents\Railroader\Mods\SylvaTie\`, then enable it under **Mods** on the main menu. It's a data mod, so it doesn't need "Allow Unsafe DLL Mods".

Before loading an existing save with it for the first time, move any cars off the main between the coal-track bridge and the depot-east switch. That piece of main is replaced, so cars sitting on it can't be placed.

## How it works

`Scripts/Data.rl` merges `Data/Map.json` into the base map when it loads. The new nodes and segments use `jamesplotts/sylvatie/...` ids so they can't clash with other mods. `tools/` has the Python used to compute the curve from the base map. It rebuilds the game's Bézier track curves to check the radius, the spacing to the main and the grade.
