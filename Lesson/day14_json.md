# Week 3 · Day 2 — JSON and nested data

**Date:** 14 November 2026
**Week / Day:** Week 3, Day 2 (session 14)
**Files:** `week-03/day02_json.py`, `data/sample/bootstrap_sample.json`,
`data/cache/player_summary.json`
**Status:** ✅ Complete

---

## Goal

Read a nested JSON snapshot shaped like the FPL `bootstrap-static` response,
turn player IDs into readable team and position names, and save a cleaned
summary for later use.

---

## Concepts

### JSON maps onto Python types

JSON is a **text format**. `json.load()` converts it into ordinary Python
objects:

| JSON | Python |
|---|---|
| object `{ "name": "Salah" }` | `dict` |
| array `[1, 2, 3]` | `list` |
| string `"Salah"` | `str` |
| number `55` / `5.5` | `int` / `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

There is no "JSON type" in Python after loading — only `dict`, `list`, `str`,
`int`, `float`, `bool`, `None`.

### Navigating nested data

Each bracket step goes one level down:

```python
data["teams"]              # list of team dicts
data["teams"][0]           # one dict: {"id": 1, "name": "Arsenal", ...}
data["teams"][0]["name"]   # "Arsenal"
```

Dicts are indexed by **key**, lists by **position number**. Mixing them up gives
`TypeError: list indices must be integers or slices, not str`.

`data.keys()` is the first thing to print on any new file: it shows the shape
(`events`, `teams`, `element_types`, `elements`).

### IDs are not names — the lookup join

An element stores references, not labels:

```json
{"id": 2, "web_name": "De Cuyper", "team": 5, "element_type": 2}
```

To display "Brighton" and "DEF", build lookup dicts once:

```python
teams_by_id = {}
for team in data["teams"]:
    teams_by_id[team["id"]] = team["name"]
```

Then `teams_by_id[5]` → `"Brighton"`. This is the same name → record lookup
pattern from Week 2, across two lists instead of one.

### Reading and writing

```python
with open(DATA_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=2)
```

- `json.load` / `json.dump` work with **files**; `json.loads` / `json.dumps`
  work with **strings**.
- `indent=2` makes the output human-readable.
- `CACHE_DIR.mkdir(exist_ok=True)` creates `data/cache/` if absent and does not
  error if it already exists.

### Prices are stored in tenths

`now_cost` is `55`, meaning **£5.5m**. The API uses integers to avoid float
rounding. Divide by 10 for display, and remember it when comparing prices.

### Status flags

`"status": "a"` means available; `"d"` means doubtful. Filtering is a loop plus
an `if`:

```python
for p in data["elements"]:
    if p["status"] == "a":
        print(p["web_name"])
```

---

## Practice answers

**A. ❌ terminology.** Answered "json / json array". After loading, the types are
`dict` and `list`: `json.load()` has already done the conversion.

**B. ✅** `data["elements"][1]["team"]` → `5`. It is a team **ID**;
`teams_by_id[5]` gives `"Brighton"`.

**C. ✅** `data["teams"][2]["short_name"]` → `"MCI"`.

**D. ✅** `False` (Python spelling, capital F). `events[-1]` is Gameweek 10, which
is unfinished — useful for knowing whether points are final.

**E. ✅** `55 / 10` → `5.5`. Printing `55` would claim £55m.

**F. ❌ syntax.** `data["elements"]["status":"a"]` treats the list as a dict and
uses invalid slice-like syntax. Correct form is a loop with
`if p["status"] == "a":`, or a list comprehension.

---

## Implementation

Extended the existing script:

1. Added a derived metric to each row dict after it was built (reusing
   `points` and `price_m` instead of recomputing them):

```python
row["ppm"] = round(row["points"] / row["price_m"], 2)
```

2. Added a `VALUE` column to the header and row format (`:>7.2f`).
3. Found the best value with the Week 2 seed-and-scan pattern:

```python
best = summary[0]
for row in summary[1:]:
    if row["ppm"] > best["ppm"]:
        best = row

print(f"Best value: {best['name']} ({best['ppm']:.2f} pts/£m)")
```

4. The existing `json.dump(summary, ...)` picked up `ppm` automatically.

**Review catch:** the first version printed `price` and `points` twice per row
because the old f-string fragment was left in alongside the new one. Removed the
duplicate so the table has one column per header. Trailing blank lines and
whitespace-only lines were tidied too.

---

## Output

```
Top-level keys: ['events', 'teams', 'element_types', 'elements']
Number of teams: 5
Number of players: 6
First event: Gameweek 1

POS PLAYER        TEAM          PRICE  PTS  VALUE
GKP Raya          Arsenal         5.5   42   7.64
DEF De Cuyper     Brighton        4.9   75  15.31
MID Palmer        Chelsea         9.8   47   4.80
MID Salah         Liverpool      13.1   89   6.79
FWD Haaland       Man City       15.0   88   5.87
MID Saka          Arsenal         9.5   62   6.53

Total points: 403
Average: 67.17
Best value: De Cuyper (15.31 pts/£m)
```

## Verification

- 42 + 75 + 47 + 89 + 88 + 62 = 403 ✅
- 403 / 6 = 67.166… → 67.17 ✅
- De Cuyper: 75 / 4.9 = 15.306… → 15.31, the highest of the six ✅
- Palmer: 47 / 9.8 = 4.795… → 4.80, the lowest ✅
- `data/cache/player_summary.json` now contains `ppm` for all 6 players ✅

---

## Key takeaways

1. After `json.load()`, data is `dict`/`list` — not a special JSON object.
2. Print `.keys()` first; nested access is one bracket per level.
3. IDs need lookup dicts: build `{id: name}` once, then join.
4. `json.dump(..., indent=2)` makes caches readable and diff-friendly.
5. Derive new fields from the row dict, not from the raw element, to keep one
   source of truth.
6. FPL prices are tenths of a million; divide by 10.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `TypeError: list indices must be integers or slices, not str` | Indexing a list with a key | Index the list by position, the dict by key |
| `KeyError: 'web_name'` | Using a key that isn't in that dict | Check `data["elements"][0].keys()` |
| Printing `55` as a price | Forgot prices are in tenths | `now_cost / 10` |
| Whole table on one line | Missing `\n` / lost f-string split | One `print` per row, f-string pieces concatenate |
| Duplicate columns | Old print fragment left in | One header field per printed value |

## Next

Week 3, Day 3 — errors and validation: `try` / `except`, tracebacks, and a
loader that skips bad records instead of crashing.
