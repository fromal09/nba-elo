"""
player_identity.py: keeps two people who share a name from sharing one Elo history.

build_elo.py calls split_namesakes(df) before it rates anything. Box scores carry names, not player IDs, so a father and
son, or two unrelated players with one name, run together unless a rule here says which seasons (and teams) belong to whom.

Every rule was checked by season, team and games played against Basketball-Reference (Sumitro Datta's datasets).

A season is its starting year: 1998 is 1998-99. Teams are canonical codes (team_canonical.py): SEA is OKC, WSB is WAS,
SDC and BUF are LAC. The player with the higher peak keeps the plain name, so his cards and links don't move; the other is
"Name (first season)". Card owners' copies follow through SPLITS in api/_lib/renames.js: change the two together.

suspects(players) is the check for the next one: validate_output.py prints any career with a gap no real one has.
split_careers(players) is the check for the opposite problem, one player under two spellings.
"""
import re
import unicodedata

import pandas as pd

from team_canonical import canon_team

# (name in the box scores, first season, last season, teams or None for all, name on the site)
RULES = [
    # Fathers, sons and strangers whose careers ran together
    ("Jaren Jackson Jr.", 1989, 2001, None, "Jaren Jackson"),          # the father
    ("Jaren Jackson", 2018, 2100, None, "Jaren Jackson Jr."),
    ("Glen Rice", 2013, 2014, None, "Glen Rice Jr."),                  # the son
    ("Roger Brown", 1972, 1979, ["LAL", "CAR", "SAS", "VIR", "DEN", "DET", "CHI"], "Roger Brown (1972)"),  # the center
    ("Bill Bradley", 1967, 1967, ["KEN"], "Bill Bradley (1967)"),
    ("Bill Smith", 1961, 1961, None, "Bill Smith (1961)"),
    ("Bob Duffy", 1946, 1946, None, "Bob Duffy (1946)"),
    ("Bobby Wilson", 1967, 1967, None, "Bobby Wilson (1967)"),
    ("Cedric Henderson", 1986, 1986, None, "Cedric Henderson (1986)"),
    ("Charlie Davis", 1981, 1989, None, "Charles Davis"),
    ("David Vaughn", 1995, 1998, None, "David Vaughn (1995)"),         # the son
    ("Don Smith", 1948, 1948, None, "Don Smith (1948)"),
    ("Freddie Lewis", 1948, 1949, None, "Freddie Lewis (1948)"),
    ("George King", 2018, 2021, None, "George King (2018)"),
    ("Jack Turner", 1961, 1961, None, "Jack Turner (1961)"),
    ("Ken Johnson", 2002, 2002, None, "Ken Johnson (2002)"),
    ("Luke Jackson", 2004, 2007, None, "Luke Jackson (2004)"),
    ("Mark Jones", 1983, 1983, None, "Mark Jones (1983)"),
    ("Matt Guokas", 1946, 1946, None, "Matt Guokas (1946)"),           # the father
    ("Michael Smith", 1989, 1994, ["BOS", "LAC"], "Michael Smith (1989)"),
    ("Steven Smith", 2006, 2006, None, "Steven Smith (2006)"),
    ("Tony Jackson", 1980, 1980, None, "Tony Jackson (1980)"),
    ("Tony Mitchell", 2013, 2013, ["MIL"], "Tony Mitchell (MIL)"),
    ("Willie Jones", 1982, 1983, None, "Hutch Jones"),
    # Already split, but some seasons went to the wrong man, or to a third record
    ("Charles Smith", 1997, 2005, None, "Charles Smith (1997)"),
    ("Charles Jones", 1994, 1997, ["HOU"], "Charles Jones (1983)"),
    ("Chris Johnson", 2012, 2012, ["MIN"], "Chris Johnson (2010)"),
    ("Eddie Johnson", 1986, 1986, ["OKC"], "Eddie Johnson (1977)"),
    ("George Johnson", 1970, 1970, None, "George Johnson (1970)"),
    ("George Johnson", 1976, 1976, None, "George Johnson (1972)"),
    ("Nate Williams", 1971, 1978, None, "Nate Williams (1971)"),
    ("Walker Russell", 1982, 1987, None, "Walker Russell (1982)"),
]

# Washington had two Charles Joneses in 1988-89 and the box scores don't say which. These 43 lines are the younger one's
# ("Charles Jones (1984)"): the only split of the season's 96 lines that gives both men their Basketball-Reference totals in
# games, minutes, points, field goals, free throws, rebounds, assists, steals, blocks, turnovers and fouls. In 21 games
# both played, so those are told apart by (minutes, points)
CHARLES_JONES_1984_ALONE = """1988-12-21 1988-12-25 1988-12-26 1988-12-30 1989-01-04 1989-01-06 1989-01-07 1989-01-10
    1989-01-12 1989-01-13 1989-01-16 1989-01-19 1989-01-21 1989-01-26 1989-01-27 1989-01-29 1989-01-31 1989-02-01 1989-02-03
    1989-02-04 1989-02-07 1989-02-09""".split()
CHARLES_JONES_1984_BOTH = {
    "1988-12-06": (19, 0), "1988-12-07": (17, 1), "1988-12-09": (15, 8), "1988-12-13": (9, 2), "1988-12-17": (11, 2),
    "1988-12-18": (4, 0), "1989-02-17": (7, 0), "1989-02-18": (4, 2), "1989-02-21": (5, 0), "1989-02-25": (4, 0),
    "1989-03-07": (7, 2), "1989-03-10": (2, 1), "1989-03-22": (16, 5), "1989-03-23": (7, 2), "1989-03-25": (11, 4),
    "1989-03-28": (7, 0), "1989-03-29": (12, 2), "1989-04-02": (4, 2), "1989-04-10": (10, 2), "1989-04-20": (6, 0),
    "1989-04-23": (10, 3)}

# Box scores that list one man's line twice, the second time under another player's name: (season, team, wrong name, his name).
# The second line goes, but only from games where the first is there too
DOUBLED = [
    (1973, "HOU", "Greg Smith", "Zaid Abdul-Aziz"),   # he was still Don Smith; Greg Smith was in Portland
    (1978, "LAL", "Johnny Davis", "Brad Davis"),
    (1979, "UTA", "Johnny Davis", "Brad Davis"),
    (1982, "WAS", "Michael Cooper", "Joe Cooper"),
    (1982, "LAC", "Michael Cooper", "Joe Cooper"),
]

# Cyrillic letters that look like Latin ones
LOOKALIKES = str.maketrans("\u0430\u0435\u0451\u043e\u0440\u0441\u0443\u0445", "aeeopcyx")

MAX_GAP = 5   # seasons missed in a row before a career looks like two people's
# Real careers with a longer gap (checked)
LONG_GAPS = {"Alex Stivrins", "Andre Emmett", "Anthony Parker", "Bob Cousy", "Bobby Brown", "Gary Plummer", "Jeremy Pargo",
             "Mario Hezonja", "Nigel Hayes-Davis", "Sergio Rodriguez", "Shane Heal", "Victor Alexander", "Will Solomon"}


def split_namesakes(df):
    """Rename rows in place, and return the frame without the doubled lines."""
    names = {r[0] for r in RULES} | {"Charles Jones"} | {n for d in DOUBLED for n in d[2:]}
    sub = df.loc[df["Player"].isin(names), ["Player", "Date", "Team", "MP", "PTS"]].copy()
    sub["d"] = pd.to_datetime(sub["Date"], errors="coerce")
    sub = sub.dropna(subset=["d"])
    sub["s"] = sub["d"].dt.year - (sub["d"].dt.month < 9)
    sub["t"] = sub["Team"].fillna("").astype(str).map(canon_team)
    moved = 0

    def rename(rows, new):
        nonlocal moved
        df.loc[rows, "Player"] = new
        moved += len(rows)

    # Two Charles Joneses on one team
    day = sub["d"].dt.strftime("%Y-%m-%d")
    line = list(zip(pd.to_numeric(sub["MP"], errors="coerce").round(), pd.to_numeric(sub["PTS"], errors="coerce")))
    cj = (sub["Player"] == "Charles Jones") & (sub["s"] == 1988) & (sub["t"] == "WAS")
    alone, both = set(CHARLES_JONES_1984_ALONE), CHARLES_JONES_1984_BOTH
    his = [c and (x in alone or both.get(x) == ln) for c, x, ln in zip(cj, day, line)]
    rename(sub.index[his], "Charles Jones (1984)")

    for name, first, last, teams, new in RULES:
        m = (sub["Player"] == name) & sub["s"].between(first, last)
        if teams:
            m &= sub["t"].isin(teams)
        rename(sub.index[m], new)

    drop = []
    for season, team, wrong, owner in DOUBLED:
        here = (sub["s"] == season) & (sub["t"] == team)
        days = set(sub.loc[here & (sub["Player"] == owner), "d"])
        drop += list(sub.index[here & (sub["Player"] == wrong) & sub["d"].isin(days)])
    print(f"  Namesakes: {moved:,} box score lines moved to the right player, {len(drop)} doubled lines dropped")
    return df.drop(index=drop).reset_index(drop=True)


def suspects(players):
    """Careers with a gap longer than MAX_GAP seasons: [(name, last season before it, first season after it)]."""
    out = []
    for p in players:
        seasons = sorted({int(e[0][:4]) - (int(e[0][5:7]) < 9) for e in p.get("elo_history") or []})
        for a, b in zip(seasons, seasons[1:]):
            if b - a - 1 > MAX_GAP and p["name"] not in LONG_GAPS:
                out.append((p["name"], a, b))
    return out


def split_careers(players):
    """The other way round: one career under two spellings ('AJ Green' then 'A.J. Green'), which starts a veteran over as a rookie.
    Names that differ only in punctuation, accents or a Jr./III, where the second starts
    around when the first ends (three seasons before to two after): [(earlier name, later name)]. Fathers and sons are a generation apart, so they don't show up."""
    by = {}
    for p in players:
        seasons = [int(e[0][:4]) - (int(e[0][5:7]) < 9) for e in p.get("elo_history") or []]
        if not seasons or re.search(r"\(.*\)$", p["name"]):
            continue
        k = unicodedata.normalize("NFD", p["name"].translate(LOOKALIKES)).lower()
        k = re.sub(r"\b(jr|sr|ii|iii|iv)\b", "", re.sub(r"[^a-z ]", "", k.replace("-", " ")))
        by.setdefault(k.replace(" ", ""), []).append((min(seasons), max(seasons), p["name"]))
    out = []
    for group in by.values():
        group.sort()
        out += [(a[2], b[2]) for a, b in zip(group, group[1:]) if -3 <= b[0] - a[1] <= 2]
    return out
