
# Krishi Insights – Karnataka Farmer Market Intelligence

## Project Overview
Krishi Insights is a data analytics and web application project designed to help users explore and compare agricultural market prices across Karnataka.

It presents market information through interactive dashboards, visualizations and a web application.

## Project Objectives
- Analyze agricultural commodity market prices.
- Compare prices across Karnataka districts and markets.
- Identify commodities with higher reported modal prices.
- Provide interactive data visualizations.
- Make agricultural market information easier to explore.

## Technologies Used
- Python
- Pandas
- SQL and SQLite
- Flask
- Streamlit
- HTML and CSS
- Power BI
- Tableau
- Matplotlib
- Chart.js

## Project Features
1. Karnataka agricultural market data analysis.
2. Commodity search and district filtering.
3. Market comparison charts.
4. District-wise arecanut comparison.
5. Top 10 commodity analysis.
6. Interactive dashboards.
7. CSV data download.
8. Flask-based web application.

## Dataset Information
Source: Government of India – data.gov.in

Dataset: Variety-wise Daily Market Prices Data (Commodity)

Current Karnataka dataset:
- 375 market records
- 22 districts
- 88 commodities
- 45 markets

The current dataset represents a single-day snapshot dated 2 December 2026. It supports comparative analysis, not historical price trends or price prediction.

## Project Structure
- data/ – Raw and processed datasets
- etl/ – Data cleaning and processing scripts
- database/ – SQLite database
- sql/ – SQL queries
- webapp/ – Flask application
- powerbi/ – Power BI dashboard
- tableau/ – Tableau workbook
- reports/ – Generated charts
- dashboard.py – Streamlit dashboard
- app.py – Flask application

## How to Run

Install dependencies:

    py -3.14 -m pip install pandas matplotlib streamlit flask

Run Streamlit dashboard:

    py -3.14 -m streamlit run dashboard.py

Run Flask web application:

    py -3.14 app.py

Open in browser:

    http://127.0.0.1:5000

## Future Improvements
- Collect historical market price datasets.
- Add price trend analysis.
- Integrate rainfall and crop production data.
- Expand agricultural insights across Karnataka.
- Improve mobile responsiveness.

## Author
Roshan

BCA Graduate | Data Analytics Project
## 📸 Project Screenshots

### Krishi Insights Web Application
![Krishi Insights Home](screenshots/krishi_insights_home.png)

### Tableau Dashboard
![Tableau Commodity Analysis](screenshots/commodity_analysis.png)

### Power BI Dashboards

#### Market Overview
![Power BI Market Overview](screenshots/powerbi_market_overview.png)

#### Commodity Analysis
![Power BI Commodity Analysis](screenshots/powerbi_commodity_analysis.png)

#### Market Comparison
![Power BI Market Comparison](screenshots/powerbi_market_comparison.png)