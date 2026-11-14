# Week 3, Day 2 - JSON and nested data
# Practice snapshot shaped like an FPL bootstrap-static response (not official)

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sample" / "bootstrap_sample.json"
CACHE_DIR = DATA_FILE.parent.parent / "cache"
CACHE_DIR.mkdir(exist_ok=True)
SUMMARY_FILE = CACHE_DIR / "player_summary.json"

# 1. Load the JSON file into Python objects.
with open(DATA_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

print("Top-level keys:", list(data.keys()))
print("Number of teams:", len(data["teams"]))
print("Number of players:", len(data["elements"]))
print("First event:", data["events"][0]["name"])
print()

# 2. Turn ID lists into lookup dictionaries.
teams_by_id = {}
for team in data["teams"]:
    teams_by_id[team["id"]] = team["name"]

positions_by_id = {}
for position in data["element_types"]:
    positions_by_id[position["id"]] = position["singular_name_short"]

# 3. Join each player to their team and position.
summary = []

print(f"{'POS':<4}{'PLAYER':<14}{'TEAM':<12}{'PRICE':>7}{'PTS':>5}{'VALUE':>7}")
for element in data["elements"]:
    row = {
        "name": element["web_name"],
        "position": positions_by_id[element["element_type"]],
        "team": teams_by_id[element["team"]],
        "price_m": element["now_cost"] / 10,
        "points": element["total_points"],
    }

    row["ppm"] = round(row["points"] / row["price_m"], 2)

    summary.append(row)
    print(
        f"{row['position']:<4}{row['name']:<14}{row['team']:<12}"
        f"{row['price_m']:>7.1f}{row['points']:>5}{row['ppm']:>7.2f}"
    )

total = 0
for row in summary:
    total += row["points"]

print()
print(f"Total points: {total}")
print(f"Average: {total / len(summary):.2f}")

# find the best value player

best = summary[0]
for row in summary[1:]:
    if row["ppm"] > best["ppm"]:
        best = row

print(f"Best value: {best['name']} ({best['ppm']:.2f} pts/£m)")


# 4. Save a derived summary as JSON for later use.
with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=2)

print(f"Saved {len(summary)} players to {SUMMARY_FILE}")


