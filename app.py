
import sqlite3
from flask import Flask, render_template, request,make_response

app = Flask(__name__, template_folder="webapp/templates")

DATABASE = "database/krishi_insights.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("index.html")




@app.route("/markets")

def markets():
    conn = get_db_connection()

    search = request.args.get("commodity", "").strip()
    district = request.args.get("district", "").strip()

    districts = conn.execute("""
        SELECT DISTINCT District
        FROM market_prices
        ORDER BY District
    """).fetchall()

    query = """
        SELECT District, Market, Commodity,
               min_price, max_price, modal_price
        FROM market_prices
        WHERE 1=1
    """
    params = []

    if search:
        query += " AND Commodity LIKE ?"
        params.append(f"%{search}%")

    if district:
        query += " AND District = ?"
        params.append(district)

    query += " ORDER BY modal_price DESC LIMIT 50"

    records = conn.execute(query, params).fetchall()
    stats = conn.execute("""
    SELECT
        COUNT(*) AS total_records,
        COUNT(DISTINCT District) AS total_districts,
        COUNT(DISTINCT Commodity) AS total_commodities,
        COUNT(DISTINCT Market) AS total_markets
    FROM market_prices
""").fetchone()
    chart_data = [
    dict(row) for row in conn.execute("""
        SELECT Commodity, AVG(modal_price) AS avg_price
        FROM market_prices
        GROUP BY Commodity
        ORDER BY avg_price DESC
        LIMIT 10
    """).fetchall()
]
    arecanut_data = [
    dict(row) for row in conn.execute("""
        SELECT Market, AVG(modal_price) AS avg_price
        FROM market_prices
        WHERE Commodity LIKE '%Arecanut%'
        GROUP BY Market
        ORDER BY avg_price DESC
    """).fetchall()
]
    district_data = [
    dict(row) for row in conn.execute("""
        SELECT District, AVG(modal_price) AS avg_price
        FROM market_prices
        WHERE Commodity LIKE '%Arecanut%'
        GROUP BY District
        ORDER BY avg_price DESC
    """).fetchall()
]
    
    conn.close()

    return render_template(
        "markets.html",
        records=records,
        search=search,
        district=district,
        districts=districts,
        stats=stats,
        chart_data=chart_data,
        arecanut_data=arecanut_data,
        district_data=district_data
    )

@app.route("/download")
@app.route("/download")
def download():
    commodity = request.args.get("commodity", "").strip()
    district = request.args.get("district", "").strip()
    print("DOWNLOAD COMMODITY:", commodity)
    print("DOWNLOAD DISTRICT:", district)

    conn = get_db_connection()

    query = """
        SELECT District, Market, Commodity,
               min_price, max_price, modal_price
        FROM market_prices
        WHERE 1=1
    """
    params = []

    if commodity:
        query += " AND Commodity LIKE ?"
        params.append(f"%{commodity}%")

    if district:
        query += " AND District = ?"
        params.append(district)
        print("FILTERED SQL:", query)
        print("FILTER PARAMETERS:", params)

    query += " ORDER BY modal_price DESC"

    records = conn.execute(query, params).fetchall()
    print("DOWNLOADED RECORD COUNT:", len(records))
    conn.close()

    import csv
    import io

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "District", "Market", "Commodity",
        "Minimum Price", "Maximum Price", "Modal Price"
    ])

    for row in records:
        writer.writerow(list(row))

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = (
        "attachment; filename=market_data.csv"
    )
    response.headers["Content-Type"] = "text/csv"

    return response
@app.route("/about")
def about():
    return render_template("about.html")    
if __name__ == "__main__":
    app.run(debug=True)
