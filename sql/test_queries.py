
import sqlite3

database_file = "database/krishi_insights.db"

connection = sqlite3.connect(database_file)
cursor = connection.cursor()

# Query 1: Total records
cursor.execute("SELECT COUNT(*) FROM market_prices")
print("\nTotal market records:", cursor.fetchone()[0])

# Query 2: Number of commodities
cursor.execute("""
    SELECT COUNT(DISTINCT Commodity)
    FROM market_prices
""")
print("Total commodities:", cursor.fetchone()[0])

# Query 3: Number of districts
cursor.execute("""
    SELECT COUNT(DISTINCT District)
    FROM market_prices
""")
print("Total districts:", cursor.fetchone()[0])

# Query 4: Top 10 highest reported modal prices
cursor.execute("""
    SELECT Commodity, District, Market, modal_price
    FROM market_prices
    ORDER BY modal_price DESC
    LIMIT 10
""")

print("\n--- TOP 10 HIGHEST REPORTED MODAL PRICES ---")

for row in cursor.fetchall():
    print(row)

connection.close()

print("\nSQL QUERIES COMPLETED SUCCESSFULLY")
