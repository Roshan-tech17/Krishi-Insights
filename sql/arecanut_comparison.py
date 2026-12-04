
import sqlite3

database_file = "database/krishi_insights.db"

connection = sqlite3.connect(database_file)
cursor = connection.cursor()

query = """
SELECT
    District,
    Market,
    ROUND(AVG(modal_price), 2) AS average_price,
    MAX(modal_price) AS highest_price,
    MIN(modal_price) AS lowest_price,
    COUNT(*) AS total_records
FROM market_prices
WHERE Commodity LIKE '%Arecanut%'
GROUP BY District, Market
ORDER BY average_price DESC
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n--- ARECANUT MARKET PRICE COMPARISON ---")

for row in results:
    district, market, average, highest, lowest, count = row

    print(f"\nDistrict: {district}")
    print(f"Market: {market}")
    print(f"Average modal price: {average}")
    print(f"Highest modal price: {highest}")
    print(f"Lowest modal price: {lowest}")
    print(f"Records: {count}")

connection.close()

print("\nARECANUT ANALYSIS COMPLETED")
