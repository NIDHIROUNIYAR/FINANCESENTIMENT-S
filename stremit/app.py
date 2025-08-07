import os
import streamlit as st
import pandas as pd
from sentiment import process_stock_csv
from plot import plot_stock_with_ema


# Set the folder where all sector folders are stored
SECTOR_DATA_FOLDER = "datasets/"

st.set_page_config(page_title="NEPSE Institutional Sentiment", layout="wide")
st.title("📈 NEPSE Institutional Sentiment Dashboard")

# Get list of sectors
sectors = [f for f in os.listdir(SECTOR_DATA_FOLDER) if os.path.isdir(os.path.join(SECTOR_DATA_FOLDER, f))]

# Sidebar
st.sidebar.header("Filter Stocks")
selected_sector = st.sidebar.selectbox("Select Sector", sectors)

if os.path.exists("sentiment_results.csv"):
    st.subheader("📋 Sector Overview: Sentiment Scores")
    df_results = pd.read_csv("sentiment_results.csv")
    st.dataframe(df_results.sort_values(by="score", ascending=False), use_container_width=True)


# List company files inside selected sector
sector_path = os.path.join(SECTOR_DATA_FOLDER, selected_sector)
csv_files = [f for f in os.listdir(sector_path) if f.endswith(".csv") and not f.lower().startswith("index")]
company_names = [os.path.splitext(f)[0] for f in csv_files]
selected_company = st.sidebar.selectbox("Select Company", company_names)

# File path
csv_path = os.path.join(sector_path, f"{selected_company}.csv")

# Process sentiment
with st.spinner("Analyzing sentiment..."):
    result = process_stock_csv(csv_path, symbol=selected_company, sector=selected_sector)

# Show sentiment metrics
col1, col2 = st.columns(2)
with col1:
    st.metric(label="📊 Sentiment Score", value=f"{result['score']}%", delta=result['trend'])
with col2:
    st.metric(label="💵 Price (1D / 1W)", value=f"{result['price_1d']} / {result['price_1w']}")

# Chart
st.subheader(f"Price Chart with EMAs for {selected_company}")
plot_stock_with_ema(csv_path, title=f"{selected_company} Candlestick + EMA")