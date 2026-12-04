
import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="Krishi Insights",
    page_icon="🌾",
    layout="wide"
)

# Title
st.title("🌾 Krishi Insights")
st.markdown(
    "### Karnataka Farmer Market Intelligence Platform"
)
st.caption("Agricultural market price analysis | Karnataka")

# Load database
@st.cache_data
def load_data():
    connection = sqlite3.connect(
        "database/krishi_insights.db"
    )
    data = pd.read_sql_query(
        "SELECT * FROM market_prices",
        connection
    )
    connection.close()
    return data

df = load_data()

# Sidebar
st.sidebar.title("Dashboard Filters")

districts = ["All"] + sorted(df["District"].dropna().unique())
commodities = ["All"] + sorted(df["Commodity"].dropna().unique())

selected_district = st.sidebar.selectbox(
    "Select District", districts
)

selected_commodity = st.sidebar.selectbox(
    "Select Commodity", commodities
)

filtered_df = df.copy()

if selected_district != "All":
    filtered_df = filtered_df[
        filtered_df["District"] == selected_district
    ]

if selected_commodity != "All":
    filtered_df = filtered_df[
        filtered_df["Commodity"] == selected_commodity
    ]

# KPI Cards
st.subheader("Market Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Market Records",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Districts",
    filtered_df["District"].nunique()
)

col3.metric(
    "Commodities",
    filtered_df["Commodity"].nunique()
)

col4.metric(
    "Markets",
    filtered_df["Market"].nunique()
)

st.divider()

# Commodity analysis
st.subheader("Commodity Price Analysis")

commodity_analysis = (
    filtered_df.groupby("Commodity")["modal_price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

if not commodity_analysis.empty:
    st.bar_chart(commodity_analysis)
else:
    st.info("No commodity data available.")

# Arecanut comparison
st.subheader("Arecanut Market Comparison")

arecanut_df = filtered_df[
    filtered_df["Commodity"].str.contains(
        "Arecanut", case=False, na=False
    )
]

if not arecanut_df.empty:
    market_analysis = (
        arecanut_df.groupby("Market")["modal_price"]
        .mean()
        .sort_values(ascending=False)
    )

    st.bar_chart(market_analysis)
else:
    st.info("No arecanut records found for the selected filters.")

# Market data table
st.subheader("Detailed Market Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Download button
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Market Data CSV",
    data=csv_data,
    file_name="krishi_insights_market_data.csv",
    mime="text/csv"
)

st.caption(
    "Source: data.gov.in | Dataset snapshot: 2 December 2026"
)
