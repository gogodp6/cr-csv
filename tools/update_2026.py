"""Bring the March 2023 battle data up to date (December 2026).

python3 -I tools/update_2026.py assets [--dry]

Every change below names its source. Sources, newest first:
  VH  = Clash Royale Wiki, "Version History" (balance change lists, 2023-2026)
  CH  = the card's own page on the Clash Royale Wiki, "History" section
  WT  = the card's own page on the Clash Royale Wiki, stat table (level 11 numbers)
When the stat table is older than a dated change, the dated change is applied on top of it.

Value kinds:
  L11 = level 11 value, turned into the file's level 1 base with rarities.csv (the game rounds down)
  s   = seconds  -> milliseconds      t = tiles -> 1/1000 tile      c = tiles -> 1/100 tile (ChargeRange)
  ct  = Crown Tower damage in % of full damage -> CrownTowerDamagePercent (stored as % - 100)
  raw = written as is ("" empties the cell)
Writes CHANGES_2026.md next to the assets folder.
"""
import csv, os, sys

A = sys.argv[1]
DRY = "--dry" in sys.argv
LEVEL = 11

# (file, row, column, value, kind, date, source, note)
CHANGES = [
    # ---------------- troops ----------------
    ("characters", "Archer", "LoadTime", 0.5, "first", "2023-04-04", "CH", "first hit 0.5 s (from 0.1)"),
    ("projectiles", "ArcherArrow", "Damage", 112, "L11", "2025-08-04", "CH", "+5% damage"),
    ("characters", "Goblin", "Damage", 125, "L11", "2026-08-04", "CH+WT", "+4% damage"),
    ("characters", "Goblin", "LoadTime", 0.6, "first", "2025-04-09", "CH", "first hit 0.6 s"),
    ("characters", "Giant", "Hitpoints", 3968, "L11", "2026-02-02", "CH+WT", "-3% hitpoints"),
    ("characters", "Giant", "Damage", 253, "L11", "2025-03-31", "CH+WT", "-0.39% damage"),
    ("characters", "Minion", "Hitpoints", 229, "L11", "2025-08-07", "CH", "+16% then -14% hitpoints"),
    ("projectiles", "MinionSpit", "Damage", 106, "L11", "2025-10-06", "CH", "-9% damage"),
    ("characters", "Minion", "HitSpeed", 1.2, "s", "2026-02-02", "CH", "hit speed 1.2 s (1.0 -> 1.1 -> 1.2)"),
    ("characters", "Minion", "Range", 2.5, "t", "2025-08-04", "CH", "range 2.5 tiles (from 1.6, no longer melee)"),
    ("characters", "Balloon", "Hitpoints", 1679, "L11", "2025-03-31", "WT", ""),
    ("characters", "Witch", "Hitpoints", 839, "L11", "2025-03-31", "CH+WT", "+0.11% hitpoints"),
    ("projectiles", "WitchProjectile", "Damage", 135, "L11", "2025-03-31", "CH+WT", "+0.74% damage"),
    ("projectiles", "WitchProjectile", "Radius", 1.5, "t", "2025-01-08", "CH", "splash 1.5 tiles (from 1)"),
    ("characters", "Barbarian", "Hitpoints", 716, "L11", "2026-08-04", "CH+WT", "+3% (Mar 2026) and +4% (Aug 2026) hitpoints"),
    ("characters", "Barbarian", "HitSpeed", 1.4, "s", "2026-03-02", "CH", "hit speed 1.4 s (from 1.3)"),
    ("characters", "Skeleton", "HitSpeed", 1.1, "s", "2025-10-06", "CH", "hit speed 1.1 s (from 1.0)"),
    ("characters", "Valkyrie", "Hitpoints", 1907, "L11", "2024-03-31", "CH+WT", "-0.05% hitpoints"),
    ("characters", "Valkyrie", "Damage", 266, "L11", "2024-03-31", "CH+WT", "-0.45% damage"),
    ("characters", "Bomber", "Hitpoints", 304, "L11", "", "WT", "wiki stat table (no dated change found)"),
    ("projectiles", "BombSkeletonProjectile", "Damage", 212, "L11", "2026-09-08", "VH+WT", "-6% damage on the wiki's 225"),
    ("characters", "Musketeer", "Hitpoints", 721, "L11", "2025-03-31", "WT", ""),
    ("projectiles", "MusketeerProjectile", "Damage", 217, "L11", "2025-03-31", "CH+WT", "-0.45% damage"),
    ("characters", "Musketeer", "LoadTime", 0.7, "first", "2025-02-04", "CH", "first hit 0.7 s (from 0.8)"),
    ("projectiles", "BabyDragonProjectile", "Damage", 168, "L11", "2026-07-06", "CH+WT", "+0.62% (2025) and +4% (Jul 2026) damage"),
    ("projectiles", "BabyDragonProjectile", "Radius", 1.5, "t", "2025-01-08", "CH", "splash 1.5 tiles (from 1.2)"),
    ("characters", "Prince", "Damage", 391, "L11", "2024-03-31", "CH+WT", "-0.25% damage"),
    ("characters", "Prince", "ChargeRange", 2.5, "c", "2025-10-06", "CH", "charges after 2.5 tiles (from 3)"),
    ("characters", "Wizard", "Hitpoints", 832, "L11", "2024-08-06", "CH+WT", "+4.8% and +0.13% hitpoints, wiki 832"),
    ("projectiles", "chr_wizardProjectile", "Damage", 303, "L11", "2026-09-08", "VH", "+8% damage"),
    ("characters", "Wizard", "LoadTime", 0.5, "first", "2026-09-08", "VH", "first hit 0.5 s (from 0.4)"),
    ("characters", "SpearGoblin", "HitSpeed", 1.6, "s", "2026-08-04", "CH+VH", "hit speed 1.6 s (from 1.7)"),
    ("characters", "GiantSkeleton", "Hitpoints", 3376, "L11", "2026-05-04", "CH", "+6% (2024), +0.02%, -7% (May 2026) hitpoints"),
    ("characters", "GiantSkeleton", "Damage", 276, "L11", "2025-07-08", "CH+WT", "+4% damage"),
    ("characters", "GiantSkeleton", "HitSpeed", 1.3, "s", "2026-01-12", "CH", "hit speed 1.3 s (from 1.4)"),
    ("characters", "GiantSkeleton", "CollisionRadius", 0.75, "t", "2026-05-04", "CH", "radius 0.75 tiles (from 1)"),
    ("buildings", "GiantSkeletonBomb", "DeathDamage", "+0.18%,+29%", "pct", "2026-05-04", "CH", "+0.18% and +29% bomb damage"),
    ("buildings", "GiantSkeletonBomb", "CrownTowerDamagePercent", "", "raw", "2026-05-04", "CH", "bomb no longer does double damage to Crown Towers"),
    ("characters", "HogRider", "Hitpoints", 1697, "L11", "2025-03-31", "CH+WT", "+0.05% hitpoints"),
    ("characters", "HogRider", "Damage", 317, "L11", "2025-03-31", "CH+WT", "-0.31% damage"),
    ("projectiles", "ice_wizardProjectile", "Damage", 89, "L11", "2025-03-31", "CH+WT", "-1.11% damage"),
    ("projectiles", "ice_wizardProjectile", "Radius", 1.5, "t", "2024-08-06", "CH", "splash 1.5 tiles (from 1)"),
    ("area_effect_objects", "IceWizardCold", "Radius", 3.0, "t", "2023-06-06", "CH", "spawn zap radius 3 tiles (from 2.5)"),
    ("characters", "RoyalGiant", "Hitpoints", 3164, "L11", "2024-05-14", "CH+WT", "+3% hitpoints"),
    ("characters", "SkeletonWarrior", "Damage", 117, "L11", "2025-05-05", "CH+WT", "+0.82% then -4% damage"),
    ("characters", "SkeletonWarrior", "LoadTime", 0.5, "first", "2025-10-06", "CH", "first hit 0.5 s"),
    ("characters", "SkeletonWarrior", "ShieldHitpoints", 256, "L11", "2024-01-03", "CH+WT", "+7% shield"),
    ("characters", "Princess", "LoadTime", 0.3, "first", "2025-03-04", "CH", "first hit 0.3 s (from 0.5)"),
    ("characters", "Princess", "DeployTime", 1.2, "s", "2025-03-04", "CH", "deploy time 1.2 s (from 1)"),
    ("projectiles", "PrincessProjectile", "Damage", 168, "L11", "2025-03-31", "CH+WT", "-0.59% damage"),
    ("characters", "DarkPrince", "Damage", 266, "L11", "2025-09-01", "CH+WT", "+7% damage"),
    ("characters", "DarkPrince", "DamageSpecial", "+7%", "pct", "2025-09-01", "CH", "+7% charge damage"),
    ("characters", "DarkPrince", "HitSpeed", 1.4, "s", "2026-05-04", "CH", "hit speed 1.4 s (from 1.3)"),
    ("characters", "DarkPrince", "LoadTime", 0.6, "first", "", "WT", "first hit 0.6 s (wiki stat table)"),
    ("characters", "DarkPrince", "ChargeRange", 3.0, "c", "2025-01-08", "CH", "charges after 3 tiles (from 3.5)"),
    ("characters", "ThreeMusketeer", "Hitpoints", 906, "L11", "2026-10-05", "VH", "883 -> 906 (reworked into Elite Musketeers in Nov 2025)"),
    ("characters", "ThreeMusketeer", "HitSpeed", 1.3, "s", "2026-02-02", "CH", "hit speed 1.3 s"),
    ("characters", "ThreeMusketeer", "LoadTime", 0.7, "first", "2025-02-04", "CH", "first hit 0.7 s"),
    ("characters", "LavaHound", "Hitpoints", 3581, "L11", "2023-10-03", "CH+WT", "-6% hitpoints"),
    ("projectiles", "LavaHoundProjectile", "Damage", 71, "L11", "2026-10-05", "VH", "53 -> 71"),
    ("characters", "LavaHound", "HitSpeed", 1.5, "s", "2026-10-05", "VH", "hit speed 1.5 s (from 1.3)"),
    ("characters", "LavaPups", "Hitpoints", 217, "L11", "2025-03-31", "CH+WT", "+0.46% hitpoints"),
    ("projectiles", "LavaPupProjectile", "Damage", 81, "L11", "2025-03-31", "CH+WT", "-7% and -3.57% damage"),
    ("characters", "IceSpirits", "Hitpoints", 216, "L11", "2026-08-04", "VH", "-6% hitpoints"),
    ("characters", "FireSpirits", "Hitpoints", 216, "L11", "2026-08-04", "VH", "-6% hitpoints"),
    ("characters", "FireSpirits", "Range", 2.5, "t", "2025-02-04", "CH", "range 2.5 tiles (from 2)"),
    ("characters", "ElectroSpirit", "Hitpoints", 216, "L11", "2026-08-04", "VH", "-6% hitpoints"),
    ("characters", "HealSpirit", "Hitpoints", 215, "L11", "2026-08-04", "VH+WT", "-0.43% and -6% hitpoints"),
    ("characters", "Miner", "Damage", 194, "L11", "2025-03-31", "CH+WT", "+0.51% damage"),
    ("characters", "Miner", "HitSpeed", 1.3, "s", "2025-08-04", "CH", "hit speed 1.3 s (from 1.2)"),
    ("characters", "Miner", "CrownTowerDamagePercent", 20, "ct", "2026-07-06", "CH", "20% damage to Crown Towers (from 25%)"),
    ("characters", "ZapMachine", "Hitpoints", 1451, "L11", "2025-03-31", "CH+WT", "-0.06% hitpoints"),
    ("characters", "Bowler", "Hitpoints", 2081, "L11", "2025-03-31", "CH+WT", "+0.04% hitpoints"),
    ("projectiles", "BowlerProjectile", "Damage", 289, "L11", "2025-03-31", "CH+WT", "+0.34% damage"),
    ("projectiles", "BowlerProjectile", "ProjectileRange", 7.0, "t", "2026-08-04", "VH", "boulder travels 7 tiles (from 7.5)"),
    ("characters", "RageBarbarian", "Damage", 256, "L11", "2025-01-08", "CH+WT", "+6% damage"),
    ("characters", "BattleRam", "Hitpoints", 967, "L11", "2023-08-08", "CH+WT", "+6% and +0.1% hitpoints"),
    ("characters", "BattleRam", "ChargeRange", 3.0, "c", "2023-08-08", "CH", "charges after 3 tiles (from 3.5)"),
    ("characters", "BattleRam", "SightRange", 6.5, "t", "2026-09-08", "VH", "sight 6.5 tiles (from 5.5)"),
    ("characters", "InfernoDragon", "Hitpoints", 1295, "L11", "2025-03-31", "CH+WT", "+0.07% hitpoints"),
    ("characters", "IceGolemite", "Hitpoints", 1216, "L11", "2026-09-08", "VH+CH", "+10% (Jul 2025) then -7.5% (Sep 2026) on the wiki's 1315"),
    ("area_effect_objects", "FreezeIceGolemite", "BuffTime", 2.5, "s", "2026-09-08", "VH", "death slow lasts 2.5 s (1.5 -> 2 -> 2.5)"),
    ("projectiles", "MegaMinionSpit", "Damage", 312, "L11", "", "WT", "wiki stat table"),
    ("characters", "MegaMinion", "HitSpeed", 1.5, "s", "", "WT", "hit speed 1.5 s (wiki stat table)"),
    ("projectiles", "BlowdartGoblinProjectile", "Damage", 143, "L11", "2026-01-12", "CH", "+8.4%, -5%, -1.48%, +17%, -8% damage"),
    ("characters", "BlowdartGoblin", "HitSpeed", 0.8, "s", "2025-08-04", "CH", "hit speed 0.8 s (from 0.7)"),
    ("characters", "BlowdartGoblin", "SightRange", 7.5, "t", "2026-03-02", "CH", "sight 7.5 tiles"),
    ("characters", "ElectroWizard", "Hitpoints", 714, "L11", "2025-03-31", "WT", ""),
    ("characters", "ElectroWizard", "Damage", 115, "L11", "2025-03-04", "CH+WT", "+5% and -0.86% damage"),
    ("area_effect_objects", "ElectroWizardZap", "Radius", 3.0, "t", "2024-08-06", "CH", "spawn zap radius 3 tiles (from 2.5)"),
    ("characters", "Hunter", "Hitpoints", 885, "L11", "", "WT", "wiki stat table"),
    ("characters", "Hunter", "LoadTime", 0.7, "first", "", "WT", "first hit 0.7 s (wiki stat table)"),
    ("projectiles", "AxeManProjectile", "Damage", 180, "L11", "2026-03-02", "CH", "-0.59% then +7% damage"),
    ("projectiles", "AxeManProjectile", "ProjectileRange", 7.0, "t", "2026-08-04", "VH", "axe travels 7 tiles (from 7.5)"),
    ("characters", "Assassin", "Hitpoints", 906, "L11", "2025-03-31", "CH+WT", "-0.11% hitpoints"),
    ("characters", "Assassin", "Damage", 194, "L11", "2025-03-31", "CH+WT", "+0.51% damage"),
    ("characters", "Recruit", "Hitpoints", 547, "L11", "2024-05-14", "CH+WT", "+3% hitpoints"),
    ("characters", "DeliveryRecruit", "Hitpoints", 547, "L11", "2024-05-14", "CH", "+3% hitpoints"),
    ("characters", "DarkWitch", "Hitpoints", 906, "L11", "2024-03-31", "CH+WT", "-0.11% hitpoints"),
    ("characters", "Ghost", "Hitpoints", 1152, "L11", "2026-10-05", "VH", "1210 -> 1152"),
    ("characters", "Ghost", "Damage", 263, "L11", "2026-10-05", "VH", "261 -> 263"),
    ("characters", "Ghost", "BuffWhenNotAttackingTime", 2.0, "s", "2026-03-02", "CH", "turns invisible after 2 s (from 1.8)"),
    ("characters", "Ram", "Hitpoints", 1766, "L11", "2026-07-06", "CH+WT", "-4% (2025), +4% (Jul 2026) hitpoints"),
    ("characters", "Ram", "Damage", 271, "L11", "2026-10-05", "VH", "250 -> 271"),
    ("characters", "Ram", "HitSpeed", 1.7, "s", "2026-01-12", "CH", "hit speed 1.7 s (from 1.8)"),
    ("characters", "Ram", "ChargeRange", 2.5, "c", "2025-10-06", "CH", "charges after 2.5 tiles"),
    ("characters", "MiniZapMachine", "Hitpoints", 529, "L11", "2025-03-31", "CH+WT", "-0.18% hitpoints"),
    ("characters", "MiniZapMachine", "Damage", 117, "L11", "2025-03-31", "CH+WT", "+0.86% damage"),
    ("characters", "MiniZapMachine", "HitSpeed", 2.3, "s", "2026-09-08", "VH", "hit speed 2.3 s (2.1 -> 2.2 -> 2.3)"),
    ("characters", "MiniZapMachine", "LoadTime", 0.8, "first", "2025-08-04", "CH", "first hit 0.8 s (from 1.1)"),
    ("characters", "RascalBoy", "Hitpoints", 1868, "L11", "2026-06-01", "CH+WT", "+6% (2023), -4% (Jun 2026) hitpoints"),
    ("characters", "RascalBoy", "Damage", 217, "L11", "2025-11-03", "CH+WT", "+54% and +6% damage"),
    ("projectiles", "RascalGirlProjectile", "Damage", 125, "L11", "2025-07-08", "CH+WT", "-6% damage"),
    ("characters", "RascalGirl", "LoadTime", 0.5, "first", "2023-04-04", "CH", "first hit 0.5 s (from 0.8)"),
    ("characters", "MovingCannon", "Hitpoints", 1809, "L11", "2025-06-03", "CH+WT", "shield removed, +109% and +5% hitpoints"),
    ("characters", "MovingCannon", "ShieldHitpoints", "", "raw", "2025-05-05", "CH", "shield removed"),
    ("characters", "MovingCannon", "HitSpeed", 0.9, "s", "2024-08-06", "CH", "hit speed 0.9 s (from 1)"),
    ("characters", "MovingCannon", "LoadTime", 0.5, "first", "2024-08-06", "CH", "first hit 0.5 s (from 0.6)"),
    ("projectiles", "WallbreakerProjectile", "Damage", 302, "L11", "2026-10-05", "VH", "-10%, -20%, then 281 -> 302"),
    ("characters", "Wallbreaker", "Hitpoints", 330, "L11", "2025-03-31", "CH+WT", "-0.3% hitpoints"),
    ("characters", "GoblinGiant", "Hitpoints", 3022, "L11", "2026-06-01", "WT", "wiki stat table (+6%, -3.2%, -7%, +3% since 2023)"),
    ("characters", "SpearGoblinGiant", "HitSpeed", 1.6, "s", "2026-08-04", "CH", "backpack Spear Goblins hit every 1.6 s"),
    ("characters", "SpearGoblinGiant", "Range", 5.0, "t", "2025-10-06", "CH", "backpack Spear Goblins' range 5 tiles"),
    ("characters", "Fisherman", "Hitpoints", 870, "L11", "2024-03-31", "CH+WT", "-0.11% hitpoints"),
    ("characters", "Fisherman", "Damage", 194, "L11", "2024-03-31", "CH+WT", "+0.51% damage"),
    ("projectiles", "FishermanProjectile", "TargetBuff", "", "raw", "2026-04-06", "VH", "hook slow removed"),
    ("projectiles", "FishermanProjectile", "BuffTime", "", "raw", "2026-04-06", "VH", "hook slow removed"),
    ("characters", "EliteArcher", "Hitpoints", 529, "L11", "2025-03-31", "CH+WT", "-0.2% and -0.18% hitpoints"),
    ("projectiles", "EliteArcherArrow", "Damage", 136, "L11", "2026-08-04", "CH", "+8% (Dec 2025), -6% (Aug 2026) damage"),
    ("characters", "EliteArcher", "LoadTime", 0.7, "first", "2024-03-05", "CH", "first hit 0.7 s"),
    ("characters", "ElectroDragon", "Hitpoints", 1046, "L11", "2026-06-01", "CH", "-0.1%, +5% (Mar 2026), +5% (Jun 2026) hitpoints"),
    ("characters", "Firecracker", "LoadTime", 0.65, "first", "2023-06-30", "CH", "first hit 0.65 s"),
    ("characters", "Firecracker", "SightRange", 8.0, "t", "2025-08-04", "CH", "sight 8 tiles (from 8.5)"),
    ("characters", "Firecracker", "AttackPushBack", 1.0, "t", "2025-08-04", "CH", "recoil 1 tile (from 1.5)"),
    ("projectiles", "FirecrackerProjectile", "Speed", 500, "raw", "2026-04-06", "CH", "projectile speed 500 (from 400)"),
    ("characters", "MightyMiner", "Hitpoints", 2250, "L11", "2023-06-06", "CH+WT", "-2.2% hitpoints"),
    ("characters", "BattleHealer", "Hitpoints", 1920, "L11", "", "WT", "wiki stat table"),
    ("characters", "BattleHealer", "Damage", 268, "L11", "2026-08-04", "VH+WT", "+81% damage"),
    ("characters", "BattleHealer", "HitSpeed", 2.0, "s", "2026-08-04", "VH", "hit speed 2 s (from 1.5)"),
    ("area_effect_objects", "BattleHealerHeal", "Radius", 3.0, "t", "2026-08-04", "VH", "heal radius 3 tiles (from 4)"),
    ("characters", "SkeletonKing", "Hitpoints", 2298, "L11", "2024-06-17", "CH+WT", "-0.08% hitpoints"),
    ("characters", "SkeletonKing", "Damage", 204, "L11", "2024-06-17", "CH+WT", "-0.48% damage"),
    ("projectiles", "ArcherQueenArrow", "Damage", 232, "L11", "2026-08-26", "VH", "+3% damage"),
    ("characters", "GoldenKnight", "Hitpoints", 1799, "L11", "2024-06-17", "CH+WT", "-0.05% hitpoints"),
    ("characters", "GoldenKnight", "Damage", 168, "L11", "2026-10-05", "VH", "161 -> 168"),
    ("characters", "GoldenKnight", "DashSecondaryRange", 5.0, "t", "2026-10-05", "VH", "dash distance 5 tiles (6 -> 5.5 -> 5)"),
    ("characters", "Monk", "Hitpoints", 2214, "L11", "2025-07-08", "CH+WT", "+7.5% and +3% hitpoints"),
    ("characters", "SkeletonDragon", "Hitpoints", 560, "L11", "2024-08-06", "CH+WT", "+5.8% and -0.5% hitpoints"),
    ("projectiles", "SkeletonDragonProjectile", "Damage", 151, "L11", "2026-05-04", "CH", "-6% damage"),
    ("projectiles", "SkeletonDragonProjectile", "Radius", 1.5, "t", "2026-04-06", "VH", "splash 1.5 tiles (from 0.8)"),
    ("characters", "SkeletonDragon", "HitSpeed", 2.0, "s", "2026-04-06", "VH", "hit speed 2 s (from 1.9)"),
    ("characters", "WitchMother", "Hitpoints", 529, "L11", "2025-03-31", "CH+WT", "-0.2% and -0.18% hitpoints"),
    ("characters", "ElectroGiant", "Hitpoints", 3952, "L11", "2026-07-06", "CH+WT", "+3% hitpoints"),
    ("characters", "ElectroGiant", "Damage", 184, "L11", "2026-08-26", "VH", "+13% damage"),
    ("characters", "ElectroGiant", "HitSpeed", 1.8, "s", "2026-05-04", "CH", "hit speed 1.8 s (from 2.1)"),
    ("characters", "ElectroGiant", "LoadTime", 1.0, "first", "2026-05-04", "CH", "first hit 1 s (from 1.5)"),
    ("characters", "Phoenix", "HitSpeed", 1.0, "s", "2023-06-06", "CH", "hit speed 1 s (from 0.9)"),
    ("characters", "PhoenixEgg", "Hitpoints", "+0.41%,+32%", "pct", "2026-03-02", "CH", "+0.41% and +32% hitpoints"),
    ("characters", "PhoenixEgg", "SpawnStartTime", 4.3, "s", "2026-03-02", "CH", "hatches after 4.3 s"),
    ("projectiles", "PhoenixFireball", "CrownTowerDamagePercent", "", "raw", "2025-08-04", "CH", "full damage to Crown Towers (30% before)"),
    ("characters", "Golemite", "Damage", 84, "L11", "2025-08-04", "CH+WT", "-2.04% then +74% damage"),
    ("characters", "Golem", "SightRange", 7.5, "t", "2026-09-08", "VH", "sight 7.5 tiles (from 7)"),
    ("characters", "MiniPekka", "Hitpoints", "+5%,-3%", "pct", "2026-01-12", "CH", "+5% (Jul 2025), -3% (Jan 2026) hitpoints"),
    ("characters", "MiniPekka", "Damage", "+5%,-3.05%,+5%", "pct", "2025-03-31", "CH", "+5%, -3.05%, +5% damage"),
    ("characters", "Pekka", "Range", 1.2, "t", "", "patch notes", "range 1.2 tiles"),
    # ---------------- buildings ----------------
    ("buildings", "Cannon", "HitSpeed", 1.0, "s", "2025-03-04", "CH", "hit speed 1 s (from 0.9)"),
    ("projectiles", "TowerCannonball", "Damage", 201, "L11", "2026-04-06", "CH", "-5% damage"),
    ("buildings", "Tesla", "Hitpoints", 1187, "L11", "2026-06-01", "CH", "+3% hitpoints"),
    ("buildings", "Tesla", "Damage", 220, "L11", "2024-07-02", "CH+WT", "-4% damage"),
    ("buildings", "Tesla", "HitSpeed", 1.1, "s", "2024-10-08", "CH", "hit speed 1.1 s"),
    ("buildings", "Tesla", "LifeTime", 25, "s", "2026-06-01", "CH", "lifetime 25 s (from 30)"),
    ("projectiles", "xbow_projectile", "Damage", 61, "L11", "2026-10-05", "VH", "-2.43%, +7.5%, +35%, +5% damage; 58 -> 61"),
    ("buildings", "Xbow", "HitSpeed", 0.4, "s", "2026-08-04", "VH", "hit speed 0.4 s (from 0.3)"),
    ("buildings", "Mortar", "HitSpeed", 4.7, "s", "2026-08-04", "VH", "hit speed 4.7 s (from 5)"),
    ("buildings", "Mortar", "LoadTime", 3.7, "s", "2026-08-04", "VH", "keeps the 1 s first hit with the faster reload"),
    ("buildings", "BombTower", "HitSpeed", 1.8, "s", "2023-10-03", "CH", "hit speed 1.8 s (from 1.6)"),
    ("buildings", "InfernoTower", "Hitpoints", 1748, "L11", "", "WT", ""),
    ("buildings", "ElixirCollector", "LifeTime", 110, "s", "2026-10-05", "VH", "lifetime 110 s (65 -> 86 -> 93 -> 110)"),
    ("buildings", "ElixirCollector", "ManaGenerateTimeMs", 15, "s", "2026-10-05", "VH", "1 elixir every 15 s (9 -> 12 -> 13 -> 15)"),
    ("spells_buildings", "GoblinHut", "ManaCost", 4, "raw", "2025-05-05", "CH", "cost 4 (from 5)"),
    ("buildings", "GoblinHut", "Hitpoints", 1228, "L11", "2025-10-06", "WT", "wiki stat table; reworked May 2025 (+46%, -6%, -4%)"),
    ("buildings", "GoblinHut", "LifeTime", 30, "s", "2025-05-05", "CH", "lifetime 30 s"),
    ("buildings", "GoblinHut", "SpawnPauseTime", 2.2, "s", "2026-04-06", "VH", "spawns every 2.2 s (10 -> 1.7 -> 1.8 -> 1.9 -> 2.1 -> 2.2)"),
    ("buildings", "GoblinHut", "SpawnNumber", 1, "raw", "2025-05-05", "CH", "1 Spear Goblin per spawn (from 3), only while an enemy is in range"),
    ("buildings", "GoblinHut", "DeathSpawnCount", 1, "raw", "2023-06-06", "CH", "1 Spear Goblin when destroyed (from 3)"),
    ("buildings", "BarbarianHut", "Hitpoints", 1164, "L11", "2025-03-31", "CH+WT", "-0.17% hitpoints"),
    ("buildings", "BarbarianHut", "SpawnPauseTime", 15, "s", "", "WT", "a wave every 15 s"),
    ("buildings", "Tombstone", "Hitpoints", 529, "L11", "2025-03-31", "CH+WT", "-0.18% hitpoints"),
    ("buildings", "FirespiritHut", "SpawnPauseTime", 5, "s", "2026-08-04", "VH", "Fire Spirit every 5 s (6 -> 5 -> 7 -> 5); Furnace is a walking troop since Aug 2025"),
    ("buildings", "GoblinCage", "Hitpoints", 780, "L11", "2024-06-17", "CH+WT", "+5.1% hitpoints"),
    ("characters", "GoblinBrawler", "Hitpoints", 1080, "L11", "2026-09-08", "WT", "wiki stat table; dated changes since 2023: +5.2%, -9%, +4%"),
    ("buildings", "GoblinDrill", "LifeTime", 10, "s", "2024-03-05", "CH", "lifetime 10 s"),
    ("buildings", "GoblinDrill", "SpawnStartTime", 1.0, "s", "2025-10-06", "CH", "first Goblin after 1 s"),
    ("area_effect_objects", "GoblinDrillDamage", "CrownTowerDamagePercent", 24, "ct", "2026-10-05", "VH", "tower damage removed in Aug 2026, back at 20 (of 84) in Oct 2026"),
    # ---------------- spells ----------------
    ("projectiles", "FireballSpell", "Damage", 688, "L11", "2025-03-31", "CH+WT", "-0.14% damage"),
    ("projectiles", "FireballSpell", "CrownTowerDamagePercent", 23, "ct", "2026-09-08", "CH+VH", "25% (Jun 2026), then tower damage -8%"),
    ("projectiles", "ArrowsSpell", "CrownTowerDamagePercent", 20, "ct", "2026-06-01", "CH", "20% (30 -> 25 -> 20)"),
    ("spells_other", "Arrows", "Radius", 3.5, "t", "2025-03-04", "CH", "radius 3.5 tiles (from 4)"),
    ("projectiles", "RocketSpell", "CrownTowerDamagePercent", 23, "ct", "2026-06-01", "CH", "23% (from 25%)"),
    ("projectiles", "LighningSpell", "CrownTowerDamagePercent", 25, "ct", "2026-06-01", "CH", "25% (30 -> 27 -> 25)"),
    ("area_effect_objects", "Zap", "CrownTowerDamagePercent", 25, "ct", "2026-06-01", "CH", "25% (from 30%)"),
    ("area_effect_objects", "Freeze", "Damage", 148, "L11", "2025-12-01", "CH", "+29% damage"),
    ("area_effect_objects", "Freeze", "CrownTowerDamagePercent", 25, "ct", "2026-06-01", "CH", "25% (from 30%)"),
    ("area_effect_objects", "Freeze", "LifeDuration", 3.5, "s", "2026-09-08", "VH", "lasts 3.5 s (from 4)"),
    ("area_effect_objects", "Freeze", "BuffTime", 3.5, "s", "2026-09-08", "VH", "freezes for 3.5 s (from 4)"),
    ("character_buffs", "Poison", "CrownTowerDamagePercent", 23, "ct", "2026-06-01", "CH", "23% (30 -> 25 -> 23)"),
    ("character_buffs", "Earthquake", "CrownTowerDamagePercent", 58, "ct", "2026-06-01", "CH", "58% (from 65%)"),
    ("area_effect_objects", "RageDamage", "CrownTowerDamagePercent", 25, "ct", "2026-06-01", "CH", "25% (from 30%)"),
    ("area_effect_objects", "RageDamage", "Damage", 179, "L11", "2025-08-04", "CH+WT", "-23% then +21% damage"),
    ("area_effect_objects", "Rage", "LifeDuration", 4.5, "s", "2025-08-04", "CH", "lasts 4.5 s (6 -> 5.5 -> 4.5)"),
    ("area_effect_objects", "Rage", "BuffTime", 1.0, "s", "2025-03-04", "CH", "boost stays 1 s after leaving (from 2)"),
    ("area_effect_objects", "BarbarianRage", "LifeDuration", 5.5, "s", "2025-01-08", "CH", "Lumberjack's Rage lasts 5.5 s"),
    ("area_effect_objects", "BarbarianRage", "BuffTime", 1.0, "s", "2025-03-04", "CH", "boost stays 1 s after leaving"),
    ("character_buffs", "Rage", "SpeedMultiplier", 130, "raw", "2025-10-06", "CH", "+30% speed (from +35%)"),
    ("character_buffs", "Rage", "HitSpeedMultiplier", 130, "raw", "2025-10-06", "CH", "+30% attack speed (from +35%)"),
    ("character_buffs", "Rage", "SpawnSpeedMultiplier", 130, "raw", "2025-10-06", "CH", "+30% spawn speed (from +35%)"),
    ("character_buffs", "IceWizardSlowDown", "SpeedMultiplier", -30, "raw", "2025-10-06", "CH", "slow -30% (from -35%)"),
    ("character_buffs", "IceWizardSlowDown", "HitSpeedMultiplier", -30, "raw", "2025-10-06", "CH", "slow -30% (from -35%)"),
    ("character_buffs", "IceWizardSlowDown", "SpawnSpeedMultiplier", -30, "raw", "2025-10-06", "CH", "slow -30% (from -35%)"),
    ("character_buffs", "IceWizardCold", "SpeedMultiplier", -30, "raw", "2025-10-06", "CH", "slow -30% (from -35%)"),
    ("character_buffs", "IceWizardCold", "HitSpeedMultiplier", -30, "raw", "2025-10-06", "CH", "slow -30% (from -35%)"),
    ("character_buffs", "IceWizardCold", "SpawnSpeedMultiplier", -30, "raw", "2025-10-06", "CH", "slow -30% (from -35%)"),
    ("character_buffs", "Tornado", "HitFrequency", 0.55, "s", "2025-04-09", "CH", "damage every 0.55 s (from 0.5)"),
    ("area_effect_objects", "Graveyard", "LifeDuration", 9.0, "s", "2024-03-05", "CH", "lasts 9 s (from 9.5)"),
    ("area_effect_objects", "Graveyard", "SpawnMinRadius", 3.3, "t", "2026-02-02", "CH", "skeletons appear 3.3 tiles out; fixed pattern, 12 skeletons (Jun 2026)"),
    ("projectiles", "RoyalDeliveryProjectile", "Damage", "-12%", "pct", "2026-08-04", "VH", "-12% landing damage"),
    ("projectiles", "BarbLogProjectileRolling", "Damage", 215, "L11", "2026-10-05", "VH", "232 -> 215"),
    ("projectiles", "BarbLogProjectileRolling", "SpawnCharacterDeployTime", 1.0, "s", "2025-12-01", "CH", "Barbarian ready after 1 s (from 0.5)"),
    ("projectiles", "IceSpiritsProjectile", "BuffTime", 1.1, "s", "2025-07-08", "CH", "freeze 1.1 s (1.3 -> 1.2 -> 1.1)"),
    ("projectiles", "ElectroSpiritProjectile", "ChainedHitRadius", 3.0, "t", "2026-08-26", "VH", "chains up to 3 tiles (from 4)"),
    ("projectiles", "ElectroSpiritProjectile", "Speed", 1000, "raw", "2025-12-01", "CH", "projectile speed 1000 (from 2000)"),
    # ---------------- Champion abilities ----------------
    ("character_abilities", "ArcherQueenRapid", "BuffTime", 3.5, "s", "2024-01-03", "CH", "Cloaking Cape lasts 3.5 s"),
    ("character_buffs", "ShieldBoostMonk", "DamageReduction", 65, "raw", "2025-07-08", "CH", "Pensive Protection 65% (from 80%)"),
    ("character_abilities", "Deflect", "TriggerDelay", 0.7, "s", "2026-10-05", "VH", "activation time 0.7 s (from 0.9)"),
    ("character_abilities", "GoldenKnightChain", "DashRange", 5.0, "t", "2026-10-05", "VH", "dash distance 5 tiles"),
    ("character_abilities", "GoldenKnightChain", "TriggerDelay", 0.05, "s", "2025-11-03", "CH", "dash delay 0.05 s (from 0.2)"),
]
for ab in ("ArcherQueenRapid", "GoldenKnightChain", "MightyMinerLaneSwitch", "SkeletonKing", "Deflect"):
    CHANGES.append(("character_abilities", ab, "Cooldown", "", "raw", "2026-08-04", "VH",
                    "Champion abilities can be used once per match (no cooldown) since Aug 2026"))


# ---------------------------------------------------------------- the CSV editing
def split_raw(line):
    """Split one CSV line into its raw fields (quotes kept), so untouched fields keep their exact text."""
    out, cur, q = [], "", False
    for ch in line:
        if ch == '"':
            q = not q
            cur += ch
        elif ch == "," and not q:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def load(f):
    p = os.path.join(A, "csv_logic", f + ".csv")
    with open(p, newline="", encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    head = [c.strip('"') for c in split_raw(lines[0])]
    return p, lines, head


rar_mult, rar_rel = {}, {}
_, rl, rh = load("rarities")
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


def scale(b, r):
    return int(b * m11(r) // 100)


def base_for(v, r):
    b = max(int(v * 100 // m11(r)) - 2, 1)
    while scale(b, r) < v:
        b += 1
    return b


cache = {}
ORIG_HS = {}
log, problems = [], []
for f, row, col, val, kind, date, src, note in CHANGES:
    if f not in cache:
        cache[f] = load(f)
    p, lines, head = cache[f]
    if col not in head:
        problems.append(f"{f}.csv has no column {col} ({row})")
        continue
    ci = head.index(col)
    idx = next((i for i, ln in enumerate(lines[2:], 2) if split_raw(ln)[0].strip('"') == row), None)
    if idx is None:
        problems.append(f"{f}.csv has no row {row} ({col})")
        continue
    cells = split_raw(lines[idx])
    while len(cells) <= ci:
        cells.append("")
    old = cells[ci].strip('"')
    rar = (cells[head.index("Rarity")].strip('"') if "Rarity" in head else "") or "Common"
    if kind == "L11":
        new = base_for(int(val), rar)
        shown_old = f"{scale(int(old), rar)} at level 11" if old else "(empty)"
        shown_new = f"{int(val)} at level 11"
    elif kind == "pct":
        v11 = scale(int(old), rar)
        x = float(v11)
        for part in val.split(","):
            x *= 1 + float(part.strip().strip("%")) / 100
        target = int(round(x))
        new = base_for(target, rar)
        shown_old, shown_new = f"{v11} at level 11", f"{target} at level 11"
    elif kind == "first":
        hs = int(split_raw(lines[idx])[head.index("HitSpeed")].strip('"'))   # may be changed earlier in this list
        hs0 = int(ORIG_HS.get((f, row), hs))
        new = hs - int(round(val * 1000))
        shown_old = f"first hit {(hs0 - int(old)) / 1000:g} s" if old else "(empty)"
        shown_new = f"first hit {val:g} s"
    elif kind == "s":
        new = int(round(val * 1000))
        shown_old, shown_new = (f"{int(old) / 1000:g} s" if old else "(empty)"), f"{val:g} s"
    elif kind == "t":
        new = int(round(val * 1000))
        shown_old, shown_new = (f"{int(old) / 1000:g} tiles" if old else "(empty)"), f"{val:g} tiles"
    elif kind == "c":
        new = int(round(val * 100))
        shown_old, shown_new = (f"{int(old) / 100:g} tiles" if old else "(empty)"), f"{val:g} tiles"
    elif kind == "ct":
        new = int(val) - 100
        shown_old = f"{100 + int(old)}%" if old else "100%"
        shown_new = f"{val}%"
    else:
        new = val
        shown_old, shown_new = old or "(empty)", (str(val) if val != "" else "(empty)")
    if str(new) == old:
        continue
    if col == "HitSpeed":
        ORIG_HS.setdefault((f, row), old)
    q = cells[ci].startswith('"') or (isinstance(new, str) and new and not new.lstrip("-").isdigit())
    cells[ci] = (f'"{new}"' if q else str(new)) if new != "" else ""
    lines[idx] = ",".join(cells)
    log.append((f, row, col, old, str(new), shown_old, shown_new, date, src, note))

# level cap 14 -> 16 (24 Nov 2025): two more levels for every rarity
p, lines, head = load("rarities")
cache["rarities"] = (p, lines, head)
ci = head.index("LevelCount")
for i, ln in enumerate(lines[2:], 2):
    cells = split_raw(ln)
    if cells[0].strip('"') and cells[ci] and cells[0].strip('"') != "Experimental":
        old = int(cells[ci])
        cells[ci] = str(old + 2)
        lines[i] = ",".join(cells)
        log.append(("rarities", cells[0].strip('"'), "LevelCount", str(old), cells[ci], str(old), cells[ci],
                    "2025-11-24", "CH", "level cap 16 (15 in Jun 2023, 16 in Nov 2025); multipliers for the new levels were already in the file"))

if not DRY:
    for f, (p, lines, head) in cache.items():
        with open(p, "w", newline="", encoding="utf-8") as fh:
            fh.write("\n".join(lines))

out = ["# Battle data changes since the March 2023 game files", "",
       "Made by `tools/update_2026.py`. Values are level 11 unless they are times or distances.",
       "Sources: **VH** = Clash Royale Wiki *Version History*; **CH** = the card's wiki page, *History*;",
       "**WT** = the card's wiki page, stat table. Where a stat table was older than a dated change, the change",
       "was applied on top of it.", "",
       "| File | Row | Column | Was | Now | Date | Source | Change |", "|---|---|---|---|---|---|---|---|"]
for f, row, col, old, new, so, sn, date, src, note in log:
    out.append(f"| {f} | {row} | {col} | {so} | {sn} | {date or '-'} | {src} | {note} |")
if problems:
    out += ["", "## Not applied", ""] + ["- " + x for x in problems]
open(os.path.join(os.path.dirname(os.path.abspath(A)), "CHANGES_2026.md"), "w").write("\n".join(out) + "\n")
print(f"{len(log)} cells changed, {len(problems)} problems")
for x in problems:
    print("  ", x)
