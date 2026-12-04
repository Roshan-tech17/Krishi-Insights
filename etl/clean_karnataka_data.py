
import pandas as pd
from pathlib import Path

# Input and output files
input_file = Path("data/processed/karnataka_market_prices.csv")
output_file = Path("data/processed/karnataka_market_prices_clean.csv")

# Load Karnataka data
df = pd.read_csv(input_file, encoding="utf-8")

# Clean text columns
text_columns = [
    "State", "District", "Market",
    "Commodity", "Variety", "Grade"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# Rename columns
df = df.rename(columns={
    "Min_x0020_Price": "min_price",
    "Max_x0020_Price": "max_price",
    "Modal_x0020_Price": "modal_price"
})

# Convert arrival date
df["Arrival_Date"] = pd.to_datetime(
    df["Arrival_Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Ensure prices are numeric
price_columns = ["min_price", "max_price", "modal_price"]

for column in price_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Check for conversion problems
print("\n--- CLEANING CHECK ---")
print("Total records:", len(df))
print("Invalid dates:", df["Arrival_Date"].isna().sum())
print("Missing prices:", df[price_columns].isna().sum().sum())

# Save cleaned dataset
output_file.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_file, index=False, encoding="utf-8")

print("\n--- CLEAN DATASET SAVED ---")
print("Output:", output_file)
print("Rows:", len(df))
print("Columns:", df.columns.tolist())
