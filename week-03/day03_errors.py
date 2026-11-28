# Week 3, Day 3 - errors, validation, and a loader that skips bad records
#
# Test data: data/sample/bootstrap_broken.json (6 good records, 3 bad ones).

import json
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parent.parent / "data" / "sample" / "bootstrap_broken.json"
)


def load_players(path):
    """Return (valid_players, skipped).

    skipped is a list of (player_name, error_message) pairs.
    One bad record must not stop the rest of the file from loading.
    """
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Lookup dicts: build once, outside the record loop.
    teams_by_id = {team["id"]: team["name"] for team in data["teams"]}
    positions_by_id = {
        position["id"]: position["singular_name_short"]
        for position in data["element_types"]
    }

    players = []
    skipped = []

    for element in data["elements"]:
        try:
            row = {
                "name": element["web_name"],
                "position": positions_by_id[element["element_type"]],
                "team": teams_by_id[element["team"]],
                "price_m": int(element["now_cost"]) / 10,
                "points": element["total_points"],
            }
            row["ppm"] = round(row["points"] / row["price_m"], 2)
            players.append(row)

        except (KeyError, ValueError, TypeError) as error:
            skipped.append((element.get("web_name", "<no name>"), str(error)))

    return players, skipped


# --- Run the loader and report what happened. -------------------------------

players, skipped = load_players(DATA_FILE)

print(f"{'POS':<4}{'PLAYER':<14}{'TEAM':<12}{'PRICE':>6}{'PTS':>5}{'VALUE':>7}")
for player in players:
    print(
        f"{player['position']:<4}{player['name']:<14}{player['team']:<12}"
        f"{player['price_m']:>6.1f}{player['points']:>5}{player['ppm']:>7.2f}"
    )

print(f"\nLoaded {len(players)} players, skipped {len(skipped)}")
for name, reason in skipped:
    print(f"  SKIPPED {name}: {reason}")


# --- A whole file can be broken, not just one record. ----------------------
# If the JSON itself is invalid, no per-record handling can save it:
# catch this once, at the document level.

try:
    json.loads('{"teams": [}')
except json.JSONDecodeError as error:
    print(f"\nFile is not valid JSON: {error}")
