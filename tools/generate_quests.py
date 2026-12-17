#!/usr/bin/env python3
"""Generate the To the Edge of Reason FTB Quests chapter tree.

The generator is deterministic: every quest, task and reward ID is derived from
a stable seed so re-running the script produces byte-identical files.

Chapter order is a guided campaign:

1. Quick Start       - Create rotation, brass and the basics.
2. Power Up          - Mekanism FE and the AE2 energy acceptor.
3. Digital Workshop  - the AE2 sprint (meteorite to online network).
4. Lift Off          - the Create Aeronautics sprint.
5. Applied Automation- bridge AE2 and Create, then automate.
6. To the Edge of Reason - mobile base, long-distance travel and the border.

Power Up and Lift Off both unlock from Quick Start so players can choose the
digital or the aviation path first. Applied Automation requires both.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUESTS = ROOT / "overrides" / "config" / "ftbquests" / "quests"
CHAPTERS = QUESTS / "chapters"
LANG = QUESTS / "lang"

GROUP_SEED = "to-the-edge-of-reason/group"


def uid(seed: str) -> str:
    return hashlib.sha1(seed.encode("utf-8")).hexdigest()[:16].upper()


def q(value: str) -> str:
    """Quote an SNBT string."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def item(item_id: str, count: int = 1) -> str:
    return "{ count: %d, id: %s }" % (count, q(item_id))


def task_item(task_id: str, item_id: str, count: int = 1) -> str:
    lines = [
        "\t\t{",
        "\t\t\tid: %s" % q(task_id),
        "\t\t\ttype: \"item\"",
        "\t\t\titem: %s" % item(item_id),
    ]
    if count > 1:
        lines.append("\t\t\tcount: %d" % count)
    lines.append("\t\t}")
    return "\n".join(lines)


def task_check(task_id: str) -> str:
    return "\t\t{\n\t\t\tid: %s\n\t\t\ttype: \"checkmark\"\n\t\t}" % q(task_id)


def reward_item(reward_id: str, item_id: str, count: int = 1) -> str:
    lines = [
        "\t\t{",
        "\t\t\tid: %s" % q(reward_id),
        "\t\t\ttype: \"item\"",
        "\t\t\titem: %s" % item(item_id),
    ]
    if count > 1:
        lines.append("\t\t\tcount: %d" % count)
    lines.append("\t\t}")
    return "\n".join(lines)


class Quest:
    def __init__(
        self,
        key: str,
        title: str,
        desc: list[str],
        icon: str,
        x: float,
        y: float,
        tasks: list[str],
        deps: list[str] | None = None,
        rewards: list[str] | None = None,
        shape: str = "circle",
        size: float = 1.0,
    ) -> None:
        self.key = key
        self.title = title
        self.desc = desc
        self.icon = icon
        self.x = x
        self.y = y
        self.tasks = tasks
        self.deps = deps or []
        self.rewards = rewards or []
        self.shape = shape
        self.size = size

    @property
    def id(self) -> str:
        return uid(self.key)


class Chapter:
    def __init__(self, key: str, title: str, subtitle: str, icon: str) -> None:
        self.key = key
        self.title = title
        self.subtitle = subtitle
        self.icon = icon
        self.quests: list[Quest] = []

    @property
    def id(self) -> str:
        return uid("to-the-edge-of-reason/chapter/" + self.key)

    def add(self, quest: Quest) -> Quest:
        self.quests.append(quest)
        return quest


def item_task(quest: Quest, item_id: str, count: int = 1) -> str:
    return task_item(uid(quest.key + "/task/item"), item_id, count)


def check_task(quest: Quest) -> str:
    return task_check(uid(quest.key + "/task/check"))


def item_reward(quest: Quest, item_id: str, count: int = 1) -> str:
    return reward_item(uid(quest.key + "/reward/item"), item_id, count)


def chapter_file(chapter: Chapter, order: int, group_id: str) -> str:
    lines: list[str] = []
    lines.append("{")
    lines.append("\tfilename: %s" % q(chapter.key))
    lines.append("\tid: %s" % q(chapter.id))
    lines.append("\tgroup: %s" % q(group_id))
    lines.append("\torder_index: %d" % order)
    lines.append("\ticon: { id: %s }" % q(chapter.icon))
    lines.append("\tdefault_quest_shape: \"circle\"")
    lines.append("\tprogression_mode: \"linear\"")
    lines.append("\tquest_links: [ ]")
    lines.append("\tquests: [")
    for qi, quest in enumerate(chapter.quests):
        lines.append("\t\t{")
        lines.append("\t\t\tid: %s" % q(quest.id))
        lines.append("\t\t\ticon: { id: %s }" % q(quest.icon))
        lines.append("\t\t\tx: %.1fd" % quest.x)
        lines.append("\t\t\ty: %.1fd" % quest.y)
        lines.append("\t\t\tshape: %s" % q(quest.shape))
        lines.append("\t\t\tsize: %.1fd" % quest.size)
        if quest.deps:
            dep_ids = ", ".join(q(uid(d)) for d in quest.deps)
            lines.append("\t\t\tdependencies: [%s]" % dep_ids)
        lines.append("\t\t\ttasks: [")
        for ti, task in enumerate(quest.tasks):
            lines.append(task + ("," if ti < len(quest.tasks) - 1 else ""))
        lines.append("\t\t\t]")
        if quest.rewards:
            lines.append("\t\t\trewards: [")
            for ri, reward in enumerate(quest.rewards):
                lines.append(reward + ("," if ri < len(quest.rewards) - 1 else ""))
            lines.append("\t\t\t]")
        lines.append("\t\t}" + ("," if qi < len(chapter.quests) - 1 else ""))
    lines.append("\t]")
    lines.append("}")
    return "\n".join(lines) + "\n"


def build() -> list[Chapter]:
    chapters: list[Chapter] = []

    # ---------------------------------------------------------------- 1
    # Quick Start: enough Create to build a powered airship frame. Kept short
    # so the player reaches AE2 and Aeronautics quickly.
    c1 = Chapter(
        "quick_start",
        "Quick Start",
        "Rotation, brass and the tools you need before flight or digital storage.",
        "create:cogwheel",
    )
    a = c1.add(Quest("start/andesite", "Andesite Alloy", [
        "Andesite Alloy is the backbone of Create. Combine andesite with iron or zinc nuggets.",
        "Craft a stack before you build anything else.",
    ], "create:andesite_alloy", 0, 0, []))
    a.tasks.append(item_task(a, "create:andesite_alloy", 8))
    a.rewards.append(item_reward(a, "minecraft:andesite", 16))

    b = c1.add(Quest("start/water_wheel", "Water Wheel", [
        "A Water Wheel is the simplest source of rotational force. Place it against flowing water.",
        "Use a Shaft to connect it to your first machine.",
    ], "create:water_wheel", 2.5, 0, [], [a.key]))
    b.tasks.append(item_task(b, "create:water_wheel"))
    b.rewards.append(item_reward(b, "create:shaft", 4))

    c = c1.add(Quest("start/cogs", "Shafts and Cogs", [
        "Shafts carry rotation in a straight line. Cogwheels change direction, speed and axis.",
        "A large cogwheel next to a small one doubles the speed of the small one.",
    ], "create:cogwheel", 5, 0, [], [b.key]))
    c.tasks.append(item_task(c, "create:cogwheel", 4))
    c.rewards.append(item_reward(c, "create:shaft", 8))

    d = c1.add(Quest("start/press", "Mechanical Press", [
        "The Mechanical Press flattens ingots into sheets and presses other recipes.",
        "Give it rotational force from above or the side with a shaft.",
    ], "create:mechanical_press", 7.5, 0, [], [c.key]))
    d.tasks.append(item_task(d, "create:mechanical_press"))
    d.rewards.append(item_reward(d, "create:iron_sheet", 4))

    e = c1.add(Quest("start/mixer", "Mechanical Mixer", [
        "The Mechanical Mixer combines ingredients in a Basin. It is required for brass.",
        "Place a Basin underneath the mixer and provide rotation.",
    ], "create:mechanical_mixer", 10, 0, [], [d.key]))
    e.tasks.append(item_task(e, "create:mechanical_mixer"))
    e.rewards.append(item_reward(e, "create:andesite_alloy", 8))

    f = c1.add(Quest("start/brass", "Brass Ingot", [
        "Brass is made by mixing copper and zinc in a basin, then pressing the result.",
        "Brass unlocks better casings, funnels and the next tier of Create machines.",
    ], "create:brass_ingot", 12.5, 0, [], [e.key]))
    f.tasks.append(item_task(f, "create:brass_ingot", 4))
    f.rewards.append(item_reward(f, "minecraft:copper_ingot", 8))

    branch1 = c1.add(Quest("start/copper_casing", "Copper Casing", [
        "Copper Casings are the shell for many Create machines.",
        "Right-click a placed casing with a wrench to rotate it.",
    ], "create:copper_casing", 7.5, 3, [], [d.key]))
    branch1.tasks.append(item_task(branch1, "create:copper_casing", 4))

    branch2 = c1.add(Quest("start/brass_casing", "Brass Casing", [
        "Brass Casings mark the transition from andesite to brass machines.",
        "You need brass ingots from a mixer and a press.",
    ], "create:brass_casing", 12.5, 3, [], [f.key]))
    branch2.tasks.append(item_task(branch2, "create:brass_casing", 4))

    done1 = c1.add(Quest("start/complete", "Ready for Power or Flight", [
        "You can make rotation and brass. Lift Off is now open.",
        "Power Up has been available since your first andesite alloy.",
    ], "create:brass_ingot", 15, 0, [], [f.key], shape="hexagon", size=1.5))
    done1.tasks.append(check_task(done1))
    done1.rewards.append(item_reward(done1, "create:brass_ingot", 4))
    chapters.append(c1)

    # ---------------------------------------------------------------- 2
    # Power Up: Mekanism FE is the intended bridge into AE2. The heat
    # generator is the cheapest first source and only needs lava.
    c2 = Chapter(
        "power_up",
        "Power Up",
        "Generate FE with Mekanism and feed it into the AE2 energy acceptor.",
        "mekanismgenerators:heat_generator",
    )
    a = c2.add(Quest("power/heat", "Heat Generator", [
        "The Heat Generator makes FE from heat. Place it next to lava and it runs day and night.",
        "This is the simplest first power source for an ME network.",
    ], "mekanismgenerators:heat_generator", 0, 0, [], ["start/andesite"]))
    a.tasks.append(item_task(a, "mekanismgenerators:heat_generator"))
    a.rewards.append(item_reward(a, "mekanism:basic_universal_cable", 4))

    b = c2.add(Quest("power/cable", "Universal Cable", [
        "Universal Cables move FE between generators, machines and the AE2 acceptor.",
        "Basic cables are enough for a starter network.",
    ], "mekanism:basic_universal_cable", 2.5, 0, [], [a.key]))
    b.tasks.append(item_task(b, "mekanism:basic_universal_cable", 4))

    c = c2.add(Quest("power/acceptor", "AE2 Energy Acceptor", [
        "The Energy Acceptor converts FE into AE energy for the ME network.",
        "Connect the cable to the acceptor and the acceptor to your controller.",
    ], "ae2:energy_acceptor", 5, 0, [], [b.key]))
    c.tasks.append(item_task(c, "ae2:energy_acceptor"))

    d = c2.add(Quest("power/solar", "Solar Generator", [
        "Solar Generators make FE during the day and need no fuel.",
        "They are a good backup once your base has open sky.",
    ], "mekanismgenerators:solar_generator", 7.5, 0, [], [c.key]))
    d.tasks.append(item_task(d, "mekanismgenerators:solar_generator"))

    e = c2.add(Quest("power/wind", "Wind Generator", [
        "Wind Generators work day and night and scale with height.",
        "Place them high above the base for more output.",
    ], "mekanismgenerators:wind_generator", 10, 0, [], [d.key]))
    e.tasks.append(item_task(e, "mekanismgenerators:wind_generator"))

    f = c2.add(Quest("power/advanced_solar", "Advanced Solar Generator", [
        "Advanced Solar Generators produce far more FE than the basic panel.",
        "They still only run during the day, so pair them with storage later.",
    ], "mekanismgenerators:advanced_solar_generator", 12.5, 0, [], [e.key]))
    f.tasks.append(item_task(f, "mekanismgenerators:advanced_solar_generator"))

    gas = c2.add(Quest("power/gas", "Gas-Burning Generator", [
        "Gas-Burning Generators burn ethylene for a large, steady FE supply.",
        "Build one once you have a Mekanism ore-processing chain.",
    ], "mekanismgenerators:gas_burning_generator", 15, 3, [], [f.key]))
    gas.tasks.append(item_task(gas, "mekanismgenerators:gas_burning_generator"))

    bio = c2.add(Quest("power/bio", "Bio Generator", [
        "Bio Generators burn organic material for early FE.",
        "They are a simple way to top up a battery bank.",
    ], "mekanismgenerators:bio_generator", 15, 4.5, [], [f.key]))
    bio.tasks.append(item_task(bio, "mekanismgenerators:bio_generator"))

    done2 = c2.add(Quest("power/complete", "Power Online", [
        "FE is flowing and the AE2 Energy Acceptor is ready.",
        "Next: find a meteorite and start the digital age.",
    ], "mekanismgenerators:advanced_solar_generator", 15, 0, [], [f.key], shape="hexagon", size=1.5))
    done2.tasks.append(check_task(done2))
    done2.rewards.append(item_reward(done2, "mekanism:basic_universal_cable", 8))
    chapters.append(c2)

    # ---------------------------------------------------------------- 3
    # Digital Workshop: the AE2 sprint, from meteorite to a working network.
    c3 = Chapter(
        "digital_workshop",
        "Digital Workshop",
        "Turn a meteorite into an online ME network with storage and patterns.",
        "ae2:meteorite_compass",
    )
    a = c3.add(Quest("ae2/compass", "Meteorite Compass", [
        "The Meteorite Compass points toward the nearest meteorite.",
        "Right-click it to check the direction, then follow the needle.",
    ], "ae2:meteorite_compass", 0, 0, [], ["power/acceptor"]))
    a.tasks.append(item_task(a, "ae2:meteorite_compass"))

    b = c3.add(Quest("ae2/find", "Find a Meteorite", [
        "Meteorites are rare surface structures. Look for a crater of sky stone and certus quartz.",
        "Mark the site with a waypoint before you mine it.",
    ], "ae2:sky_stone_block", 2.5, 0, [], [a.key]))
    b.tasks.append(check_task(b))

    press = c3.add(Quest("ae2/presses", "Collect the Presses", [
        "Meteorites contain inscriber press plates: calculation, logic, engineering and silicon.",
        "The presses are not consumed, so one set lasts forever.",
    ], "ae2:calculation_processor_press", 2.5, 3, [], [b.key]))
    press.tasks.append(check_task(press))

    c = c3.add(Quest("ae2/sky_stone", "Sky Stone", [
        "Sky Stone is the shell of a meteorite. Mine it with an iron pickaxe or better.",
        "You need it for the inscriber and later AE2 blocks.",
    ], "ae2:sky_stone_block", 5, 0, [], [b.key]))
    c.tasks.append(item_task(c, "ae2:sky_stone_block", 8))

    d = c3.add(Quest("ae2/certus", "Certus Quartz", [
        "Certus Quartz grows inside meteorites and in crystal clusters underground.",
        "Keep the crystals and the dust; both are used in processors.",
    ], "ae2:certus_quartz_crystal", 7.5, 0, [], [c.key]))
    d.tasks.append(item_task(d, "ae2:certus_quartz_crystal", 8))

    charger = c3.add(Quest("ae2/charger", "Charger", [
        "The Charger charges certus quartz without waiting for lightning.",
        "It is the reliable way to make charged certus in bulk.",
    ], "ae2:charger", 7.5, 3, [], [d.key]))
    charger.tasks.append(item_task(charger, "ae2:charger"))

    e = c3.add(Quest("ae2/charged", "Charged Certus", [
        "Charged Certus Quartz is required for fluix crystals and energy parts.",
        "Charge certus in a Charger or find it already charged in a meteorite.",
    ], "ae2:charged_certus_quartz_crystal", 10, 0, [], [d.key]))
    e.tasks.append(item_task(e, "ae2:charged_certus_quartz_crystal"))

    f = c3.add(Quest("ae2/inscriber", "Inscriber", [
        "The Inscriber prints circuits and silicon. It needs power and press plates.",
        "Place it next to the AE2 energy acceptor or another FE source.",
    ], "ae2:inscriber", 12.5, 0, [], [e.key]))
    f.tasks.append(item_task(f, "ae2:inscriber"))
    f.rewards.append(item_reward(f, "ae2:calculation_processor_press", 1))

    g = c3.add(Quest("ae2/silicon", "Printed Silicon", [
        "Print silicon in the Inscriber. It is the base for every processor.",
        "Keep a steady supply of silicon and redstone.",
    ], "ae2:printed_silicon", 15, 0, [], [f.key]))
    g.tasks.append(item_task(g, "ae2:printed_silicon"))

    h = c3.add(Quest("ae2/calculation", "Calculation Processor", [
        "Calculation Processors are used in terminals, drives and crafting units.",
        "Combine printed silicon, redstone and a calculation press in the inscriber.",
    ], "ae2:calculation_processor", 17.5, 0, [], [g.key]))
    h.tasks.append(item_task(h, "ae2:calculation_processor"))

    i = c3.add(Quest("ae2/logic", "Logic Processor", [
        "Logic Processors are used in controllers, interfaces and pattern providers.",
        "They need gold and printed silicon.",
    ], "ae2:logic_processor", 20, 0, [], [h.key]))
    i.tasks.append(item_task(i, "ae2:logic_processor"))

    j = c3.add(Quest("ae2/engineering", "Engineering Processor", [
        "Engineering Processors are the rarest of the three. They need diamonds.",
        "Save them for controllers, quantum rings and spatial storage.",
    ], "ae2:engineering_processor", 22.5, 0, [], [i.key]))
    j.tasks.append(item_task(j, "ae2:engineering_processor"))

    k = c3.add(Quest("ae2/controller", "ME Controller", [
        "The ME Controller is the brain of your network. It routes channels and power.",
        "Start with one controller block; you can expand it into a multiblock later.",
    ], "ae2:controller", 25, 0, [], [j.key]))
    k.tasks.append(item_task(k, "ae2:controller"))

    l = c3.add(Quest("ae2/drive", "ME Drive", [
        "The ME Drive holds storage cells. Each cell adds item storage to the network.",
        "Place it next to the controller or connect it with ME cables.",
    ], "ae2:drive", 27.5, 0, [], [k.key]))
    l.tasks.append(item_task(l, "ae2:drive"))

    comp = c3.add(Quest("ae2/cell_component", "1k Cell Component", [
        "Cell Components determine storage size. A 1k component is the first tier.",
        "You need one for every storage cell you craft.",
    ], "ae2:cell_component_1k", 27.5, 3, [], [l.key]))
    comp.tasks.append(item_task(comp, "ae2:cell_component_1k"))

    m = c3.add(Quest("ae2/cell", "1k Storage Cell", [
        "A 1k Storage Cell is enough to hold your first automated resources.",
        "Craft it from a cell housing and a 1k cell component.",
    ], "ae2:item_storage_cell_1k", 30, 0, [], [l.key]))
    m.tasks.append(item_task(m, "ae2:item_storage_cell_1k"))

    n = c3.add(Quest("ae2/crafting_terminal", "Crafting Terminal", [
        "The Crafting Terminal is your window into the network. It can craft and search.",
        "Place it on an ME cable and right-click to open the grid.",
    ], "ae2:crafting_terminal", 32.5, 0, [], [m.key]))
    n.tasks.append(item_task(n, "ae2:crafting_terminal"))

    o = c3.add(Quest("ae2/pattern_terminal", "Pattern Encoding Terminal", [
        "The Pattern Encoding Terminal writes crafting and processing patterns.",
        "Patterns tell the network how to automate an item.",
    ], "ae2:pattern_encoding_terminal", 35, 0, [], [n.key]))
    o.tasks.append(item_task(o, "ae2:pattern_encoding_terminal"))

    p = c3.add(Quest("ae2/provider", "Pattern Provider", [
        "Pattern Providers push patterns into adjacent machines.",
        "Place one against a Create machine and set the pattern in the terminal.",
    ], "ae2:pattern_provider", 37.5, 0, [], [o.key]))
    p.tasks.append(item_task(p, "ae2:pattern_provider"))

    formation = c3.add(Quest("ae2/formation", "Formation Core", [
        "Formation Cores are used in export buses and other output devices.",
        "They are cheap once your certus supply is stable.",
    ], "ae2:formation_core", 37.5, 3, [], [p.key]))
    formation.tasks.append(item_task(formation, "ae2:formation_core"))

    q2 = c3.add(Quest("ae2/interface", "Interface", [
        "Interfaces expose the network to machines and other inventories.",
        "They are the glue between AE2 and the rest of your factory.",
    ], "ae2:interface", 40, 0, [], [p.key]))
    q2.tasks.append(item_task(q2, "ae2:interface"))

    annihilation = c3.add(Quest("ae2/annihilation", "Annihilation Core", [
        "Annihilation Cores are used in import buses and storage buses.",
        "Pair them with formation cores to move items in and out of the network.",
    ], "ae2:annihilation_core", 40, 3, [], [q2.key]))
    annihilation.tasks.append(item_task(annihilation, "ae2:annihilation_core"))

    done3 = c3.add(Quest("ae2/complete", "Network Online", [
        "Your ME network has storage, terminals, patterns and a power feed.",
        "Next: build an airship, or automate the workshop first.",
    ], "ae2:controller", 42.5, 0, [], [q2.key], shape="hexagon", size=1.5))
    done3.tasks.append(check_task(done3))
    done3.rewards.append(item_reward(done3, "ae2:item_storage_cell_1k", 1))
    chapters.append(c3)

    # ---------------------------------------------------------------- 4
    # Lift Off: the Create Aeronautics sprint. Unlocked from Quick Start so
    # it runs in parallel with the AE2 path.
    c4 = Chapter(
        "lift_off",
        "Lift Off",
        "Build your first airship with Create Aeronautics.",
        "aeronautics:white_envelope",
    )
    a = c4.add(Quest("flight/assembler", "Physics Assembler", [
        "The Physics Assembler turns a contraption into a moving airship.",
        "Build a stable frame first; the assembler scans everything attached.",
    ], "simulated:physics_assembler", 0, 0, [], ["start/complete"]))
    a.tasks.append(item_task(a, "simulated:physics_assembler"))

    b = c4.add(Quest("flight/steering", "Steering Wheel", [
        "The Steering Wheel controls yaw and pitch. Place it where the pilot can see.",
        "It must be part of the assembled ship.",
    ], "simulated:steering_wheel", 2.5, 0, [], [a.key]))
    b.tasks.append(item_task(b, "simulated:steering_wheel"))

    c = c4.add(Quest("flight/throttle", "Throttle", [
        "The Throttle controls forward thrust. More throttle means more speed and more fuel.",
        "Keep it low until you know how the ship handles.",
    ], "simulated:throttle_lever", 5, 0, [], [b.key]))
    c.tasks.append(item_task(c, "simulated:throttle_lever"))

    d = c4.add(Quest("flight/bearing", "Propeller Bearing", [
        "Propeller Bearings attach propellers to the ship and provide thrust.",
        "Place them at the rear or sides where they have clear air.",
    ], "aeronautics:propeller_bearing", 7.5, 0, [], [c.key]))
    d.tasks.append(item_task(d, "aeronautics:propeller_bearing"))

    gyro = c4.add(Quest("flight/gyro", "Gyroscopic Bearing", [
        "The Gyroscopic Propeller Bearing can tilt thrust for tighter turns.",
        "Upgrade to it once your first ship flies straight.",
    ], "aeronautics:gyroscopic_propeller_bearing", 7.5, 3, [], [d.key]))
    gyro.tasks.append(item_task(gyro, "aeronautics:gyroscopic_propeller_bearing"))

    e = c4.add(Quest("flight/engine", "Portable Engine", [
        "A Portable Engine burns fuel to make rotation on board the ship.",
        "This frees you from carrying a water wheel or steam engine into the air.",
    ], "simulated:white_portable_engine", 10, 0, [], [d.key]))
    e.tasks.append(item_task(e, "simulated:white_portable_engine"))

    f = c4.add(Quest("flight/propeller", "Andesite Propellers", [
        "Andesite Propellers are the first tier of propeller. They are cheap and reliable.",
        "You need at least two for a stable first flight.",
    ], "aeronautics:andesite_propeller", 12.5, 0, [], [e.key]))
    f.tasks.append(item_task(f, "aeronautics:andesite_propeller", 2))

    g = c4.add(Quest("flight/envelope", "White Envelope", [
        "The White Envelope is a basic balloon envelope. It provides lift when filled with hot air.",
        "Place it above the frame and connect it to a burner.",
    ], "aeronautics:white_envelope", 15, 0, [], [f.key]))
    g.tasks.append(item_task(g, "aeronautics:white_envelope"))

    envelope2 = c4.add(Quest("flight/orange_envelope", "Orange Envelope", [
        "A second colored envelope lets you build a larger balloon.",
        "Every envelope color follows the same lift rules.",
    ], "aeronautics:orange_envelope", 15, 3, [], [g.key]))
    envelope2.tasks.append(item_task(envelope2, "aeronautics:orange_envelope"))

    h = c4.add(Quest("flight/burner", "Hot Air Burner", [
        "The Adjustable Burner controls the heat going into the envelope.",
        "More heat means more lift, but also more fuel use.",
    ], "aeronautics:adjustable_burner", 17.5, 0, [], [g.key]))
    h.tasks.append(item_task(h, "aeronautics:adjustable_burner"))

    i = c4.add(Quest("flight/altitude", "Altitude Sensor", [
        "The Altitude Sensor reports your height. Use it to keep a safe cruising altitude.",
        "It can also trigger redstone at a set height.",
    ], "simulated:altitude_sensor", 20, 0, [], [h.key]))
    i.tasks.append(item_task(i, "simulated:altitude_sensor"))

    j = c4.add(Quest("flight/docking", "Docking Connector", [
        "Docking Connectors let ships link to each other or to a sky base.",
        "They are essential for resupply and for building a mobile workshop.",
    ], "simulated:docking_connector", 22.5, 0, [], [i.key]))
    j.tasks.append(item_task(j, "simulated:docking_connector"))

    flight = c4.add(Quest("flight/first_flight", "First Flight", [
        "Assemble the ship, board it, and lift off. Keep the throttle low and watch your altitude.",
        "Land safely before you celebrate.",
    ], "aeronautics:white_envelope", 25, 0, [], [j.key], shape="hexagon", size=1.5))
    flight.tasks.append(check_task(flight))
    flight.rewards.append(item_reward(flight, "aeronautics:white_envelope", 1))
    chapters.append(c4)

    # ---------------------------------------------------------------- 5
    # Applied Automation: requires both the AE2 network and a working airship.
    c5 = Chapter(
        "applied_automation",
        "Applied Automation",
        "Bridge AE2 and Create, then let the workshop build itself.",
        "appliedcreate:brass_pattern_provider",
    )
    a = c5.add(Quest("auto/saw", "Mechanical Saw", [
        "The Mechanical Saw cuts wood, stone and other blocks into shaped parts.",
        "It is also the cleanest way to strip logs at scale.",
    ], "create:mechanical_saw", 0, 0, [], ["ae2/complete", "flight/first_flight"]))
    a.tasks.append(item_task(a, "create:mechanical_saw"))
    a.rewards.append(item_reward(a, "minecraft:oak_planks", 16))

    b = c5.add(Quest("auto/deployer", "Deployer", [
        "The Deployer is a mechanical hand. It can use items, place blocks and interact with the world.",
        "You will use it constantly for automation and assembly lines.",
    ], "create:deployer", 2.5, 0, [], [a.key]))
    b.tasks.append(item_task(b, "create:deployer"))
    b.rewards.append(item_reward(b, "create:brass_hand", 2))

    c = c5.add(Quest("auto/precision", "Precision Mechanism", [
        "Precision Mechanisms gate the next tier of Create machines.",
        "Assemble one with a Deployer and the correct sequence of parts.",
    ], "create:precision_mechanism", 5, 0, [], [b.key]))
    c.tasks.append(item_task(c, "create:precision_mechanism"))
    c.rewards.append(item_reward(c, "create:brass_ingot", 4))

    d = c5.add(Quest("auto/belts", "Belts and Depots", [
        "Belts move items between machines. Depots hold items for deployers and other interactions.",
        "Place a belt connector between two shafts, then extend it with belts.",
    ], "create:belt_connector", 7.5, 0, [], [c.key]))
    d.tasks.append(item_task(d, "create:belt_connector", 3))
    d.rewards.append(item_reward(d, "create:depot", 2))

    e = c5.add(Quest("auto/funnels", "Funnels", [
        "Andesite Funnels insert and extract items from inventories.",
        "Brass Funnels are faster and can filter, but andesite is enough to start.",
    ], "create:andesite_funnel", 10, 0, [], [d.key]))
    e.tasks.append(item_task(e, "create:andesite_funnel", 4))

    f = c5.add(Quest("auto/item_vault", "Item Vault", [
        "Item Vaults are large, cheap storage. They connect into one inventory when placed together.",
        "A wall of vaults is the heart of a stock system.",
    ], "create:item_vault", 12.5, 0, [], [e.key]))
    f.tasks.append(item_task(f, "create:item_vault"))

    stock = c5.add(Quest("auto/stock", "Stock Link", [
        "Stock Links connect inventories to a stock ticker and let you request items.",
        "Link your vaults and machines, then request from the stock ticker.",
    ], "create:stock_link", 12.5, 3, [], [f.key]))
    stock.tasks.append(item_task(stock, "create:stock_link"))

    g = c5.add(Quest("auto/crafter", "Mechanical Crafter", [
        "Mechanical Crafters automate shaped and shapeless recipes.",
        "Arrange them in the same pattern as a crafting table and power them with shafts.",
    ], "create:mechanical_crafter", 15, 0, [], [f.key]))
    g.tasks.append(item_task(g, "create:mechanical_crafter", 3))

    h = c5.add(Quest("auto/crushing", "Crushing Wheels", [
        "Crushing Wheels process ores and stone far faster than a millstone.",
        "Place two wheels next to each other and rotate them toward the gap.",
    ], "create:crushing_wheel", 17.5, 0, [], [g.key]))
    h.tasks.append(item_task(h, "create:crushing_wheel", 2))

    i = c5.add(Quest("auto/fan", "Encased Fan", [
        "Encased Fans push air through blocks. With lava or water in front they smelt or wash items.",
        "They are also used for bulk processing and item movement.",
    ], "create:encased_fan", 20, 0, [], [h.key]))
    i.tasks.append(item_task(i, "create:encased_fan"))

    j = c5.add(Quest("auto/steam_engine", "Steam Engine", [
        "Steam Engines generate rotational force from heat and water.",
        "They are the first power source that scales beyond a water wheel.",
    ], "create:steam_engine", 22.5, 0, [], [i.key]))
    j.tasks.append(item_task(j, "create:steam_engine"))
    j.rewards.append(item_reward(j, "create:fluid_tank", 2))

    tank = c5.add(Quest("auto/fluid_tank", "Fluid Tank", [
        "Fluid Tanks store liquids for steam engines, mixers and other machines.",
        "Tanks connect vertically and can be made with a window for looks.",
    ], "create:fluid_tank", 22.5, 3, [], [j.key]))
    tank.tasks.append(item_task(tank, "create:fluid_tank"))

    k = c5.add(Quest("auto/brass_provider", "Brass Pattern Provider", [
        "Applied Create adds a Brass Pattern Provider that speaks Create's kinetic network.",
        "Use it to feed Create machines directly from AE2 patterns.",
    ], "appliedcreate:brass_pattern_provider", 25, 0, [], [j.key]))
    k.tasks.append(item_task(k, "appliedcreate:brass_pattern_provider"))

    l = c5.add(Quest("auto/kinetic", "Kinetic Energy Acceptor", [
        "The Kinetic Energy Acceptor turns Create rotation into AE energy.",
        "Place it on your Create network and connect it to the ME controller.",
    ], "appliedcreate:kinetic_energy_acceptor", 27.5, 0, [], [k.key]))
    l.tasks.append(item_task(l, "appliedcreate:kinetic_energy_acceptor"))

    done5 = c5.add(Quest("auto/complete", "Automated Workshop", [
        "Your ME network can drive Create machines and the workshop runs itself.",
        "Next: take the whole base into the sky and head for the border.",
    ], "create:precision_mechanism", 30, 0, [], [l.key], shape="hexagon", size=1.5))
    done5.tasks.append(check_task(done5))
    done5.rewards.append(item_reward(done5, "create:precision_mechanism", 2))
    chapters.append(c5)

    # ---------------------------------------------------------------- 6
    # To the Edge of Reason: mobile base, long-distance travel and the finale.
    c6 = Chapter(
        "to_the_edge_of_reason",
        "To the Edge of Reason",
        "Link the sky base, stock up and travel to the world border.",
        "minecraft:lodestone",
    )
    a = c6.add(Quest("border/wap", "Wireless Access Point", [
        "The Wireless Access Point extends your ME network to wireless terminals.",
        "Place it high and keep it powered.",
    ], "ae2:wireless_access_point", 0, 0, [], ["auto/complete"]))
    a.tasks.append(item_task(a, "ae2:wireless_access_point"))

    booster = c6.add(Quest("border/booster", "Wireless Booster", [
        "Wireless Boosters extend the range of your access point.",
        "Place them in the access point's upgrade slots.",
    ], "ae2:wireless_booster", 0, 3, [], [a.key]))
    booster.tasks.append(item_task(booster, "ae2:wireless_booster", 2))

    b = c6.add(Quest("border/wireless_terminal", "Wireless Terminal", [
        "The Wireless Terminal lets you access the ME network from anywhere in range.",
        "Bind it to the network by right-clicking the access point.",
    ], "ae2:wireless_terminal", 2.5, 0, [], [a.key]))
    b.tasks.append(item_task(b, "ae2:wireless_terminal"))

    chest = c6.add(Quest("border/me_chest", "ME Chest", [
        "The ME Chest is a standalone storage cell with a terminal.",
        "It is useful for small outposts where a full drive is overkill.",
    ], "ae2:chest", 2.5, 3, [], [b.key]))
    chest.tasks.append(item_task(chest, "ae2:chest"))

    c = c6.add(Quest("border/quantum_ring", "Quantum Ring", [
        "Quantum Rings connect two networks across dimensions or extreme distances.",
        "Build a ring of eight blocks around a Quantum Link.",
    ], "ae2:quantum_ring", 5, 0, [], [b.key]))
    c.tasks.append(item_task(c, "ae2:quantum_ring", 4))

    d = c6.add(Quest("border/quantum_link", "Quantum Link", [
        "The Quantum Link is the core of a quantum bridge. Two linked networks behave as one.",
        "Place it in the center of a Quantum Ring.",
    ], "ae2:quantum_link", 7.5, 0, [], [c.key]))
    d.tasks.append(item_task(d, "ae2:quantum_link"))

    e = c6.add(Quest("border/spatial_pylon", "Spatial Pylon", [
        "Spatial Pylons define the corners of a spatial storage region.",
        "You need at least three to define a volume.",
    ], "ae2:spatial_pylon", 10, 0, [], [d.key]))
    e.tasks.append(item_task(e, "ae2:spatial_pylon", 3))

    f = c6.add(Quest("border/spatial_io", "Spatial IO Port", [
        "The Spatial IO Port moves a defined region into spatial storage.",
        "It is the gateway between your base and a pocket dimension.",
    ], "ae2:spatial_io_port", 12.5, 0, [], [e.key]))
    f.tasks.append(item_task(f, "ae2:spatial_io_port"))

    g = c6.add(Quest("border/spatial_cell", "Spatial Storage Cell", [
        "Spatial Storage Cells hold the regions you capture. Bigger cells hold bigger regions.",
        "A 16-block cell is enough for a small outpost.",
    ], "ae2:spatial_storage_cell_16", 15, 0, [], [f.key]))
    g.tasks.append(item_task(g, "ae2:spatial_storage_cell_16"))

    h = c6.add(Quest("border/anchor", "Sky Base Anchor", [
        "A Lodestone anchors your sky base and makes it easy to find with a compass.",
        "Place one at the heart of the base before you expand.",
    ], "minecraft:lodestone", 17.5, 0, [], [g.key]))
    h.tasks.append(item_task(h, "minecraft:lodestone"))

    i = c6.add(Quest("border/stock", "Stock Up", [
        "The border is tens of thousands of blocks away. Bring food, blocks, tools and a bed.",
        "A bed is the difference between a setback and a disaster.",
    ], "minecraft:chest", 20, 0, [], [h.key]))
    i.tasks.append(check_task(i))

    j = c6.add(Quest("border/1000", "Travel 1,000 Blocks", [
        "Leave spawn behind and establish a first forward camp.",
        "Use the nether or an airship if you have one; both are faster than walking.",
    ], "minecraft:compass", 22.5, 0, [], [i.key]))
    j.tasks.append(check_task(j))

    compass = c6.add(Quest("border/compass", "Compass", [
        "A compass points to your spawn point. It is your backup when maps fail.",
        "Carry one even if you rely on waypoints.",
    ], "minecraft:compass", 22.5, 3, [], [j.key]))
    compass.tasks.append(item_task(compass, "minecraft:compass"))

    k = c6.add(Quest("border/forward_base", "Forward Base", [
        "Place a Lodestone and a bed. This is your respawn and navigation anchor.",
        "Build a small shelter before you continue.",
    ], "minecraft:lodestone", 25, 0, [], [j.key]))
    k.tasks.append(item_task(k, "minecraft:lodestone"))

    l = c6.add(Quest("border/cartography", "Cartography Table", [
        "A Cartography Table lets you copy and zoom maps.",
        "Keep a map of your route so you can find your way home.",
    ], "minecraft:cartography_table", 27.5, 0, [], [k.key]))
    l.tasks.append(item_task(l, "minecraft:cartography_table"))

    m = c6.add(Quest("border/waypoints", "Waypoint Network", [
        "Set Xaero's waypoints at every base and landmark.",
        "A waypoint network turns a dangerous journey into a repeatable route.",
    ], "minecraft:compass", 30, 0, [], [l.key]))
    m.tasks.append(check_task(m))

    pearl = c6.add(Quest("border/pearl", "Ender Pearls", [
        "Ender Pearls get you out of trouble and across gaps.",
        "Keep a stack for the final journey.",
    ], "minecraft:ender_pearl", 30, 3, [], [m.key]))
    pearl.tasks.append(item_task(pearl, "minecraft:ender_pearl", 4))

    n = c6.add(Quest("border/5000", "Travel 5,000 Blocks", [
        "Five thousand blocks out, the terrain changes and resources get richer.",
        "Top up your supplies at the forward base before pushing on.",
    ], "minecraft:compass", 32.5, 0, [], [m.key]))
    n.tasks.append(check_task(n))

    o = c6.add(Quest("border/10000", "Travel 10,000 Blocks", [
        "Ten thousand blocks is deep into the world. Keep your base stocked and your maps current.",
        "Consider a second forward base here.",
    ], "minecraft:compass", 35, 0, [], [n.key]))
    o.tasks.append(check_task(o))

    p = c6.add(Quest("border/20000", "Travel 20,000 Blocks", [
        "Twenty thousand blocks. The border is close enough to feel real.",
        "Do not rush the last stretch; prepare for the final push.",
    ], "minecraft:compass", 37.5, 0, [], [o.key]))
    p.tasks.append(check_task(p))

    border = c6.add(Quest("border/border", "To the Edge of Reason", [
        "Reach the world border. Stand at the edge of the world and look out.",
        "You started with a water wheel and a dream. Now the world has an edge.",
    ], "minecraft:lodestone", 40, 0, [], [p.key], shape="hexagon", size=1.5))
    border.tasks.append(check_task(border))

    touch = c6.add(Quest("border/touch", "Touch the Border", [
        "Walk into the world border and touch it. There is nothing beyond.",
        "Take a screenshot. You earned it.",
    ], "minecraft:lodestone", 42.5, 0, [], [border.key]))
    touch.tasks.append(check_task(touch))

    final = c6.add(Quest("border/complete", "The Journey Complete", [
        "You reached the border. The pack is complete, but the world is yours to rebuild.",
        "Thank you for playing To the Edge of Reason.",
    ], "minecraft:lodestone", 45, 0, [], [border.key], shape="hexagon", size=1.5))
    final.tasks.append(check_task(final))
    final.rewards.append(item_reward(final, "minecraft:lodestone", 1))
    chapters.append(c6)

    return chapters


def lang_file(chapters: list[Chapter], group_id: str) -> str:
    lines: list[str] = ["{"]
    lines.append("\tchapter_group.%s.title: %s" % (group_id, q("To the Edge of Reason")))
    for chapter in chapters:
        lines.append("\tchapter.%s.title: %s" % (chapter.id, q(chapter.title)))
        lines.append("\tchapter.%s.chapter_subtitle: %s" % (chapter.id, q(chapter.subtitle)))
        for quest in chapter.quests:
            lines.append("\tquest.%s.title: %s" % (quest.id, q(quest.title)))
            desc = ", ".join(q(line) for line in quest.desc)
            lines.append("\tquest.%s.quest_desc: [%s]" % (quest.id, desc))
            for task in quest.tasks:
                # checkmark tasks need a title; item tasks get their item name automatically
                if 'type: "checkmark"' in task:
                    tid = task.split('id: "')[1].split('"')[0]
                    lines.append("\ttask.%s.title: %s" % (tid, q(quest.title)))
    lines.append("}")
    return "\n".join(lines) + "\n"


def chapter_group_file(group_id: str) -> str:
    return (
        "{\n"
        "\tchapter_groups: [\n"
        "\t\t{\n"
        "\t\t\tid: %s\n"
        "\t\t}\n"
        "\t]\n"
        "}\n"
    ) % q(group_id)


def data_file() -> str:
    return (
        "{\n"
        "\tversion: 13\n"
        "\tgrid_scale: 0.5d\n"
        "\tdefault_reward_team: false\n"
        "\tdefault_consume_items: false\n"
        "\tdefault_autoclaim_rewards: \"disabled\"\n"
        "\tdefault_quest_shape: \"circle\"\n"
        "\tdefault_quest_disable_jei: false\n"
        "\tdrop_loot_crates: false\n"
        "\tdefault_quest_size: 1.0d\n"
        "}\n"
    )


def main() -> None:
    if QUESTS.exists():
        shutil.rmtree(QUESTS)
    CHAPTERS.mkdir(parents=True)
    LANG.mkdir(parents=True)

    chapters = build()
    group_id = uid(GROUP_SEED)

    # sanity checks
    ids: set[str] = set()
    for chapter in chapters:
        if chapter.id in ids:
            raise SystemExit("duplicate chapter id: " + chapter.id)
        ids.add(chapter.id)
        for quest in chapter.quests:
            if quest.id in ids:
                raise SystemExit("duplicate quest id: " + quest.id)
            ids.add(quest.id)

    # dependencies may cross chapters now, so validate against every quest key
    all_keys = {quest.key for chapter in chapters for quest in chapter.quests}
    for chapter in chapters:
        for quest in chapter.quests:
            for dep in quest.deps:
                if dep not in all_keys:
                    raise SystemExit("missing dependency %s for %s" % (dep, quest.key))

    (QUESTS / "chapter_groups.snbt").write_text(chapter_group_file(group_id), encoding="utf-8")
    (QUESTS / "data.snbt").write_text(data_file(), encoding="utf-8")
    for order, chapter in enumerate(chapters):
        (CHAPTERS / (chapter.key + ".snbt")).write_text(
            chapter_file(chapter, order, group_id), encoding="utf-8"
        )
    (LANG / "en_us.snbt").write_text(lang_file(chapters, group_id), encoding="utf-8")

    quest_count = sum(len(c.quests) for c in chapters)
    print("generated %d chapters, %d quests" % (len(chapters), quest_count))
    print("group id:", group_id)


if __name__ == "__main__":
    main()
