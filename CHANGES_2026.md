# Battle data changes since the March 2023 game files

Made by `tools/update_2026.py`. Values are level 11 unless they are times or distances.
Sources: **VH** = Clash Royale Wiki *Version History*; **CH** = the card's wiki page, *History*;
**WT** = the card's wiki page, stat table. Where a stat table was older than a dated change, the change
was applied on top of it.

| File | Row | Column | Was | Now | Date | Source | Change |
|---|---|---|---|---|---|---|---|
| characters | Archer | LoadTime | first hit 0.1 s | first hit 0.5 s | 2023-04-04 | CH | first hit 0.5 s (from 0.1) |
| projectiles | ArcherArrow | Damage | 107 at level 11 | 112 at level 11 | 2025-08-04 | CH | +5% damage |
| characters | Goblin | Damage | 120 at level 11 | 125 at level 11 | 2026-08-04 | CH+WT | +4% damage |
| characters | Goblin | LoadTime | first hit 0.4 s | first hit 0.6 s | 2025-04-09 | CH | first hit 0.6 s |
| characters | Giant | Hitpoints | 4091 at level 11 | 3968 at level 11 | 2026-02-02 | CH+WT | -3% hitpoints |
| projectiles | MinionSpit | Damage | 117 at level 11 | 106 at level 11 | 2025-10-06 | CH | -9% damage |
| characters | Minion | HitSpeed | 1 s | 1.2 s | 2026-02-02 | CH | hit speed 1.2 s (1.0 -> 1.1 -> 1.2) |
| characters | Minion | Range | 1.6 tiles | 2.5 tiles | 2025-08-04 | CH | range 2.5 tiles (from 1.6, no longer melee) |
| characters | Witch | Hitpoints | 838 at level 11 | 839 at level 11 | 2025-03-31 | CH+WT | +0.11% hitpoints |
| projectiles | WitchProjectile | Damage | 134 at level 11 | 135 at level 11 | 2025-03-31 | CH+WT | +0.74% damage |
| projectiles | WitchProjectile | Radius | 1 tiles | 1.5 tiles | 2025-01-08 | CH | splash 1.5 tiles (from 1) |
| characters | Barbarian | Hitpoints | 670 at level 11 | 716 at level 11 | 2026-08-04 | CH+WT | +3% (Mar 2026) and +4% (Aug 2026) hitpoints |
| characters | Barbarian | HitSpeed | 1.3 s | 1.4 s | 2026-03-02 | CH | hit speed 1.4 s (from 1.3) |
| characters | Skeleton | HitSpeed | 1 s | 1.1 s | 2025-10-06 | CH | hit speed 1.1 s (from 1.0) |
| characters | Bomber | Hitpoints | 332 at level 11 | 304 at level 11 | - | WT | wiki stat table (no dated change found) |
| projectiles | BombSkeletonProjectile | Damage | 222 at level 11 | 212 at level 11 | 2026-09-08 | VH+WT | -6% damage on the wiki's 225 |
| characters | Musketeer | Hitpoints | 720 at level 11 | 721 at level 11 | 2025-03-31 | WT |  |
| characters | Musketeer | LoadTime | first hit 0.8 s | first hit 0.7 s | 2025-02-04 | CH | first hit 0.7 s (from 0.8) |
| projectiles | BabyDragonProjectile | Damage | 160 at level 11 | 168 at level 11 | 2026-07-06 | CH+WT | +0.62% (2025) and +4% (Jul 2026) damage |
| projectiles | BabyDragonProjectile | Radius | 1.2 tiles | 1.5 tiles | 2025-01-08 | CH | splash 1.5 tiles (from 1.2) |
| characters | Prince | ChargeRange | 3 tiles | 2.5 tiles | 2025-10-06 | CH | charges after 2.5 tiles (from 3) |
| characters | Wizard | Hitpoints | 720 at level 11 | 832 at level 11 | 2024-08-06 | CH+WT | +4.8% and +0.13% hitpoints, wiki 832 |
| projectiles | chr_wizardProjectile | Damage | 281 at level 11 | 303 at level 11 | 2026-09-08 | VH | +8% damage |
| characters | Wizard | LoadTime | first hit 0.4 s | first hit 0.5 s | 2026-09-08 | VH | first hit 0.5 s (from 0.4) |
| characters | SpearGoblin | HitSpeed | 1.7 s | 1.6 s | 2026-08-04 | CH+VH | hit speed 1.6 s (from 1.7) |
| characters | GiantSkeleton | Hitpoints | 3424 at level 11 | 3376 at level 11 | 2026-05-04 | CH | +6% (2024), +0.02%, -7% (May 2026) hitpoints |
| characters | GiantSkeleton | Damage | 267 at level 11 | 276 at level 11 | 2025-07-08 | CH+WT | +4% damage |
| characters | GiantSkeleton | HitSpeed | 1.4 s | 1.3 s | 2026-01-12 | CH | hit speed 1.3 s (from 1.4) |
| characters | GiantSkeleton | CollisionRadius | 1 tiles | 0.75 tiles | 2026-05-04 | CH | radius 0.75 tiles (from 1) |
| buildings | GiantSkeletonBomb | DeathDamage | 534 at level 11 | 690 at level 11 | 2026-05-04 | CH | +0.18% and +29% bomb damage |
| buildings | GiantSkeletonBomb | CrownTowerDamagePercent | 100 | (empty) | 2026-05-04 | CH | bomb no longer does double damage to Crown Towers |
| characters | HogRider | Hitpoints | 1696 at level 11 | 1697 at level 11 | 2025-03-31 | CH+WT | +0.05% hitpoints |
| projectiles | ice_wizardProjectile | Damage | 90 at level 11 | 89 at level 11 | 2025-03-31 | CH+WT | -1.11% damage |
| projectiles | ice_wizardProjectile | Radius | 1 tiles | 1.5 tiles | 2024-08-06 | CH | splash 1.5 tiles (from 1) |
| area_effect_objects | IceWizardCold | Radius | 2.5 tiles | 3 tiles | 2023-06-06 | CH | spawn zap radius 3 tiles (from 2.5) |
| characters | RoyalGiant | Hitpoints | 3072 at level 11 | 3164 at level 11 | 2024-05-14 | CH+WT | +3% hitpoints |
| characters | SkeletonWarrior | Damage | 121 at level 11 | 117 at level 11 | 2025-05-05 | CH+WT | +0.82% then -4% damage |
| characters | SkeletonWarrior | LoadTime | first hit 0.4 s | first hit 0.5 s | 2025-10-06 | CH | first hit 0.5 s |
| characters | SkeletonWarrior | ShieldHitpoints | 240 at level 11 | 256 at level 11 | 2024-01-03 | CH+WT | +7% shield |
| characters | Princess | LoadTime | first hit 0.5 s | first hit 0.3 s | 2025-03-04 | CH | first hit 0.3 s (from 0.5) |
| characters | Princess | DeployTime | 1 s | 1.2 s | 2025-03-04 | CH | deploy time 1.2 s (from 1) |
| projectiles | PrincessProjectile | Damage | 169 at level 11 | 168 at level 11 | 2025-03-31 | CH+WT | -0.59% damage |
| characters | DarkPrince | Damage | 248 at level 11 | 266 at level 11 | 2025-09-01 | CH+WT | +7% damage |
| characters | DarkPrince | DamageSpecial | 496 at level 11 | 531 at level 11 | 2025-09-01 | CH | +7% charge damage |
| characters | DarkPrince | HitSpeed | 1.3 s | 1.4 s | 2026-05-04 | CH | hit speed 1.4 s (from 1.3) |
| characters | DarkPrince | LoadTime | first hit 0.4 s | first hit 0.6 s | - | WT | first hit 0.6 s (wiki stat table) |
| characters | DarkPrince | ChargeRange | 3.5 tiles | 3 tiles | 2025-01-08 | CH | charges after 3 tiles (from 3.5) |
| characters | ThreeMusketeer | Hitpoints | 720 at level 11 | 906 at level 11 | 2026-10-05 | VH | 883 -> 906 (reworked into Elite Musketeers in Nov 2025) |
| characters | ThreeMusketeer | HitSpeed | 1 s | 1.3 s | 2026-02-02 | CH | hit speed 1.3 s |
| characters | ThreeMusketeer | LoadTime | first hit 0.8 s | first hit 0.7 s | 2025-02-04 | CH | first hit 0.7 s |
| characters | LavaHound | Hitpoints | 3811 at level 11 | 3581 at level 11 | 2023-10-03 | CH+WT | -6% hitpoints |
| projectiles | LavaHoundProjectile | Damage | 54 at level 11 | 71 at level 11 | 2026-10-05 | VH | 53 -> 71 |
| characters | LavaHound | HitSpeed | 1.3 s | 1.5 s | 2026-10-05 | VH | hit speed 1.5 s (from 1.3) |
| characters | LavaPups | Hitpoints | 216 at level 11 | 217 at level 11 | 2025-03-31 | CH+WT | +0.46% hitpoints |
| projectiles | LavaPupProjectile | Damage | 90 at level 11 | 81 at level 11 | 2025-03-31 | CH+WT | -7% and -3.57% damage |
| characters | IceSpirits | Hitpoints | 230 at level 11 | 216 at level 11 | 2026-08-04 | VH | -6% hitpoints |
| characters | FireSpirits | Hitpoints | 230 at level 11 | 216 at level 11 | 2026-08-04 | VH | -6% hitpoints |
| characters | FireSpirits | Range | 2 tiles | 2.5 tiles | 2025-02-04 | CH | range 2.5 tiles (from 2) |
| characters | ElectroSpirit | Hitpoints | 230 at level 11 | 216 at level 11 | 2026-08-04 | VH | -6% hitpoints |
| characters | HealSpirit | Hitpoints | 231 at level 11 | 215 at level 11 | 2026-08-04 | VH+WT | -0.43% and -6% hitpoints |
| characters | Miner | Damage | 193 at level 11 | 194 at level 11 | 2025-03-31 | CH+WT | +0.51% damage |
| characters | Miner | HitSpeed | 1.2 s | 1.3 s | 2025-08-04 | CH | hit speed 1.3 s (from 1.2) |
| characters | Miner | CrownTowerDamagePercent | 30% | 20% | 2026-07-06 | CH | 20% damage to Crown Towers (from 25%) |
| characters | Bowler | Hitpoints | 2080 at level 11 | 2081 at level 11 | 2025-03-31 | CH+WT | +0.04% hitpoints |
| projectiles | BowlerProjectile | Damage | 288 at level 11 | 289 at level 11 | 2025-03-31 | CH+WT | +0.34% damage |
| projectiles | BowlerProjectile | ProjectileRange | 7.5 tiles | 7 tiles | 2026-08-04 | VH | boulder travels 7 tiles (from 7.5) |
| characters | RageBarbarian | Damage | 242 at level 11 | 256 at level 11 | 2025-01-08 | CH+WT | +6% damage |
| characters | BattleRam | Hitpoints | 911 at level 11 | 967 at level 11 | 2023-08-08 | CH+WT | +6% and +0.1% hitpoints |
| characters | BattleRam | ChargeRange | 3.5 tiles | 3 tiles | 2023-08-08 | CH | charges after 3 tiles (from 3.5) |
| characters | BattleRam | SightRange | 5.5 tiles | 6.5 tiles | 2026-09-08 | VH | sight 6.5 tiles (from 5.5) |
| characters | InfernoDragon | Hitpoints | 1294 at level 11 | 1295 at level 11 | 2025-03-31 | CH+WT | +0.07% hitpoints |
| characters | IceGolemite | Hitpoints | 1197 at level 11 | 1216 at level 11 | 2026-09-08 | VH+CH | +10% (Jul 2025) then -7.5% (Sep 2026) on the wiki's 1315 |
| area_effect_objects | FreezeIceGolemite | BuffTime | 1.5 s | 2.5 s | 2026-09-08 | VH | death slow lasts 2.5 s (1.5 -> 2 -> 2.5) |
| projectiles | MegaMinionSpit | Damage | 311 at level 11 | 312 at level 11 | - | WT | wiki stat table |
| characters | MegaMinion | HitSpeed | 1.6 s | 1.5 s | - | WT | hit speed 1.5 s (wiki stat table) |
| projectiles | BlowdartGoblinProjectile | Damage | 131 at level 11 | 143 at level 11 | 2026-01-12 | CH | +8.4%, -5%, -1.48%, +17%, -8% damage |
| characters | BlowdartGoblin | HitSpeed | 0.7 s | 0.8 s | 2025-08-04 | CH | hit speed 0.8 s (from 0.7) |
| characters | ElectroWizard | Hitpoints | 713 at level 11 | 714 at level 11 | 2025-03-31 | WT |  |
| characters | ElectroWizard | Damage | 110 at level 11 | 115 at level 11 | 2025-03-04 | CH+WT | +5% and -0.86% damage |
| area_effect_objects | ElectroWizardZap | Radius | 2.5 tiles | 3 tiles | 2024-08-06 | CH | spawn zap radius 3 tiles (from 2.5) |
| characters | Hunter | Hitpoints | 838 at level 11 | 885 at level 11 | - | WT | wiki stat table |
| characters | Hunter | LoadTime | first hit 0.8 s | first hit 0.7 s | - | WT | first hit 0.7 s (wiki stat table) |
| projectiles | AxeManProjectile | Damage | 169 at level 11 | 180 at level 11 | 2026-03-02 | CH | -0.59% then +7% damage |
| projectiles | AxeManProjectile | ProjectileRange | 7.5 tiles | 7 tiles | 2026-08-04 | VH | axe travels 7 tiles (from 7.5) |
| characters | Assassin | Hitpoints | 907 at level 11 | 906 at level 11 | 2025-03-31 | CH+WT | -0.11% hitpoints |
| characters | Assassin | Damage | 193 at level 11 | 194 at level 11 | 2025-03-31 | CH+WT | +0.51% damage |
| characters | Recruit | Hitpoints | 532 at level 11 | 547 at level 11 | 2024-05-14 | CH+WT | +3% hitpoints |
| characters | DeliveryRecruit | Hitpoints | 532 at level 11 | 547 at level 11 | 2024-05-14 | CH | +3% hitpoints |
| characters | DarkWitch | Hitpoints | 907 at level 11 | 906 at level 11 | 2024-03-31 | CH+WT | -0.11% hitpoints |
| characters | Ghost | Hitpoints | 1210 at level 11 | 1152 at level 11 | 2026-10-05 | VH | 1210 -> 1152 |
| characters | Ghost | Damage | 261 at level 11 | 263 at level 11 | 2026-10-05 | VH | 261 -> 263 |
| characters | Ghost | BuffWhenNotAttackingTime | 1.8 s | 2 s | 2026-03-02 | CH | turns invisible after 2 s (from 1.8) |
| characters | Ram | Hitpoints | 1767 at level 11 | 1766 at level 11 | 2026-07-06 | CH+WT | -4% (2025), +4% (Jul 2026) hitpoints |
| characters | Ram | Damage | 266 at level 11 | 271 at level 11 | 2026-10-05 | VH | 250 -> 271 |
| characters | Ram | HitSpeed | 1.8 s | 1.7 s | 2026-01-12 | CH | hit speed 1.7 s (from 1.8) |
| characters | Ram | ChargeRange | 3 tiles | 2.5 tiles | 2025-10-06 | CH | charges after 2.5 tiles |
| characters | MiniZapMachine | Damage | 116 at level 11 | 117 at level 11 | 2025-03-31 | CH+WT | +0.86% damage |
| characters | MiniZapMachine | HitSpeed | 2.1 s | 2.3 s | 2026-09-08 | VH | hit speed 2.3 s (2.1 -> 2.2 -> 2.3) |
| characters | MiniZapMachine | LoadTime | first hit 1.1 s | first hit 0.8 s | 2025-08-04 | CH | first hit 0.8 s (from 1.1) |
| characters | RascalBoy | Hitpoints | 1830 at level 11 | 1868 at level 11 | 2026-06-01 | CH+WT | +6% (2023), -4% (Jun 2026) hitpoints |
| characters | RascalBoy | Damage | 133 at level 11 | 217 at level 11 | 2025-11-03 | CH+WT | +54% and +6% damage |
| projectiles | RascalGirlProjectile | Damage | 133 at level 11 | 125 at level 11 | 2025-07-08 | CH+WT | -6% damage |
| characters | RascalGirl | LoadTime | first hit 0.8 s | first hit 0.5 s | 2023-04-04 | CH | first hit 0.5 s (from 0.8) |
| characters | MovingCannon | Hitpoints | 892 at level 11 | 1809 at level 11 | 2025-06-03 | CH+WT | shield removed, +109% and +5% hitpoints |
| characters | MovingCannon | HitSpeed | 1 s | 0.9 s | 2024-08-06 | CH | hit speed 0.9 s (from 1) |
| projectiles | WallbreakerProjectile | Damage | 392 at level 11 | 302 at level 11 | 2026-10-05 | VH | -10%, -20%, then 281 -> 302 |
| characters | GoblinGiant | Hitpoints | 3147 at level 11 | 3022 at level 11 | 2026-06-01 | WT | wiki stat table (+6%, -3.2%, -7%, +3% since 2023) |
| characters | SpearGoblinGiant | HitSpeed | 1.5 s | 1.6 s | 2026-08-04 | CH | backpack Spear Goblins hit every 1.6 s |
| characters | SpearGoblinGiant | Range | 5.5 tiles | 5 tiles | 2025-10-06 | CH | backpack Spear Goblins' range 5 tiles |
| characters | Fisherman | Damage | 193 at level 11 | 194 at level 11 | 2024-03-31 | CH+WT | +0.51% damage |
| projectiles | FishermanProjectile | TargetBuff | IceWizardSlowDown | (empty) | 2026-04-06 | VH | hook slow removed |
| projectiles | FishermanProjectile | BuffTime | 2500 | (empty) | 2026-04-06 | VH | hook slow removed |
| characters | EliteArcher | Hitpoints | 532 at level 11 | 529 at level 11 | 2025-03-31 | CH+WT | -0.2% and -0.18% hitpoints |
| projectiles | EliteArcherArrow | Damage | 134 at level 11 | 136 at level 11 | 2026-08-04 | CH | +8% (Dec 2025), -6% (Aug 2026) damage |
| characters | EliteArcher | LoadTime | first hit 0.5 s | first hit 0.7 s | 2024-03-05 | CH | first hit 0.7 s |
| characters | ElectroDragon | Hitpoints | 950 at level 11 | 1046 at level 11 | 2026-06-01 | CH | -0.1%, +5% (Mar 2026), +5% (Jun 2026) hitpoints |
| characters | Firecracker | LoadTime | first hit 0.6 s | first hit 0.65 s | 2023-06-30 | CH | first hit 0.65 s |
| characters | Firecracker | SightRange | 8.5 tiles | 8 tiles | 2025-08-04 | CH | sight 8 tiles (from 8.5) |
| characters | Firecracker | AttackPushBack | 1.5 tiles | 1 tiles | 2025-08-04 | CH | recoil 1 tile (from 1.5) |
| projectiles | FirecrackerProjectile | Speed | 400 | 500 | 2026-04-06 | CH | projectile speed 500 (from 400) |
| characters | MightyMiner | Hitpoints | 2300 at level 11 | 2250 at level 11 | 2023-06-06 | CH+WT | -2.2% hitpoints |
| characters | BattleHealer | Hitpoints | 1717 at level 11 | 1920 at level 11 | - | WT | wiki stat table |
| characters | BattleHealer | Damage | 148 at level 11 | 268 at level 11 | 2026-08-04 | VH+WT | +81% damage |
| characters | BattleHealer | HitSpeed | 1.5 s | 2 s | 2026-08-04 | VH | hit speed 2 s (from 1.5) |
| area_effect_objects | BattleHealerHeal | Radius | 4 tiles | 3 tiles | 2026-08-04 | VH | heal radius 3 tiles (from 4) |
| characters | SkeletonKing | Hitpoints | 2300 at level 11 | 2298 at level 11 | 2024-06-17 | CH+WT | -0.08% hitpoints |
| characters | SkeletonKing | Damage | 205 at level 11 | 204 at level 11 | 2024-06-17 | CH+WT | -0.48% damage |
| projectiles | ArcherQueenArrow | Damage | 225 at level 11 | 232 at level 11 | 2026-08-26 | VH | +3% damage |
| characters | GoldenKnight | Hitpoints | 1800 at level 11 | 1799 at level 11 | 2024-06-17 | CH+WT | -0.05% hitpoints |
| characters | GoldenKnight | Damage | 160 at level 11 | 168 at level 11 | 2026-10-05 | VH | 161 -> 168 |
| characters | GoldenKnight | DashSecondaryRange | 6 tiles | 5 tiles | 2026-10-05 | VH | dash distance 5 tiles (6 -> 5.5 -> 5) |
| characters | Monk | Hitpoints | 2000 at level 11 | 2214 at level 11 | 2025-07-08 | CH+WT | +7.5% and +3% hitpoints |
| characters | SkeletonDragon | Hitpoints | 532 at level 11 | 560 at level 11 | 2024-08-06 | CH+WT | +5.8% and -0.5% hitpoints |
| projectiles | SkeletonDragonProjectile | Damage | 161 at level 11 | 151 at level 11 | 2026-05-04 | CH | -6% damage |
| projectiles | SkeletonDragonProjectile | Radius | 0.8 tiles | 1.5 tiles | 2026-04-06 | VH | splash 1.5 tiles (from 0.8) |
| characters | SkeletonDragon | HitSpeed | 1.9 s | 2 s | 2026-04-06 | VH | hit speed 2 s (from 1.9) |
| characters | WitchMother | Hitpoints | 532 at level 11 | 529 at level 11 | 2025-03-31 | CH+WT | -0.2% and -0.18% hitpoints |
| characters | ElectroGiant | Hitpoints | 3856 at level 11 | 3952 at level 11 | 2026-07-06 | CH+WT | +3% hitpoints |
| characters | ElectroGiant | Damage | 163 at level 11 | 184 at level 11 | 2026-08-26 | VH | +13% damage |
| characters | ElectroGiant | HitSpeed | 2.1 s | 1.8 s | 2026-05-04 | CH | hit speed 1.8 s (from 2.1) |
| characters | ElectroGiant | LoadTime | first hit 1.5 s | first hit 1 s | 2026-05-04 | CH | first hit 1 s (from 1.5) |
| characters | Phoenix | HitSpeed | 0.9 s | 1 s | 2023-06-06 | CH | hit speed 1 s (from 0.9) |
| characters | PhoenixEgg | Hitpoints | 239 at level 11 | 317 at level 11 | 2026-03-02 | CH | +0.41% and +32% hitpoints |
| projectiles | PhoenixFireball | CrownTowerDamagePercent | -70 | (empty) | 2025-08-04 | CH | full damage to Crown Towers (30% before) |
| characters | Golemite | Damage | 49 at level 11 | 84 at level 11 | 2025-08-04 | CH+WT | -2.04% then +74% damage |
| characters | Golem | SightRange | 7 tiles | 7.5 tiles | 2026-09-08 | VH | sight 7.5 tiles (from 7) |
| characters | MiniPekka | Hitpoints | 1361 at level 11 | 1386 at level 11 | 2026-01-12 | CH | +5% (Jul 2025), -3% (Jan 2026) hitpoints |
| characters | MiniPekka | Damage | 720 at level 11 | 770 at level 11 | 2025-03-31 | CH | +5%, -3.05%, +5% damage |
| buildings | Cannon | HitSpeed | 0.9 s | 1 s | 2025-03-04 | CH | hit speed 1 s (from 0.9) |
| projectiles | TowerCannonball | Damage | 212 at level 11 | 201 at level 11 | 2026-04-06 | CH | -5% damage |
| buildings | Tesla | Hitpoints | 1152 at level 11 | 1187 at level 11 | 2026-06-01 | CH | +3% hitpoints |
| buildings | Tesla | Damage | 230 at level 11 | 220 at level 11 | 2024-07-02 | CH+WT | -4% damage |
| buildings | Tesla | HitSpeed | 1.2 s | 1.1 s | 2024-10-08 | CH | hit speed 1.1 s |
| buildings | Tesla | LifeTime | 30 s | 25 s | 2026-06-01 | CH | lifetime 25 s (from 30) |
| projectiles | xbow_projectile | Damage | 41 at level 11 | 61 at level 11 | 2026-10-05 | VH | -2.43%, +7.5%, +35%, +5% damage; 58 -> 61 |
| buildings | Xbow | HitSpeed | 0.3 s | 0.4 s | 2026-08-04 | VH | hit speed 0.4 s (from 0.3) |
| buildings | Mortar | HitSpeed | 5 s | 4.7 s | 2026-08-04 | VH | hit speed 4.7 s (from 5) |
| buildings | Mortar | LoadTime | 4 s | 3.7 s | 2026-08-04 | VH | keeps the 1 s first hit with the faster reload |
| buildings | BombTower | HitSpeed | 1.6 s | 1.8 s | 2023-10-03 | CH | hit speed 1.8 s (from 1.6) |
| buildings | ElixirCollector | LifeTime | 65 s | 110 s | 2026-10-05 | VH | lifetime 110 s (65 -> 86 -> 93 -> 110) |
| buildings | ElixirCollector | ManaGenerateTimeMs | 9 s | 15 s | 2026-10-05 | VH | 1 elixir every 15 s (9 -> 12 -> 13 -> 15) |
| spells_buildings | GoblinHut | ManaCost | 5 | 4 | 2025-05-05 | CH | cost 4 (from 5) |
| buildings | GoblinHut | Hitpoints | 848 at level 11 | 1228 at level 11 | 2025-10-06 | WT | wiki stat table; reworked May 2025 (+46%, -6%, -4%) |
| buildings | GoblinHut | LifeTime | 29 s | 30 s | 2025-05-05 | CH | lifetime 30 s |
| buildings | GoblinHut | SpawnPauseTime | 10 s | 2.2 s | 2026-04-06 | VH | spawns every 2.2 s (10 -> 1.7 -> 1.8 -> 1.9 -> 2.1 -> 2.2) |
| buildings | GoblinHut | SpawnNumber | 3 | 1 | 2025-05-05 | CH | 1 Spear Goblin per spawn (from 3), only while an enemy is in range |
| buildings | GoblinHut | DeathSpawnCount | 3 | 1 | 2023-06-06 | CH | 1 Spear Goblin when destroyed (from 3) |
| buildings | BarbarianHut | SpawnPauseTime | 14 s | 15 s | - | WT | a wave every 15 s |
| buildings | FirespiritHut | SpawnPauseTime | 6 s | 5 s | 2026-08-04 | VH | Fire Spirit every 5 s (6 -> 5 -> 7 -> 5); Furnace is a walking troop since Aug 2025 |
| buildings | GoblinCage | Hitpoints | 742 at level 11 | 780 at level 11 | 2024-06-17 | CH+WT | +5.1% hitpoints |
| characters | GoblinBrawler | Hitpoints | 1028 at level 11 | 1080 at level 11 | 2026-09-08 | WT | wiki stat table; dated changes since 2023: +5.2%, -9%, +4% |
| buildings | GoblinDrill | LifeTime | 9 s | 10 s | 2024-03-05 | CH | lifetime 10 s |
| area_effect_objects | GoblinDrillDamage | CrownTowerDamagePercent | 30% | 24% | 2026-10-05 | VH | tower damage removed in Aug 2026, back at 20 (of 84) in Oct 2026 |
| projectiles | FireballSpell | CrownTowerDamagePercent | 30% | 23% | 2026-09-08 | CH+VH | 25% (Jun 2026), then tower damage -8% |
| projectiles | ArrowsSpell | CrownTowerDamagePercent | 30% | 20% | 2026-06-01 | CH | 20% (30 -> 25 -> 20) |
| spells_other | Arrows | Radius | 4 tiles | 3.5 tiles | 2025-03-04 | CH | radius 3.5 tiles (from 4) |
| projectiles | RocketSpell | CrownTowerDamagePercent | 25% | 23% | 2026-06-01 | CH | 23% (from 25%) |
| projectiles | LighningSpell | CrownTowerDamagePercent | 30% | 25% | 2026-06-01 | CH | 25% (30 -> 27 -> 25) |
| area_effect_objects | Zap | CrownTowerDamagePercent | 30% | 25% | 2026-06-01 | CH | 25% (from 30%) |
| area_effect_objects | Freeze | Damage | 115 at level 11 | 148 at level 11 | 2025-12-01 | CH | +29% damage |
| area_effect_objects | Freeze | CrownTowerDamagePercent | 30% | 25% | 2026-06-01 | CH | 25% (from 30%) |
| area_effect_objects | Freeze | LifeDuration | 4 s | 3.5 s | 2026-09-08 | VH | lasts 3.5 s (from 4) |
| area_effect_objects | Freeze | BuffTime | 4 s | 3.5 s | 2026-09-08 | VH | freezes for 3.5 s (from 4) |
| character_buffs | Poison | CrownTowerDamagePercent | 30% | 23% | 2026-06-01 | CH | 23% (30 -> 25 -> 23) |
| character_buffs | Earthquake | CrownTowerDamagePercent | 65% | 58% | 2026-06-01 | CH | 58% (from 65%) |
| area_effect_objects | RageDamage | CrownTowerDamagePercent | 30% | 25% | 2026-06-01 | CH | 25% (from 30%) |
| area_effect_objects | RageDamage | Damage | 192 at level 11 | 179 at level 11 | 2025-08-04 | CH+WT | -23% then +21% damage |
| area_effect_objects | Rage | LifeDuration | 6 s | 4.5 s | 2025-08-04 | CH | lasts 4.5 s (6 -> 5.5 -> 4.5) |
| area_effect_objects | Rage | BuffTime | 2 s | 1 s | 2025-03-04 | CH | boost stays 1 s after leaving (from 2) |
| area_effect_objects | BarbarianRage | LifeDuration | 6 s | 5.5 s | 2025-01-08 | CH | Lumberjack's Rage lasts 5.5 s |
| area_effect_objects | BarbarianRage | BuffTime | 2 s | 1 s | 2025-03-04 | CH | boost stays 1 s after leaving |
| character_buffs | Rage | SpeedMultiplier | 135 | 130 | 2025-10-06 | CH | +30% speed (from +35%) |
| character_buffs | Rage | HitSpeedMultiplier | 135 | 130 | 2025-10-06 | CH | +30% attack speed (from +35%) |
| character_buffs | Rage | SpawnSpeedMultiplier | 135 | 130 | 2025-10-06 | CH | +30% spawn speed (from +35%) |
| character_buffs | IceWizardSlowDown | SpeedMultiplier | -35 | -30 | 2025-10-06 | CH | slow -30% (from -35%) |
| character_buffs | IceWizardSlowDown | HitSpeedMultiplier | -35 | -30 | 2025-10-06 | CH | slow -30% (from -35%) |
| character_buffs | IceWizardSlowDown | SpawnSpeedMultiplier | -35 | -30 | 2025-10-06 | CH | slow -30% (from -35%) |
| character_buffs | IceWizardCold | SpeedMultiplier | -35 | -30 | 2025-10-06 | CH | slow -30% (from -35%) |
| character_buffs | IceWizardCold | HitSpeedMultiplier | -35 | -30 | 2025-10-06 | CH | slow -30% (from -35%) |
| character_buffs | IceWizardCold | SpawnSpeedMultiplier | -35 | -30 | 2025-10-06 | CH | slow -30% (from -35%) |
| character_buffs | Tornado | HitFrequency | 0.5 s | 0.55 s | 2025-04-09 | CH | damage every 0.55 s (from 0.5) |
| area_effect_objects | Graveyard | LifeDuration | 9.5 s | 9 s | 2024-03-05 | CH | lasts 9 s (from 9.5) |
| area_effect_objects | Graveyard | SpawnMinRadius | 3 tiles | 3.3 tiles | 2026-02-02 | CH | skeletons appear 3.3 tiles out; fixed pattern, 12 skeletons (Jun 2026) |
| projectiles | RoyalDeliveryProjectile | Damage | 437 at level 11 | 385 at level 11 | 2026-08-04 | VH | -12% landing damage |
| projectiles | BarbLogProjectileRolling | Damage | 241 at level 11 | 215 at level 11 | 2026-10-05 | VH | 232 -> 215 |
| projectiles | BarbLogProjectileRolling | SpawnCharacterDeployTime | 0.5 s | 1 s | 2025-12-01 | CH | Barbarian ready after 1 s (from 0.5) |
| projectiles | IceSpiritsProjectile | BuffTime | 1.3 s | 1.1 s | 2025-07-08 | CH | freeze 1.1 s (1.3 -> 1.2 -> 1.1) |
| projectiles | ElectroSpiritProjectile | ChainedHitRadius | 4 tiles | 3 tiles | 2026-08-26 | VH | chains up to 3 tiles (from 4) |
| projectiles | ElectroSpiritProjectile | Speed | 2000 | 1000 | 2025-12-01 | CH | projectile speed 1000 (from 2000) |
| character_abilities | ArcherQueenRapid | BuffTime | 3 s | 3.5 s | 2024-01-03 | CH | Cloaking Cape lasts 3.5 s |
| character_buffs | ShieldBoostMonk | DamageReduction | 80 | 65 | 2025-07-08 | CH | Pensive Protection 65% (from 80%) |
| character_abilities | Deflect | TriggerDelay | 0.933 s | 0.7 s | 2026-10-05 | VH | activation time 0.7 s (from 0.9) |
| character_abilities | GoldenKnightChain | DashRange | 6 tiles | 5 tiles | 2026-10-05 | VH | dash distance 5 tiles |
| character_abilities | GoldenKnightChain | TriggerDelay | 0.2 s | 0.05 s | 2025-11-03 | CH | dash delay 0.05 s (from 0.2) |
| character_abilities | ArcherQueenRapid | Cooldown | 15000 | (empty) | 2026-08-04 | VH | Champion abilities can be used once per match (no cooldown) since Aug 2026 |
| character_abilities | GoldenKnightChain | Cooldown | 11000 | (empty) | 2026-08-04 | VH | Champion abilities can be used once per match (no cooldown) since Aug 2026 |
| character_abilities | MightyMinerLaneSwitch | Cooldown | 13000 | (empty) | 2026-08-04 | VH | Champion abilities can be used once per match (no cooldown) since Aug 2026 |
| character_abilities | SkeletonKing | Cooldown | 20000 | (empty) | 2026-08-04 | VH | Champion abilities can be used once per match (no cooldown) since Aug 2026 |
| character_abilities | Deflect | Cooldown | 17000 | (empty) | 2026-08-04 | VH | Champion abilities can be used once per match (no cooldown) since Aug 2026 |
| rarities | Common | LevelCount | 14 | 16 | 2025-11-24 | CH | level cap 16 (15 in Jun 2023, 16 in Nov 2025); multipliers for the new levels were already in the file |
| rarities | Rare | LevelCount | 12 | 14 | 2025-11-24 | CH | level cap 16 (15 in Jun 2023, 16 in Nov 2025); multipliers for the new levels were already in the file |
| rarities | Epic | LevelCount | 9 | 11 | 2025-11-24 | CH | level cap 16 (15 in Jun 2023, 16 in Nov 2025); multipliers for the new levels were already in the file |
| rarities | Legendary | LevelCount | 6 | 8 | 2025-11-24 | CH | level cap 16 (15 in Jun 2023, 16 in Nov 2025); multipliers for the new levels were already in the file |
| rarities | Champion | LevelCount | 4 | 6 | 2025-11-24 | CH | level cap 16 (15 in Jun 2023, 16 in Nov 2025); multipliers for the new levels were already in the file |
