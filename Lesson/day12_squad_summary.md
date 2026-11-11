# Week 2 · Day 6 — Review + Squad Summary v1

**Date:** 12 November 2026
**Week / Day:** Week 2, Day 6 (session 12)
**File:** `week-02/squad_summary.py`
**Status:** ✅ Complete — Week 2 finished

---

## Goal

Check Week 2 understanding, then combine conditions, lists, loops, dicts, and
functions into one working program.

---

## Review quiz

| Q | Result | Feedback |
|---|---|---|
| 1 | ✅ | `average` — `15.31 >= 6` is true first, so the `elif` is never reached |
| 2 | ✅ | `Haaland`, `3`, and the slice `['Raya', 'Palmer']` (a slice prints as a list) |
| 3 | ✅ | `8`; fix by moving `total = 0` above the loop |
| 4 | ⏭ skipped | Safe read: `player.get("goals", 0)` — returns the default when the key is missing |
| 5 | ✅ | `player.get("goals", 0)` → `0`; `player["goals"]` raises `KeyError` |
| 6 | ◑ partial | A function with no `return` gives back `None` (not "nothing"). **Scope** is where a name can be seen: variables inside a function are local |

Score: 5 of 6 answered, 5 correct. Re-read Q4/Q6 in the next review.

---

## Mini-project requirements (met)

1. Squad as a **list of dicts** (15 players).
2. Functions: `points_per_million`, `value_rating`, `squad_total`,
   `squad_average`, `best_value`, `position_counts`.
3. Formatted table with points, price, pts/£m, and rating.
4. Total, average, best value, position counts.
5. Practice-threshold disclaimer.

---

## Final code

```python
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
```

---

## Output

```
=== FPL Squad Summary (practice data) ===
POS Name                    Pts  Price   Pts/£m  Rating
--------------------------------------------------------------
GK  Flekken                  28    4.5     6.22  average
GK  Raya                     42    5.5     7.64  average
DEF De Cuyper                75    4.9    15.31  excellent
DEF Alexander-Arnold         68    7.0     9.71  average
DEF Mykolenko                44    4.5     9.78  average
DEF Pedro Porro              55    5.5    10.00  good
DEF Saliba                   61    5.5    11.09  good
MID Palmer                   47    9.8     4.80  below average
MID Salah                    89   13.1     6.79  average
MID Mbeumo                   51    7.5     6.80  average
MID Andreas                  38    5.0     7.60  average
MID Saka                     62    9.5     6.53  average
FWD Haaland                  88   15.0     5.87  below average
FWD Watkins                  56    8.5     6.59  average
FWD Isak                     71    8.5     8.35  average

Total points:   875
Average points: 58.3
Best value:     De Cuyper (15.31 pts/£m, excellent)
Squad by position: GK 2  DEF 5  MID 5  FWD 3

Note: the value thresholds are invented for practice, not FPL advice.
```

## Verification

- Total = 875, matching the sum of the table rows.
- Average = 875 / 15 = 58.3 ✅
- Best value = De Cuyper at 15.31 pts/£m ✅
- Position counts total 15: 2 + 5 + 5 + 3 ✅
- `position_counts` uses the dict-accumulator pattern:
  `counts[pos] = counts.get(pos, 0) + 1`.

---

## Key takeaways

1. A list of dicts keeps each player's data together — no parallel lists to
   keep in sync.
2. Functions hide detail: the print loop only needs `points_per_million(p)`
   and `value_rating(p)`.
3. Small functions can call each other (`value_rating` → `points_per_million`;
   `squad_average` → `squad_total`).
4. `.get(key, default)` makes dict reads safe.
5. Building a dict in a loop (`counts.get(pos, 0) + 1`) is a common counting
   pattern used again later in analysis.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `KeyError` | Reading a missing key with `d["key"]` | Use `d.get("key", default)` |
| `TypeError` in `squad_average` | Passing a list where a dict is expected | Match the parameter to the call |
| Wrong total | Accumulator reset inside the loop | Initialise before the loop |
| Function prints `None` | Missing `return` | Return the value you want back |

## Week 2 completion check

| Skill | Status |
|---|---|
| `if` / `elif` / `else` and ordering | ✅ |
| Lists: index, slice, append, remove, `in` | ✅ |
| Loops: `for`, `range`, `enumerate`, accumulators | ✅ |
| Dicts: keys, `.get`, nesting, dict-in-loop counting | ✅ |
| Functions: `def`, parameters, `return`, scope, docstrings | ✅ |
| Mini-project (Squad Summary v1) | ✅ |
| Notes and log kept | ✅ |

## Next

Week 3, Day 1 — files and CSV: read the squad from a file instead of typing it
into the script.
