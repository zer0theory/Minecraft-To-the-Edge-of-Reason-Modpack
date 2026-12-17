# To the Edge of Reason

A CurseForge modpack for Minecraft 1.21.1 running on NeoForge 21.1.251.

## Requirements

- Minecraft 1.21.1
- NeoForge 21.1.251
- A CurseForge-compatible launcher such as Prism Launcher or the CurseForge app

## Installation

1. Open your launcher and add a new instance from a modpack zip.
2. Import `To-The-Edge-of-Reason-1.21.1.zip`.
3. Start the instance.

The launcher reads `manifest.json` inside the zip and fetches every listed
CurseForge project and file automatically. You do not need to download any mod
jars by hand; the manifest handles it. Direct manual downloads from CurseForge
can return 403, so rely on the launcher's built-in fetching instead.

## Pack archive

Import the latest versioned pack zip, e.g. `To-The-Edge-of-Reason-1.21.1-v1.zip`.
Each remade zip gets a new version tag at the end of the filename
(`To-The-Edge-of-Reason-1.21.1-v{N}.zip`). The previous unversioned
`To-The-Edge-of-Reason-1.21.1.zip` is preserved alongside versioned builds.

To rebuild the zip with a new version tag, run:

    python3 tools/build_pack.py --bump

This creates `To-The-Edge-of-Reason-1.21.1-v{N+1}.zip` from `overrides/`,
`manifest.json`, `modlist.html`, and `CHANGELOG.md`, then increments the
version stored in `.pack-version`.

The previous build is preserved as `MC-Mod-1.21.1-baseline.zip` for comparison;
only import that older archive if you specifically want the previous mod set.

Files under `overrides/` are copied into the instance during import. This
includes `overrides/config/alwaysloaded.json` for the minimap,
`overrides/config/defaultoptions/keybindings.txt` for the AlwaysLoaded map key,
`overrides/config/inventoryhud-client.toml` for the Inventory HUD+ defaults,
the FTB Quests book under `overrides/config/ftbquests/quests/`, the
`to-the-edge-of-reason-start.zip` title-screen resource pack, and the bundled
**Border Presets** mod under `overrides/mods/`.

## Quest book

The pack ships a six-chapter FTB Quests book called **To the Edge of Reason**. The
first two chapters are a fast route into power and AE2, while Create
Aeronautics unlocks in parallel:

1. **Quick Start** - andesite alloy, water wheels, cogs, presses and your first
   brass.
2. **Power Up** - Mekanism heat, solar and wind generators, universal cables and
   the AE2 energy acceptor.
3. **Digital Workshop** - meteorites, sky stone, certus quartz, processors and
   your first ME network.
4. **Lift Off** - Create Aeronautics physics assemblers, propellers, envelopes
   and your first airship.
5. **Applied Automation** - belts, crafters, brass pattern providers and the
   Applied Create bridge.
6. **To the Edge of Reason** - wireless access, quantum links, spatial storage, forward
   bases and the long journey to the world border.

Every player receives a copy of the quest book on first join. Right-click the
book, or use the FTB Quests button on the pause menu. Progress is stored per
team.

## Starter kit

The Quick Start chapter opens with a **Read the Introduction** quest. Its
checkmark task explains the pack goal: build a Create Aeronautics flying
machine, make it your mobile base, and fly it to the world border. The quest
also lays out the progression through Quick Start, Power Up, Digital Workshop,
Lift Off, Applied Automation, and To the Edge of Reason.

Claiming the quest gives the full starter kit: a Meteorite Compass, ME
Controller, ME Drive, 1k ME Item Storage Cell, 8 Fluix ME Smart Cables, ME
Crafting Terminal, a Crystal Resonance Generator, and 8 Honeyed Apples. The Crystal
Resonance Generator powers the first ME network without fuel, and the apples
cover the first food supply. The kit is a quest reward, not an automatic
first-join grant.

## Start screen

`overrides/resourcepacks/to-the-edge-of-reason-start.zip` replaces the title-screen
panorama, logo and splash text with an original To the Edge of Reason theme. Resource
Pack Overrides is already in the manifest and
`overrides/config/resourcepackoverrides.json` marks the pack as default,
required and fixed in the pack list.

If an existing instance does not show the new title screen after updating, open
Options -> Resource Packs and enable **To the Edge of Reason Start Screen** once, or
press `Ctrl+T` to reload resources. Fresh imports enable it automatically.

## World border presets

The pack ships a small custom NeoForge mod, **Border Presets**, as
`overrides/mods/border_presets-1.0.0.jar`. It opens a **Choose World Border
Size** picker when the Create New World screen appears. The picker starts on
Large and offers three sizes:

1. **Small (10%)** - 5,999,996.8 blocks across.
2. **Medium (30%)** - 17,999,990.4 blocks across.
3. **Large (default)** - 59,999,968 blocks across, the vanilla default.

Choose a size and press **Continue**. The World tab also keeps a **World Border**
button that shows the current pending size and cycles through the same three
options if you want to change it before creating the world. Large is selected by
default; closing the picker without choosing leaves Large selected.

The chosen size is written into the new world's `data/border_presets.dat` and
applied to the overworld border when the world starts, centered on the world
spawn. The End and Nether are untouched. The picker and button round the block
count for readability; the stored border uses the exact percentage of the
vanilla 59,999,968-block diameter, so the smaller options are still very large.

## AlwaysLoaded minimap

AlwaysLoaded is the pack's chunk-loading world map, and its minimap is separate.
The pack hides that minimap by default and does not bind a minimap toggle key.
If you want to change the minimap yourself:

1. Open Controls, then the Always Loaded category, and use "Open world map"
   (the chunk-loading map). The pack defaults this key to N. Xaero's World Map
   keeps its own M key.
2. In that map screen, go to Settings, then Minimap, then set it to Off.

Alternatively, close the game and edit `config/alwaysloaded.json` in your
instance, setting `"visible"` to `false`.

Fresh imports already ship `overrides/config/alwaysloaded.json` with
`"visible": false`, so the AlwaysLoaded minimap is hidden by default. You only
need the steps above if you re-enable it and want to turn it off again.

## AlwaysLoaded keybind

Press **N** to open the AlwaysLoaded chunk-loading world map. The pack ships
`overrides/config/defaultoptions/keybindings.txt`, which tells Default Options
to set `key.alwaysloaded.map` to `key.keyboard.n` for fresh profiles. Xaero's
World Map remains on M, so the two maps no longer share a default key.

Default Options only applies this to keybinds that are not already saved in
your `options.txt`. If you already launched an older build and have AlwaysLoaded
saved on M, change it once in Controls or remove the
`key_key.alwaysloaded.map` line from `options.txt`.

## AlwaysLoaded chunk limit

AlwaysLoaded limits how many chunks each player can keep loaded. The pack raises
that limit from the mod's default of 16 to **32 chunks per player**. Border
Presets writes a new world's `alwaysloaded.json` with `maxChunksPerPlayer: 32`
and `maxDistanceInChunks: 64` before AlwaysLoaded starts, so newly created
worlds use the higher limit automatically.

Existing worlds keep their own `alwaysloaded.json`. To raise the limit for one
of those, close the game, open
`saves/<world>/alwaysloaded.json`, and change `"maxChunksPerPlayer"` to `32`.
The value is clamped by AlwaysLoaded to the range 1-256 on load.

## Inventory HUD+

The pack ships `overrides/config/inventoryhud-client.toml` with all three
Inventory HUD+ overlays disabled by default: the main inventory grid, the
ArmorStatus HUD, and the Potions HUD. The mod stays installed. Players can
re-enable any of them later from the Inventory HUD+ keybinds or the in-game
config screen, then adjust each overlay's individual toggle there.

Fresh imports start with the overlays off. An existing instance keeps its
current `config/inventoryhud-client.toml` until you change it, or you can set
`byDefault`, `ArmorDamage`, and `Potions` to `false` in that file and restart.

## Pack contents

`manifest.json` lists the Minecraft version, the NeoForge loader, and every
required mod as a CurseForge project and file pair. `modlist.html` is a
human-readable index of the same mods and is kept in sync with the manifest.

AlwaysLoaded is included as projectID 1786659, fileID 9472423
(`always-loaded-neoforge-1.21.1-1.0.0.jar`).

Applied Create is included as projectID 1474758, fileID 9306615
(`appliedcreate-1.21.1-1.1.8.jar`). Its required dependencies, Create,
Applied Energistics 2, and Kotlin for Forge, are already in the manifest.

Default Options is included as projectID 232131, fileID 8498229
(`defaultoptions-neoforge-1.21.1-21.1.8.jar`). It applies
`overrides/config/defaultoptions/keybindings.txt` without replacing the
player's whole `options.txt`.

Paxi is included as projectID 1015157, fileID 6485740
(`Paxi-1.21.1-NeoForge-5.1.3.jar`). It loads the datapacks under
`config/paxi/datapacks/` automatically. Paxi requires YUNG's API, which is
already in the manifest as projectID 1015100, fileID 8894736.

Border Presets is the pack's only locally built mod. It is not a CurseForge
project, so it has no `manifest.json` entry; the jar is shipped directly as
`overrides/mods/border_presets-1.0.0.jar` and is copied into the instance with
the rest of the overrides.

## Client presentation and enchantment info

Not Enough Animations is included as projectID 433760, fileID 9396193
(`notenoughanimations-neoforge-1.12.7-mc1.21.1.jar`). It is client-side only
and adds third-person animations for eating, maps, shields, boats, ladders and
similar actions. Its settings are available in the mod list config screen.

Enchantment Descriptions is included as projectID 250419, fileID 8693034
(`enchdesc-neoforge-1.21.1-21.1.11.jar`). It adds enchantment descriptions to
enchanted book tooltips. Its required libraries, Bookshelf
(projectID 228525, fileID 7606240) and Prickle (projectID 1023259,
fileID 6961457), are also included. None of these four mods add world
generation, ores or structures.

## Elytra travel

Elytras are not a travel option in this pack. **Elytras Disabled** is included as
projectID 1226639, fileID 6893411 (`trivonoelytra-0.0.4-1.21.jar`), so elytra
flight is blocked even when the item is equipped.

A Paxi datapack at `overrides/config/paxi/datapacks/flight-disabled/` catches
elytras from any source, including the vanilla End Ship. When a player picks one
up or equips it, the datapack:

1. removes the elytra,
2. gives 2 Netherite Ingots as salvage,
3. prints a chat warning explaining that elytra flight is disabled and that
   Create / Create Aeronautics airships are the intended travel method.

This is deliberately not a silent item deletion. Players get a clear warning and
valuable compensation instead of finding loot that does nothing. No Waystones
mod is included; long-distance travel stays with Create and Create Aeronautics.

## Dimensional Stabilizer recipe

Mekanism's Dimensional Stabilizer is the early-game chunk loader for this pack.
The default late-game recipe is replaced by a Paxi datapack at
`overrides/config/paxi/datapacks/stabilizer/`:

```text
redstone dust  copper ingot  redstone dust
copper ingot   diamond block copper ingot
redstone dust  copper ingot  redstone dust
```

The block of diamond stays in the center; redstone dust fills the four corners
and copper ingots fill the side edges. The datapack uses the same recipe ID as
Mekanism, so it replaces the mod recipe instead of adding a duplicate. After
launching the pack, `/datapack list` should show the Paxi pack in pink.
