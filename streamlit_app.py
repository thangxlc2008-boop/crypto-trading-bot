
import streamlit as st
import random
import pandas as pd

st.set_page_config(page_title="Crypto Trading Bot", layout="wide")

st.title("🤖 CRYPTO TRADING BOT")
st.caption("Chế độ mô phỏng - Không giao dịch tiền thật")

if "prices" not in st.session_state:
    st.session_state.prices = [100 + random.uniform(-2, 2)]
    for _ in range(59):
        st.session_state.prices.append(
            max(1, st.session_state.prices[-1] + random.uniform(-2, 2))
        )
    st.session_state.cash = 10000.0
    st.session_state.coins = 0.0
    st.session_state.trades = []

prices = st.session_state.prices
price = prices[-1]

df = pd.DataFrame({"Giá": prices})

st.subheader("📊 Thị trường mô phỏng")
st.metric("Giá BTC giả lập", f"${price:.2f}")

st.line_chart(df)

sma_short = sum(prices[-10:]) / min(10, len(prices))
sma_long = sum(prices[-30:]) / min(30, len(prices))

st.subheader("🧠 Phân tích chiến lược")

if sma_short > sma_long:
    signal = "TÍN HIỆU MUA (MÔ PHỎNG)"
    st.success(signal)
else:
    signal = "TÍN HIỆU BÁN (MÔ PHỎNG)"
    st.warning(signal)

st.write(f"SMA 10: ${sma_short:.2f}")
st.write(f"SMA 30: ${sma_long:.2f}")

st.subheader("💰 Tài khoản tiền ảo")

col1, col2 = st.columns(2)
col1.metric("Số dư USD ảo", f"${st.session_state.cash:.2f}")
col2.metric("BTC ảo", f"{st.session_state.coins:.6f}")

quantity = st.number_input(
    "Số BTC muốn giao dịch",
    min_value=0.0001,
    value=0.01,
    step=0.001,
    format="%.6f"
)

c1, c2 = st.columns(2)

with c1:
    if st.button("🟢 MUA BTC"):
        cost = quantity * price
        if cost <= st.session_state.cash:
            st.session_state.cash -= cost
            st.session_state.coins += quantity
            st.session_state.trades.append(
                f"MUA {quantity} BTC tại ${price:.2f}"
            )
            st.rerun()
        else:
            st.error("Không đủ USD ảo!")

with c2:
    if st.button("🔴 BÁN BTC"):
        if quantity <= st.session_state.coins:
            st.session_state.cash += quantity * price
            st.session_state.coins -= quantity
            st.session_state.trades.append(
                f"BÁN {quantity} BTC tại ${price:.2f}"
            )
            st.rerun()
        else:
            st.error("Không đủ BTC ảo!")

if st.button("🔄 Tạo nến giá mới"):
    new_price = max(1, prices[-1] + random.uniform(-3, 3))
    st.session_state.prices.append(new_price)
    st.rerun()

st.subheader("📜 Lịch sử giao dịch")

for trade in reversed(st.session_state.trades):
    st.write("• " + trade)

st.caption("Đây là môi trường học tập bằng dữ liệu giả lập.")


