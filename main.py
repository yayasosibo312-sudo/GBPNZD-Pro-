# main.py - TRUE SIDE BY SIDE ON MOBILE
import streamlit as st
import requests
from datetime import datetime
import pytz

st.set_page_config(page_title="GBPNZD Pro Tracker", layout="wide", page_icon="🧭")

st.markdown("""
<style>
.stApp { background: #07160d; }
.block-container { padding: 8px !important; max-width: 100% !important; }

/* FORCE 2 COLUMNS ON MOBILE */
div[data-testid="stHorizontalBlock"] {
  flex-direction: row !important;
  flex-wrap: nowrap !important;
  gap: 8px !important;
}
div[data-testid="column"] {
  width: 50% !important;
  flex: 1 1 50% !important;
  min-width: 0 !important;
}

.card {
  background: linear-gradient(180deg, #14301f 0%, #0c2013 100%);
  border: 1.5px solid #2f6a42;
  border-radius: 14px;
  padding: 10px;
  box-shadow: 0 0 18px #00ff7760;
}
.buy { background:#c0392b; color:white; text-align:center; padding:8px; border-radius:8px; font-weight:900; font-size:14px; }
.title { color:#f0d27a; font-weight:800; font-size:11px; line-height:1.2; }
.small { color:#8ec49a; font-size:10px; }
.prob { height:5px; background:#1a3d27; border-radius:10px; }
.prob > div { height:5px; background:#f0d27a; }
.locked { background:#1d4a2b; color:#7eff9e; text-align:center; padding:6px; border-radius:6px; font-weight:800; font-size:12px; margin-top:8px; }
</style>
""", unsafe_allow_html=True)

def get_price():
    try:
        r=requests.get("https://api.exchangerate.host/convert?from=GBP&to=NZD",timeout=8).json()
        return float(r.get('result') or r['info']['rate'])
    except:
        return 2.39390

price=get_price()
now=datetime.now(pytz.timezone('Africa/Johannesburg'))

st.markdown(f"<h3 style='text-align:center;color:#f0d27a;margin:0;'>🧭 GBPNZD Pro Tracker</h3><p style='text-align:center;color:#8ec49a;font-size:10px;'>{price:.5f} | {now.strftime('%H:%M SAST')}</p>", unsafe_allow_html=True)

tp1, tp2, tp3, sl = price+0.0030, price+0.0070, price+0.0150, price-0.0065

c1, c2 = st.columns(2, gap="small")

with c1:
    st.markdown(f"""<div class="card"><div class="title">LONDON 07:30<br>SET A</div><div class="small">GBP→NZD • 75%</div><div class="prob"><div style="width:75%"></div></div><div class="buy" style="margin-top:8px;">Buy</div><div class="small" style="margin-top:6px;">Open: <b style="color:white;">{price:.4f}</b></div></div>""", unsafe_allow_html=True)
    a1=st.checkbox(f"TP1 {tp1:.4f}", key="a1")
    a2=st.checkbox(f"TP2 {tp2:.4f}", key="a2")
    a3=st.checkbox(f"TP3 {tp3:.4f}", key="a3")
    p=(12 if a1 else 0)+(29 if a2 else 0)+(63 if a3 else 0)
    if a1 and a2: p=63
    if a1 and a2 and a3: p=105
    st.markdown(f'<div class="locked">${p} locked</div>', unsafe_allow_html=True)

with c2:
    st.markdown(f"""<div class="card"><div class="title">NY 14:00<br>SET B</div><div class="small">GBP→NZD • 75%</div><div class="prob"><div style="width:75%"></div></div><div class="buy" style="margin-top:8px;">Buy</div><div class="small" style="margin-top:6px;">Open: <b style="color:white;">{price:.4f}</b></div></div>""", unsafe_allow_html=True)
    b1=st.checkbox(f"TP1 {tp1:.4f}", key="b1")
    b2=st.checkbox(f"TP2 {tp2:.4f}", key="b2")
    b3=st.checkbox(f"TP3 {tp3:.4f}", key="b3")
    p2=(12 if b1 else 0)+(29 if b2 else 0)+(63 if b3 else 0)
    if b1 and b2: p2=63
    if b1 and b2 and b3: p2=105
    st.markdown(f'<div class="locked">${p2} locked</div>', unsafe_allow_html=True)

st.markdown("""
<div style="background:#0e2616;border:1px solid #2f6a42;border-radius:12px;padding:10px;margin-top:12px;display:flex;gap:6px;">
  <div style="flex:1;text-align:center;"><div class="small">Trades</div><div style="color:#f0d27a;font-weight:800;">24</div></div>
  <div style="flex:1;text-align:center;"><div class="small">Win</div><div style="color:#4ade80;font-weight:800;">82%</div></div>
  <div style="flex:1;text-align:center;"><div class="small">Profit</div><div style="color:#f0d27a;font-weight:800;">$0</div></div>
</div>
""", unsafe_allow_html=True)
