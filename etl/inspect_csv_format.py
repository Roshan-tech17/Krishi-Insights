
from pathlib import Path

file_path = Path("data/processed/karnataka_market_prices.csv")

# Read the file as raw bytes and decode for inspection
with open(file_path, "rb") as file:
    content = file.read().decode("latin1")

lines = content.splitlines()

print("--- CSV FILE INSPECTION ---")
print("Total lines:", len(lines))

print("\n--- HEADER ---")
print(lines[0])

print("\n--- LINES 48 TO 55 ---")

for line_number in range(48, min(56, len(lines) + 1)):
    print(f"\nLine {line_number}:")
    print(lines[line_number - 1])
    print("Comma count:", lines[line_number - 1].count(","))
