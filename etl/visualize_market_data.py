
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned data
df = pd.read_csv(
    "data/processed/karnataka_market_prices_clean.csv"
)

# Create reports folder
output_folder = Path("reports")
output_folder.mkdir(exist_ok=True)

# Chart 1: Top 10 commodities
commodity = (
    df.groupby("Commodity")
    .agg(
        average_price=("modal_price", "mean"),
        records=("modal_price", "count")
    )
    .sort_values("average_price", ascending=False)
    .head(10)
    .sort_values("average_price")
)

plt.figure(figsize=(11, 7))
plt.barh(commodity.index, commodity["average_price"])
plt.xlabel("Average reported modal price (dataset units)")
plt.title("Top 10 Commodities - Karnataka Market Snapshot")
plt.tight_layout()
plt.savefig(output_folder / "top_10_commodities.png", dpi=300)
plt.close()

# Filter Arecanut
arecanut = df[
    df["Commodity"].str.contains(
        "Arecanut", case=False, na=False
    )
].copy()

if arecanut.empty:
    raise ValueError("No Arecanut records found!")

# Chart 2: Arecanut market comparison
market = (
    arecanut.groupby("Market")
    .agg(
        average_price=("modal_price", "mean"),
        records=("modal_price", "count")
    )
    .sort_values("average_price")
)

plt.figure(figsize=(11, 7))
plt.barh(market.index, market["average_price"])
plt.xlabel("Average reported modal price (dataset units)")
plt.title("Arecanut Price Comparison Across Markets")
plt.tight_layout()
plt.savefig(output_folder / "arecanut_market_comparison.png", dpi=300)
plt.close()

# Chart 3: Arecanut district comparison
district = (
    arecanut.groupby("District")
    .agg(
        average_price=("modal_price", "mean"),
        records=("modal_price", "count")
    )
    .sort_values("average_price")
)

plt.figure(figsize=(10, 6))
plt.barh(district.index, district["average_price"])
plt.xlabel("Average reported modal price (dataset units)")
plt.title("Arecanut Price Comparison Across Districts")
plt.tight_layout()
plt.savefig(output_folder / "arecanut_district_comparison.png", dpi=300)
plt.close()

print("\n--- VISUALIZATION COMPLETED ---")
print("Charts saved in:", output_folder)
print("\nGenerated files:")
print("1. top_10_commodities.png")
print("2. arecanut_market_comparison.png")
print("3. arecanut_district_comparison.png")
