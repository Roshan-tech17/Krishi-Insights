
import pandas as pd
from pathlib import Path

input_file = Path("data/raw/market_prices.csv")
output_file = Path("data/processed/karnataka_market_prices.csv")

# Read the original CSV
df = pd.read_csv(input_file, encoding="utf-8")

# Clean state names
df["State"] = df["State"].astype(str).str.strip()

# Filter Karnataka
karnataka = df[
    df["State"].str.casefold() == "karnataka"
].copy()

if karnataka.empty:
    raise ValueError("No Karnataka records found!")

# Save as a genuine CSV file
karnataka.to_csv(
    output_file,
    index=False,
    encoding="utf-8"
)

print("\n--- KARNATAKA CSV RECREATED ---")
print("Records:", len(karnataka))
print("Districts:", karnataka["District"].nunique())
print("Commodities:", karnataka["Commodity"].nunique())
print("Markets:", karnataka["Market"].nunique())
print("File saved:", output_file)
