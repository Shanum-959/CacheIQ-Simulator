import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd
import random
import os
import pickle
from collections import OrderedDict, deque, Counter

st.set_page_config(
    page_title="CacheIQ — AI Cache Simulator",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeInLeft {
    from { opacity: 0; transform: translateX(-20px); }
    to   { opacity: 1; transform: translateX(0); }
}
@keyframes pulse-border {
    0%, 100% { border-color: rgba(128,0,32,0.5); }
    50%       { border-color: rgba(180,0,50,1); }
}
@keyframes shimmer {
    0%   { background-position: -200% center; }
    100% { background-position:  200% center; }
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50%       { transform: translateY(-4px); }
}

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif !important;
}

.stApp {
    background: #FFFFFF !important;
}

.main .block-container {
    padding: 2rem 2.5rem !important;
    max-width: 1400px !important;
    animation: fadeInUp 0.6s ease both;
}

.hero-header {
    background: linear-gradient(135deg, #5C0018 0%, #800020 45%, #6B0028 100%);
    border: 1px solid rgba(255,220,220,0.25);
    border-radius: 24px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
    animation: fadeInUp 0.7s ease both;
}
.hero-header::before {
    content: '';
    position: absolute;
    top: -60%; left: -40%;
    width: 200%; height: 200%;
    background: radial-gradient(ellipse at 25% 50%, rgba(255,200,200,0.1) 0%, transparent 55%),
                radial-gradient(ellipse at 75% 50%, rgba(248,244,240,0.07) 0%, transparent 55%);
    pointer-events: none;
}
.hero-title {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(135deg, #FDEEF0 0%, #F8F4F0 50%, #FDEEF0 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 4s linear infinite;
    margin: 0 0 0.5rem 0;
    letter-spacing: -1px;
}
.hero-subtitle {
    color: #FFE87C !important;
    font-size: 1rem;
    margin: 0;
    font-weight: 600;
    letter-spacing: 0.3px;
    text-shadow: 0 1px 8px rgba(0,0,0,0.18);
}
.hero-badge {
    display: inline-block;
    background: rgba(255,220,220,0.18);
    border: 1px solid rgba(255,200,200,0.45);
    color: #FDEEF0;
    font-size: 0.68rem;
    font-weight: 700;
    padding: 4px 14px;
    border-radius: 20px;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

.metric-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 14px;
    margin-bottom: 2rem;
}
.metric-card {
    background: #FFFFFF;
    border: 1px solid rgba(128,0,32,0.12);
    border-radius: 18px;
    padding: 1.2rem 1.4rem;
    position: relative;
    overflow: hidden;
    transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
    animation: fadeInUp 0.5s ease both;
}
.metric-card:hover {
    transform: translateY(-4px);
    border-color: rgba(128,0,32,0.3);
    box-shadow: 0 12px 40px rgba(128,0,32,0.12);
}
.metric-card.winner {
    border-color: rgba(128,0,32,0.55);
    background: linear-gradient(135deg, #FFFFFF, #FFF0F2);
    animation: pulse-border 2.5s ease infinite, fadeInUp 0.5s ease both;
}
.metric-card.winner::after {
    content: '⚡ BEST';
    position: absolute;
    top: 10px; right: 12px;
    font-size: 0.58rem;
    font-weight: 700;
    color: #FFD700;
    letter-spacing: 1.2px;
    animation: float 2s ease infinite;
}
.metric-label {
    font-size: 0.72rem;
    font-weight: 700;
    color: rgba(92,0,24,0.45);
    letter-spacing: 1.8px;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}
.metric-value {
    font-size: 2.1rem;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    line-height: 1;
    margin-bottom: 0.35rem;
}
.metric-delta {
    font-size: 0.72rem;
    color: rgba(92,0,24,0.4);
    font-family: 'JetBrains Mono', monospace;
}
.color-lru   { color: #800020; }
.color-fifo  { color: #A0003A; }
.color-lfu   { color: #C00040; }
.color-clock { color: #5C0018; }
.color-ml    { color: #3D0010; }

section[data-testid="stSidebar"] {
    background: #5C0018 !important;
    border-right: 1px solid rgba(255,255,255,0.1) !important;
}
section[data-testid="stSidebar"] .block-container {
    padding: 1.5rem 1.2rem !important;
}
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] li,
section[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] code {
    background: rgba(255,255,255,0.12) !important;
    color: #FFD700 !important;
}
.section-title {
    font-size: 0.65rem;
    font-weight: 700;
    color: rgba(255,255,255,0.55) !important;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    margin: 1.5rem 0 0.8rem 0;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid rgba(255,255,255,0.15);
}

.stTabs [data-baseweb="tab-list"] {
    background: #FFFFFF !important;
    border-radius: 14px !important;
    padding: 5px !important;
    gap: 4px !important;
    border: 1px solid rgba(128,0,32,0.12) !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px !important;
    font-size: 0.84rem !important;
    font-weight: 500 !important;
    color: rgba(92,0,24,0.45) !important;
    padding: 8px 20px !important;
    transition: all 0.2s ease !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(128,0,32,0.1), rgba(160,0,58,0.12)) !important;
    color: #800020 !important;
}

div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid rgba(128,0,32,0.3) !important;
    border-radius: 10px !important;
    color: #800020 !important;
}
div[data-baseweb="select"] span {
    color: #800020 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
}
div[data-baseweb="select"] svg { fill: #FFD700 !important; }
div[data-baseweb="popover"] {
    background: #FFFFFF !important;
    border: 1px solid rgba(128,0,32,0.18) !important;
    border-radius: 12px !important;
}
div[data-baseweb="popover"] li {
    background: transparent !important;
    color: rgba(92,0,24,0.85) !important;
}
div[data-baseweb="popover"] li:hover {
    background: rgba(128,0,32,0.07) !important;
    color: #800020 !important;
}

[data-testid="stDownloadButton"] > button {
    background: linear-gradient(135deg, #800020, #5C0018) !important;
    border: none !important;
    color: #FFFFFF !important;
    border-radius: 12px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 1.8rem !important;
    letter-spacing: 0.5px !important;
    transition: all 0.25s ease !important;
    box-shadow: 0 4px 20px rgba(128,0,32,0.3) !important;
}
[data-testid="stDownloadButton"] > button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    box-shadow: 0 8px 30px rgba(128,0,32,0.45) !important;
    color: #FFFFFF !important;
}
[data-testid="stDownloadButton"] > button p,
[data-testid="stDownloadButton"] > button span,
[data-testid="stDownloadButton"] > button div {
    color: #FFFFFF !important;
}

.stButton > button {
    background: rgba(128,0,32,0.06) !important;
    border: 1px solid rgba(128,0,32,0.35) !important;
    color: #800020 !important;
    border-radius: 12px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    background: rgba(128,0,32,0.12) !important;
    border-color: #800020 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(128,0,32,0.2) !important;
}

[data-testid="stFileUploader"] {
    background: rgba(128,0,32,0.03) !important;
    border: 1.5px dashed rgba(128,0,32,0.3) !important;
    border-radius: 14px !important;
    padding: 1rem !important;
    transition: border-color 0.2s ease !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: rgba(128,0,32,0.65) !important;
}
[data-testid="stFileUploader"] span { color: #FFD700 !important; }
[data-testid="stFileUploader"] svg  { fill: #FFD700 !important; stroke: #FFD700 !important; }

[data-testid="stDataFrame"] {
    border-radius: 14px !important;
    overflow: hidden !important;
    border: 1px solid rgba(128,0,32,0.1) !important;
}

.info-box {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.2);
    border-left: 3px solid #FFD700;
    border-radius: 0 10px 10px 0;
    padding: 0.9rem 1.1rem;
    font-size: 0.83rem;
    color: #FFFFFF;
    margin: 0.5rem 0;
    animation: fadeInLeft 0.4s ease both;
}
.ml-box {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.2);
    border-left: 3px solid #FFD700;
    border-radius: 0 10px 10px 0;
    padding: 0.9rem 1.1rem;
    font-size: 0.83rem;
    color: #FFFFFF;
    animation: fadeInLeft 0.4s ease both;
}
.upload-guide {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.2);
    border-left: 3px solid #FFD700;
    border-radius: 0 10px 10px 0;
    padding: 0.9rem 1.1rem;
    font-size: 0.82rem;
    color: #FFFFFF;
    margin: 0.5rem 0;
    line-height: 1.7;
}

.policy-table { width: 100%; border-collapse: collapse; }
.policy-table td {
    padding: 8px 10px;
    font-size: 0.82rem;
    border-bottom: 1px solid rgba(255,255,255,0.1);
}
.policy-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 0.68rem;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.5px;
    background: rgba(255,215,0,0.15) !important;
    color: #FFD700 !important;
    border: 1px solid rgba(255,215,0,0.4) !important;
}

.footer {
    text-align: center;
    padding: 2rem;
    color: rgba(128,0,32,0.35);
    font-size: 0.75rem;
    border-top: 1px solid rgba(128,0,32,0.1);
    margin-top: 3rem;
    letter-spacing: 1.5px;
}

p, li { color: rgba(60,0,15,0.75) !important; }
label { color: rgba(60,0,15,0.8) !important; }
h1, h2, h3 { color: #5C0018 !important; }

/* Sidebar SVG icons golden */
section[data-testid="stSidebar"] svg path,
section[data-testid="stSidebar"] svg rect,
section[data-testid="stSidebar"] svg circle,
section[data-testid="stSidebar"] svg polyline,
section[data-testid="stSidebar"] svg line {
    fill: #FFD700 !important;
    stroke: #FFD700 !important;
}
/* Radio button selected */
section[data-testid="stSidebar"] [data-baseweb="radio"] [aria-checked="true"] div div {
    background: #FFD700 !important;
    border-color: #FFD700 !important;
}
/* Slider thumb */
section[data-testid="stSidebar"] [role="slider"] {
    background: #FFD700 !important;
    border-color: #FFD700 !important;
}
/* Metric delta arrows */
[data-testid="metric-container"] svg {
    fill: #FFD700 !important;
}
/* Download icon stays white */
[data-testid="stDownloadButton"] > button svg {
    fill: #FFFFFF !important;
    stroke: #FFFFFF !important;
}
/* Select dropdown arrow golden */
div[data-baseweb="select"] svg { fill: #FFD700 !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  CACHE POLICY FUNCTIONS
# ─────────────────────────────────────────────

def lru(trace, size):
    cache = OrderedDict()
    hits = 0
    for addr in trace:
        if addr in cache:
            cache.move_to_end(addr)
            hits += 1
        else:
            if len(cache) >= size:
                cache.popitem(last=False)
            cache[addr] = 1
    return round(hits / len(trace) * 100, 2)


def fifo(trace, size):
    cache, queue = [], deque()
    hits = 0
    for addr in trace:
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
                cache.remove(queue.popleft())
            cache.append(addr)
            queue.append(addr)
    return round(hits / len(trace) * 100, 2)


def lfu(trace, size):
    cache, freq = [], Counter()
    hits = 0
    for addr in trace:
        freq[addr] += 1
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
                cache.remove(min(cache, key=lambda x: freq[x]))
            cache.append(addr)
    return round(hits / len(trace) * 100, 2)


def ai_policy(trace, size):
    cache, hits = [], 0
    for i, addr in enumerate(trace):
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
                future = trace[i+1:]
                scores = {c: future.index(c) if c in future else 9999 for c in cache}
                cache.remove(max(scores, key=scores.get))
            cache.append(addr)
    return round(hits / len(trace) * 100, 2)


def clock_policy(trace, size):
    cache, hand, hits = [], 0, 0
    for addr in trace:
        cached_addrs = [x[0] for x in cache]
        if addr in cached_addrs:
            hits += 1
            idx = cached_addrs.index(addr)
            cache[idx] = (addr, 1)
        else:
            if len(cache) < size:
                cache.append((addr, 1))
            else:
                while True:
                    if hand >= len(cache):
                        hand = 0
                    if cache[hand][1] == 0:
                        cache[hand] = (addr, 1)
                        hand = (hand + 1) % size
                        break
                    else:
                        cache[hand] = (cache[hand][0], 0)
                        hand = (hand + 1) % size
    return round(hits / len(trace) * 100, 2)


def ml_policy_run(trace, size):
    model_path = 'cache_model.pkl'
    if not os.path.exists(model_path):
        return None
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    cache, hits = [], 0
    for i, addr in enumerate(trace):
        if addr in cache:
            hits += 1
        else:
            if len(cache) >= size:
                scores = {}
                for c in cache:
                    freq      = trace[:i].count(c)
                    past      = trace[:i]
                    recency   = i - (len(past) - 1 - past[::-1].index(c)) if c in past else i + 1
                    occupancy = len(cache) / size
                    in_cache  = 1
                    rank      = trace.count(c) / len(trace)
                    recent_c  = trace[max(0, i-5):i].count(c)
                    prob = model.predict_proba([[freq, recency, occupancy, in_cache, rank, recent_c]])[0][1]
                    scores[c] = prob
                cache.remove(min(scores, key=scores.get))
            cache.append(addr)
    return round(hits / len(trace) * 100, 2)


def get_step_by_step(trace, size, policy='LRU'):
    cache, results = [], []
    for i, addr in enumerate(trace):
        if addr in cache:
            cache.remove(addr)
            cache.append(addr)
            results.append({'#': i+1, 'Address': addr,
                            'Cache State': ' → '.join(cache),
                            'Event': '✅ HIT'})
        else:
            evicted = None
            if len(cache) >= size:
                evicted = cache.pop(0)
            cache.append(addr)
            results.append({'#': i+1, 'Address': addr,
                            'Cache State': ' → '.join(cache),
                            'Event': f'❌ MISS  (evicted: {evicted})'})
    return pd.DataFrame(results)


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 1.5rem;">
        <div style="font-size:2.5rem; margin-bottom:0.3rem; color:#FFD700;">⚡</div>
        <div style="font-size:1.1rem; font-weight:700; color:#FFFFFF;">CacheIQ</div>
        <div style="font-size:0.7rem; color:rgba(255,255,255,0.55); letter-spacing:2px;">AI CACHE SIMULATOR</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Cache Configuration</div>', unsafe_allow_html=True)
    size = st.slider("Cache Size (blocks)", 2, 12, 4)

    st.markdown('<div class="section-title">Memory Trace Input</div>', unsafe_allow_html=True)
    input_mode = st.radio("Source", ["Default Trace", "Random Generate", "Upload File"],
                          label_visibility="collapsed")

    trace = ["A","B","C","A","D","B","E","A","C","B","D","A","B","C","E","A","F","B","A","D"]

    if input_mode == "Upload File":
        st.markdown("""
        <div class="upload-guide">
            <span style="color:#FFD700;">📄</span> <b style="color:#FFD700;">File format — .txt file</b><br>
            Addresses space ya newline se alag likho.<br><br>
            <b>Example:</b> <code style="color:#FFD700;">A B C A D B E A</code><br>
            Ya har line pe ek: <code style="color:#FFD700;">A</code> / <code style="color:#FFD700;">B</code>
        </div>
        """, unsafe_allow_html=True)
        uploaded = st.file_uploader("Upload .txt", type="txt", label_visibility="collapsed")
        if uploaded:
            trace = uploaded.read().decode().split()
            st.markdown(f'<div class="ml-box"><span style="color:#FFD700;">✓</span> {len(trace)} addresses loaded!</div>', unsafe_allow_html=True)

    elif input_mode == "Random Generate":
        num  = st.slider("Accesses", 10, 150, 30)
        pool = st.slider("Unique Addresses", 3, 12, 6)
        if st.button("⚡ Generate New Trace"):
            addrs = [chr(65+i) for i in range(pool)]
            st.session_state['trace'] = [random.choice(addrs) for _ in range(num)]
        trace = st.session_state.get('trace', trace)
        st.code(" ".join(trace), language=None)

    else:
        st.markdown('<div class="info-box"><span style="color:#FFD700;">ℹ</span> Using built-in reference trace (20 accesses)</div>',
                    unsafe_allow_html=True)

    st.markdown('<div class="section-title">Model Status</div>', unsafe_allow_html=True)
    ml_exists = os.path.exists('cache_model.pkl')
    if ml_exists:
        st.markdown('<div class="ml-box"><span style="color:#FFD700;">✓</span> ML Model loaded — Random Forest active</div>',
                    unsafe_allow_html=True)
    else:
        st.markdown('<div class="info-box"><span style="color:#FFD700;">ℹ</span> Run train_model.py to enable ML policy</div>',
                    unsafe_allow_html=True)

    st.markdown('<div class="section-title">Policy Reference</div>', unsafe_allow_html=True)
    st.markdown("""
    <table class="policy-table">
    <tr>
        <td><span class="policy-badge">LRU</span></td>
        <td style="color:rgba(255,255,255,0.7);">Least Recently Used</td>
    </tr>
    <tr>
        <td><span class="policy-badge">FIFO</span></td>
        <td style="color:rgba(255,255,255,0.7);">First In First Out</td>
    </tr>
    <tr>
        <td><span class="policy-badge">LFU</span></td>
        <td style="color:rgba(255,255,255,0.7);">Least Frequently Used</td>
    </tr>
    <tr>
        <td><span class="policy-badge">CLK</span></td>
        <td style="color:rgba(255,255,255,0.7);">Clock / Second Chance</td>
    </tr>
    <tr>
        <td><span class="policy-badge">ML</span></td>
        <td style="color:rgba(255,255,255,0.7);">Random Forest AI</td>
    </tr>
    </table>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  HERO
# ─────────────────────────────────────────────

st.markdown("""
<div class="hero-header">
    <div class="hero-badge">Computer Architecture · AI Simulator</div>
    <h1 class="hero-title">CacheIQ</h1>
    <p class="hero-subtitle">
        Intelligent Cache Replacement Policy Simulator — LRU · FIFO · LFU · Clock · ML-Powered AI
    </p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  COMPUTE RESULTS
# ─────────────────────────────────────────────

lru_r   = lru(trace, size)
fifo_r  = fifo(trace, size)
lfu_r   = lfu(trace, size)
clock_r = clock_policy(trace, size)
ml_r    = ml_policy_run(trace, size)

policies_base = ['LRU', 'FIFO', 'LFU', 'Clock']
rates_base    = [lru_r, fifo_r, lfu_r, clock_r]
colors_hex    = ['#800020', '#A0003A', '#C00040', '#5C0018']
color_cls     = ['color-lru', 'color-fifo', 'color-lfu', 'color-clock']

if ml_r is not None:
    policies_all = policies_base + ['ML-AI']
    rates_all    = rates_base + [ml_r]
    colors_all   = colors_hex + ['#3D0010']
else:
    policies_all = policies_base
    rates_all    = rates_base
    colors_all   = colors_hex

best = max(rates_all)


# ─────────────────────────────────────────────
#  METRIC CARDS
# ─────────────────────────────────────────────

def metric_card(label, value, delta, css_color, is_winner):
    winner_cls = "winner" if is_winner else ""
    delta_str = f"+{delta:.1f}% vs LRU" if delta >= 0 else f"{delta:.1f}% vs LRU"
    return f"""
    <div class="metric-card {winner_cls}">
        <div class="metric-label">{label}</div>
        <div class="metric-value {css_color}">{value}%</div>
        <div class="metric-delta">{delta_str}</div>
    </div>"""


cards_html = '<div class="metric-grid">'
policy_colors = {
    'LRU':   ('color-lru',   lru_r),
    'FIFO':  ('color-fifo',  fifo_r),
    'LFU':   ('color-lfu',   lfu_r),
    'Clock': ('color-clock', clock_r),
}
if ml_r is not None:
    policy_colors['ML-AI'] = ('color-ml', ml_r)

for name, (cls, val) in policy_colors.items():
    delta = val - lru_r if name != 'LRU' else 0.0
    cards_html += metric_card(name, val, delta, cls, val == best)
cards_html += '</div>'

st.markdown(cards_html, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊  Bar Comparison",
    "📈  Cache Size Effect",
    "🔍  Step-by-Step Trace",
    "📋  Full Results Table",
    "🧠  About Policies"
])

CARD_BG   = "#FFF7F8"
GRID_CLR  = "#E8C8CC"
TEXT_CLR  = '#5C0018'
MUTED_CLR = (128/255, 0/255, 32/255, 0.5)


# ── TAB 1: BAR CHART ──
with tab1:
    col_chart, col_info = st.columns([3, 1])
    with col_chart:
        fig, ax = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor(CARD_BG)
        ax.set_facecolor(CARD_BG)

        x = range(len(policies_all))
        bars = ax.bar(x, rates_all, width=0.55,
                      color=colors_all, edgecolor='none', zorder=3)

        for i, (bar, rate) in enumerate(zip(bars, rates_all)):
            if rate == best:
                ax.bar(bar.get_x() + bar.get_width()/2, rate,
                       width=0.6, color=colors_all[i], alpha=0.12, zorder=2)
            ax.text(bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 1.5,
                    f'{rate}%',
                    ha='center', va='bottom',
                    color=colors_all[i],
                    fontsize=12, fontweight='bold', fontfamily='monospace')

        ax.set_xticks(list(x))
        ax.set_xticklabels(policies_all, color=TEXT_CLR, fontsize=11, fontweight='500')
        ax.set_ylabel('Hit Rate %', color=MUTED_CLR, fontsize=10)
        ax.set_ylim(0, 110)
        ax.set_title('Cache Policy Hit Rate Comparison', color=TEXT_CLR,
                     fontsize=14, fontweight='600', pad=20)
        ax.tick_params(axis='y', colors=MUTED_CLR)
        ax.tick_params(axis='x', length=0)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color(GRID_CLR)
        ax.spines['bottom'].set_color(GRID_CLR)
        ax.yaxis.grid(True, color=GRID_CLR, linewidth=0.5, zorder=0)
        ax.set_axisbelow(True)
        fig.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col_info:
        st.markdown("<br><br>", unsafe_allow_html=True)
        winner_name  = policies_all[rates_all.index(best)]
        winner_color = colors_all[rates_all.index(best)]
        st.markdown(f"""
        <div style="background:#FFFFFF;border:1px solid rgba(128,0,32,0.12);
                    border-radius:14px;padding:1.2rem;margin-top:1rem;">
            <div style="font-size:0.65rem;font-weight:700;color:rgba(128,0,32,0.4);
                        letter-spacing:2px;text-transform:uppercase;margin-bottom:0.8rem;">Winner</div>
            <div style="font-size:2rem;font-weight:700;color:{winner_color};
                        font-family:monospace;">{winner_name}</div>
            <div style="font-size:1.5rem;font-weight:700;color:#5C0018;margin:0.3rem 0;">{best}%</div>
            <div style="font-size:0.75rem;color:rgba(128,0,32,0.4);">hit rate</div>
        </div>
        <div style="background:#FFFFFF;border:1px solid rgba(128,0,32,0.12);
                    border-radius:14px;padding:1.2rem;margin-top:1rem;">
            <div style="font-size:0.65rem;font-weight:700;color:rgba(128,0,32,0.4);
                        letter-spacing:2px;text-transform:uppercase;margin-bottom:0.8rem;">Trace Info</div>
            <div style="font-size:0.85rem;color:rgba(92,0,24,0.55);line-height:1.8;">
                <span style="color:#FFD700;">📍</span> Length: <span style="color:#5C0018;font-family:monospace;">{len(trace)}</span><br>
                <span style="color:#FFD700;">🗂</span> Unique: <span style="color:#5C0018;font-family:monospace;">{len(set(trace))}</span><br>
                <span style="color:#FFD700;">💾</span> Cache: <span style="color:#5C0018;font-family:monospace;">{size} blocks</span>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ── TAB 2: CACHE SIZE EFFECT ──
with tab2:
    sizes = list(range(2, 13))
    fig2, ax2 = plt.subplots(figsize=(11, 5))
    fig2.patch.set_facecolor(CARD_BG)
    ax2.set_facecolor(CARD_BG)

    line_styles = ['-', '--', '-.', ':', '-']
    markers     = ['o', 's', '^', 'D', '*']
    plot_policies = list(zip(
        ['LRU', 'FIFO', 'LFU', 'Clock'],
        [lru, fifo, lfu, clock_policy],
        colors_hex, line_styles, markers
    ))

    for name, fn, col, ls, mk in plot_policies:
        vals = [fn(trace, s) for s in sizes]
        ax2.plot(sizes, vals, marker=mk, color=col, label=name,
                 linewidth=2.5, markersize=7, linestyle=ls, zorder=3)

    if ml_r is not None:
        ml_vals = [ml_policy_run(trace, s) or 0 for s in sizes]
        ax2.plot(sizes, ml_vals, marker='*', color='#3D0010',
                 label='ML-AI', linewidth=3, markersize=10, zorder=4)

    ax2.axvline(x=size, color=(128/255, 0, 32/255, 0.18),
                linestyle='--', linewidth=1, zorder=1)
    ax2.text(size + 0.1, 5, f'Current\n({size})',
             color=(128/255, 0, 32/255, 0.4), fontsize=9)

    ax2.set_xlabel('Cache Size (blocks)', color=MUTED_CLR, fontsize=11)
    ax2.set_ylabel('Hit Rate %', color=MUTED_CLR, fontsize=11)
    ax2.set_title('Hit Rate vs Cache Size — All Policies', color=TEXT_CLR,
                  fontsize=14, fontweight='600', pad=20)
    ax2.set_ylim(0, 105)
    ax2.tick_params(colors=MUTED_CLR)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.spines['left'].set_color(GRID_CLR)
    ax2.spines['bottom'].set_color(GRID_CLR)
    ax2.yaxis.grid(True, color=GRID_CLR, linewidth=0.5, zorder=0)
    ax2.xaxis.grid(True, color=GRID_CLR, linewidth=0.5, zorder=0)
    ax2.set_axisbelow(True)
    legend = ax2.legend(facecolor='#FFFFFF', edgecolor=GRID_CLR,
                        labelcolor=TEXT_CLR, fontsize=10, loc='lower right')
    fig2.tight_layout()
    st.pyplot(fig2)
    plt.close()


# ── TAB 3: STEP BY STEP ──
with tab3:
    sel_policy = st.selectbox("Select Policy", ['LRU', 'FIFO', 'LFU', 'Clock'])
    df_steps = get_step_by_step(trace, size, sel_policy)
    st.dataframe(df_steps, width='stretch', hide_index=True,
        column_config={
            '#':           st.column_config.NumberColumn(width="small"),
            'Address':     st.column_config.TextColumn(width="small"),
            'Cache State': st.column_config.TextColumn(width="large"),
            'Event':       st.column_config.TextColumn(width="medium"),
        })
    hits   = df_steps['Event'].str.contains('HIT').sum()
    misses = df_steps['Event'].str.contains('MISS').sum()
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Accesses", len(trace))
    c2.metric("Hits",   hits)
    c3.metric("Misses", misses)


# ── TAB 4: RESULTS TABLE ──
with tab4:
    rows = []
    for name, rate in zip(policies_all, rates_all):
        rows.append({
            'Policy':      name,
            'Hit Rate %':  rate,
            'Miss Rate %': round(100 - rate, 2),
            'Hits':        round(rate * len(trace) / 100),
            'Misses':      round((100 - rate) * len(trace) / 100),
            'vs LRU':      f"{round(rate - lru_r, 1):+.1f}%",
            'Best':        '🏆' if rate == best else ''
        })
    df_results = pd.DataFrame(rows)
    st.dataframe(df_results, width='stretch', hide_index=True)
    csv = df_results.to_csv(index=False)
    st.download_button(label="⬇ Download Results CSV", data=csv,
                       file_name="cache_results.csv", mime="text/csv")


# ── TAB 5: ABOUT ──
with tab5:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div style="background:#FFFFFF;border:1px solid rgba(128,0,32,0.12);
                    border-radius:14px;padding:1.5rem;margin-bottom:1rem;">
            <div style="color:#800020;font-weight:700;font-size:0.9rem;margin-bottom:0.8rem;">
                <span style="color:#FFD700;">⚡</span> LRU — Least Recently Used
            </div>
            <p style="color:rgba(92,0,24,0.6);font-size:0.85rem;line-height:1.7;margin:0;">
                Evicts the page that was accessed least recently.
                Exploits temporal locality — recently used data is likely
                to be used again. O(1) with OrderedDict.
            </p>
        </div>
        <div style="background:#FFFFFF;border:1px solid rgba(192,0,64,0.12);
                    border-radius:14px;padding:1.5rem;margin-bottom:1rem;">
            <div style="color:#C00040;font-weight:700;font-size:0.9rem;margin-bottom:0.8rem;">
                <span style="color:#FFD700;">🔁</span> LFU — Least Frequently Used
            </div>
            <p style="color:rgba(92,0,24,0.6);font-size:0.85rem;line-height:1.7;margin:0;">
                Evicts the page with the lowest access count.
                Good for workloads where popular pages are repeatedly
                accessed over long periods.
            </p>
        </div>
        <div style="background:#FFFFFF;border:1px solid rgba(61,0,16,0.12);
                    border-radius:14px;padding:1.5rem;">
            <div style="color:#3D0010;font-weight:700;font-size:0.9rem;margin-bottom:0.8rem;">
                <span style="color:#FFD700;">🧠</span> ML-AI — Random Forest
            </div>
            <p style="color:rgba(92,0,24,0.6);font-size:0.85rem;line-height:1.7;margin:0;">
                A trained Random Forest classifier predicts whether a
                cached page will be accessed again soon. Features:
                frequency, recency, occupancy, rank, recent window count.
                Run train_model.py to activate.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div style="background:#FFFFFF;border:1px solid rgba(160,0,58,0.12);
                    border-radius:14px;padding:1.5rem;margin-bottom:1rem;">
            <div style="color:#A0003A;font-weight:700;font-size:0.9rem;margin-bottom:0.8rem;">
                <span style="color:#FFD700;">📦</span> FIFO — First In First Out
            </div>
            <p style="color:rgba(92,0,24,0.6);font-size:0.85rem;line-height:1.7;margin:0;">
                Evicts the oldest page in cache regardless of usage.
                Simple queue-based implementation. Can suffer from
                Belady's anomaly with certain traces.
            </p>
        </div>
        <div style="background:#FFFFFF;border:1px solid rgba(92,0,24,0.12);
                    border-radius:14px;padding:1.5rem;margin-bottom:1rem;">
            <div style="color:#5C0018;font-weight:700;font-size:0.9rem;margin-bottom:0.8rem;">
                <span style="color:#FFD700;">🕐</span> Clock — Second Chance
            </div>
            <p style="color:rgba(92,0,24,0.6);font-size:0.85rem;line-height:1.7;margin:0;">
                A circular buffer with use-bits. Pages get a second
                chance before eviction. Used in real OS kernels
                including Linux (approximates LRU efficiently).
            </p>
        </div>
        <div style="background:#FFFFFF;border:1px solid rgba(128,0,32,0.08);
                    border-radius:14px;padding:1.5rem;">
            <div style="color:#800020;font-weight:700;font-size:0.9rem;margin-bottom:0.8rem;">
                <span style="color:#FFD700;">📊</span> Belady's Optimal (AI Baseline)
            </div>
            <p style="color:rgba(92,0,24,0.6);font-size:0.85rem;line-height:1.7;margin:0;">
                The theoretical best — evicts the page whose next
                use is farthest in the future. Requires future knowledge
                so it's not implementable in real systems, but serves as
                an upper-bound benchmark.
            </p>
        </div>
        """, unsafe_allow_html=True)


st.markdown("""
<div class="footer">
    CACHEIQ · CACHE REPLACEMENT POLICY SIMULATOR · COMPUTER ARCHITECTURE PROJECT
</div>
""", unsafe_allow_html=True)