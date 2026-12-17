# Changelog

## 2026-12-12 - Zip versioning + Powah row alignment + Map quest description

### Added

- **Zip versioning** — every remade pack zip now gets a version tag at the end of the filename (`To-The-Border-1.21.1-v{N}.zip`).
  - `tools/build_pack.py` — builds the zip from `overrides/`, `manifest.json`, `modlist.html`, `CHANGELOG.md` with an incrementing version number. Run with `--bump` to increment the version before building.
  - `.pack-version` — tracks the current version number (starts at 1).
  - First versioned build: `To-The-Border-1.21.1-v1.zip` (integrity verified clean via `unzip -tq`).
- The previous unversioned `To-The-Border-1.21.1.zip` is preserved alongside the versioned build.

### Changed

- **Power Up Powah row** — moved Dielectric Paste (`04D89F136D92CF86`), Dielectric Casing (`0E30D893857DE70A`), Starter Furnator (`991958CCF5203068`), Player Transmitter (`3F22376A724D0AB9`) and Powah Online (`AEED727FBBF89D66`) from `y=-3` to `y=6` so the full Paste→Casing→Furnator→Cable→Cell→Orb→Transmitter→Powah Online row is horizontally aligned at `y=6`. Fixes the diagonal Furnator→Cable line and the broken line down to Transmitter that appeared missing/floating in-game.
- **Map and Claimed Chunks quest** (`DD6C895F648C6903`, Quick Start) — added description covering opening the map with M and force-loading chunks via the map menu.
- `en_us.snbt` reorg — moved Energy Cable (`BC02F9F426E27DAF`), Energy Cell (`AFAA53C16ED392EF`) and Energizing Orb (`4A6DEF8BE52B2CF2`) from orphaned position between chapters into the Power Up section alongside their related quests (cosmetic only; FTB Quests reads lang keys by ID, not position).
- No commit made.

### Changed

- **Power Up Powah row** — moved Dielectric Paste (`04D89F136D92CF86`), Dielectric Casing (`0E30D893857DE70A`), Starter Furnator (`991958CCF5203068`), Player Transmitter (`3F22376A724D0AB9`) and Powah Online (`AEED727FBBF89D66`) from `y=-3` to `y=6` so the full Paste→Casing→Furnator→Cable→Cell→Orb→Transmitter→Powah Online row is horizontally aligned at `y=6`. Fixes the diagonal Furnator→Cable line and the broken line down to Transmitter that appeared missing/floating in-game.
- **Map and Claimed Chunks quest** (`DD6C895F648C6903`, Quick Start) — added description covering opening the map with M and force-loading chunks via the map menu.
- `en_us.snbt` reorg — moved Energy Cable (`BC02F9F426E27DAF`), Energy Cell (`AFAA53C16ED392EF`) and Energizing Orb (`4A6DEF8BE52B2CF2`) from orphaned position between chapters into the Power Up section alongside their related quests (cosmetic only; FTB Quests reads lang keys by ID, not position).
- `To-The-Border-1.21.1.zip` rebuilt from scratch; integrity verified clean (`unzip -tq` OK).
- No commit made.

## 2026-12-11 - Levitite quest moved to Lift Off chapter

### Changed

- **Levitite quest** (quest ID C1D2E3F4A5B6C7D8) moved from Extra Credit chapter to **Lift Off** chapter, placed after Hot Air Burner alongside other Create Aeronautics airship components (envelopes, burner, altitude sensor).
- Task: obtain 1 levitite (`aeronautics:levitite`). Reward: 4 levitite. Quest description explains how levitite is made (Levitite Blend: 4 End Stone Powder + 2 Zinc Nuggets + 500 mB water in heated mixer, then crystallised by heat).
- Altitude Sensor, Docking Connector and First Flight shifted right to (22.5, 25.0, 27.5) to make room.
- Levitiite removed from Extra Credit chapter; Extra Credit now contains only the two End-border quests.
- `To-The-Border-1.21.1.zip` rebuilt; integrity verified clean (`unzip -tq` OK).
- No commit made.

## 2026-12-11 - Disable WorldWeaver and NeoForge update check popups

### Added

- **config/fml.toml** — NeoForge global version checking disabled (`versionCheck = false`), suppressing the mod update notification popup/icon on the main menu.
- **config/wover/client.json** — WorldWeaver: New Dawn update check disabled (`check_for_new_versions = false`), preventing its one-time update check popup on first launch.

## 2026-12-11 - Added Extra Credit bonus chapter (End dimension border via airship)

### Added

- **Extra Credit chapter** (chapter ID E1D2C3B4A5F6E7D8, order_index 6) — new bonus chapter after To the Border.
- **"To the End Border" quest** (quest ID E2D3C4B5A6F7E8D9) — depends on "Touch the Border" (3A6342ED32A315EF). Checkmark task. Instructs the player to build a Create Aeronautics airship, fly it through an End portal, and reach The End dimension border. Reward: 16 ender pearls.
- **"Stand at the End Border" quest** (quest ID E5D6C7B8A9F0E1D2) — depends on "To the End Border". Item task: 1 ender pearl. Reward: 1 totem of undying.

### Notes

- Chapter is gated behind "Touch the Border" via cross-chapter quest dependency (same pattern used throughout the pack).
- `To-The-Border-1.21.1.zip` rebuilt with extra_credit.snbt and updated en_us.snbt; integrity verified clean (`unzip -tq` OK).
- No commit made.

## 2026-12-11 - Added Map and Claimed Chunks quest to Quick Start

### Added

- **Map and Claimed Chunks quest** (quest ID DD6C895F648C6903) — placed directly after "Read the Introduction" in Quick Start, at (-2.5, -3). Explains opening the map with M and claimed chunks. Reward: 3 diamonds.
- **Dependency chain updated**: Andesite Alloy now depends on Map and Claimed Chunks instead of directly on "Read the Introduction", so the new quest sits in the linear progression.

### Notes

- `To-The-Border-1.21.1.zip` rebuilt with updated quick_start.snbt and en_us.snbt; integrity verified clean.

## 2026-12-11 - Suppress LMFT in-game error message

### Added

- **Load My Fing Tags (LMFT)** (projectID 656346, fileID 7084444) — added to manifest.json as `required: true`. Previously listed in modlist.html but missing from manifest.json.
- **overrides/config/lmft.toml** — pre-created with `disableIngameError = true` to suppress the LMFT error chat message on first join.

## 2026-12-11 - Added missing manifest dependencies AE2 and wover

### Added

- **Applied Energistics 2** (projectID 223794, fileID 9676922) — added to manifest.json as `required: true`. Resolves missing dependency crashes for ae2wtlib_api, ae2ct, appflux, extendedae, appliedcreate, and aeinfinitybooster.
- **WorldWeaver: New Dawn** (projectID 1422284, fileID 10097870) — added to manifest.json as `required: true`. Resolves missing dependency crashes for betterend and bclib. WunderLib: New Dawn (1422273:9172421) and BCLib (1422283:10097875) were already present.

### Notes

- AE2 already present in modlist.html (line 23); WorldWeaver: New Dawn already present in modlist.html (line 96).
- `To-The-Border-1.21.1.zip` rebuilt with updated manifest.json; integrity verified clean.

## 2026-12-11 - Removed Always Loaded and XAeronautics

### Removed

- **Always Loaded** (projectID 1786659, fileID 9472423) — removed from manifest.json and overrides/config/alwaysloaded.json deleted. Functionality replaced by FTB Chunks.
- **XAeronautics** (projectID 1691279, fileID 8858358) — removed from manifest.json and modlist.html. Not available via launcher API; add manually from `/home/zero/Downloads/xareonautics-1.0.0.jar` if desired.

### Changed

- `To-The-Border-1.21.1.zip` rebuilt from scratch; zip integrity verified clean; no references to XAeronautics or Always Loaded remain in manifest.json, modlist.html, or the zip.

## 2026-12-11 - End dimension expansion mods added to manifest

### Added

- **BetterEnd: New Dawn** — 24+ new End biomes, custom terrain generator, 9 wood types, 7 stone types, custom music/sounds per biome. Requires BCLib: New Dawn, WunderLib: New Dawn, WorldWeaver: New Dawn (all added to manifest.json).
- **Unusual End** — Vanilla+ End enhancement: 3 new biomes (Gloopy Plains, Warped Reef, expanded Highlands), new structures (End House, Ancient End Tower, Flying End Ships), new mobs, Endstone Golem boss.
- **BCLib: New Dawn** — Required dependency for BetterEnd: New Dawn.
- **WunderLib: New Dawn** — Required dependency for BetterEnd: New Dawn.
- **WorldWeaver: New Dawn** — Required dependency for BetterEnd: New Dawn.
- **The Beyond** — Extensive End overhaul.
- **The Beyond - Isleweaver Addon** — Required compatibility layer when combining The Beyond with other End mods.
- **Blueprint** — Required dependency for Unusual End.
- **FTB Library** — Required dependency for FTB Chunks.
- **FTB Teams** — Required dependency for FTB Chunks (team progression library).
- **Architectury API** — Required dependency for FTB Chunks (multiplatform modding API).
- **FTB Chunks** — Chunk loading and claiming utility (replaces Always Loaded). Available via launcher API.

### Optional (manual installation)

- **XAeronautics** — Compatibility mod for Create Aeronautics on Xaero's Minimap. Not available via launcher API; add manually from `/home/zero/Downloads/xareonautics-1.0.0.jar` if desired.

### Notes

- All 12 core new mods are now listed in `manifest.json` with CurseForge projectID/fileID pairs — no loose jars in `overrides/mods/`.
- Removed 7 loose jar files from `overrides/mods/` (they will be downloaded automatically by the CurseForge launcher).
- Remaining jars in `overrides/mods/`: border_presets-1.0.0.jar (not on CurseForge).
- `modlist.html` updated with entries for all new mods.
- `To-The-Border-1.21.1.zip` integrity verified (`unzip -tq` clean).

## 2026-12-10 - Disable Ender IO flight items

### Fixed

- **Ender IO Staff of Levity** recipe removed via Paxi datapack (`flight-disabled`) — item provided near-creative-flight mobility via levitation, bypassing airship travel
- **Ender IO Glider** recipe removed via Paxi datapack (`flight-disabled`) — item provided controlled descent/flight without building an airship
- **Ender IO Staff of Travelling** and **Travel Anchors** kept — these require visiting locations first to set up anchor chains, preserving the airship progression philosophy
- **Elytras** already disabled via existing `flight-disabled` datapack (converted to netherite salvage on equip)
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-10 - AE2 item ID fixes

### Fixed

- **Pattern Encoding Terminal** reward: `ae2:crafting_storage_1k` → `ae2:1k_crafting_storage` (confirmed correct AE2 block/item ID from source code)
- **Pattern Encoding Terminal** reward: `ae2:co_processing_unit` → `ae2:crafting_accelerator` (confirmed correct AE2 item ID from source code — AE2 calls this "Crafting Accelerator", not "Co-Processing Unit")
- Verified `ae2:molecular_assembler` is already correct
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-10 - Broken icon fixes (broken rewards)

### Changed

- **Steam Engine** reward changed from 8 Basic Mechanical Pipes (`create:basic_mechanical_pipe`) to 8 Basic Mechanical Pipes (`mekanism:basic_mechanical_pipe`) — item is from Mekanism, not Create.
- **Steering Wheel** reward changed from Honey Glue (`create:honey_glue`) to Honey Glue (`simulated:honey_glue`) — item is from Create: Simulated, not base Create.
- **Pattern Encoding Terminal** reward changed Co-Processing Units from `ae2:crafting_co_processing_unit` to `ae2:co_processing_unit` x3. Molecular Assemblers (`ae2:molecular_assembler` x4) and Crafting Storage (`ae2:crafting_storage_1k` x1) unchanged.
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-10 - Energy Acceptor reward + Silicon pressing recipe

### Changed

- **AE2 Energy Acceptor** reward changed from Applied Flux Flux Accessor to **1k ME Item Storage Cell** (`ae2:item_storage_cell_1k` x1).
- **Added** Mechanical Press recipe: **Silicon → Printed Silicon** (`ae2:silicon` → `ae2:printed_silicon`) via `create:pressing`, processing time 100.
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-09 - Quest reward batch 3

### Changed

- **Physics Assembler** reward changed from Physics Assembler to **Super Glue** (`create:super_glue`).
- **Steering Wheel** reward changed from Steering Wheel to **Honey Glue** (`simulated:honey_glue`).
- **White Envelope** reward changed from 1 to **16 White Envelopes** (`aeronautics:white_envelope` x16).
- **Orange Envelope** reward changed from 1 to **16 Orange Envelopes** (`aeronautics:orange_envelope` x16).
- **First Flight** (Lift Off final quest) reward changed from 1 to **32 White Envelopes** (`aeronautics:white_envelope` x32).
- **Crafting Terminal** reward changed from Crafting Terminal to **16 Blank Patterns** (`ae2:blank_pattern` x16).
- **Pattern Encoding Terminal** reward changed from Pattern Encoding Terminal to **4 Molecular Assemblers + 1k Crafting Storage + 3 Crafting Co-Processing Units** (`ae2:molecular_assembler` x4, `ae2:crafting_storage_1k` x1, `ae2:co_processing_unit` x3).
- **Steam Engine** reward changed from 2 Fluid Tanks to **Hose Pulley + 8 Basic Mechanical Pipes** (`create:hose_pulley` x1, `mekanism:basic_mechanical_pipe` x8).
- **Fluid Tank** reward changed from 1 Tank to **3 Tanks** (`create:fluid_tank` x3).
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-09 - Quest reward tweaks and Forward Base removal

### Changed

- **AE2 Energy Acceptor** reward changed from Mekanism Flux Accessor to **Applied Flux Flux Accessor** (`appliedflux:flux_accessor`).
- **Charger** reward changed from another Charger to **8 Fluix ME Smart Cables** (`ae2:fluix_smart_cable` x8).
- **Inscriber** reward changed from Calculation Processor Press to **Engineering Processor** (`ae2:engineering_processor`).
- Removed **Forward Base** (bed) quest from To The Border; **Cartography Table** dependency rewired to Travel 1,000 Blocks.
- Verified all 90 quests have descriptions in `en_us.snbt`; no missing descriptions.
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-09 - Quest reward tweaks and Power Up descriptions

### Changed

- **Wireless Terminal** reward changed from a second Wireless Terminal to a **4k ME Item Storage Cell** (`ae2:item_storage_cell_1k` x4).
- **Mechanical Press** reward changed from iron sheets to a **block of iron** (`minecraft:iron_block`).
- **Brass Ingot** reward changed from copper ingots to **4 brass ingots** (`create:brass_ingot` x4).
- **AE2 Energy Acceptor** reward changed from another Energy Acceptor to a **Flux Accessor** (`appliedflux:flux_accessor`).
- Fixed `en_us.snbt`: removed stale Powah quest lang keys (old Cable/Cell/Orb IDs) and moved the new Powah quest descriptions inside the JSON object so Energy Cable, Energy Cell, and Energizing Orb all display descriptions in-game.
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-08 - Power Up Powah row rebuilt

### Changed

- Removed and rewrote the **Energy Cable**, **Energy Cell**, and **Energizing Orb**
  quests in Power Up as brand-new quests with new IDs at new positions (y = 6.0
  instead of y = -3.0) to force FTB Quests to redraw their dependency lines.
- Rewired **Furnator → Cable → Cell → Orb → Player Transmitter** progression to the
  new quest IDs. Icons, tasks, rewards, and titles unchanged.
- Rebuilt `To-The-Border-1.21.1.zip`; zipped file hashes match source exactly.

## 2026-12-07 - Power Up links and To the Border trim

### Changed

- Reflowed **Gas-Burning Generator** and **Bio Generator** in Power Up so their
  dependency lines visibly join **Advanced Solar** instead of floating to the
  right.
- Shifted the **Powah** row right so its first dependency line is not clipped by
  the chapter edge. Progression is unchanged.
- **Stock Up** now depends on the **AE Wireless Transceiver**.
- **Forward Base** now requires a bed and rewards bread instead of requiring a
  lodestone.
- Replaced remaining lodestone and compass icons in To the Border with maps,
  netherite scrap, and a nether star. The chapter icon is now a filled map.
- Rebuilt `To-The-Border-1.21.1.zip` with the updated questbook.

### Removed

- Removed the **Wireless Booster** quest from To the Border. The **Dimension
  Card** reward from the preceding wireless quest already removes the range
  limitation.
- Removed the **Sky Base Anchor** and **Compass** quests from To the Border.
  Lodestones and compasses are not needed with the map and waypoint setup.

## 2026-12-07 - Powah quest branch and questbook reflow

### Added

- Added a **Powah** branch to Power Up with eight quests: Dielectric Paste,
  Dielectric Casing, Starter Furnator, Energy Cable, Energy Cell, Energizing
  Orb, Player Transmitter, and Powah Online. The branch starts at the Heat
  Generator and gives players a compact FE option alongside Mekanism.

### Changed

- Quick Start now places **Mechanical Crafter** before **Crushing Wheels**.
  This corrects the previous entry, which had the order reversed.
- Reflowed quest positions in Applied Automation, Digital Workshop, and To the
  Border to close gaps left by removed quests.
- Removed the **Spatial Pylon**, **Spatial IO Port**, and **Spatial Storage Cell**
  quests from To the Border. Rewired **Sky Base Anchor** to the **AE Wireless
  Transceiver**; it was removed in the next cleanup.
- Updated the Power Up subtitle to mention Powah.
- Rebuilt `To-The-Border-1.21.1.zip` with the updated questbook.

## 2026-12-07 - Questbook cleanup

### Changed

- Removed the **Item Vault** and **Stock Link** quests from Applied Automation.
  Players should use ME storage for item logistics instead of a separate Create
  stock system.
- Moved the **Mechanical Crafter** quest into Quick Start immediately after
  **Crushing Wheels**, and made **Ready for Power or Flight** depend on it.
- Removed the **Meteorite Compass** quest from Digital Workshop. Players still
  receive a Meteorite Compass from the introduction quest, so the separate quest
  was redundant.
- Removed the **Quantum Ring** and **Quantum Link** quests from To the Border.
  The newer AE Wireless Transceiver provides long-distance and cross-dimensional
  links without the quantum bridge progression.
- Rewired dependencies to keep the remaining quests connected:
  - **Sky Stone Block** now depends on **Energy Acceptor**.
  - **Encased Fan** now depends on **Funnels** and **Mechanical Crafter**.
  - **Spatial Pylon** now depends on **AE Wireless Transceiver**.
- Updated the Engineering Processor description to stop referring to Quantum
  Rings.
- Rebuilt `To-The-Border-1.21.1.zip` with the updated questbook.

## 2026-12-07 - Wireless quest rewards and transceiver quest

### Added

- Added a new **AE Wireless Transceiver** quest to the To the Border chapter.
  It branches from the Wireless Terminal and rewards one Wireless Connector so
  players can link their first transceiver pair.
- The quest explains master/sub transceiver placement, channel support, FTB
  Teams support, and optional cross-dimensional links.

### Changed

- The Wireless Access Point quest now rewards a **Dimension Card**
  (`aeinfinitybooster:dimension_card`) instead of a second Wireless Access
  Point, making the reward immediately useful for cross-dimensional AE2 access.
- Rebuilt `To-The-Border-1.21.1.zip` with the updated quest chapter and
  language file.

## 2026-12-06 - Quest chapter names and intro quest reward

### Fixed

- Fixed the four "Unnamed" quest chapters in the current instance by adding
  chapter title and subtitle language keys for its regenerated chapter IDs
  `0A3C0F9161859C3A`, `7AF70103C6E82084`, `75E6A385A5BF959F`, and
  `42467BD81C30C1AC`, plus group titles for the instance chapter group.
  Existing quest progress is preserved.
- Added the missing intro quest language keys for the current instance quest
  `1C3DEA4B03EE095F` and wrote the full introduction text so the quest page is
  no longer blank.

### Added

- The Quick Start **Read the Introduction** quest now rewards the full starter
  kit: Meteorite Compass, ME Controller, ME Drive, 1k ME Item Storage Cell,
  8 Fluix ME Smart Cables, ME Crafting Terminal, a Crystal Resonance Generator, and
  8 Honeyed Apples.
- The first andesite quest now depends on the introduction quest in both the
  pack and the current instance.

### Changed

- Removed the automatic first-join starter kit from Border Presets; the kit is
  now claimed from the quest.
- Rebuilt the Border Presets jar and `To-The-Border-1.21.1.zip`, and documented
  the full quest reward in the README.

## 2026-12-06 - AlwaysLoaded chunk limit raised to 32

### Changed

- Raised AlwaysLoaded's per-player chunk limit from 16 to 32 for newly created
  worlds. Border Presets seeds each new world's `alwaysloaded.json` with
  `maxChunksPerPlayer: 32` and `maxDistanceInChunks: 64` before AlwaysLoaded
  loads it.
- Updated the current test world's `maxChunksPerPlayer` from 16 to 32.
- Rebuilt the Border Presets jar and `To-The-Border-1.21.1.zip`, and documented
  the new limit in the README.

## 2026-12-06 - Inventory HUDs disabled by default

### Changed

- Added `overrides/config/inventoryhud-client.toml` with the main Inventory
  HUD+, ArmorStatus HUD, and Potions HUD disabled by default. The mod remains
  installed; players can re-enable the overlays from the Inventory HUD+
  keybinds or the in-game config screen.
- Rebuilt `To-The-Border-1.21.1.zip` with the new client config.

## 2026-12-06 - World border size picker

### Added

- Added a **Choose World Border Size** modal that opens when the Create New
  World screen appears. It starts on Large and offers Small, Medium, and Large
  with a Continue button.
- Kept the World tab's **World Border** button as a live status/edit control;
  its label now refreshes from the current pending preset.

### Changed

- Rebuilt the Border Presets jar and `To-The-Border-1.21.1.zip` with the modal
  flow.
- Updated README documentation for the picker and the World tab button.

## 2026-12-05 - World border presets

### Added

- Added the custom **Border Presets** NeoForge mod
  (`overrides/mods/border_presets-1.0.0.jar`). It adds a World Border button to
  the World tab of the Create New World screen.
- The button cycles Small (10%, 5,999,996.8 blocks), Medium (30%,
  17,999,990.4 blocks), and Large (default, 59,999,968 blocks) overworld border
  sizes. Large is selected by default.
- The selected preset is saved in the new world's `data/border_presets.dat`,
  then applied to the overworld border centered on the world spawn when the world
  starts. The End and Nether are untouched.

### Changed

- Rebuilt `To-The-Border-1.21.1.zip` with the custom border-preset mod and
  updated README documentation.

## 2026-12-05 - Title logo layout update

### Changed

- Replaced the title-screen logo with a new "To the Border" layout: a small
  gold "To The" kicker sits at the upper-left of a larger ivory-to-amber
  "Border" wordmark. The shipping texture is 1024x256, with all artwork in the
  top 1024x176 that the vanilla renderer samples.
- Added a fully transparent `edition.png` to the start-screen resource pack so
  the vanilla "Java Edition" label does not overlay the wider logo.
- Rebuilt `To-The-Border-1.21.1.zip` with the updated start-screen pack.

## 2026-12-04 - Fast-start quests, starting book, initial logo

### Added

- Added the `starting-book` Paxi datapack. On first join, every player receives
  an `ftbquests:book` and a short chat hint.
- Added the first title-screen logo pass: "The Border" at the largest size the
  1.21.1 vanilla `LogoRenderer` can display (252x36 artwork in a 256x44 frame).
  Superseded by the 2026-12-05 layout update.

### Changed

- Reworked the FTB Quests book into six chapters and 92 quests: Quick Start,
  Power Up, Digital Workshop, Lift Off, Applied Automation, and To the Border.
  AE2 and Create Aeronautics are now reachable much earlier.
- Power Up opens after the first Create quest instead of the full Create
  chapter, and Digital Workshop opens as soon as the AE2 Energy Acceptor is
  built.
- Rebuilt `To-The-Border-1.21.1.zip` with the new quests, starting-book
  datapack, and title-screen logo.
- Updated README for the six-chapter flow and the first-join quest book.

## 2026-12-01 - Elytra travel disabled

Elytra flight is disabled, with a warning and salvage replacement instead of
useless loot.

### Added

- Added Elytras Disabled 0.0.4-1.21 for 1.21.1 NeoForge (projectID 1226639,
  fileID 6893411, `trivonoelytra-0.0.4-1.21.jar`). It blocks elytra-like flight,
  including modded elytras.
- Added the `flight-disabled` Paxi datapack. It catches elytras from any source,
  removes the item, gives 2 Netherite Ingots, and prints an in-game warning that
  elytra flight is disabled and that Create / Create Aeronautics airships are the
  intended travel method.
- Added a README section documenting the disable, warning, and salvage behavior.

### Not added

- No Waystones mod was added. Travel remains focused on Create and Create
  Aeronautics.
- Regions Unexplored and The Endergetic Expansion remain excluded.

## 2026-12-01

Safe client presentation and enchantment tooltip additions.

### Added

- Added Not Enough Animations 1.12.7 for 1.21.1 NeoForge (projectID 433760,
  fileID 9396193). Client-side third-person animations only.
- Added Enchantment Descriptions 21.1.11 for 1.21.1 NeoForge (projectID 250419,
  fileID 8693034).
- Added the required Enchantment Descriptions libraries: Bookshelf 21.1.81
  (projectID 228525, fileID 7606240) and Prickle 21.1.11 (projectID 1023259,
  fileID 6961457).
- Added README notes for the four new entries.

### Not added

- Regions Unexplored was not added. It needs Lithostitched, adds 64 biomes and
  needs a runtime test with Biomes O' Plenty before it can be trusted with ore
  and structure distribution.
- The Endergetic Expansion was not added. It has no 1.21.1 NeoForge build; the
  latest release targets 1.20.1 and requires Blueprint.

## 2026-11-30

To the Border rebrand and progression pass.

### Added

- Added the **To the Border** FTB Quests book with seven chapters and 93
  quests: Create Foundations, Workshop Automation, Meteorfall, Digital
  Workshop, Lift Off, Skyworks, and To the Border. Progress is stored per team.
- Added `tools/generate_quests.py`, which deterministically rebuilds the quest
  book under `overrides/config/ftbquests/quests/`.
- Added the `to-the-border-start.zip` resource pack with an original
  title-screen panorama, logo, and splash text.
- Added `tools/generate_resourcepack.py` to rebuild the start-screen pack.
- Added `overrides/config/resourcepackoverrides.json` so the start-screen pack
  is enabled by default, required, and fixed in the resource-pack list.
- Added README sections for the quest book and start screen.

### Changed

- Renamed the distributed pack archive to `To-The-Border-1.21.1.zip`.
- Updated README install and archive instructions for the new pack name.
- Preserved the previous build as `MC-Mod-1.21.1-baseline.zip`.

## 2026-11-30

Polish pass on the modpack.

### Added

- Added AlwaysLoaded to the manifest and modlist, then repackaged the zip so
  the pack ships with it. AlwaysLoaded is projectID 1786659, fileID 9472423
  (`always-loaded-neoforge-1.21.1-1.0.0.jar`).
- Added `overrides/config/alwaysloaded.json` with `"visible": false`, so fresh
  imports hide the AlwaysLoaded minimap by default.
- Added README.md with install and import steps plus notes on the AlwaysLoaded
  minimap and the M keybind conflict.
- Added this CHANGELOG.md.

### Changed

- Regenerated the modlist so it matches the manifest entry for entry.

### AlwaysLoaded keybind

- Added `overrides/config/defaultoptions/keybindings.txt` to set
  `key.alwaysloaded.map` to `key.keyboard.n` through the already-included
  Default Options mod.
- The pack default is now N for fresh profiles, while Xaero's World Map stays
  on M. Default Options does not override a key that is already saved in an
  existing `options.txt`.
- Updated README.md with the new default and the existing-profile caveat.

### Mekanism Dimensional Stabilizer

- Added Paxi to the manifest and modlist as projectID 1015157, fileID 6485740
  (`Paxi-1.21.1-NeoForge-5.1.3.jar`), so the pack can load global datapacks.
- Added `overrides/config/paxi/datapacks/stabilizer/pack.mcmeta` and a
  same-ID `mekanism:dimensional_stabilizer` recipe override.
- Changed the Dimensional Stabilizer recipe to redstone dust corners, copper
  ingot edges, and a diamond block center.
- Documented the new recipe and Paxi requirement in README.md.

### Applied Create

- Added Applied Create 1.1.8 to the manifest and modlist as projectID 1474758,
  fileID 9306615 (`appliedcreate-1.21.1-1.1.8.jar`).
- Its required dependencies, Create, Applied Energistics 2, and Kotlin for
  Forge, are already included; the optional JEI dependency is provided by the
  pack's existing JEI entry.
