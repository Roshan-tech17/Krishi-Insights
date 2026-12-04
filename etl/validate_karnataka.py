
import pandas as pd

# Load Karnataka dataset

df = pd.read_csv(
    "data/processed/karnataka_market_prices.csv",
    encoding="utf-8"
)


print("\n--- DATASET OVERVIEW ---")
print("Rows:", len(df))
print("Columns:", len(df.columns))

# Check duplicate records
print("\n--- DUPLICATE CHECK ---")
print("Duplicate rows:", df.duplicated().sum())

# Check price values
print("\n--- PRICE VALIDATION ---")

min_price = df["Min_x0020_Price"]
max_price = df["Max_x0020_Price"]
modal_price = df["Modal_x0020_Price"]

print("Minimum price <= Maximum price violations:",
      (min_price > max_price).sum())

print("Modal price below minimum:",
      (modal_price < min_price).sum())

print("Modal price above maximum:",
      (modal_price > max_price).sum())

print("Zero or negative prices:",
      ((min_price <= 0) | (max_price <= 0) | (modal_price <= 0)).sum())

# Check arrival dates
print("\n--- DATE VALIDATION ---")

print("Sample original dates:")
print(df["Arrival_Date"].head(10).to_list())

dates = pd.to_datetime(
    df["Arrival_Date"],
    errors="coerce",
    dayfirst=True
)

print("Invalid dates:", dates.isna().sum())

if dates.notna().any():
    print("Earliest date:", dates.min())
    print("Latest date:", dates.max())

# Show most common commodities
print("\n--- TOP 10 COMMODITIES ---")
print(df["Commodity"].value_counts().head(10))

print("\n--- VALIDATION COMPLETED ---")
