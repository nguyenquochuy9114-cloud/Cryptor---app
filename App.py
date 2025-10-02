import streamlit as st
import requests
import pandas as pd
import altair as alt

st.title("Crypto Price Tracker 🚀")

# Chọn coin
coins = ["bitcoin", "ethereum", "dogecoin", "solana", "cardano"]
coin = st.selectbox("Chọn đồng coin:", coins)

# Lấy dữ liệu từ CoinGecko
url = f"https://api.coingecko.com/api/v3/coins/{coin}/market_chart"
params = {"vs_currency": "usd", "days": 7}  # 7 ngày gần nhất
response = requests.get(url, params=params).json()

prices = response["prices"]
df = pd.DataFrame(prices, columns=["time", "price"])
df["time"] = pd.to_datetime(df["time"], unit="ms")

# Hiển thị biểu đồ
chart = alt.Chart(df).mark_line().encode(
    x="time:T",
    y="price:Q"
).properties(
    title=f"Biểu đồ giá {coin.capitalize()} (7 ngày)"
)

st.altair_chart(chart, use_container_width=True)

# Hiển thị giá hiện tại
current_price = df["price"].iloc[-1]
st.metric(label=f"Giá {coin.capitalize()} hiện tại", value=f"${current_price:,.2f}")
