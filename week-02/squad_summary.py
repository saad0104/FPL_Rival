# Week 2, Day 6 - Squad Summary v1
# Practice snapshot, Gameweek 10 (fictional data, not official FPL data)

squad = [
    {"name": "Flekken",          "position": "GK",  "points": 28, "price": 4.5},
    {"name": "Raya",             "position": "GK",  "points": 42, "price": 5.5},
    {"name": "De Cuyper",        "position": "DEF", "points": 75, "price": 4.9},
    {"name": "Alexander-Arnold", "position": "DEF", "points": 68, "price": 7.0},
    {"name": "Mykolenko",        "position": "DEF", "points": 44, "price": 4.5},
    {"name": "Pedro Porro",      "position": "DEF", "points": 55, "price": 5.5},
    {"name": "Saliba",           "position": "DEF", "points": 61, "price": 5.5},
    {"name": "Palmer",           "position": "MID", "points": 47, "price": 9.8},
    {"name": "Salah",            "position": "MID", "points": 89, "price": 13.1},
    {"name": "Mbeumo",           "position": "MID", "points": 51, "price": 7.5},
    {"name": "Andreas",          "position": "MID", "points": 38, "price": 5.0},
    {"name": "Saka",             "position": "MID", "points": 62, "price": 9.5},
    {"name": "Haaland",          "position": "FWD", "points": 88, "price": 15.0},
    {"name": "Watkins",          "position": "FWD", "points": 56, "price": 8.5},
    {"name": "Isak",             "position": "FWD", "points": 71, "price": 8.5},
]


def points_per_million(player):
    """Return a player's points divided by price (per £m)."""
    return player["points"] / player["price"]


def value_rating(player):
    """Return a practice value label. Thresholds are invented, not FPL advice."""
    ppm = points_per_million(player)
    if ppm >= 15:
        return "excellent"
    elif ppm >= 10:
        return "good"
    elif ppm >= 6:
        return "average"
    else:
        return "below average"


def squad_total(players):
    """Return the total points for a list of player dicts."""
    total = 0
    for p in players:
        total += p["points"]
    return total


def squad_average(players):
    """Return the average points per player."""
    return squad_total(players) / len(players)


def best_value(players):
    """Return the player dict with the highest points per £m."""
    best = players[0]
    for p in players[1:]:
        if points_per_million(p) > points_per_million(best):
            best = p
    return best


def position_counts(players):
    """Return a dict counting how many players there are in each position."""
    counts = {}
    for p in players:
        pos = p["position"]
        counts[pos] = counts.get(pos, 0) + 1
    return counts


print("=== FPL Squad Summary (practice data) ===")
print(f"{'POS':<4}{'Name':<22}{'Pts':>5}{'Price':>7}{'Pts/£m':>9}  Rating")
print("-" * 62)

for p in squad:
    ppm = points_per_million(p)
    print(
        f"{p['position']:<4}{p['name']:<22}{p['points']:>5}"
        f"{p['price']:>7.1f}{ppm:>9.2f}  {value_rating(p)}"
    )

print()
print(f"Total points:   {squad_total(squad)}")
print(f"Average points: {squad_average(squad):.1f}")

top = best_value(squad)
print(f"Best value:     {top['name']} ({points_per_million(top):.2f} pts/£m, {value_rating(top)})")

counts = position_counts(squad)
print("Squad by position: ", end="")
for position in ["GK", "DEF", "MID", "FWD"]:
    print(f"{position} {counts.get(position, 0)}", end="  ")
print()

print()
print("Note: the value thresholds are invented for practice, not FPL advice.")
