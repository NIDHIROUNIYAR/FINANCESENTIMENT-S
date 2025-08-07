import pandas as pd

def count_price_above_emas(price, ema_list):
    return sum(price > ema for ema in ema_list)

def calculate_ema_score(price, ema_list):
    count = count_price_above_emas(price, ema_list)
    return round(count / 3, 2)


def process_stock_csv(filepath, symbol, sector):
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['t'], unit='s')
    df.sort_values('date', inplace=True)

    # Daily EMAs
    df['ema5_1d'] = df['c'].ewm(span=5).mean()
    df['ema10_1d'] = df['c'].ewm(span=10).mean()
    df['ema20_1d'] = df['c'].ewm(span=20).mean()
    latest_day = df.iloc[-1]
    price_1d = latest_day['c']

    # Weekly
    df_weekly = df.set_index('date').resample('W-FRI').agg({'c': 'last'})
    df_weekly['ema5_1w'] = df_weekly['c'].ewm(span=5).mean()
    df_weekly['ema10_1w'] = df_weekly['c'].ewm(span=10).mean()
    df_weekly['ema20_1w'] = df_weekly['c'].ewm(span=20).mean()
    latest_week = df_weekly.iloc[-1]
    price_1w = latest_week['c']

    # EMA scores
    ema_score_1d = calculate_ema_score(price_1d, [
    latest_day['ema5_1d'],
    latest_day['ema10_1d'],
    latest_day['ema20_1d']
    ])

    ema_score_1w = calculate_ema_score(price_1w, [
    latest_week['ema5_1w'],
    latest_week['ema10_1w'],
    latest_week['ema20_1w']
    ])


    ema_score_avg = round(ema_score_1w * 0.6 + ema_score_1d * 0.4, 2)


    # Logic
    htf_bullish = price_1w > latest_week['ema5_1w'] > latest_week['ema10_1w'] > latest_week['ema20_1w']
    ltf_bullish = price_1d > latest_day['ema5_1d'] > latest_day['ema10_1d'] > latest_day['ema20_1d']
    score = 0
    if htf_bullish and ltf_bullish:
        score = 100
    elif htf_bullish or ltf_bullish:
        score = int(60 * htf_bullish + 40 * ltf_bullish)
    trend = "Bullish" if score >= 50 else "Bearish"

    return {
        "symbol": symbol,
        "sector": sector,
        "price_1d": round(price_1d, 2),
        "price_1w": round(price_1w, 2),
        "score": score,
        "trend": trend,
        "ema_score_1d": ema_score_1d,
        "ema_score_1w": ema_score_1w,
        "ema_score_avg": ema_score_avg
    }