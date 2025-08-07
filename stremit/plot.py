import pandas as pd
import plotly.graph_objects as go
import streamlit as st

def plot_stock_with_ema(csv_file, title="Stock Chart"):
    df = pd.read_csv(csv_file)
    df['date'] = pd.to_datetime(df['t'], unit='s')
    df.sort_values('date', inplace=True)

    # Calculate EMAs
    df['ema5'] = df['c'].ewm(span=5).mean()
    df['ema10'] = df['c'].ewm(span=10).mean()
    df['ema20'] = df['c'].ewm(span=20).mean()

    fig = go.Figure()

    # Add candlestick
    fig.add_trace(go.Candlestick(
        x=df['date'],
        open=df['o'],
        high=df['h'],
        low=df['l'],
        close=df['c'],
        name="Candlestick"
    ))

    # Add EMA lines
    fig.add_trace(go.Scatter(x=df['date'], y=df['ema5'], line=dict(color='orange'), name="EMA 5"))
    fig.add_trace(go.Scatter(x=df['date'], y=df['ema10'], line=dict(color='blue'), name="EMA 10"))
    fig.add_trace(go.Scatter(x=df['date'], y=df['ema20'], line=dict(color='green'), name="EMA 20"))

    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title="Price",
        xaxis_rangeslider_visible=False,
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)