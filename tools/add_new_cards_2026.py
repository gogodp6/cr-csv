"""Add the 1v1 cards released after the 2023-03-27 data, with stats from the Clash Royale Wiki (Dec 2026).

Each new row starts as a copy of a similar existing row (the "template"), then the
stats the wiki gives are written over it. Columns not listed below keep the
template's value, so art names and hidden values such as mass come from the template.
Everything set here, and what is not modelled, is listed in NEW_CARDS_2026.md.

Usage: python3 tools/add_new_cards_2026.py assets
Run once: a row that already exists is not added again.
"""
import os
import sys

A = sys.argv[1]
LEVEL = 11
WIKI = "https://clashroyale.fandom.com/wiki/"

# (file, new name, template row, {column: value}, wiki page, notes)
# A value ("L", n) is a level-11 stat: it is stored as the base value for the row's rarity.
# Seconds and tiles are already converted: ms and 1/1000 tile.
L = lambda v: ("L", v)
NEW = [
    # ---------------- Berserker (Common, 2)
    ("characters", "Berserker", "Knight",
     {"Hitpoints": L(896), "Damage": L(102), "HitSpeed": 600, "LoadTime": 400, "Speed": 90, "Range": 800, "TID": ""},
     "Berserker", ""),
    ("spells_characters", "Berserker", "Knight",
     {"ManaCost": 2, "SummonCharacter": "Berserker", "TID": "", "TID_INFO": ""}, "Berserker", ""),

    # ---------------- Little Prince (Champion, 3) and his Guardienne
    ("projectiles", "LittlePrinceProjectile", "MusketeerProjectile",
     {"Rarity": "Champion", "Speed": 800, "Damage": L(104)}, "Little_Prince", ""),
    ("characters", "LittlePrince", "Musketeer",
     {"Rarity": "Champion", "Hitpoints": L(698), "HitSpeed": 1200, "LoadTime": 800, "Range": 5500,
      "Projectile": "LittlePrinceProjectile", "TID": ""},
     "Little_Prince", "Hit speed speeds up 1.2 s, 0.6 s, 0.4 s after 3 attacks on a target: not modelled, stage 1 stored."),
    ("characters", "LittlePrinceGuardienne", "Knight",
     {"Rarity": "Champion", "Hitpoints": L(1600), "Damage": L(217), "HitSpeed": 1200, "LoadTime": 700,
      "DeployTime": 300, "TID": ""},
     "Little_Prince", "Comes in with the Royal Rescue ability (3 elixir, single use, dash 4 tiles, 256 charge damage): ability not modelled."),
    ("spells_characters", "LittlePrince", "Knight",
     {"Rarity": "Champion", "ManaCost": 3, "SummonCharacter": "LittlePrince", "TID": "", "TID_INFO": ""},
     "Little_Prince", ""),

    # ---------------- Boss Bandit (Champion, 6)
    ("characters", "BossBandit", "Assassin",
     {"Rarity": "Champion", "Hitpoints": L(2624), "Damage": L(244), "DashDamage": L(489), "HitSpeed": 1100,
      "LoadTime": 700, "Speed": 90, "Range": 800, "DashMinRange": 3500, "DashMaxRange": 6000, "TID": ""},
     "Boss_Bandit", "Getaway Grenade ability (1 elixir, usable twice, dash 6 tiles, 3 s invisible): not modelled."),
    ("spells_characters", "BossBandit", "Assassin",
     {"Rarity": "Champion", "ManaCost": 6, "SummonCharacter": "BossBandit", "TID": "", "TID_INFO": ""},
     "Boss_Bandit", ""),

    # ---------------- Goblin Demolisher (Rare, 4)
    ("projectiles", "GoblinDemolisherProjectile", "BabyDragonProjectile",
     {"Rarity": "Rare", "Speed": 400, "Damage": L(186), "Radius": 1500, "AoeToAir": ""}, "Goblin_Demolisher", ""),
    ("characters", "GoblinDemolisher", "Bomber",
     {"Rarity": "Rare", "Hitpoints": L(1300), "HitSpeed": 1200, "LoadTime": 700, "Speed": 60, "Range": 5000,
      "Projectile": "GoblinDemolisherProjectile", "TID": ""},
     "Goblin_Demolisher", "At 50% hitpoints he turns into the kamikaze form below: the switch is not modelled."),
    ("characters", "GoblinDemolisherKamikaze", "Wallbreaker",
     {"Rarity": "Rare", "Hitpoints": L(650), "Speed": 120, "Range": 500, "DeathDamage": L(404),
      "DeathDamageRadius": 2500, "Projectile": "", "TID": ""},
     "Goblin_Demolisher", "Hitpoints = half of the full form; runs at buildings for up to 10 s, then explodes for the death damage."),
    ("spells_characters", "GoblinDemolisher", "Bomber",
     {"Rarity": "Rare", "ManaCost": 4, "SummonCharacter": "GoblinDemolisher", "TID": "", "TID_INFO": ""},
     "Goblin_Demolisher", ""),

    # ---------------- Goblin Machine (Legendary, 5)
    ("projectiles", "GoblinMachineRocket", "BabyDragonProjectile",
     {"Rarity": "Legendary", "Speed": 250, "Damage": L(304), "Radius": 1500, "CrownTowerDamagePercent": -50},
     "Goblin_Machine", ""),
    ("characters", "GoblinMachine", "Knight",
     {"Rarity": "Legendary", "Hitpoints": L(2150), "Damage": L(212), "HitSpeed": 1200, "LoadTime": 700,
      "Speed": 60, "Range": 1200, "TID": ""},
     "Goblin_Machine", "Also fires GoblinMachineRocket every 3.5 s (first after 1.5 s) at targets 2.5 to 5 tiles away, air and ground: the second attack is not modelled."),
    ("spells_characters", "GoblinMachine", "Knight",
     {"Rarity": "Legendary", "ManaCost": 5, "SummonCharacter": "GoblinMachine", "TID": "", "TID_INFO": ""},
     "Goblin_Machine", ""),

    # ---------------- Goblinstein (Champion, 5): Doctor + Monster
    ("projectiles", "GoblinsteinDoctorProjectile", "MusketeerProjectile",
     {"Rarity": "Champion", "Damage": L(92)}, "Goblinstein", ""),
    ("characters", "GoblinsteinDoctor", "Musketeer",
     {"Rarity": "Champion", "Hitpoints": L(721), "HitSpeed": 1800, "LoadTime": 1300, "Range": 5500,
      "Projectile": "GoblinsteinDoctorProjectile", "TID": ""},
     "Goblinstein", "Each hit freezes for 0.5 s: not modelled."),
    ("characters", "GoblinsteinMonster", "Giant",
     {"Rarity": "Champion", "Hitpoints": L(2393), "Damage": L(128), "HitSpeed": 1500, "LoadTime": 700,
      "Speed": 60, "Range": 1200, "TID": ""},
     "Goblinstein", "Lightning Link ability (2 elixir, 107 damage, 23 to crown towers) between Doctor and Monster: not modelled."),
    ("spells_characters", "Goblinstein", "Giant",
     {"Rarity": "Champion", "ManaCost": 5, "SummonCharacter": "GoblinsteinMonster",
      "SummonCharacterSecond": "GoblinsteinDoctor", "SummonCharacterSecondCount": 1, "TID": "", "TID_INFO": ""},
     "Goblinstein", ""),

    # ---------------- Minion Giant (Rare, 4)
    ("projectiles", "MinionGiantSpit", "BabyDragonProjectile",
     {"Rarity": "Rare", "Damage": L(168)}, "Minion_Giant", "Splash radius not on the wiki: Baby Dragon's 1.5 tiles kept."),
    ("characters", "MinionGiant", "Balloon",
     {"Rarity": "Rare", "Hitpoints": L(1817), "HitSpeed": 1700, "LoadTime": 1200, "Speed": 60, "Range": 4000,
      "Projectile": "MinionGiantSpit", "Damage": "", "DeathSpawnCharacter": "", "TID": ""},
     "Minion_Giant", "First hit speed is 'Unknown' on the wiki: 0.5 s assumed. The wiki DPS column (126) does not match 168 / 1.7 s."),
    ("spells_characters", "MinionGiant", "Balloon",
     {"Rarity": "Rare", "ManaCost": 4, "SummonCharacter": "MinionGiant", "TID": "", "TID_INFO": ""},
     "Minion_Giant", ""),

    # ---------------- Ronin (Legendary, 5)
    ("characters", "Ronin", "Knight",
     {"Rarity": "Legendary", "Hitpoints": L(1779), "Damage": L(371), "HitSpeed": 1300, "LoadTime": 900,
      "Speed": 90, "Range": 1200, "TID": ""},
     "Ronin", "Parries one melee attack every 3.5 s and hits back for 200% of it: not modelled."),
    ("spells_characters", "Ronin", "Knight",
     {"Rarity": "Legendary", "ManaCost": 5, "SummonCharacter": "Ronin", "TID": "", "TID_INFO": ""}, "Ronin", ""),

    # ---------------- Rune Giant (Epic, 4)
    ("characters", "RuneGiant", "Giant",
     {"Rarity": "Epic", "Hitpoints": L(2662), "Damage": L(120), "HitSpeed": 1500, "LoadTime": 1000,
      "Speed": 60, "Range": 1200, "TID": ""},
     "Rune_Giant", "Buffs the 2 nearest allies within 8.5 tiles for 5 s: every 3rd attack deals 220 extra damage. Not modelled."),
    ("spells_characters", "RuneGiant", "Giant",
     {"Rarity": "Epic", "ManaCost": 4, "SummonCharacter": "RuneGiant", "TID": "", "TID_INFO": ""}, "Rune_Giant", ""),

    # ---------------- Spirit Empress (Legendary): 6-elixir air form and 3-elixir ground form
    ("projectiles", "SpiritEmpressProjectile", "MusketeerProjectile",
     {"Rarity": "Legendary", "Damage": L(320)}, "Spirit_Empress", ""),
    ("characters", "SpiritEmpressAir", "MegaMinion",
     {"Rarity": "Legendary", "Hitpoints": L(1121), "HitSpeed": 1400, "LoadTime": 800, "Speed": 60, "Range": 5000,
      "Projectile": "SpiritEmpressProjectile", "AttacksGround": "true", "AttacksAir": "true", "TID": ""},
     "Spirit_Empress", "6-elixir flying form, ranged, hits air and ground, first hit 0.6 s. Hitpoints 1121 = 1192 (after the 1 Sep 2025 -10%) -1% (2 Mar 2026) -5% (4 May 2026); matches the wiki table. Damage 320 = 309 +4% (8 Sep 2026)."),
    ("characters", "SpiritEmpressGround", "Knight",
     {"Rarity": "Legendary", "Hitpoints": L(1125), "Damage": L(320), "HitSpeed": 1200, "LoadTime": 900,
      "Speed": 90, "Range": 1200, "AttacksAir": "", "TID": ""},
     "Spirit_Empress", "3-elixir ground form, melee, hits ground only, fast, first hit 0.3 s. Hitpoints estimated: 1134 (LDPlayer, Sep 2025) +10% (3 Nov 2025) -7% (2 Mar 2026) -3% (4 May 2026) = about 1125. Check in game."),
    ("spells_characters", "SpiritEmpress", "MegaMinion",
     {"Rarity": "Legendary", "ManaCost": 6, "SummonCharacter": "SpiritEmpressAir", "TID": "", "TID_INFO": ""},
     "Spirit_Empress", "One card in the game, and the form is not your choice: with 6+ elixir it always costs 6 and plays the air form (you cannot play the ground form then); with under 6 elixir it costs 3 and plays the ground form. Stored as two card rows: this one is the 6-elixir form."),
    ("spells_characters", "SpiritEmpressGround", "Knight",
     {"Rarity": "Legendary", "ManaCost": 3, "SummonCharacter": "SpiritEmpressGround", "TID": "", "TID_INFO": ""},
     "Spirit_Empress", "The 3-elixir form of the same card: only playable when you have under 6 elixir. Not a separate card in a deck."),

    # ---------------- Suspicious Bush (Rare, 2)
    ("characters", "BushGoblin", "Goblin",
     {"Rarity": "Rare", "Hitpoints": L(304), "Damage": L(256), "HitSpeed": 1400, "Speed": 60, "Range": 800, "TID": ""},
     "Suspicious_Bush", ""),
    ("characters", "SuspiciousBush", "Wallbreaker",
     {"Rarity": "Rare", "Hitpoints": L(81), "Speed": 60, "Range": 500, "Projectile": "", "DeathSpawnCharacter": "BushGoblin",
      "DeathSpawnCount": 2, "TID": ""},
     "Suspicious_Bush", "Hidden while moving; when it reaches a building or dies it releases 2 Bush Goblins (stored as a death spawn)."),
    ("spells_characters", "SuspiciousBush", "Wallbreakers",
     {"Rarity": "Rare", "ManaCost": 2, "SummonCharacter": "SuspiciousBush", "TID": "", "TID_INFO": ""},
     "Suspicious_Bush", ""),

    # ---------------- Goblin Curse (Epic spell, 2)
    ("characters", "CursedGoblin", "Goblin",
     {"Rarity": "Epic", "Hitpoints": L(202), "Damage": L(120), "HitSpeed": 1100, "LoadTime": 700, "TID": ""},
     "Goblin_Curse", "Enemy troops that die while cursed come back as one of these on your side: not modelled."),
    ("area_effect_objects", "GoblinCurse", "Poison",
     {"Rarity": "Epic", "LifeDuration": 6000, "Radius": 3000, "HitSpeed": 1000, "Damage": L(35),
      "CrownTowerDamagePercent": -71, "Buff": "", "BuffTime": "", "BuffNumber": ""},
     "Goblin_Curse", "6 hits of 35 (10 to crown towers)."),
    ("spells_other", "GoblinCurse", "Poison",
     {"Rarity": "Epic", "ManaCost": 2, "Radius": 3000, "AreaEffectObject": "GoblinCurse", "TID": "", "TID_INFO": ""},
     "Goblin_Curse", ""),

    # ---------------- Vines (Epic spell, 3)
    ("area_effect_objects", "Vines", "Poison",
     {"Rarity": "Epic", "LifeDuration": 2000, "Radius": 2500, "HitSpeed": 1000, "Damage": L(153),
      "CrownTowerDamagePercent": -75, "MaximumTargets": 3, "HitBiggestTargets": "TRUE",
      "Buff": "Freeze", "BuffTime": 2000, "BuffNumber": 1},
     "Vines", "Grabs the 3 highest-hitpoint troops in range, holds them 2 s (air troops are pulled to the ground), 2 hits of 153 (39 to crown towers). Deploy time 0.9 s."),
    ("spells_other", "Vines", "Poison",
     {"Rarity": "Epic", "ManaCost": 3, "Radius": 2500, "AreaEffectObject": "Vines", "TID": "", "TID_INFO": ""},
     "Vines", ""),

    # ---------------- Void (Epic spell, 5)
    ("area_effect_objects", "Void", "Poison",
     {"Rarity": "Epic", "LifeDuration": 4000, "Radius": 2500, "HitSpeed": 1333, "Damage": L(696),
      "CrownTowerDamagePercent": -86, "Buff": "", "BuffTime": "", "BuffNumber": ""},
     "Void", "3 hits. Damage per hit depends on how many targets are inside: 1 target 696 (97 to crown towers), 2 to 4 targets 307 (51), 5+ targets 153 (35). The 1-target value is stored."),
    ("spells_other", "Void", "Poison",
     {"Rarity": "Epic", "ManaCost": 5, "Radius": 2500, "AreaEffectObject": "Void", "TID": "", "TID_INFO": ""},
     "Void", ""),

    # ---------------- Tower troops (replace the Tower Princess on the princess towers)
    ("projectiles", "CannoneerProjectile", "TowerPrincessProjectile", {"Damage": L(320)}, "Cannoneer", ""),
    ("buildings", "CannoneerTower", "PrincessTower",
     {"Hitpoints": L(2616), "HitSpeed": 2200, "LoadTime": 1400, "Projectile": "CannoneerProjectile", "TID": ""},
     "Cannoneer", "Tower troop. First hit 0.8 s."),
    ("projectiles", "DaggerDuchessProjectile", "TowerPrincessProjectile", {"Damage": L(107), "Speed": 1000},
     "Dagger_Duchess", ""),
    ("buildings", "DaggerDuchessTower", "PrincessTower",
     {"Hitpoints": L(2768), "HitSpeed": 500, "Projectile": "DaggerDuchessProjectile", "TID": ""},
     "Dagger_Duchess", "Tower troop. Throws up to 8 daggers at 0.5 s, then reloads one at a time (about 1.4 s per dagger): only the 0.5 s burst is stored."),
    ("projectiles", "RoyalChefProjectile", "TowerPrincessProjectile", {"Damage": L(109)}, "Royal_Chef", ""),
    ("buildings", "RoyalChefTower", "PrincessTower",
     {"Hitpoints": L(2703), "HitSpeed": 1000, "LoadTime": 200, "Projectile": "RoyalChefProjectile", "TID": ""},
     "Royal_Chef", "Tower troop. First hit 0.8 s. Every 23 to 38 s throws a pancake at your highest-hitpoint troop: +1 level. Not modelled."),
]

# ---------------------------------------------------------------- helpers (same as update_2026.py)
def split_raw(line):
    """Split one CSV line into raw fields (quotes kept), so copied fields keep their exact text."""
    out, cur, qt = [], "", False
    for ch in line:
        if ch == '"':
            qt = not qt
            cur += ch
        elif ch == "," and not qt:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def load_lines(a, f):
    p = os.path.join(a, "csv_logic", f + ".csv")
    with open(p, newline="", encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    return p, lines, [c.strip('"') for c in split_raw(lines[0])]


rar_mult, rar_rel = {}, {}
_, rl, rh = load_lines(A, "rarities")
cur = None
for ln in rl[2:]:
    if not ln:
        continue
    c = [x.strip('"') for x in split_raw(ln)]
    if c[0]:
        cur = c[0]
        rar_mult[cur] = [100]
        rar_rel[cur] = int(c[rh.index("RelativeLevel")])
    if c[rh.index("PowerLevelMultiplier")]:
        rar_mult[cur].append(int(c[rh.index("PowerLevelMultiplier")]))


def m11(r):
    return rar_mult[r][max(LEVEL - 1 - rar_rel[r], 0)]


def base_for(v, r):
    b = max(int(v * 100 // m11(r)) - 2, 1)
    while int(b * m11(r) // 100) < v:
        b += 1
    return b


def q(v, like):
    """Write v quoted if the template cell was quoted, and quote any text."""
    s = str(v)
    if s == "":
        return ""
    if like.startswith('"') or not s.lstrip("-").isdigit():
        return '"' + s + '"'
    return s


cache = {}
log = []
for f, name, tmpl, cols, page, note in NEW:
    if f not in cache:
        cache[f] = load_lines(A, f)
    p, lines, head = cache[f]
    names = [split_raw(ln)[0].strip('"') for ln in lines]
    if name in names:
        log.append((f, name, tmpl, "(already there, skipped)", page, note))
        continue
    cells = split_raw(lines[names.index(tmpl)])
    cells += [""] * (len(head) - len(cells))
    cells[0] = '"' + name + '"'
    rar = cols.get("Rarity", cells[head.index("Rarity")].strip('"')) if "Rarity" in head else "Common"
    shown = []
    for c, v in cols.items():
        i = head.index(c)            # KeyError = wrong column name: stop
        if isinstance(v, tuple):
            v = base_for(v[1], rar)
            shown.append(f"{c} {cols[c][1]} at level 11")
        else:
            shown.append(f"{c} {v if v != '' else '(empty)'}")
        cells[i] = q(v, cells[i])
    # the row goes at the end of the file, before the trailing empty line
    end = len(lines)
    while end and lines[end - 1] == "":
        end -= 1
    lines.insert(end, ",".join(cells))
    log.append((f, name, tmpl, "; ".join(shown), page, note))

for f, (p, lines, head) in cache.items():
    with open(p, "w", newline="", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

added = [x for x in log if not x[3].startswith("(already")]
if not added:
    print("0 rows added (all already there); NEW_CARDS_2026.md left as it is")
    sys.exit(0)
out = ["# New 1v1 cards added (stats as of December 2026)", "",
       "Cards released after the 2023-03-27 data, added by `tools/add_new_cards_2026.py`.",
       "Stats are level-11 values from each card's Clash Royale Wiki page, stored as base values for the row's",
       "rarity like the rest of the files (for Rare/Epic/Legendary rows the stored base can give 1 more than the wiki at level 11, from rounding). Each row is a copy of the template row, with the listed columns changed;",
       "every other column (art, mass, collision, sight range...) is the template's and is a guess.",
       "Special abilities and mechanics the CSV columns cannot express are listed under Not modelled.", "",
       "Not added: evolutions and hero versions (not in these files' format), event-only cards, Super cards.", "",
       "| File | New row | Template | Set | Wiki page | Not modelled / notes |",
       "|---|---|---|---|---|---|"]
for f, name, tmpl, shown, page, note in log:
    out.append(f"| {f} | {name} | {tmpl} | {shown} | [{page.replace('_', ' ')}]({WIKI}{page}) | {note} |")
with open(os.path.join(A, "..", "NEW_CARDS_2026.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print(len(added), "rows added")
