# Project: To the Edge of Reason 1.21.1 (NeoForge FTB Quests modpack)

## CRITICAL: FTB Quests regenerates quest IDs

FTB Quests regenerates `.snbt` quest / chapter / task / reward IDs whenever a world
is loaded or an instance is imported. This has repeatedly broken this pack:

- A quest's `dependencies` entry points at the old source ID, which no longer exists
  in the instance => no connecting line, quest stays unlocked.
- `lang/en_us.snbt` keys use old IDs => titles fall back to the default ("Checkmark").

### MANDATORY before every `python3 tools/build_pack.py --bump`

1. Find the newest PrismLauncher instance:
   `ls -d /home/zero/.local/share/PrismLauncher/instances/To-The-Edge-of-Reason-1.21.1-v*`
   (the user deletes and recreates instances from each zip, so the version changes).
2. Read the instance's generated files:
   `<instance>/minecraft/config/ftbquests/quests/chapters/*.snbt`
   `<instance>/minecraft/config/ftbquests/quests/lang/en_us.snbt`
3. Compare every ID in `overrides/config/ftbquests/quests/` against the instance.
   If FTB regenerated any ID, remap the source chapter/task/reward IDs, all quest
   `dependencies`, and all lang keys to the instance-generated IDs.
4. Do NOT invent new IDs for quests FTB has already regenerated.
5. Add inline `title:` fields to checkmark tasks as a fallback against lang misses.

### Known FTB-regenerated ID mappings (source -> instance)

| Object | Source ID | Instance ID |
|---|---|---|
| Extra Credit chapter | `E1D2C3B4A5F6E7D8` | `68695CD7319A33A9` |
| 'To the End Border' quest | `E2D3C4B5A6F7E8D9` | `7AADE877B286BA4E` |
|  its task | `E3D4C5B6A7F8E9D0` | `515B3B6808F07930` |
|  its reward | `F2A3B4C5D6E7F809` | `004260CB3CD8AE17` |
| 'Stand at the End Border' quest | `E5D6C7B8A9F0E1D2` | `7C55A5263CD4C81E` |
|  its task | `E6D7C8B9A0F1E2D3` | `205F625A2605DA8F` |
|  its reward | `F3B4C5D6E7F8091A` | `1C5D7BF02D93F2C9` |
| Map quest | `DD6C895F648C6903` | `0BA628F65B84A328` |
| quick_start reward (duplicate-ID fix) | `D4E5F6A7B8C9D0E1` | `D4E5F6A7B8C9D0E2` |

These mappings should already be applied in source (as of v17). Verify, don't
reapply blindly.

## Other hard constraints

- NEVER run `tools/generate_quests.py`.
- NEVER commit unless explicitly requested.
- NEVER include a saved world / `saves/` in the zip.
- Build with `python3 tools/build_pack.py --bump` (increments `.pack-version`).
- Keep all backups.
