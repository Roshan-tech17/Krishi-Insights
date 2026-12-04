
import pandas as pd
import sqlite3
from pathlib import Path

# File paths
input_file = "data/processed/karnataka_market_prices_clean.csv"
database_file = "database/krishi_insights.db"

# Create database folder if needed
Path("database").mkdir(exist_ok=True)

# Load cleaned data
df = pd.read_csv(input_file)

# Connect to SQLite database
connection = sqlite3.connect(database_file)

# Save data into a database table
df.to_sql(
    "market_prices",
    connection,
    if_exists="replace",
    index=False
)

# Check database records
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM market_prices")
total_records = cursor.fetchone()[0]

connection.close()

print("\n--- DATABASE CREATED SUCCESSFULLY ---")
print("Database:", database_file)
print("Table: market_prices")
print("Total records:", total_records)
