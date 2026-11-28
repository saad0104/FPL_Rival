# Week 3 · Day 3 — Errors and validation

**Date:** 29 November 2026
**Week / Day:** Week 3, Day 3 (session 15)
**Files:** `week-03/day03_errors.py`, `data/sample/bootstrap_broken.json`
**Status:** ✅ Complete

---

## Goal

Build a loader where one bad record costs only that record, not the whole run.
Learn to read tracebacks and catch the exceptions data actually produces.

---

## Concepts

### Reading a traceback

Read **bottom-up**:

1. **Last line** — exception type and message (`KeyError: 'nickname'`).
2. **Deepest `File "...", line N, in name` frame** — where inside the function
   it broke.
3. **Frames above** — the callers that led there.

The code shown under a frame is the exact expression that failed.

### Common exceptions

| Exception | Typical cause | Example |
|---|---|---|
| `FileNotFoundError` | wrong path / missing file | bad filename |
| `KeyError` | dict key absent | `element["nickname"]` |
| `ValueError` | right type, bad value | `int("7.5")`, `int("sixty")` |
| `TypeError` | wrong type for the operation | `"55" / 10` |
| `json.JSONDecodeError` | document isn't valid JSON | truncated response |
| `IndexError` | list position out of range | `elements[10]` on 6 items |

`JSONDecodeError` is a subclass of `ValueError`.

### `try` / `except`

```python
try:
    price = int(element["now_cost"]) / 10
except (KeyError, ValueError, TypeError) as error:
    print(f"Skipping bad record: {error}")
```

- Wrap only the risky lines. A wide `try` hides which line failed.
- Name specific exceptions. Bare `except:` also catches `Ctrl+C` and your own
  bugs, turning crashes into silent wrong data.
- `as error` gives you the message to report — silence is not handling.
- `except ...: pass` records nothing; totals look plausible but are incomplete.
- `.get("key", default)` is for optional fields; `try/except` is for data you
  can't trust.

### Scope decides what survives

- `try` **inside** the record loop → lose one record.
- `try` **around** the loop → lose the whole run at the first bad record.
- `try` around `json.load` → handles a broken *document*, which per-record
  handling cannot fix.

Today's script has both levels, deliberately separated.

### EAFP vs LBYL

- **LBYL** ("look before you leap"): `Path.exists()` first — good for a friendly
  message on a fixed path.
- **EAFP** ("easier to ask forgiveness"): `try/except FileNotFoundError` — better
  when the file can vanish between check and open, or when the failure is
  `PermissionError` / `IsADirectoryError`, which `exists()` doesn't detect.

### Dict comprehensions

```python
teams_by_id = {team["id"]: team["name"] for team in data["teams"]}
```

A one-line version of "for each team, key = id, value = name". Built once,
outside the record loop.

---

## Practice answers

**A. ❌ partial.** Correct that `IndexError` isn't raised, but wrong reason:
`data["teams"][0]` exists. The failure is at the *last* step: looking up the
missing key `"nickname"` in a dict → `KeyError: 'nickname'`.

**B. ❌ 1 of 3.** Only `int("7.5")` raises `ValueError`. `int(7.5)` succeeds and
returns `7` (truncates toward zero, does not round); `float("7.5")` returns `7.5`.
`int()` on a string parses digits only.

**C. ◑ partial.** "Hides details" is right, but the two concrete dangers are:
it catches everything including `KeyboardInterrupt` and real coding bugs; and
`pass` records nothing, so you can't tell which rows were dropped.

**D. ❌ vague.** The **last line** gives the exception type; the deepest
`File "...", line N, in load_players` frame gives the line inside the function.

**E. ✅** `TypeError: unsupported operand type(s) for /: 'str' and 'int'`.
Convert first: `int(element["now_cost"]) / 10`.

**F. ◑ incomplete.** `exists()` is fine for a fixed local file; `try` wins when
the file can disappear between check and open, or when the error is something
other than "missing".

---

## Implementation

`data/sample/bootstrap_broken.json` — a copy of the Day 2 snapshot with 9
elements: the 6 good players plus:

- `Ghost` — `"team": 99`, no such team → `KeyError: 99`
- `Broken Price` — `"now_cost": "sixty"` → `ValueError` from `int()`
- `No Points` — missing `total_points` → `KeyError: 'total_points'`

`week-03/day03_errors.py` — built from a scaffold with four TODOs:

1. In the `try`: build a clean row dict from `element` (with
   `int(element["now_cost"]) / 10`) and append it to `players`.
2. Add the derived `ppm` field.
3. In the `except`: `skipped.append((element.get("web_name", "<no name>"),
   str(error)))`.
4. Print one aligned table row per valid player.

The module-level demo uses `json.loads('{"teams": [}')` to trigger and catch
`JSONDecodeError` without a second file. `ZeroDivisionError` was deliberately
left out of the `except` tuple — unexpected failures should still crash loudly.

---

## Output

```
POS PLAYER        TEAM         PRICE  PTS  VALUE
GKP Raya          Arsenal        5.5   42   7.64
DEF De Cuyper     Brighton       4.9   75  15.31
MID Palmer        Chelsea        9.8   47   4.80
MID Salah         Liverpool     13.1   89   6.79
FWD Haaland       Man City      15.0   88   5.87
MID Saka          Arsenal        9.5   62   6.53

Loaded 6 players, skipped 3
  SKIPPED Ghost: 99
  SKIPPED Broken Price: invalid literal for int() with base 10: 'sixty'
  SKIPPED No Points: 'total_points'

File is not valid JSON: Expecting value: line 1 column 12 (char 11)
```

## Verification

- 6 good + 3 bad = 9 input records; 6 loaded + 3 skipped = 9 accounted for ✅
- Valid rows match Day 2 exactly (403 points total, De Cuyper 15.31) ✅
- No traceback escaped the loader; script completed normally ✅
- The malformed JSON demo reported line 1, column 12 ✅

---

## Key takeaways

1. Read tracebacks from the bottom line upward.
2. Catch only the exceptions you expect; `except: pass` is not handling.
3. Put `try` inside the loop so a bad record doesn't kill the run.
4. Record skipped records with name + reason — visible failure beats silent data loss.
5. Use `.get()` inside an error handler so the handler itself can't fail.
6. Handle a broken *document* at document level, separately from bad records.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| Whole run stops at first bad row | `try` outside the loop | Move `try` inside the loop |
| Silent wrong totals | `except: pass` | Name exception types and record the reason |
| Handler crashes | `element["web_name"]` on a nameless record | Use `element.get("web_name", "<no name>")` |
| `ValueError` on `"55"` | Converting after arithmetic | `int(value)` before `/ 10` |
| `JSONDecodeError` escapes | Per-record handler can't see it | Separate `try` around `json.load` |

## Next

Week 3, Day 4 — modules and imports: move `load_players` into `fpl_io.py`, add
an `if __name__ == "__main__":` guard, and call it from a small CLI script.
