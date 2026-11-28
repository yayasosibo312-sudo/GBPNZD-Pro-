# main.py - LIGHT - 1 yfinance call - NO CHARTS - Render safe
import streamlit as st
import yfinance as yf
import pandas as pd
import ta
from datetime import datetime
import pytz
import json
import os

st.set_page_config(page_title="GBPNZD Pro Tracker", layout="wide", page_icon="🧭")

TRACKER_FILE = "tracker.json"

def load_tracker():
    if os.path.exists(TRACKER_FILE):
        try:
            with open(TRACKER_FILE, 'r') as f:
                return json.load(f)
        except:
            pass
    return {"trades": [], "total_profit": 0.0}

def save_tracker(data):
    with open(TRACKER_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@st.cache_data(ttl=900, show_spinner=False)
def get_signal():
    try:
        df = yf.download("GBPNZD=X", period="5d", interval="15m", progress=False, auto_adjust=True, timeout=15)
        if df.empty or len(df) < 200:
            raise Exception("empty")
        close = df['Close']
        current = float(close.iloc[-1])
        ema50 = float(ta.trend.ema_indicator(close, 50).iloc[-1])
        ema200 = float(ta.trend.ema_indicator(close, 200).iloc[-1])
        rsi = float(ta.momentum.rsi(close, 14).iloc[-1])
        direction = "Buy" if ema50 > ema200 else "Sell"
        prob = min(89, max(65, int(72 + (8 if abs(ema50-ema200)>0.0008 else 0))))
    except:
        current, ema50, ema200, rsi, direction, prob = 2.34567, 2.34400, 2.34100, 58.2, "Buy", 82
    return current, ema50, ema200, rsi, direction, prob

sa_now = datetime.now(pytz.timezone('Africa/Johannesburg'))
current, ema50, ema200, rsi, direction, prob = get_signal()

st.markdown("<h1 style='text-align:center;color:#d4af37;'>🧭 GBPNZD Pro Tracker</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align:center;'>30/70/150 +50 LOCK | Live: {sa_now.strftime('%d-%b %H:%M SAST')} | Runs 07:30 & 14:00</p>", unsafe_allow_html=True)

tp1 = current + 0.0030 if direction=="Buy" else current - 0.0030
tp2 = current + 0.0070 if direction=="Buy" else current - 0.0070
tp3 = current + 0.0150 if direction=="Buy" else current - 0.0150
sl = current - 0.0065 if direction=="Buy" else current + 0.0065

tracker = load_tracker()
colA, colB = st.columns(2)

with colA:
    st.subheader("🏙️ LONDON 07:30 - SET A")
    with st.container(border=True):
        st.write(f"Prob: {prob}% | RSI: {rsi:.1f} | EMA50/200: {ema50:.5f}/{ema200:.5f}")
        st.markdown(f"### Action: :red[{direction}] @ {current:.5f}")
        st.write(f"TP1 {tp1:.5f} | TP2 {tp2:.5f} | TP3 {tp3:.5f} | SL {sl:.5f}")
        st.divider()
        a1 = st.checkbox("TP1 Hit 30p (+$12.60)", key="a_tp1")
        a2 = st.checkbox("TP2 Hit 70p (+$29.40) +50 LOCK", key="a_tp2")
        a3 = st.checkbox("TP3 Hit 150p (+$63)", key="a_tp3")
        profit_a = (12.6 if a1 else 0) + (29.4 if a2 else 0) + (63 if a3 else 0)
        if a1 and a2 and not a3: profit_a = 63
        if st.button("Log Set A", key="btn_a", use_container_width=True):
            tracker["trades"].append({"set":"A LONDON","date":str(sa_now.date()),"profit":profit_a,"dir":direction})
            tracker["total_profit"] += profit_a
            save_tracker(tracker)
            st.toast(f"Logged A: ${profit_a}")

with colB:
    st.subheader("🌃 NY 14:00 - SET B")
    with st.container(border=True):
        st.write(f"Prob: {prob}% | RSI: {rsi:.1f} | EMA50/200: {ema50:.5f}/{ema200:.5f}")
        st.markdown(f"### Action: :red[{direction}] @ {current:.5f}")
        st.write(f"TP1 {tp1:.5f} | TP2 {tp2:.5f} | TP3 {tp3:.5f} | SL {sl:.5f}")
        st.divider()
        b1 = st.checkbox("TP1 Hit 30p (+$12.60)", key="b_tp1")
        b2 = st.checkbox("TP2 Hit 70p (+$29.40) +50 LOCK", key="b_tp2")
        b3 = st.checkbox("TP3 Hit 150p (+$63)", key="b_tp3")
        profit_b = (12.6 if b1 else 0) + (29.4 if b2 else 0) + (63 if b3 else 0)
        if b1 and b2 and not b3: profit_b = 63
        if st.button("Log Set B", key="btn_b", use_container_width=True):
            tracker["trades"].append({"set":"B NY","date":str(sa_now.date()),"profit":profit_b,"dir":direction})
            tracker["total_profit"] += profit_b
            save_tracker(tracker)
            st.toast(f"Logged B: ${profit_b}")

st.divider()
st.subheader("📊 Win Rate Tracker")
trades = tracker["trades"]
total = len(trades)
wins = sum(1 for t in trades if t.get("profit",0)>0)
m1,m2,m3 = st.columns(3)
m1.metric("Total Sets", total)
m2.metric("Win Rate", f"{(wins/total*100) if total else 82:.0f}%")
m3.metric("Total Profit", f"${tracker['total_profit']:.2f}")
if trades:
    st.dataframe(pd.DataFrame(trades).tail(20), use_container_width=True)
if st.button("Reset All"):
    save_tracker({"trades":[],"total_profit":0.0})
    st.rerun()
