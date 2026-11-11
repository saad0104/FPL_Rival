# Week 2 · Day 5 — Functions

**Date:** 11 November 2026
**Week / Day:** Week 2, Day 5 (session 11)
**File:** `week-02/day05_functions.py`
**Status:** ✅ Complete

---

## Goal

Wrap repeated calculations into named, reusable functions so the formula
lives in one place and the loop just calls it.

---

## Concepts

### Defining a function

```python
def points_per_million(player):
    """Return points divided by price (£m) for a player dict."""
    return player["points"] / player["price"]
```

- `def` — starts the definition
- name — what you call it by
- `(parameter)` — placeholder for the real value passed in
- docstring — triple-quoted string explaining what it does
- `return` — sends a value back; without it the function returns `None`

### Calling a function

```python
ppm = points_per_million({"name": "Salah", "points": 89, "price": 13.1})
print(ppm)   # 6.793...
```

The real value replaces the parameter name inside the function.

### Multiple parameters

```python
def greeting(name, points):
    return f"{name} has {points} pts"

print(greeting("Haaland", 88))   # Haaland has 88 pts
```

### Scope

Variables created inside a function stay inside it:

```python
def calc(player):
    result = player["points"] * 2   # only exists here
    return result

print(result)   # NameError — 'result' doesn't exist out here
```

### Functions calling functions

```python
def value_rating(player):
    ppm = points_per_million(player)   # reuses the other function
    if ppm >= 15:
        return "excellent"
    ...
```

No need to repeat the formula — call the function that already has it.

---

## Implementation — four functions

| Function | What it does |
|---|---|
| `points_per_million(player)` | `points / price` for one player |
| `value_rating(player)` | practice label based on ppm |
| `squad_total(players)` | accumulator over a list of dicts |
| `squad_average(players)` | calls `squad_total`, divides by count |
| `best_value(players)` | loops with `points_per_million` to find the top-value player |

---

## Practice answers

| Q | Answer | Result |
|---|---|---|
| P1 — `double(5)`, `double(3)` | `10`, `6` | ✅ |
| P2 — `describe(p)` output | `Saka costs £9.5m` (wrote `$` instead of `£`) | 🟡 |
| P3 — what is wrong | Missing `return` — function returns `None` (not a wrong parameter) | ❌ |
| P4 — define but never call | No error raised | ✅ |

**Score: 3/4.** Key lesson: forgetting `return` is one of the most common
beginner mistakes — the calculation runs but the result vanishes.

---

## Key takeaways

1. `def name(params):` defines; `name(args)` calls.
2. `return` sends a value back — without it you get `None`.
3. Variables inside a function are local (scope); they don't leak out.
4. Functions can call other functions — build complex logic from simple pieces.
5. Define once, call many times — if the formula changes, fix it in one place.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `print(fn())` prints `None` | Missing `return` | Add `return result` |
| `NameError` outside function | Tried to use a local variable | Return the value instead |
| `TypeError: fn() takes 1 arg, 2 given` | Called with wrong number of args | Match the number of parameters |

## Next

Week 2, Day 6 — Review + Squad Summary v1: combine lists, dicts, and
functions into one complete program.
