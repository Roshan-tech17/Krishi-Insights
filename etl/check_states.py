
import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/market_prices.csv")

# Display all available states
print("\n--- AVAILABLE STATES ---")
print(sorted(df["State"].unique()))

# Count records for each state
print("\n--- RECORDS BY STATE ---")
print(df["State"].value_counts())

# Check Karnataka records
karnataka = df[
    df["State"].str.strip().str.lower() == "karnataka"
]

print("\n--- KARNATAKA DATA ---")
print("Total Karnataka records:", len(karnataka))

print("\nDistricts available:")
print(sorted(karnataka["District"].unique()))
