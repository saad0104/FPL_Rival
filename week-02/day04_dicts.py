# Week 2, Day 4 — Dictionaries: keys, values, nesting, .get()
# Practice snapshot, Gameweek 10 (fictional data, not official)

# --- 1. A single player as a dictionary ---
player = {
    "name":     "Salah",
    "position": "MID",
    "points":   89,
    "price":    13.1,
}

print("=== Single player ===")
print("Name:    ", player["name"])
print("Points:  ", player["points"])
print("Goals:   ", player.get("goals", 0))   # key absent → returns default
print("'price' in player:", "price" in player)

# Update and add keys
player["points"] = 95
player["goals"]  = 12
print("Updated points:", player["points"])
print("Goals added:   ", player["goals"])

# --- 2. Squad as a list of dictionaries ---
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

print("\n=== Squad Points Table ===")
for p in squad:
    print(f"{p['position']:<4}  {p['name']:<22}  {p['points']} pts  £{p['price']}m")

# --- 3. Accumulator over a list of dicts ---
total = 0
for p in squad:
    total += p["points"]

print(f"\nTotal points:   {total}")
print(f"Average points: {total / len(squad):.1f}")

# --- 4. Name → player lookup dictionary ---
lookup = {p["name"]: p for p in squad}   # build lookup from the list

print("\n=== Lookup by name ===")
name = input("Enter a player name to look up: ")
if name in lookup:
    found = lookup[name]
    print(found)
    print(f"  Position: {found['position']}")
    print(f"  Points:   {found['points']}")
    print(f"  Price:    £{found['price']}m")
    print(f"  Goals:    {found.get('goals', 'n/a')}")
else:
    print(f"  '{name}' is not in the squad.")
