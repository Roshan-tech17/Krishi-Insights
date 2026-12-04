
import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/karnataka_market_prices_clean.csv"
)

# 1. Top 10 commodities by average modal price
print("\n--- TOP 10 COMMODITIES BY AVERAGE MODAL PRICE ---")

commodity_analysis = (
    df.groupby("Commodity")
    .agg(
        average_modal_price=("modal_price", "mean"),
        minimum_price=("min_price", "min"),
        maximum_price=("max_price", "max"),
        market_count=("Market", "nunique"),
        record_count=("Commodity", "count")
    )
    .sort_values("average_modal_price", ascending=False)
)

print(commodity_analysis.head(10).round(2))

# 2. Market comparison for Arecanut
print("\n--- ARECANUT MARKET COMPARISON ---")

arecanut = df[
    df["Commodity"].str.contains(
        "Arecanut", case=False, na=False
    )
]

arecanut_analysis = (
    arecanut.groupby(["District", "Market"])
    .agg(
        average_modal_price=("modal_price", "mean"),
        record_count=("modal_price", "count")
    )
    .sort_values("average_modal_price", ascending=False)
)

print(arecanut_analysis)

# 3. District-wise average modal price
print("\n--- DISTRICT-WISE AVERAGE MODAL PRICE ---")

district_analysis = (
    df.groupby("District")
    .agg(
        average_modal_price=("modal_price", "mean"),
        commodity_count=("Commodity", "nunique"),
        market_count=("Market", "nunique")
    )
    .sort_values("average_modal_price", ascending=False)
)

print(district_analysis.round(2))

# 4. Save analysis results
commodity_analysis.to_csv(
    "data/processed/commodity_analysis.csv"
)

arecanut_analysis.to_csv(
    "data/processed/arecanut_market_comparison.csv"
)

district_analysis.to_csv(
    "data/processed/district_analysis.csv"
)

print("\nAnalysis completed successfully!")
