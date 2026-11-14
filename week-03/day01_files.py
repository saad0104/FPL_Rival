# Week 3, Day 1 - reading a CSV file with pathlib and csv
# Practice snapshot, Gameweek 10 (fictional data, not official FPL data)

import csv
from pathlib import Path

# __file__ is this script; .parent is week-03/, .parent.parent is the project root.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sample" / "squad.csv"

# 1. Peek at the raw text file (first line only).
with open(DATA_FILE, "r", encoding="utf-8") as file:
    first_line = file.readline().strip()

print("Raw header line:", first_line)
print("File name:", DATA_FILE.name)
print()

# 2. Read the CSV into a list of dictionaries.
players = []

with open(DATA_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        players.append(
            {
                "name": row["name"],
                "position": row["position"],
                "points": int(row["points"]),
                "price": float(row["price"]),
            }
        )

print(f"Loaded {len(players)} players")
print(f"{'POS':<5}{'NAME':<22}{'PTS':>4}{'PRICE':>7}")
for p in players:
    print(f"{p['position']:<5}{p['name']:<22}{p['points']:>4}{p['price']:>7.1f}")

total = 0
for p in players:
    total += p["points"]

print()
print("Total points:", total)

print(f"Average: {total/len(players):.1f}")
