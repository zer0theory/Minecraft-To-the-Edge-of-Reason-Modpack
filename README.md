# To the Edge of Reason

**To the Edge of Reason** is a modpack that primarily uses Create Aeronautics and Applied Energistics 2 for players to build a sky ship base and fly to the world border!

A CurseForge modpack for Minecraft 1.21.1 running on NeoForge 21.1.251.

## Modpack source repo

This repository contains the modpack source files (`manifest.json`, `modlist.html`, and `overrides/`) used to build and maintain the pack. It does not include the distributable modpack `.zip`; download the playable pack from CurseForge once approved.

## Requirements

- Minecraft 1.21.1
- NeoForge 21.1.251
- A CurseForge-compatible launcher such as Prism Launcher or the CurseForge app

## Installation

Download the modpack zip from CurseForge: **[CurseForge page (pending approval)](CURSEFORGE_LINK_HERE)**

1. Open your launcher and add a new instance from a modpack zip.
2. Import the downloaded `To-The-Border-1.21.1.zip`.
3. Start the instance.

## Quest book

The first two chapters are a fast route into power and AE2, while Create Aeronautics unlocks in parallel:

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
6. **To the Border** - wireless access, quantum links, spatial storage, forward
   bases and the long journey to the world border.
7. **Extra Credit** - Travel to The End dimension border.

## Starter kit

The Quick Start chapter opens with a **Read the Introduction** quest. Its checkmark task explains the pack goal: build a Create Aeronautics flying machine, make it your mobile base, and fly it to the world border. The quest also lays out the progression through Quick Start, Power Up, Digital Workshop, Lift Off, Applied Automation, To the Border, finally a bonus Extra Credit chapter.

Claiming the first quest gives the full starter kit: a Meteorite Compass, ME Controller, ME Drive, 1k ME Item Storage Cell, 8 Fluix ME Smart Cables, ME Crafting Terminal, a Crystal Resonance Generator, and 8 Honeyed Apples. The Crystal Resonance Generator powers the first ME network without fuel, and the apples cover the first food supply. The kit is a quest reward, not an automatic first-join grant.

## World border presets

Select from between three different world border distances to start with.

1. **Small (10%)** - 5,999,996.8 blocks across.
2. **Medium (30%)** - 17,999,990.4 blocks across.
3. **Large (default)** - 59,999,968 blocks across, the vanilla default.

Choose a size and press **Continue**. The World tab also keeps a **World Border** button that shows the current pending size and cycles through the same three options if you want to change it before creating the world. Large is selected by default; closing the picker without choosing leaves Large selected.

The chosen size is written into the new world's `data/border_presets.dat` and applied to the overworld border when the world starts, centered on the world spawn. The End and Nether are untouched. The picker and button round the block count for readability; the stored border uses the exact percentage of the vanilla 59,999,968-block diameter, so the smaller options are still very large.

## Elytra travel and Jetpacks

Elytras and jetpacks are not travel options in this pack.

This is deliberately not a silent item deletion. Players get a clear warning and valuable compensation instead of finding loot that does nothing. No Waystones mod is included; long-distance travel stays with Create and Create Aeronautics vehicles.
