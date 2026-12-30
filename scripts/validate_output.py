#!/usr/bin/env python3
"""Run after build_elo.py to verify output contract is intact."""
import json, sys
from datetime import date

_t = date.today()
_season_y = _t.year if _t.month >= 9 else _t.year - 1
RETIRED_BEFORE = f"{_season_y - 1}-01-01"  # Jan 1 of last season's start year

print("Validating elo.json...")
data = json.load(open('public/data/elo.json'))
players = data['players']
errors = []

# Check required fields
required = ['name','current_elo','peak_elo','games_played','team','last_played',
            'is_fpr_eligible','fpr_rank','current_tpr_rank','peak_fpr_rank',
            'elo_history','team_history','badges']
for field in required:
    missing = [p['name'] for p in players[:10] if field not in p]
    if missing:
        errors.append(f"Missing field '{field}' on: {missing}")

# Check elo_history entry format (5 elements)
for p in players[:100]:
    for e in (p.get('elo_history') or [])[:5]:
        if len(e) != 5:
            errors.append(f"{p['name']}: elo_history entry has {len(e)} elements (expected 5): {e}")
            break

# Check fpr_rank is assigned for eligible players
eligible = [p for p in players if p.get('is_fpr_eligible')]
no_rank = [p['name'] for p in eligible if p.get('fpr_rank') is None]
if no_rank:
    errors.append(f"Eligible players missing fpr_rank: {no_rank[:5]}")

# Check fpr_rank #1 is most eligible player by current_elo
rank1 = next((p for p in players if p.get('fpr_rank') == 1), None)
best_elo = max(eligible, key=lambda p: p['current_elo'])
if rank1 and rank1['name'] != best_elo['name']:
    errors.append(f"fpr_rank #1 is {rank1['name']} but highest elo eligible is {best_elo['name']}")

# Check no retired players are eligible
for p in eligible:
    if p['last_played'] < RETIRED_BEFORE:
        errors.append(f"Retired player marked eligible: {p['name']} last played {p['last_played']}")

print(f"  {len(players)} players, {len(eligible)} eligible")

print("Validating games.json...")
games = json.load(open('public/data/games.json'))['games']
max_score = max(g['score'] for g in games)
min_score = min(g['score'] for g in games)
if abs(max_score - 100.0) > 0.5:
    errors.append(f"Games not normalized to 100: max={max_score}")
if not games:
    errors.append("games.json is empty")
print(f"  {len(games):,} games, score range {min_score:.1f}–{max_score:.1f}")


# Check Charlotte/New Orleans disambiguation
print("Checking Charlotte/NO disambiguation...")
cp = next((p for p in players if p["name"] == "Chris Paul"), None)
kemba = next((p for p in players if "Kemba" in p["name"]), None)
if cp:
    cp_teams = set(e[4] for e in cp.get("elo_history",[]) if len(e)>4)
    if "CHO" in cp_teams:
        errors.append(f"Chris Paul has CHO entries — Charlotte remap broken")
    else:
        print(f"  Chris Paul teams OK: {cp_teams}")
if kemba:
    kemba_teams = set(e[4] for e in kemba.get("elo_history",[]) if len(e)>4)
    if "NOP" in kemba_teams and "CHO" not in kemba_teams:
        errors.append(f"Kemba Walker has NOP but not CHO — Charlotte remap broken")
    else:
        print(f"  Kemba Walker teams OK: {kemba_teams}")

# Check fpr_rank is populated for eligible players
rank1 = next((p for p in players if p.get("fpr_rank") == 1), None)
if not rank1:
    errors.append("No player has fpr_rank=1")
else:
    print(f"  FPR #1: {rank1['name']} ({rank1['current_elo']:.0f})")

# Check no duplicate player names
from collections import Counter
name_counts = Counter(p["name"] for p in players)
dupes = [n for n,c in name_counts.items() if c > 1]
if dupes:
    errors.append(f"Duplicate player names: {dupes}")
else:
    print(f"  No duplicate player names ✓")

# Two people under one name (scripts/player_identity.py). A long gap in a career is the sign: the nightly run can bring in a
# rookie who shares a retired player's name. A warning, not a failure, so the night's games still go up
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from player_identity import split_careers, suspects
known = {p["name"] for p in players}
for pair in (("Jaren Jackson", "Jaren Jackson Jr."), ("Glen Rice", "Glen Rice Jr."), ("Roger Brown", "Roger Brown (1972)")):
    if not known.issuperset(pair):
        errors.append(f"Namesakes merged again: expected both {pair[0]} and {pair[1]}")
maybe = suspects(players)
for n, a, b in maybe:
    print(f"::warning::{n} has no games between {a}-{(a + 1) % 100:02d} and {b}-{(b + 1) % 100:02d}. Two players? Add a rule to scripts/player_identity.py")
if not maybe:
    print("  No career looks like two people's ✓")
two = split_careers(players)
for a, b in two:
    print(f"::warning::{a} and {b} look like one player under two spellings. Add the pair to NAME_ALIASES in scripts/build_elo.py and RENAMES in api/_lib/renames.js")
if not two:
    print("  No player is under two spellings ✓")

if errors:
    print(f"\n❌ VALIDATION FAILED ({len(errors)} errors):")
    for e in errors:
        print(f"  • {e}")
    sys.exit(1)
else:
    print("\n✅ All checks passed")
