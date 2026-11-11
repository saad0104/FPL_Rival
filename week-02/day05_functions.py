# Week 2, Day 5 — Functions: parameters, return, scope, docstrings
# Practice snapshot, Gameweek 10 (fictional data, not official)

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

# --- 1. Metric functions ---

def points_per_million(player):
    """Return points divided by price (£m) for a player dict."""
    return player["points"] / player["price"]

def value_rating(player):
    """Return a practice value label based on points per £m.
    Thresholds are invented for learning, not FPL advice.
    """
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
    """Return the average points for a list of player dicts."""
    return squad_total(players) / len(players)

# --- 2. Call functions on the whole squad ---

print("=== Squad Metrics ===")
for p in squad:
    ppm = points_per_million(p)
    rating = value_rating(p)
    print(f"{p['position']:<4}  {p['name']:<22}  {ppm:>5.2f} pts/£m  ({rating})")

# --- 3. Squad summary using functions ---

total   = squad_total(squad)
average = squad_average(squad)

print(f"\nTotal points:   {total}")
print(f"Average points: {average:.1f}")

# --- 4. Find best value player using a function ---

def best_value(players):
    """Return the player dict with the highest points per £m."""
    best = players[0]
    for p in players[1:]:
        if points_per_million(p) > points_per_million(best):
            best = p
    return best

top = best_value(squad)
print(f"\nBest value: {top['name']} ({points_per_million(top):.2f} pts/£m)")
