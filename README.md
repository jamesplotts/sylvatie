# Sylva Paperboard Tie-In

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

**Download:** [railroadermods.com/mod/sylvatie](https://railroadermods.com/mod/sylvatie) (virus-scanned releases), or install and keep it updated with the [Switchyard mod manager](https://github.com/jamesplotts/switchyard).

Source: https://github.com/jamesplotts/sylvatie
Download: https://github.com/jamesplotts/sylvatie/releases

A small track mod for Railroader 0.6 (Maintenance of Way). The short paperboard stub east of the Sylva depot used to end beside the main-line switch. This mod extends it west along the inside of the main's curve and ties it into the main with a new switch, about 40 m before the bridge by Sylva Coal & Lumber. Trains from the paperboard tracks can then head west toward Dillsboro and Whittier without running around through the depot switch.

- The new track runs about 5.8 m (track centers) from the main, curves no tighter than about 200 m, and drops the 1.7 m from the old end of the stub to the main at the switch, at no more than 0.87%. Through the switch it follows the main's own grade. The game only builds a switch (points, frog and switch stand) if the inner rails of the two legs meet within 2 cm, height included. Version 0.1.0 missed that by about 3 cm, so the switch worked but was drawn as plain track with no stand.
- The main isn't moved. Its segment between the coal-track bridge and the depot-east switch is split in two around the new switch. The east half keeps the original segment id, S377, so the scene's marker on it still resolves. The other marker, M9i8, sat 7.5 m from the bridge end, which is now on the west half. Railroader logs a warning about it at startup ("Track marker M9i8 is not on the track"). It's a generic marker, which Railroader's AI engineer doesn't use, so the warning is harmless.
- The old end of the stub is turned 8° toward the main so the extension keeps its spacing.
- The road to the chip mill, which ran along the north side right where the extension goes, is moved about 9 m north of it and lowered to track height. Its short crossing to West Main Street (`sy-cross-road`) is lengthened to meet it, graded up to meet the new track cleanly, and fitted with a wooden grade crossing pad and AI crossing whistle trigger (`SylvaTie.dll`) that activates once the Sylva Paperboard trackage is built.

## Changelog

### 0.2.1 (2026-12-23)
- Lowered `Nxjz` (`622.311 m`) and `jamesplotts/sylvatie/curve` (`621.880 m`) so the tie-in track runs level with the adjacent main line (`Stvw`) at `sy-cross-road` (`0.01 cm` height difference instead of `+57 cm`, with the `0.86%` descent now spread cleanly along the 79.5 m paperboard lead `Swd2` from `Nj7z`).
- Re-graded `sy-cross-road` and `sy-chipper-curve` to match so `sy-cross-road` runs dead flat across both tracks (`9.7 cm` below railhead, `12 cm` above ballast), eliminating the ramp that previously overlapped the main-line rail on one side and dipped below the new track's ballast on the other.

### 0.2.0 (2026-12-22)
- Added a wooden grade crossing pad (`TrackCurveMeshBuilder`) and `TrackMarker(Crossing)` whistle trigger on the new tie-in track where it crosses the chip mill connector road (`sy-cross-road`), activating in sync with the Sylva Paperboard track group and MoW rail construction.
- Added an intermediate road spline point on `sy-cross-road` at the tie-in crossing (`0.097 m` below railhead, matching the adjacent main-line crossing) so the roadway meets the crossing pad cleanly.

### 0.1.4 (2026-11-30)
- Updated manifest metadata for Railroader 0.6+.

### 0.1.3 (2026-11-30)
- Same track as 0.1.1. An earlier upload briefly had the Sylva Yard Crossover file in place of this mod; this release restores the Tie-In. (0.1.2 moved the chip mill road and was withdrawn.)

### 0.1.1 (2026-11-05)
- Match the main's grade through the switch so the game builds it with a stand.

### 0.1.0 (2026-11-04)
- First release.

## Install

Enable **Preferences > Features > Experimental > Allow Unsafe DLL Mods**, unzip the release into `Documents\Railroader\Mods\SylvaTie\` (or install with [Switchyard](https://github.com/jamesplotts/switchyard)), then enable it under **Mods** on the main menu.

Before loading an existing save with it for the first time, move any cars off the main between the coal-track bridge and the depot-east switch. That piece of main is replaced, so cars sitting on it can't be placed.

## How it works

`Scripts/Data.rl` merges `Data/Map.json` into the base map when it loads. The new nodes and segments use `jamesplotts/sylvatie/...` ids so they can't clash with other mods. `SylvaTie.dll` clones the adjacent main-line grade crossing pad onto `jamesplotts/sylvatie/tie-2` at `sy-cross-road` so the crossing has wooden crossing planks and a crossing whistle trigger whenever the Sylva Paperboard track is built. `tools/` has the Python used to compute the curve (`design.py`), the road move (`roadfix.py`), and the frog check (`frogcheck.py`) from the base map. It rebuilds the game's Bézier track and road curves to check the radius, the spacing to the main, and the grade.

## License

[MIT + NO CLAUDE (MITNC-1.0)](LICENSE).
