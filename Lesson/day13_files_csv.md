# Week 3 · Day 1 — Files and CSV

**Date:** 14 November 2026
**Week / Day:** Week 3, Day 1 (session 13)
**Files:** `week-03/day01_files.py`, `data/sample/squad.csv`
**Status:** ✅ Complete

---

## Goal

Load player data from a file instead of typing it into the script.

---

## Concepts

### Finding the file with `pathlib`

```python
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sample" / "squad.csv"
```

- `__file__` is the path of the running script.
- `.resolve()` makes it absolute, so it works from any working directory.
- `.parent` goes up one folder; twice reaches the project root.
- `/` joins path parts on any operating system.
- `DATA_FILE.name` → `"squad.csv"`.

### Opening safely with `with`

```python
with open(DATA_FILE, "r", encoding="utf-8") as file:
    first_line = file.readline().strip()
```

- `with` is a **context manager**: it closes the file automatically when the
  block ends, even if an error occurs.
- Without `with`, you must call `file.close()` yourself; forgetting leaves the
  handle open and can lose buffered writes.
- `"r"` reads, `"w"` overwrites/creates, `"a"` appends.
- `encoding="utf-8"` handles `£` and other non-ASCII characters.
- `.readline()` reads one line; `.read()` reads all; iterating reads one line at
  a time.
- `.strip()` removes the newline and surrounding whitespace.

### Reading CSV with `csv.DictReader`

```python
import csv

with open(DATA_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        ...
```

Each row is a dictionary whose **keys are the header names**:

```python
{"name": "Flekken", "position": "GK", "points": "28", "price": "4.5"}
```

**Every value is a string.** Convert before arithmetic:

```python
"points": int(row["points"]),
"price": float(row["price"]),
```

Without conversion, `"28" + "42"` gives `"2842"` (text), not `70`.

---

## Demo output

```
Raw header line: name,position,points,price
File name: squad.csv

Loaded 15 players
POS  NAME                   PTS  PRICE
GK   Flekken                 28    4.5
...
Total points: 875
```

---

## Practice answers

**A.** `with open(...)` guarantees the file is closed when the block exits,
even if an exception is raised. Manual `open()` without `close()` can leak the
handle and lose buffered data. (Initially unknown; corrected.)

**B.** CSV values are strings. `int(row["points"])` turns `"28"` into `28` so
points add numerically instead of concatenating text.

**C.** Each `row` is a `dict`; its keys are the header names
(`name`, `position`, `points`, `price`), and its values are strings.

**D.** `"w"` overwrites or creates a file; `"a"` appends to the end. (Only
`"w"` was given; `"a"` added.)

---

## Implementation

1. Added a 16th row to `data/sample/squad.csv`:

```csv
Gvardiol,DEF,58,6.0
```

2. Added the average at the end of `week-03/day01_files.py`:

```python
print(f"Average: {total / len(players):.1f}")
```

3. Output:

```
Loaded 16 players
...
DEF  Gvardiol                58    6.0

Total points: 933
Average: 58.3
```

## Verification

- 15 original players + Gvardiol = 16 ✅
- 875 + 58 = 933 ✅
- 933 / 16 = 58.3125 → 58.3 ✅
- The table picked up the new row automatically — no Python code change was
  needed to add a player, only a CSV row.

---

## Key takeaways

1. Keep data in files, not inside scripts.
2. `with open(...)` closes files safely; use `encoding="utf-8"`.
3. `csv.DictReader` gives one dictionary per row, keyed by the header.
4. CSV values arrive as strings — convert before calculating.
5. Paths built from `__file__` survive changes to the working directory.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `FileNotFoundError` | Wrong path or wrong working directory | Build the path from `__file__`; check spelling |
| `KeyError: 'points'` | Header name mismatch or spaces in header | Match the CSV header exactly |
| `ValueError: invalid literal for int()` | Empty cell or non-numeric text | Clean/validate the data (Day 3) |
| `"2842"` instead of `70` | Adding strings | Convert with `int()` / `float()` |

## Next

Week 3, Day 2 — JSON: the nested format the FPL API uses.
