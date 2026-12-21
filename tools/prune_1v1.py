"""Trim cr-csv/assets down to what a normal 1v1 battle uses.

Usage: python3 -I prune_1v1.py <cr-csv/assets> [--dry]

Keeps:
  csv_logic: the card files, the unit/projectile/effect files (only rows a playable card or a
  Crown Tower reaches), globals (battle rows only), rarities, battle_timelines (Default),
  game_modes (Ladder + Training rows), npcs/predefined_decks (Training Camp only),
  locations.csv (TrainingCamp + one ladder arena row)
  csv_client/texts.csv (only the text ids the kept rows use)
  tilemaps/tilemap.csv, locations/training_arena.csv
Deletes everything else (clan wars, daily tasks, shop, chests, pass, emotes, skins, 2v2, events, ...).
"""
import csv, io, os, sys

A = sys.argv[1]
DRY = "--dry" in sys.argv
L = lambda *p: os.path.join(A, *p)


RAW = {}   # id(row) -> the row's original text, so kept rows are written back byte for byte


class Row(list):
    pass


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        lines = f.read().splitlines(keepends=True)
    rows, it, prev = [], iter(lines), 0
    r = csv.reader(it)
    for rec in r:
        row = Row(rec)
        row.raw = "".join(lines[prev:r.line_num])
        prev = r.line_num
        rows.append(row)
    return rows


def save(path, rows):
    if DRY:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        f.write("".join(r.raw for r in rows))


def groups(rows):
    """Data rows grouped by entry: a row with a Name plus the unnamed rows under it."""
    out, cur = [], None
    for row in rows[2:]:
        if row and row[0]:
            cur = [row]
            out.append(cur)
        elif cur is not None:
            cur.append(row)
    return out


CARD_FILES = ["spells_characters", "spells_buildings", "spells_other"]
OBJ_FILES = ["characters", "buildings", "projectiles", "area_effect_objects", "character_buffs",
             "character_abilities"]
# cards that are in the files but are not in normal 1v1 (removed from the game or event only)
NOT_1V1_CARDS = {"GlobalClone", "GoblinPartyRocket", "BarbarianLauncher", "GoblinPartyHut"}

data = {f: load(L("csv_logic", f + ".csv")) for f in CARD_FILES + OBJ_FILES}
where = {}
for f in OBJ_FILES:
    for g in groups(data[f]):
        where.setdefault(g[0][0], [])
        if f not in where[g[0][0]]:
            where[g[0][0]].append(f)

keep = {f: set() for f in OBJ_FILES}
removed_cards = []
kept_cards = {}
todo = []
for f in CARD_FILES:
    h = data[f][0]
    kept_cards[f] = []
    for g in groups(data[f]):
        d = dict(zip(h, g[0]))
        name = d["Name"]
        if (d.get("NotVisible") == "TRUE" or d.get("NotInUse") == "TRUE" or name in NOT_1V1_CARDS
                or name.startswith(("CHAR_DISABLED", "DISABLED_"))):
            removed_cards.append(f"{f}: {name}")
            continue
        kept_cards[f].append(name)
        todo += [c for row in g for c in row]
# Crown Towers
todo += ["KingTower", "PrincessTower"]

seen = set()
while todo:
    v = todo.pop()
    if v in seen or v not in where:
        continue
    seen.add(v)
    for f in where[v]:
        keep[f].add(v)
        for g in groups(data[f]):
            if g[0][0] == v:
                todo += [c for row in g for c in row]

report = ["# What prune_1v1.py removed\n", "## Cards not in normal 1v1"] + ["- " + x for x in removed_cards]


def filter_file(f, ok):
    rows = data[f]
    out = rows[:2]
    gone = []
    for g in groups(rows):
        if ok(g[0][0]):
            out += g
        else:
            gone.append(g[0][0])
    save(L("csv_logic", f + ".csv"), out)
    return gone


for f in CARD_FILES:
    names = set(kept_cards[f])
    filter_file(f, lambda n: n in names)
for f in OBJ_FILES:
    gone = filter_file(f, lambda n: n in keep[f])
    report += [f"\n## {f}.csv: {len(keep[f])} rows kept, {len(gone)} removed", ", ".join(gone)]

# globals: drop rows about clans, shop, chests, rewards, trophies, tournaments, accounts...
BAD = {"ALLIANCE", "CLAN", "ACHIEVEMENT", "ACHIEVEMENTS", "DIAMOND", "DIAMONDS", "GOLD", "GEM", "GEMS", "CHEST",
       "CHESTS", "SHOP", "TOURNAMENT", "TOURNAMENTS", "TOURNAMENTCAP", "QUEST", "QUESTS", "TRADE", "TRADES", "GAMBLE",
       "TROPHY", "TROPHIES", "SEASON", "PASS", "EMOTE", "EMOTES", "DAILY", "REWARD", "REWARDS", "OFFER", "OFFERS",
       "STORE", "PURCHASE", "BILLING", "NEWS", "FRIEND", "FRIENDS", "INBOX", "MAIL", "MESSAGE", "CHAT", "LEAGUE",
       "LEAGUES", "RANKED", "WAR", "WARS", "BOAT", "DONATE", "DONATION", "DONATIONS", "REQUEST", "KICK", "INVITE",
       "PROFILE", "BADGE", "BADGES", "BANNER", "BANNERS", "TAUNT", "TAUNTS", "SKIN", "SKINS", "DECO", "TUTORIAL",
       "TV", "REPLAY", "REPLAYS", "SPECTATE", "SPECTATOR", "TOKEN", "TOKENS", "WILD", "BOOK", "STAR", "EXP", "XP",
       "UPGRADE", "LOGIN", "SESSION", "SERVER", "CACHE", "ANALYTICS", "NOTIFICATION", "NOTIFICATIONS", "POPUP",
       "GOOGLE", "APPLE", "FACEBOOK", "SCID", "PARENTAL", "CHINA", "KOREA", "REGION", "LOCALE", "LANGUAGE",
       "COUNTRY", "2V2", "CHALLENGE", "CHALLENGES", "EVENT", "EVENTS", "DRAFT", "TOUCHDOWN", "HEIST", "PVE", "TVE",
       "MASTERY", "LEADERBOARD", "FORTUNE", "SHARE", "RESOURCE", "SPEED_UP", "LEVELUP", "PRESTIGE", "COLLECTION",
       "LADDER", "ARENA_UNLOCK", "MIGRATION", "HOME", "CROWNS", "LUCKY", "DROPS", "RENT", "RENTAL", "SHARD",
       "SHARDS", "ELITE", "LEGENDARY_KING", "PATH", "STREAK", "MISSION", "MISSIONS", "BOOST", "BOOSTS", "KEEP"}
KEEP_ANYWAY = {"STARTING_ELIXIR", "MAX_MANA"}
GOOD = {"MANA", "ELIXIR", "DAMAGE", "HITPOINT", "ATTACK", "MELEE", "RANGE", "SIGHT", "ACTIVATE", "BUFF", "AOE",
        "WATER", "TOWER", "TOWERS", "PANIC", "ABILITY", "PATHFIND", "DEPLOY", "SPAWN", "COMBAT", "OVERTIME",
        "CHARACTER", "SPELL", "PROJECTILE", "TARGET", "HIT", "PUSHBACK", "KNOCKBACK", "SPEED", "COLLISION", "RADIUS",
        "STUN", "FREEZE", "JUMP", "CHARGE", "DASH", "HEAL", "SHIELD", "DEATH", "SUMMONER", "PROTECTION", "LANE",
        "RIVER", "BRIDGE", "BUILDING", "BUILDINGS", "TROOP", "TROOPS", "MOVE", "MOVEMENT"}
DROP_ALSO = {"PRICE", "BUY", "DEVICE", "LINK", "GAME_ROOM", "GAMEROOM", "ROOM", "ROOMS", "CHEERING", "UNLOCK",
             "UNLOCKED", "RELEASE", "STAGGERED", "PING", "RECORD", "REFRESH", "NOTICE", "SCORE", "K", "FACTOR",
             "DECKS", "LOG", "FREE", "USAGE", "ANIM", "TIMER", "TEAM", "VS", "DAY", "PICK", "SWAPPING",
             "MERGE"}
g_rows = load(L("csv_logic", "globals.csv"))
g_out, g_gone = g_rows[:2], []
for grp in groups(g_rows):
    n = grp[0][0]
    tok = set(n.replace(" ", "_").split("_"))
    if n in KEEP_ANYWAY or (n.startswith("LOGIC_") or tok & GOOD) and not tok & (BAD | DROP_ALSO):
        g_out += grp
    else:
        g_gone.append(n)
save(L("csv_logic", "globals.csv"), g_out)
report += [f"\n## globals.csv: {len(g_out) - 2} rows kept, {len(g_gone)} removed", ", ".join(g_gone),
           "\nKept globals:", ", ".join(r[0] for r in g_out[2:] if r[0])]


def keep_groups(f, names):
    rows = load(L("csv_logic", f + ".csv"))
    out = rows[:2]
    for g in groups(rows):
        if g[0][0] in names:
            out += g
    save(L("csv_logic", f + ".csv"), out)


keep_groups("battle_timelines", {"Default"})
keep_groups("game_modes", {"Ladder", "Training"})
keep_groups("locations", {"TrainingCamp", "PvP_royal"})
# Training Camp opponents and their decks
npcs = load(L("csv_logic", "npcs.csv"))
h = npcs[0]
tc = [r for r in npcs[2:] if r and dict(zip(h, r)).get("Location") == "TrainingCamp"]
decks = {dict(zip(h, r)).get("PredefinedDeck") for r in tc}
save(L("csv_logic", "npcs.csv"), npcs[:2] + tc)
keep_groups("predefined_decks", decks)
report.append(f"\n## Training Camp: {len(tc)} opponents kept in npcs.csv, decks: {', '.join(sorted(decks))}")

KEEP_LOGIC = set(CARD_FILES + OBJ_FILES + ["globals", "rarities", "battle_timelines", "game_modes", "npcs",
                                           "predefined_decks", "locations"])
deleted = []
for root, dirs, files in os.walk(A):
    for fn in files:
        rel = os.path.relpath(os.path.join(root, fn), A)
        ok = (rel.startswith("csv_logic/") and fn[:-4] in KEEP_LOGIC) or rel in (
            "csv_client/texts.csv", "tilemaps/tilemap.csv", "locations/training_arena.csv")
        if not ok:
            deleted.append(rel)
            if not DRY:
                os.remove(os.path.join(root, fn))

# texts: only ids used by kept rows
used = set()
for root, dirs, files in os.walk(A):
    for fn in files:
        if fn.endswith(".csv") and fn != "texts.csv" and os.path.join(root, fn) not in [L(d) for d in deleted]:
            for row in load(os.path.join(root, fn)):
                used.update(c for c in row if c.startswith("TID_"))
t = load(L("csv_client", "texts.csv"))
t_out = t[:2] + [r for r in t[2:] if r and r[0] in used]
save(L("csv_client", "texts.csv"), t_out)
report += [f"\n## texts.csv: {len(t_out) - 2} of {len(t) - 2} text rows kept",
           f"\n## Files deleted ({len(deleted)})", "\n".join("- " + d for d in sorted(deleted))]
print("\n".join(report))
