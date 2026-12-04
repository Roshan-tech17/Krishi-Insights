
import pandas as pd

# Read the agricultural market dataset
df = pd.read_csv("data/raw/market_prices.csv")

# Display first 5 records
print("\n--- FIRST 5 RECORDS ---")
print(df.head())

# Check number of rows and columns
print("\n--- DATASET SIZE ---")
print(df.shape)

# Display column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Check dataset information
print("\n--- DATASET INFORMATION ---")
df.info()

# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())
