# Week 2 · Day 4 — Dictionaries

**Date:** 11 November 2026
**Week / Day:** Week 2, Day 4 (session 10)
**File:** `week-02/day04_dicts.py`
**Status:** ✅ Complete

---

## Goal

Replace three fragile parallel lists with one dictionary per player, and build
a name → player lookup so any squad member can be found instantly by name.

---

## Concepts

### Dictionary syntax

```python
player = {
    "name":     "Salah",
    "position": "MID",
    "points":   89,
    "price":    13.1,
}
```

Key–value pairs separated by `:`, pairs separated by `,`.
Keys are usually strings; values can be any type.

### Reading values

```python
player["name"]              # "Salah"   — raises KeyError if absent
player.get("goals", 0)      # 0         — returns default, never crashes
"price" in player           # True      — membership checks keys
```

Always prefer `.get()` when a key might be missing.

### Writing / updating values

```python
player["points"] = 95   # update existing key
player["goals"]  = 12   # add a new key
```

Assignment works the same whether the key exists or not.

### Useful views

```python
player.keys()    # all keys
player.values()  # all values
```

### List of dictionaries — the squad shape

```python
squad = [
    {"name": "Raya",    "position": "GK",  "points": 42, "price": 5.5},
    {"name": "Salah",   "position": "MID", "points": 89, "price": 13.1},
    ...
]
for p in squad:
    print(p["name"], p["points"])
```

Each player is one self-contained bundle — no parallel lists that can drift.

### Name → player lookup

```python
lookup = {p["name"]: p for p in squad}
```

Builds `{"Salah": {whole dict}, "Raya": {whole dict}, ...}` in one line.
Access any player instantly: `lookup["Salah"]["points"]`.

---

## Practice answers

| Q | Answer | Result |
|---|---|---|
| P1 — `p["price"]`, `.get("goals",0)`, `"points" in p` | `9.8`, `0`, `True` | ✅ |
| P2 — `p["points"]` after two assignments | `55` | ✅ |
| P3 — loop printing name and points | `Raya - 42`, `Haaland - 88`, `Saka - 62` | ✅ |
| P4 — `.get("club","Unknown")` when key absent | `"Unknown"` | ✅ |

**Score: 4/4** (up from 1/4 yesterday — concept clicked cleanly.)

---

## Implementation

`week-02/day04_dicts.py` — four sections:

1. Single player dict: create, read with `[]` and `.get()`, update, add key.
2. 15-player squad as a list of dicts — one bundle per player.
3. Accumulator over the list using `p["points"]`.
4. `lookup = {p["name"]: p for p in squad}` — interactive name search.

Tested with `Salah` (found, details printed) and a name not in the squad
(not-found branch printed cleanly, no crash).

---

## Key takeaways

1. A dictionary maps a **key** to a **value** — `d["key"]` reads it.
2. `.get(key, default)` is safer than `d[key]` when the key might be absent.
3. A **list of dicts** keeps all player data bundled — nothing can drift out of sync.
4. A **lookup dict** (`{p["name"]: p for p in squad}`) lets you find a player by name instantly.
5. `"key" in d` checks keys; assignment adds or updates a key.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `KeyError` | Key doesn't exist | Use `.get(key, default)` |
| Reading wrong player's data | Parallel lists out of sync | Use list of dicts instead |
| Overwriting whole dict | `player = ...` instead of `player["key"] = ...` | Only assign the key, not the dict |

## Next

Week 2, Day 5 — Functions: wrap repeated logic into reusable, named blocks.
