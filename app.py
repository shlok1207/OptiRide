import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import math
import random
import time
import heapq
from datetime import datetime
import pandas as pd
import numpy as np

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="RideMatrix · Dispatch OS",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  GLOBAL CSS  — dark luxury + glassmorphism
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; }

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background: #080b12 !important;
    color: #e8eaf0 !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 2rem 3rem !important; max-width: 1400px; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1120 0%, #080b12 100%) !important;
    border-right: 1px solid rgba(99,179,237,0.12);
}
[data-testid="stSidebar"] * { color: #c8cfe0 !important; }
[data-testid="stSidebarContent"] { padding: 1.5rem 1.2rem; }

/* ── Sidebar nav pills ── */
.nav-pill {
    display: flex; align-items: center; gap: 10px;
    padding: 10px 14px; border-radius: 10px;
    cursor: pointer; transition: all .25s ease;
    font-size: .9rem; font-weight: 600; letter-spacing: .02em;
    margin-bottom: 4px; color: #8892a4;
    border: 1px solid transparent;
}
.nav-pill:hover, .nav-pill.active {
    background: rgba(99,179,237,.1);
    border-color: rgba(99,179,237,.25);
    color: #63b3ed !important;
}
.nav-pill .icon { font-size: 1.1rem; width: 22px; text-align: center; }

/* ── Hero ── */
.hero {
    position: relative; overflow: hidden;
    background: linear-gradient(135deg, #0f172a 0%, #0d1b33 50%, #0f172a 100%);
    border: 1px solid rgba(99,179,237,.18);
    border-radius: 20px; padding: 3rem 3.5rem;
    margin: 1.5rem 0 2rem; text-align: center;
}
.hero::before {
    content: ''; position: absolute; inset: 0;
    background: radial-gradient(ellipse 80% 60% at 50% 0%, rgba(56,139,253,.15) 0%, transparent 70%);
    pointer-events: none;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: .75rem; letter-spacing: .18em;
    color: #63b3ed; text-transform: uppercase;
    margin-bottom: .8rem;
}
.hero h1 {
    font-size: clamp(2rem, 4vw, 3.4rem);
    font-weight: 800; line-height: 1.1;
    background: linear-gradient(135deg, #e8eaf0 30%, #63b3ed 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: .9rem;
}
.hero-sub {
    font-size: 1rem; color: #8892a4; max-width: 520px;
    margin: 0 auto 1.8rem; line-height: 1.6;
}
.pulse-dot {
    display: inline-block; width: 8px; height: 8px;
    background: #38ef7d; border-radius: 50%; margin-right: 6px;
    animation: pulse 1.6s ease-in-out infinite;
}
@keyframes pulse {
    0%,100% { box-shadow: 0 0 0 0 rgba(56,239,125,.5); }
    50%      { box-shadow: 0 0 0 8px rgba(56,239,125,0); }
}

/* ── KPI cards ── */
.kpi-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 1rem; margin-bottom: 2rem; }
.kpi-card {
    background: rgba(255,255,255,.03);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 16px; padding: 1.4rem 1.6rem;
    position: relative; overflow: hidden;
    transition: transform .25s, border-color .25s;
}
.kpi-card:hover { transform: translateY(-3px); border-color: rgba(99,179,237,.3); }
.kpi-card::after {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: var(--accent); border-radius: 16px 16px 0 0;
}
.kpi-label { font-family: 'DM Mono', monospace; font-size: .7rem; letter-spacing: .12em;
    text-transform: uppercase; color: #6b7280; margin-bottom: .5rem; }
.kpi-value { font-size: 2rem; font-weight: 800; color: #e8eaf0; line-height: 1; }
.kpi-sub { font-size: .78rem; color: #38ef7d; margin-top: .35rem; }

/* ── Glass panel ── */
.glass {
    background: rgba(255,255,255,.035);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 18px; padding: 1.6rem 2rem;
    margin-bottom: 1.5rem;
    backdrop-filter: blur(12px);
}
.glass h3 {
    font-size: 1rem; font-weight: 700;
    color: #cbd5e0; margin-bottom: 1.2rem;
    text-transform: uppercase; letter-spacing: .08em;
}

/* ── Ride card ── */
.ride-card {
    background: rgba(255,255,255,.03);
    border: 1px solid rgba(255,255,255,.07);
    border-radius: 14px; padding: 1.1rem 1.4rem;
    margin-bottom: .8rem; display: flex; align-items: center;
    gap: 1rem; transition: all .2s;
    animation: slideIn .4s ease forwards;
}
.ride-card:hover { background: rgba(99,179,237,.07); border-color: rgba(99,179,237,.25); }
@keyframes slideIn {
    from { opacity:0; transform: translateX(-16px); }
    to   { opacity:1; transform: translateX(0); }
}
.ride-avatar {
    width: 42px; height: 42px; border-radius: 50%;
    background: linear-gradient(135deg, #1e3a5f, #2d6a9f);
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem; flex-shrink: 0;
    border: 1.5px solid rgba(99,179,237,.3);
}
.ride-info { flex: 1; }
.ride-title { font-weight: 700; font-size: .9rem; color: #e8eaf0; }
.ride-meta { font-family: 'DM Mono', monospace; font-size: .72rem; color: #6b7280; margin-top: 2px; }
.badge {
    padding: 3px 10px; border-radius: 999px; font-size: .7rem;
    font-weight: 600; font-family: 'DM Mono', monospace;
}
.badge-surge { background: rgba(239,68,68,.15); color: #f87171; border: 1px solid rgba(239,68,68,.2); }
.badge-ok    { background: rgba(56,239,125,.1);  color: #38ef7d; border: 1px solid rgba(56,239,125,.2); }

/* ── Tabs ── */
[data-testid="stTabs"] button {
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important; font-size: .85rem !important;
    color: #6b7280 !important; border: none !important;
    padding: .6rem 1.2rem !important;
}
[data-testid="stTabs"] button[aria-selected="true"] {
    color: #63b3ed !important;
    border-bottom: 2px solid #63b3ed !important;
    background: transparent !important;
}
[data-testid="stTabs"] { border-bottom: 1px solid rgba(255,255,255,.07) !important; }

/* ── Sliders & widgets ── */
[data-testid="stSlider"] > div > div { background: rgba(99,179,237,.2) !important; }
[data-testid="stSlider"] [role="slider"] { background: #63b3ed !important; }
[data-testid="stSelectbox"] select,
[data-testid="stNumberInput"] input { background: rgba(255,255,255,.04) !important; border: 1px solid rgba(255,255,255,.1) !important; }

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #1e4fad, #2d6af0) !important;
    color: #fff !important; border: none !important;
    border-radius: 10px !important; font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important; letter-spacing: .04em !important;
    padding: .55rem 1.5rem !important;
    transition: all .2s !important; box-shadow: 0 4px 20px rgba(45,106,240,.3) !important;
}
.stButton > button:hover { transform: translateY(-2px) !important; box-shadow: 0 8px 28px rgba(45,106,240,.45) !important; }

/* ── Metric overrides ── */
[data-testid="metric-container"] {
    background: rgba(255,255,255,.03) !important;
    border: 1px solid rgba(255,255,255,.08) !important;
    border-radius: 14px !important; padding: 1rem 1.2rem !important;
}
[data-testid="stMetricValue"] { color: #e8eaf0 !important; font-weight: 800 !important; }
[data-testid="stMetricDelta"] { color: #38ef7d !important; }

/* ── Progress bar ── */
[data-testid="stProgress"] > div { background: rgba(255,255,255,.06) !important; }
[data-testid="stProgress"] > div > div { background: linear-gradient(90deg,#2d6af0,#63b3ed) !important; }

/* ── Divider ── */
hr { border-color: rgba(255,255,255,.07) !important; }

/* ── Section label ── */
.section-label {
    font-family: 'DM Mono', monospace; font-size: .68rem;
    letter-spacing: .18em; text-transform: uppercase;
    color: #63b3ed; margin-bottom: .6rem;
}

/* ── Map tooltip ── */
.map-info {
    background: rgba(13,17,32,.9); border: 1px solid rgba(99,179,237,.2);
    border-radius: 10px; padding: .8rem 1rem;
    font-family: 'DM Mono', monospace; font-size: .75rem; color: #8892a4;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  CORE LOGIC (inline, no external file deps)
# ─────────────────────────────────────────────
class Driver:
    def __init__(self, driver_id, x, y):
        self.driver_id = driver_id
        self.location = (x, y)
        self.available = True
        self.rating = round(random.uniform(3.5, 5.0), 1)

class Rider:
    def __init__(self, rider_id, x, y):
        self.rider_id = rider_id
        self.location = (x, y)

def euclidean(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

def estimate_eta(dist, speed=30):
    return round((dist / speed) * 60, 2)

def surge_multiplier(dist):
    if dist < 2:   return 1.0
    elif dist < 5: return 1.3
    elif dist < 8: return 1.6
    else:          return 2.0

def calculate_price(base, dist, surge, rate=10):
    return (base + dist * rate) * surge

def find_nearest_driver(rider, drivers):
    heap = []
    for d in drivers:
        if d.available:
            dist = euclidean(rider.location, d.location)
            heapq.heappush(heap, (dist / d.rating, d.driver_id, d))
    if heap:
        best = heapq.heappop(heap)[2]
        best.available = False
        return best
    return None

def run_dispatch(drivers, riders, base_fare=50):
    results = []
    driver_pool = [Driver(d.driver_id, d.location[0], d.location[1]) for d in drivers]
    for d_orig, d_copy in zip(drivers, driver_pool):
        d_copy.rating = d_orig.rating
    for rider in riders:
        drv = find_nearest_driver(rider, driver_pool)
        if drv:
            dist = euclidean(rider.location, drv.location)
            surge = surge_multiplier(dist)
            eta   = estimate_eta(dist)
            price = calculate_price(base_fare, dist, surge)
            results.append({
                "rider":   rider.rider_id,
                "driver":  drv.driver_id,
                "rating":  drv.rating,
                "dist":    round(dist, 2),
                "eta":     eta,
                "surge":   surge,
                "price":   round(price, 2),
                "rider_loc":  rider.location,
                "driver_loc": drv.location,
            })
        else:
            results.append({"rider": rider.rider_id, "driver": None})
    return results

# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
def init_state():
    if "page" not in st.session_state:
        st.session_state.page = "Dashboard"
    if "theme" not in st.session_state:
        st.session_state.theme = "dark"
    if "history" not in st.session_state:
        st.session_state.history = []
    if "live_tick" not in st.session_state:
        st.session_state.live_tick = 0
    if "base_fare" not in st.session_state:
        st.session_state.base_fare = 50
    if "n_drivers" not in st.session_state:
        st.session_state.n_drivers = 5
    if "n_riders" not in st.session_state:
        st.session_state.n_riders = 4

init_state()

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;margin-bottom:2rem;'>
      <div style='font-size:2.2rem;'>⬡</div>
      <div style='font-size:1.1rem;font-weight:800;color:#e8eaf0;letter-spacing:.06em;'>RIDEMATRIX</div>
      <div style='font-family:"DM Mono",monospace;font-size:.65rem;color:#6b7280;letter-spacing:.14em;margin-top:2px;'>DISPATCH OS v2.4</div>
    </div>
    """, unsafe_allow_html=True)

    pages = [
        ("⬡", "Dashboard"),
        ("⊕", "Dispatch"),
        ("◎", "Live Map"),
        ("⊞", "Analytics"),
        ("◈", "Settings"),
    ]
    for icon, name in pages:
        active = "active" if st.session_state.page == name else ""
        if st.button(f"{icon}  {name}", key=f"nav_{name}", use_container_width=True):
            st.session_state.page = name
            st.rerun()

    st.markdown("---")
    st.markdown('<div class="section-label">Live Status</div>', unsafe_allow_html=True)

    now = datetime.now()
    st.markdown(f"""
    <div style='font-family:"DM Mono",monospace;font-size:.75rem;color:#6b7280;line-height:1.9;'>
      <span class="pulse-dot"></span>System Online<br>
      🕐 {now.strftime('%H:%M:%S')}<br>
      📡 Network: Optimal<br>
      🔋 Load: {random.randint(18,42)}%
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="section-label">Quick Config</div>', unsafe_allow_html=True)
    st.session_state.n_drivers = st.slider("Drivers", 2, 12, st.session_state.n_drivers)
    st.session_state.n_riders  = st.slider("Riders",  1, 10, st.session_state.n_riders)
    st.session_state.base_fare = st.slider("Base Fare (₹)", 20, 150, st.session_state.base_fare)

# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────
def gen_drivers(n):
    random.seed(42)
    return [Driver(f"D{i+1}", round(random.uniform(0,10),1), round(random.uniform(0,10),1)) for i in range(n)]

def gen_riders(n):
    random.seed(7)
    return [Rider(f"R{i+1}", round(random.uniform(0,10),1), round(random.uniform(0,10),1)) for i in range(n)]

PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Syne", color="#8892a4", size=11),
    margin=dict(l=10, r=10, t=30, b=10),
    xaxis=dict(gridcolor="rgba(255,255,255,.05)", zerolinecolor="rgba(255,255,255,.05)"),
    yaxis=dict(gridcolor="rgba(255,255,255,.05)", zerolinecolor="rgba(255,255,255,.05)"),
)

# ─────────────────────────────────────────────
#  PAGE: DASHBOARD
# ─────────────────────────────────────────────
if st.session_state.page == "Dashboard":

    st.markdown("""
    <div class="hero">
      <div class="hero-eyebrow">⬡ Intelligent Mobility Platform</div>
      <h1>RideMatrix<br>Dispatch OS</h1>
      <p class="hero-sub">Real-time driver-rider matching powered by priority queues, surge intelligence, and dynamic ETA prediction.</p>
      <div style="display:flex;gap:.8rem;justify-content:center;flex-wrap:wrap;">
        <span style="background:rgba(56,239,125,.1);border:1px solid rgba(56,239,125,.25);border-radius:999px;padding:6px 16px;font-size:.78rem;color:#38ef7d;font-weight:600;">
          <span class="pulse-dot"></span>All Systems Nominal
        </span>
        <span style="background:rgba(99,179,237,.1);border:1px solid rgba(99,179,237,.25);border-radius:999px;padding:6px 16px;font-size:.78rem;color:#63b3ed;font-weight:600;">
          ⚡ Surge Active in Zone 3
        </span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    drivers = gen_drivers(st.session_state.n_drivers)
    riders  = gen_riders(st.session_state.n_riders)
    results = run_dispatch(drivers, riders, st.session_state.base_fare)
    matched = [r for r in results if r.get("driver")]

    total_rev = sum(r["price"] for r in matched)
    avg_eta   = round(sum(r["eta"] for r in matched)/len(matched), 1) if matched else 0
    avg_surge = round(sum(r["surge"] for r in matched)/len(matched), 2) if matched else 1
    match_rt  = f"{len(matched)}/{len(riders)}"

    col1, col2, col3, col4 = st.columns(4)
    metrics = [
        (col1, "Total Revenue", f"₹{total_rev:.0f}", "+12.4% vs avg", "#2d6af0"),
        (col2, "Matched Rides", match_rt, "Real-time dispatch", "#38ef7d"),
        (col3, "Avg ETA", f"{avg_eta} min", "↓ 8% faster", "#f59e0b"),
        (col4, "Surge Multiplier", f"{avg_surge}×", "Zone-based pricing", "#f87171"),
    ]
    for col, label, val, sub, color in metrics:
        with col:
            st.markdown(f"""
            <div class="kpi-card" style="--accent:{color}">
              <div class="kpi-label">{label}</div>
              <div class="kpi-value">{val}</div>
              <div class="kpi-sub">{sub}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    left, right = st.columns([1.2, 1])

    with left:
        st.markdown('<div class="section-label">Active Dispatch Queue</div>', unsafe_allow_html=True)
        for i, r in enumerate(matched[:6]):
            surge_badge = f'<span class="badge badge-surge">⚡ {r["surge"]}×</span>' if r["surge"] > 1 else '<span class="badge badge-ok">● Standard</span>'
            st.markdown(f"""
            <div class="ride-card" style="animation-delay:{i*0.08}s">
              <div class="ride-avatar">🧑</div>
              <div class="ride-info">
                <div class="ride-title">{r["rider"]} → {r["driver"]}</div>
                <div class="ride-meta">📍 {r["dist"]} km · ⏱ {r["eta"]} min · ★ {r["rating"]}</div>
              </div>
              <div style="text-align:right">
                <div style="font-weight:800;font-size:1rem;color:#e8eaf0">₹{r["price"]:.0f}</div>
                {surge_badge}
              </div>
            </div>
            """, unsafe_allow_html=True)

    with right:
        st.markdown('<div class="section-label">Price Distribution</div>', unsafe_allow_html=True)
        prices = [r["price"] for r in matched]
        rider_ids = [r["rider"] for r in matched]
        colors_map = {1.0: "#38ef7d", 1.3: "#f59e0b", 1.6: "#f97316", 2.0: "#f87171"}
        bar_colors = [colors_map.get(r["surge"], "#63b3ed") for r in matched]

        fig = go.Figure(go.Bar(
            x=rider_ids, y=prices,
            marker=dict(color=bar_colors, line=dict(width=0)),
            hovertemplate="<b>%{x}</b><br>₹%{y:.2f}<extra></extra>",
        ))
        fig.update_layout(**PLOTLY_LAYOUT, height=260,
            showlegend=False,
            bargap=0.35,
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        st.markdown('<div class="section-label" style="margin-top:.5rem">Surge Legend</div>', unsafe_allow_html=True)
        st.markdown("""
        <div style="display:flex;gap:.6rem;flex-wrap:wrap;font-family:'DM Mono',monospace;font-size:.7rem;">
          <span style="color:#38ef7d">■ 1.0× Standard</span>
          <span style="color:#f59e0b">■ 1.3× Moderate</span>
          <span style="color:#f97316">■ 1.6× High</span>
          <span style="color:#f87171">■ 2.0× Peak</span>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PAGE: DISPATCH
# ─────────────────────────────────────────────
elif st.session_state.page == "Dispatch":

    st.markdown('<div class="section-label">Manual Dispatch Console</div>', unsafe_allow_html=True)
    st.markdown("## Dispatch a Ride")

    tab1, tab2 = st.tabs(["⊕  New Ride", "⊞  Batch Dispatch"])

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="glass"><h3>🧑 Rider</h3>', unsafe_allow_html=True)
            rider_id = st.text_input("Rider ID", value="R_CUSTOM", key="rid")
            rx = st.number_input("X coordinate", 0.0, 10.0, 3.0, key="rx")
            ry = st.number_input("Y coordinate", 0.0, 10.0, 4.0, key="ry")
            st.markdown('</div>', unsafe_allow_html=True)

        with c2:
            st.markdown('<div class="glass"><h3>🚗 Driver Pool</h3>', unsafe_allow_html=True)
            n = st.session_state.n_drivers
            pool_info = "\n".join([f"D{i+1} · ({round(random.uniform(0,10),1)}, {round(random.uniform(0,10),1)})" for i in range(min(n,5))])
            st.code(pool_info, language=None)
            st.markdown('</div>', unsafe_allow_html=True)

        if st.button("⬡  Dispatch Ride", use_container_width=True):
            with st.spinner("Matching algorithm running…"):
                time.sleep(0.8)
            drivers = gen_drivers(st.session_state.n_drivers)
            rider   = Rider(rider_id, rx, ry)
            drv     = find_nearest_driver(rider, drivers)
            if drv:
                dist   = euclidean(rider.location, drv.location)
                surge  = surge_multiplier(dist)
                eta    = estimate_eta(dist)
                price  = calculate_price(st.session_state.base_fare, dist, surge)
                entry  = {"rider": rider_id, "driver": drv.driver_id, "rating": drv.rating,
                          "dist": round(dist,2), "eta": eta, "surge": surge, "price": round(price,2),
                          "ts": datetime.now().strftime("%H:%M:%S")}
                st.session_state.history.append(entry)

                st.success(f"✓ Matched {rider_id} with {drv.driver_id}")
                m1,m2,m3,m4 = st.columns(4)
                m1.metric("Driver", drv.driver_id)
                m2.metric("Distance", f"{dist:.2f} km")
                m3.metric("ETA", f"{eta} min")
                m4.metric("Price", f"₹{price:.2f}")

                st.progress(min(surge/2.0, 1.0), text=f"Surge: {surge}×")
            else:
                st.error("No drivers available.")

    with tab2:
        st.markdown("**Run full batch dispatch across all riders**")
        if st.button("▶  Run Batch Dispatch", use_container_width=True):
            drivers = gen_drivers(st.session_state.n_drivers)
            riders  = gen_riders(st.session_state.n_riders)
            bar = st.progress(0)
            results = []
            for i, rider in enumerate(riders):
                time.sleep(0.1)
                bar.progress((i+1)/len(riders), text=f"Dispatching {rider.rider_id}…")
                drv = find_nearest_driver(rider, drivers)
                if drv:
                    dist  = euclidean(rider.location, drv.location)
                    surge = surge_multiplier(dist)
                    eta   = estimate_eta(dist)
                    price = calculate_price(st.session_state.base_fare, dist, surge)
                    results.append({"Rider": rider.rider_id, "Driver": drv.driver_id,
                                    "Rating": drv.rating, "Dist (km)": round(dist,2),
                                    "ETA (min)": eta, "Surge": surge, "Price (₹)": round(price,2)})
                else:
                    results.append({"Rider": rider.rider_id, "Driver": "—", "Rating":"—",
                                    "Dist (km)":"—","ETA (min)":"—","Surge":"—","Price (₹)":"—"})

            st.success(f"✓ Batch complete — {len([r for r in results if r['Driver']!='—'])} matched")
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True, hide_index=True)

    if st.session_state.history:
        st.markdown("---")
        st.markdown("### 📜 Dispatch History")
        df_h = pd.DataFrame(st.session_state.history)
        st.dataframe(df_h, use_container_width=True, hide_index=True)

# ─────────────────────────────────────────────
#  PAGE: LIVE MAP
# ─────────────────────────────────────────────
elif st.session_state.page == "Live Map":

    st.markdown("## ◎  Live Dispatch Map")
    st.markdown('<div class="section-label">Positions refresh on each dispatch run</div>', unsafe_allow_html=True)

    drivers = gen_drivers(st.session_state.n_drivers)
    riders  = gen_riders(st.session_state.n_riders)
    results = run_dispatch(drivers, riders, st.session_state.base_fare)
    matched = [r for r in results if r.get("driver")]

    fig = go.Figure()

    # Grid lines for aesthetic
    for v in range(11):
        fig.add_shape(type="line", x0=v, y0=0, x1=v, y1=10,
                      line=dict(color="rgba(255,255,255,.04)", width=1))
        fig.add_shape(type="line", x0=0, y0=v, x1=10, y1=v,
                      line=dict(color="rgba(255,255,255,.04)", width=1))

    # Connection lines
    for r in matched:
        fig.add_trace(go.Scatter(
            x=[r["rider_loc"][0], r["driver_loc"][0]],
            y=[r["rider_loc"][1], r["driver_loc"][1]],
            mode="lines",
            line=dict(color=f"rgba(99,179,237,{0.35 if r['surge']==1 else 0.65})",
                      width=1.5, dash="dot"),
            showlegend=False, hoverinfo="skip",
        ))

    # Drivers
    drv_x = [d.location[0] for d in drivers]
    drv_y = [d.location[1] for d in drivers]
    drv_t = [f"<b>{d.driver_id}</b><br>★ {d.rating}<br>{'Available' if d.available else 'On Trip'}"
             for d in drivers]
    fig.add_trace(go.Scatter(
        x=drv_x, y=drv_y, mode="markers+text",
        text=[d.driver_id for d in drivers],
        textposition="top center",
        textfont=dict(size=9, color="#63b3ed"),
        marker=dict(symbol="diamond", size=14, color="#2d6af0",
                    line=dict(color="#63b3ed", width=1.5)),
        name="Drivers", hovertext=drv_t, hoverinfo="text",
    ))

    # Riders
    rdr_x = [r.location[0] for r in riders]
    rdr_y = [r.location[1] for r in riders]
    rdr_t = [f"<b>{r.rider_id}</b><br>({r.location[0]}, {r.location[1]})" for r in riders]
    fig.add_trace(go.Scatter(
        x=rdr_x, y=rdr_y, mode="markers+text",
        text=[r.rider_id for r in riders],
        textposition="top center",
        textfont=dict(size=9, color="#38ef7d"),
        marker=dict(symbol="circle", size=11, color="#38ef7d",
                    line=dict(color="#38ef7d", width=1.5),
                    opacity=0.85),
        name="Riders", hovertext=rdr_t, hoverinfo="text",
    ))

    fig.update_layout(
        **PLOTLY_LAYOUT,
        height=520,
        xaxis=dict(range=[-0.5,10.5], gridcolor="rgba(255,255,255,.03)", zeroline=False, showticklabels=False),
        yaxis=dict(range=[-0.5,10.5], gridcolor="rgba(255,255,255,.03)", zeroline=False, showticklabels=False),
        legend=dict(orientation="h", y=-0.02, x=0.5, xanchor="center",
                    bgcolor="rgba(0,0,0,0)", font=dict(color="#8892a4")),
        title=dict(text="<b>Dispatch Grid · Real-Time</b>", font=dict(size=13, color="#8892a4"), x=0.01),
    )

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="map-info">
          ◆ Blue diamonds = Drivers &nbsp;|&nbsp; ● Green circles = Riders<br>
          Dotted lines show matched pairs · Dashed = surge active
        </div>
        """, unsafe_allow_html=True)
    with col2:
        if st.button("↺  Regenerate Positions", use_container_width=True):
            random.seed(random.randint(0,999))
            st.rerun()

# ─────────────────────────────────────────────
#  PAGE: ANALYTICS
# ─────────────────────────────────────────────
elif st.session_state.page == "Analytics":

    st.markdown("## ⊞  Analytics & Insights")

    drivers = gen_drivers(st.session_state.n_drivers)
    riders  = gen_riders(st.session_state.n_riders)
    results = run_dispatch(drivers, riders, st.session_state.base_fare)
    matched = [r for r in results if r.get("driver")]

    tab1, tab2, tab3 = st.tabs(["📈  Revenue", "⏱  ETA Analysis", "⚡  Surge Heatmap"])

    with tab1:
        # Simulate time series
        np.random.seed(0)
        hours = list(range(24))
        rev_series = [round(abs(np.random.normal(800, 200) + 200*math.sin(h/4)), 2) for h in hours]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=hours, y=rev_series,
            mode="lines",
            line=dict(color="#2d6af0", width=2.5),
            fill="tozeroy",
            fillcolor="rgba(45,106,240,.08)",
            hovertemplate="Hour %{x}:00<br>₹%{y:,.0f}<extra></extra>",
            name="Revenue",
        ))
        fig.add_trace(go.Scatter(
            x=hours, y=[sum(rev_series)/24]*24,
            mode="lines",
            line=dict(color="#63b3ed", width=1, dash="dash"),
            name="Avg",
        ))
        fig.update_layout(**PLOTLY_LAYOUT, height=300,
            title=dict(text="Hourly Revenue Simulation", font=dict(size=12, color="#6b7280")),
            xaxis_title="Hour", yaxis_title="₹ Revenue",
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        # Current batch totals
        c1, c2, c3 = st.columns(3)
        c1.metric("Batch Revenue", f"₹{sum(r['price'] for r in matched):.2f}", f"+{len(matched)} rides")
        c2.metric("Max Fare",      f"₹{max(r['price'] for r in matched):.2f}" if matched else "—")
        c3.metric("Min Fare",      f"₹{min(r['price'] for r in matched):.2f}" if matched else "—")

    with tab2:
        dists = [r["dist"] for r in matched]
        etas  = [r["eta"]  for r in matched]
        rider_ids = [r["rider"] for r in matched]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=dists, y=etas,
            mode="markers+text",
            text=rider_ids,
            textposition="top center",
            textfont=dict(size=8, color="#8892a4"),
            marker=dict(
                size=[r["surge"]*10 for r in matched],
                color=[r["price"] for r in matched],
                colorscale=[[0,"#1e4fad"],[0.5,"#63b3ed"],[1,"#38ef7d"]],
                showscale=True,
                colorbar=dict(title="Price ₹", tickfont=dict(color="#6b7280")),
                line=dict(width=1, color="rgba(255,255,255,.15)"),
            ),
            hovertemplate="<b>%{text}</b><br>Dist: %{x} km<br>ETA: %{y} min<extra></extra>",
        ))
        # Trend line
        if len(dists) > 1:
            m, b = np.polyfit(dists, etas, 1)
            xs = np.linspace(min(dists), max(dists), 50)
            fig.add_trace(go.Scatter(x=xs.tolist(), y=(m*xs+b).tolist(),
                mode="lines", line=dict(color="rgba(99,179,237,.3)", dash="dash"), name="Trend"))

        fig.update_layout(**PLOTLY_LAYOUT, height=350,
            title=dict(text="Distance vs ETA  (bubble size = surge)", font=dict(size=12, color="#6b7280")),
            xaxis_title="Distance (km)", yaxis_title="ETA (min)",
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    with tab3:
        # Surge grid heatmap (10x10)
        grid = np.zeros((10,10))
        for r in matched:
            xi = min(int(r["rider_loc"][0]), 9)
            yi = min(int(r["rider_loc"][1]), 9)
            grid[yi][xi] = r["surge"]

        fig = px.imshow(
            grid,
            color_continuous_scale=[[0,"#0d1120"],[0.3,"#1e3a5f"],[0.6,"#2d6af0"],[0.85,"#f59e0b"],[1,"#f87171"]],
            zmin=0, zmax=2,
            labels=dict(color="Surge"),
            aspect="auto",
        )
        fig.update_layout(**PLOTLY_LAYOUT, height=320,
            title=dict(text="Surge Intensity Heatmap", font=dict(size=12, color="#6b7280")),
            coloraxis_colorbar=dict(tickfont=dict(color="#6b7280"), title="Surge×"),
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ─────────────────────────────────────────────
#  PAGE: SETTINGS
# ─────────────────────────────────────────────
elif st.session_state.page == "Settings":

    st.markdown("## ◈  System Settings")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="glass"><h3>Pricing Engine</h3>', unsafe_allow_html=True)
        st.slider("Base Fare (₹)", 10, 200, st.session_state.base_fare,
                  key="sf_base", on_change=lambda: setattr(st.session_state, "base_fare", st.session_state.sf_base))
        st.selectbox("Surge Algorithm", ["Distance-band (default)", "Demand/Supply Ratio", "Time-of-Day"])
        st.selectbox("Rate per km", ["₹10 (Standard)", "₹12 (Premium)", "₹8 (Budget)"])
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="glass"><h3>Matching Algorithm</h3>', unsafe_allow_html=True)
        st.selectbox("Priority Function", ["Distance / Rating (default)", "Pure Distance", "Pure Rating"])
        st.number_input("Max Match Radius (km)", 0.5, 20.0, 10.0, 0.5)
        st.toggle("Enable real-time rebalancing", value=True)
        st.toggle("Driver rating boost", value=False)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass"><h3>Display</h3>', unsafe_allow_html=True)
    dcols = st.columns(3)
    dcols[0].toggle("Dark mode", value=True)
    dcols[1].toggle("Animations", value=True)
    dcols[2].toggle("Live updates", value=False)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("✓  Save Configuration", use_container_width=True):
        with st.spinner("Applying settings…"):
            time.sleep(0.6)
        st.success("Configuration saved successfully.")

    if st.button("⟳  Reset to Defaults", use_container_width=True):
        st.session_state.base_fare = 50
        st.session_state.n_drivers = 5
        st.session_state.n_riders  = 4
        st.session_state.history   = []
        st.rerun()