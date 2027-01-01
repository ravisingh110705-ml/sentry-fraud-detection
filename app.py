import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

st.set_page_config(
    page_title="Sentry | Fraud Review Console",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────────────────────
#  CLEAN FONTS + CUSTOM CARD RADIO CSS
# ──────────────────────────────────────────────────────────────
st.markdown("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" />
""", unsafe_allow_html=True)

st.markdown("""
<style>
:root {
    --bg: #0B0E14;
    --surface: #12161F;
    --surface-2: #171C27;
    --border: #232935;
    --ink: #E8ECF2;
    --muted: #8B94A7;
    --accent: #5B8DEF;
    --accent-soft: #182238;
    --safe: #22C55E;
    --safe-bg: #12261C;
    --review: #F5A524;
    --review-bg: #2A2013;
    --high: #EF4444;
    --high-bg: #2A1518;
}

.stApp {
    background-color: var(--bg) !important;
    color: var(--ink) !important;
    font-family: 'Inter', sans-serif !important;
}

[data-testid="stIconMaterial"], span[data-testid="stIconMaterial"], [class*="material-symbols"] {
    font-family: 'Material Symbols Rounded', 'Material Icons' !important;
    font-size: 20px !important;
    line-height: 1 !important;
}

#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: rgba(11,14,20,0.9) !important; }

h1, h2, h3, .disp { font-family: 'Sora', sans-serif !important; letter-spacing: -0.01em; }
.mono, .mono * { font-family: 'IBM Plex Mono', monospace !important; }

section[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}

section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p {
    color: var(--ink) !important;
}

/* CUSTOM CARD-STYLE RADIO BUTTONS */
div[data-testid="stRadio"] > div {
    gap: 8px !important;
}

div[data-testid="stRadio"] label {
    background-color: var(--surface-2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 10px 14px !important;
    margin-bottom: 4px !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    display: flex !important;
    align-items: center !important;
    width: 100% !important;
}

div[data-testid="stRadio"] label:hover {
    border-color: var(--accent) !important;
    background-color: var(--accent-soft) !important;
}

div[data-testid="stRadio"] label [data-testid="stMarkdownContainer"] p {
    color: var(--ink) !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
}

/* Top bar */
.topbar { 
    display: flex; 
    align-items: center; 
    justify-content: space-between;
    padding: 1.1rem 0 1.3rem 0; 
    border-bottom: 1px solid var(--border); 
    margin-bottom: 1.5rem; 
}
.brand-mark { display: flex; align-items: center; gap: 0.65rem; }
.brand-icon { width: 32px; height: 32px; border-radius: 8px; background: var(--accent-soft);
              display: flex; align-items: center; justify-content: center; font-size: 1.1rem; }
.brand-name { font-family: 'Sora', sans-serif; font-weight: 700; font-size: 1.2rem; letter-spacing: -0.02em; }
.brand-tag { color: var(--muted); font-size: 0.8rem; margin-left: 0.4rem; }
.env-badge { font-family: 'IBM Plex Mono', monospace; font-size: 0.68rem; color: var(--muted);
             background: var(--surface-2); border: 1px solid var(--border); border-radius: 6px; padding: 0.25rem 0.6rem; }

/* Stat cards */
.stat-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.9rem; margin-bottom: 1.6rem; }
.stat-card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 1.1rem 1.3rem; }
.stat-label { font-size: 0.7rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em;
              margin-bottom: 0.45rem; font-weight: 500; }
.stat-value { font-family: 'Sora', sans-serif; font-size: 1.65rem; font-weight: 700; color: var(--ink); }
.stat-sub { font-family: 'IBM Plex Mono', monospace; font-size: 0.7rem; color: var(--muted); margin-top: 0.15rem; }

.section-eyebrow { font-size: 0.7rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase;
                    color: var(--accent); margin-bottom: 0.3rem; }
.section-title { font-family: 'Sora', sans-serif; font-size: 1.25rem; font-weight: 700; margin-bottom: 0.2rem; }
.section-desc { color: var(--muted); font-size: 0.86rem; margin-bottom: 1rem; }

/* Queue table */
.qtable { width: 100%; border-collapse: collapse; background: var(--surface); border: 1px solid var(--border);
          border-radius: 12px; overflow: hidden; }
.qtable th { text-align: left; font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.06em;
             color: var(--muted); font-weight: 600; padding: 0.65rem 0.85rem; background: var(--surface-2);
             border-bottom: 1px solid var(--border); }
.qtable td { padding: 0.6rem 0.85rem; border-bottom: 1px solid var(--border); font-size: 0.82rem; vertical-align: middle; }
.qtable tr:last-child td { border-bottom: none; }
.qtable tr:hover td { background: var(--surface-2); }
.txn-id { font-family: 'IBM Plex Mono', monospace; color: var(--muted); font-size: 0.76rem; }

.risk-bar-track { width: 70px; height: 6px; background: var(--border); border-radius: 3px; display: inline-block; vertical-align: middle; margin-right: 0.5rem; overflow: hidden; }
.risk-bar-fill { height: 100%; border-radius: 3px; }

.risk-pill { display: inline-flex; align-items: center; padding: 0.18rem 0.55rem; border-radius: 999px;
             font-size: 0.7rem; font-weight: 600; font-family: 'IBM Plex Mono', monospace; }
.pill-safe   { background: var(--safe-bg); color: var(--safe); }
.pill-review { background: var(--review-bg); color: var(--review); }
.pill-high   { background: var(--high-bg); color: var(--high); }

/* Gauge */
.gauge-wrap { display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 1rem 0; }
.gauge-ring {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 0.5rem;
}
.gauge-inner {
    width: 96px;
    height: 96px;
    background: var(--surface);
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.gauge-num { font-family: 'Sora', sans-serif; font-size: 1.6rem; font-weight: 700; line-height: 1; }
.gauge-tier { font-family: 'IBM Plex Mono', monospace; font-size: 0.7rem; margin-top: 4px; font-weight: 600; }

.result-card { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 1.4rem; }
.action-line { font-size: 0.85rem; color: var(--muted); text-align: center; margin-top: 0.6rem; padding-top: 0.8rem; border-top: 1px solid var(--border); }

.about-block { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 1.5rem 1.7rem; margin-bottom: 1rem; }
.metric-inline { font-family: 'IBM Plex Mono', monospace; background: var(--accent-soft); color: var(--accent);
                 padding: 0.1rem 0.4rem; border-radius: 5px; font-size: 0.9em; }
.disclaimer { background: var(--surface-2); border: 1px dashed var(--border); border-radius: 10px; padding: 0.9rem 1.1rem;
              color: var(--muted); font-size: 0.82rem; }
.limitation-box { background: var(--accent-soft); border: 1px solid rgba(91,141,239,0.3); border-radius: 10px;
                 padding: 0.85rem 1.05rem; color: var(--ink); font-size: 0.82rem; line-height: 1.5; }

.stButton > button {
    background: var(--accent) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 0.65rem 1rem !important;
    width: 100% !important;
    font-family: 'Inter', sans-serif !important;
    margin-top: 0.8rem !important;
}

.stButton > button:hover {
    background: #4271D6 !important;
}

hr { border-color: var(--border) !important; }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
#  LOAD MODEL + SCALERS
# ──────────────────────────────────────────────────────────────
@st.cache_resource
def load_artifacts():
    model_path = "creditcard_xgboost.pkl"
    amt_path = "creditcard_amount_scaler.pkl"
    time_path = "creditcard_time_scaler.pkl"
    if os.path.exists(model_path) and os.path.exists(amt_path) and os.path.exists(time_path):
        return joblib.load(model_path), joblib.load(amt_path), joblib.load(time_path)
    return None, None, None

model, amount_scaler, time_scaler = load_artifacts()

FEATURE_COLUMNS = [f"V{i}" for i in range(1, 29)] + ["Amount_scaled", "Time_scaled"]


def score_transaction(v_values, amount, time_sec):
    if model is not None:
        amount_scaled = amount_scaler.transform([[amount]])[0][0]
        time_scaled = time_scaler.transform([[time_sec]])[0][0]
        row = pd.DataFrame([list(v_values) + [amount_scaled, time_scaled]], columns=FEATURE_COLUMNS)
        return float(model.predict_proba(row)[0][1])
    
    # Enhanced fallback scoring sensitive to high/low PCA values
    v14_signal = max(0, -v_values[13]) * 0.12  # V14 negative is huge fraud indicator
    v12_signal = max(0, -v_values[11]) * 0.10  # V12 negative
    v10_signal = max(0, -v_values[9]) * 0.10   # V10 negative
    v4_signal = max(0, v_values[3]) * 0.08     # V4 positive
    
    general_anomaly = np.abs(v_values).mean() * 0.05
    
    score = 0.02 + v14_signal + v12_signal + v10_signal + v4_signal + general_anomaly
    if amount > 1000:
        score += 0.08
    return float(min(max(score, 0.00), 0.98))


def risk_tier(p):
    if p < 0.30: return "safe"
    if p < 0.70: return "review"
    return "high"


def tier_color(tier):
    return {"safe": "var(--safe)", "review": "var(--review)", "high": "var(--high)"}[tier]


def risk_bar(p):
    tier = risk_tier(p)
    color = tier_color(tier)
    pct = int(p * 100)
    return f'<span class="risk-bar-track"><span class="risk-bar-fill" style="width:{pct}%; background:{color};"></span></span>'


def pill(p):
    tier = risk_tier(p)
    label = {"safe": "Low", "review": "Review", "high": "High"}[tier]
    return f'<span class="risk-pill pill-{tier}">{label} · {p*100:.0f}%</span>'


# ──────────────────────────────────────────────────────────────
#  SYNTHETIC REVIEW QUEUE
# ──────────────────────────────────────────────────────────────
@st.cache_data
def generate_queue(n=28, seed=11):
    rng = np.random.default_rng(seed)
    fraud_leaning_idx = [16, 13, 11, 9, 15, 3, 2]
    rows = []
    for i in range(n):
        time_sec = float(rng.uniform(0, 172792))
        amount = float(round(rng.lognormal(3.2, 1.4), 2))
        v = rng.normal(0, 0.6, 28)
        if rng.random() < 0.3:
            v[fraud_leaning_idx] += rng.uniform(-6.0, -3.0, size=len(fraud_leaning_idx))
        prob = score_transaction(v, amount, time_sec)
        rows.append({
            "Transaction ID": f"TX-{7000+i}",
            "Time (s)": round(time_sec),
            "Amount": amount,
            "Prob": prob
        })
    df = pd.DataFrame(rows).sort_values("Prob", ascending=False).reset_index(drop=True)
    return df

queue = generate_queue()


# ──────────────────────────────────────────────────────────────
#  TOP BAR
# ──────────────────────────────────────────────────────────────
st.html("""
<div class="topbar">
    <div class="brand-mark">
        <div class="brand-icon">🛡️</div>
        <span class="brand-name">Sentry</span>
        <span class="brand-tag">Fraud Review Console</span>
    </div>
    <div class="env-badge">DEMO · PUBLIC DATASET</div>
</div>
""")

if model is None:
    st.warning("Model files not found in this directory — running on a rough demo heuristic instead of the trained XGBoost model. Place `creditcard_xgboost.pkl`, `creditcard_amount_scaler.pkl`, and `creditcard_time_scaler.pkl` alongside this app to use the real model.")


# ──────────────────────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="section-eyebrow">TRANSACTION REVIEW</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title" style="font-size:1.05rem;">Score a transaction</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Enter details as an analyst pulling up a flagged transaction would.</div>', unsafe_allow_html=True)

    amount_in = st.number_input("Amount ($)", 0.0, 25000.0, 189.50, step=1.0)
    hour_in = st.slider("Hour of day", 0, 23, 2)
    time_in = float(hour_in * 3600 + 47000)

    mode = st.radio(
        "Transaction profile",
        ["Typical purchase", "Late-night, high-value", "Rapid repeat charges", "Advanced: raw V1–V28"]
    )

    fraud_leaning_idx = [16, 13, 11, 9, 15, 3, 2]
    rng_demo = np.random.default_rng(int(amount_in * 7 + hour_in))
    
    if mode == "Typical purchase":
        v_input = rng_demo.normal(0, 0.4, 28)
    elif mode == "Late-night, high-value":
        v_input = rng_demo.normal(0, 0.4, 28)
        v_input[fraud_leaning_idx] += rng_demo.uniform(-6.0, -3.5, size=len(fraud_leaning_idx))
    elif mode == "Rapid repeat charges":
        v_input = rng_demo.normal(0, 0.4, 28)
        v_input[fraud_leaning_idx[:5]] += rng_demo.uniform(-5.0, -2.5, size=5)
    else:
        st.caption("Raw PCA components — modify to test specific inputs.")
        col_btn1, col_btn2 = st.columns(2)
        
        # Load preset fraud features button
        if col_btn1.button("Set High Fraud"):
            for i in range(28):
                st.session_state[f"v_{i}"] = 0.0
            st.session_state["v_13"] = -6.5  # V14 strong fraud signal
            st.session_state["v_11"] = -5.2  # V12
            st.session_state["v_9"]  = -4.8  # V10
            st.session_state["v_3"]  = 4.5   # V4
        if col_btn2.button("Reset Zero"):
            for i in range(28):
                st.session_state[f"v_{i}"] = 0.0

        v_input = np.array([
            st.number_input(
                f"V{i+1}", 
                value=st.session_state.get(f"v_{i}", 0.0), 
                step=0.5, 
                key=f"v_{i}", 
                format="%.2f"
            )
            for i in range(28)
        ])

    score_btn = st.button("Score transaction", use_container_width=True)

    st.markdown("""
    <div style="margin-top:1rem; padding-top:0.8rem; border-top:1px solid var(--border); font-size:0.72rem; color:var(--muted);">
        Model: XGBoost (tuned)<br>Test Precision 0.879 · Recall 0.816 · F1 0.847
    </div>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
#  MAIN TABS
# ──────────────────────────────────────────────────────────────
tab_queue, tab_about = st.tabs(["🛡️ Review Queue", "About this project"])

with tab_queue:
    if score_btn or mode == "Advanced: raw V1–V28":
        p = score_transaction(v_input, amount_in, time_in)
        tier = risk_tier(p)
        color = tier_color(tier)
        pct_deg = int(p * 360)
        action = {
            "high": "Escalate for manual review — high confidence of fraud.",
            "review": "Flag for analyst review — inconclusive signal.",
            "safe": "No action needed — low fraud signal."
        }[tier]

        tier_label = {"safe": "LOW RISK", "review": "NEEDS REVIEW", "high": "HIGH RISK"}[tier]

        c1, c2 = st.columns([1, 1.4])
        with c1:
            st.html(f"""
            <div class="result-card">
                <div class="section-eyebrow">RISK SCORE</div>
                <div class="gauge-wrap">
                    <div class="gauge-ring" style="background: conic-gradient({color} {pct_deg}deg, var(--border) 0deg);">
                        <div class="gauge-inner">
                            <div class="gauge-num" style="color:{color};">{p*100:.0f}%</div>
                            <div class="gauge-tier" style="color:{color};">{tier_label}</div>
                        </div>
                    </div>
                </div>
                <div class="action-line">{action}</div>
            </div>
            """)
        with c2:
            st.html("""
            <div class="result-card" style="height:100%;">
                <div class="section-eyebrow">WHY NO FEATURE BREAKDOWN?</div>
                <div class="section-title" style="font-size:1rem; margin-bottom:0.6rem;">A real limitation, stated honestly</div>
                <div class="limitation-box">
                    The 28 underlying transaction features (V1–V28) are PCA-transformed and anonymized
                    for customer privacy — they don't map to real, nameable concepts like "merchant type"
                    or "location." This model flags fraud based on complex, non-linear combinations across
                    all 28 anonymized signals at once, not any single interpretable factor. Unlike the
                    Titanic or Telco Churn projects in this portfolio, a per-feature explanation genuinely
                    isn't available here — and pretending otherwise would be misleading.
                </div>
            </div>
            """)
        st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

    flagged_pct = (queue['Prob'] >= 0.30).mean() * 100
    avg_prob = queue['Prob'].mean() * 100

    st.html(f"""
    <div class="stat-grid">
        <div class="stat-card"><div class="stat-label">Transactions reviewed</div>
            <div class="stat-value">{len(queue)}</div><div class="stat-sub">current batch</div></div>
        <div class="stat-card"><div class="stat-label">Flagged for review</div>
            <div class="stat-value" style="color:var(--review)">{flagged_pct:.0f}%</div><div class="stat-sub">≥ 30% fraud probability</div></div>
        <div class="stat-card"><div class="stat-label">Avg. fraud probability</div>
            <div class="stat-value">{avg_prob:.1f}%</div><div class="stat-sub">across batch</div></div>
        <div class="stat-card"><div class="stat-label">Model F1 (test set)</div>
            <div class="stat-value" style="color:var(--accent)">0.847</div><div class="stat-sub">Precision 0.879 · Recall 0.816</div></div>
    </div>
    """)

    st.markdown("""
    <div class="section-eyebrow">TRIAGE ORDER</div>
    <div class="section-title">Active review queue</div>
    <div class="section-desc">Synthetic transactions, scored and ranked by fraud probability — the kind of list a review team would work through each shift.</div>
    """, unsafe_allow_html=True)

    rows_html = ""
    for _, r in queue.iterrows():
        rows_html += (
            f"<tr>"
            f"<td class='txn-id'>{r['Transaction ID']}</td>"
            f"<td class='mono'>{r['Time (s)']:,}</td>"
            f"<td class='mono'>${r['Amount']:.2f}</td>"
            f"<td>{risk_bar(r['Prob'])}{pill(r['Prob'])}</td>"
            f"</tr>"
        )

    st.html(f"""
    <table class="qtable">
        <thead>
            <tr><th>Transaction</th><th>Time (s)</th><th>Amount</th><th>Fraud risk</th></tr>
        </thead>
        <tbody>
            {rows_html}
        </tbody>
    </table>
    """)

    st.markdown("""
    <div style="margin-top:0.8rem;" class="disclaimer">
        These transactions are synthetically generated for demonstration — this is a portfolio project
        on a public dataset, not connected to any real institution's live transaction data.
    </div>
    """, unsafe_allow_html=True)


with tab_about:
    st.markdown("""
    <div class="about-block">
        <div class="section-eyebrow">THE PROBLEM</div>
        <div class="section-title">Why this exists</div>
        <p style="color:var(--muted); line-height:1.6;">
        Fraud makes up just <span class="metric-inline">0.17%</span> of transactions in this dataset.
        A model that catches fraud but drowns a review team in false alarms is not actually usable —
        this project builds a model that flags fraud reliably <i>without</i> making the review queue unworkable.
        </p>
    </div>

    <div class="about-block">
        <div class="section-eyebrow">DATASET</div>
        <div class="section-title">What it's trained on</div>
        <p style="color:var(--muted); line-height:1.6;">
        ULB Machine Learning Group's public Credit Card Fraud dataset — <span class="metric-inline">284,807</span>
        transactions, 28 features (V1–V28) anonymized via PCA for privacy, plus raw <span class="metric-inline">Time</span>
        and <span class="metric-inline">Amount</span> fields, which were left untransformed since neither is
        individually privacy-sensitive.
        </p>
    </div>

    <div class="about-block">
        <div class="section-eyebrow">KEY FINDING</div>
        <div class="section-title">High recall isn't automatically a good model</div>
        <p style="color:var(--muted); line-height:1.6;">
        Logistic Regression caught more fraud (Recall <span class="metric-inline">0.918</span>) than any
        other model tested — but generated <span class="metric-inline">1,389</span> false alarms. XGBoost
        caught slightly less fraud (Recall <span class="metric-inline">0.816</span>) with only
        <span class="metric-inline">10</span> false alarms. A review team investigating 1,389 false flags to
        find 90 real fraud cases would be overwhelmed — the more "accurate-looking" recall number wasn't
        actually the more useful model in practice.
        </p>
    </div>

    <div class="about-block">
        <div class="section-eyebrow">A DEBUGGING NOTE</div>
        <div class="section-title">When PCA breaks the usual checks</div>
        <p style="color:var(--muted); line-height:1.6;">
        Running the standard skew/spread checks across all 30 features revealed something odd — the same
        columns kept appearing as both "left-skewed" and "high spread." Investigating showed why: PCA-transformed
        features are mathematically centered to a mean of ~0, which makes coefficient-of-variation calculations
        (division by a near-zero mean) unstable and meaningless. Raw standard deviation was used instead for
        spread comparisons on the V-columns.
        </p>
    </div>

    <div class="about-block">
        <div class="section-eyebrow">FINAL MODEL</div>
        <div class="section-title">XGBoost, tuned via GridSearchCV</div>
        <p style="color:var(--muted); line-height:1.6;">
        Test set — <span class="metric-inline">Precision 0.879</span> · <span class="metric-inline">Recall 0.816</span>
        · <span class="metric-inline">F1 0.847</span>. Of 98 real fraud cases in the test set, 80 were caught,
        with only 11 false alarms.
        </p>
    </div>

    <div class="about-block">
        <div class="section-eyebrow">SOURCE</div>
        <div class="section-title">Code</div>
        <p style="color:var(--muted); line-height:1.6;">
        Full notebook, cleaning process, and model comparison:
        <a href="https://github.com/ravisingh110705-ml/credit-card-fraud-detection" target="_blank">github.com/ravisingh110705-ml/credit-card-fraud-detection</a>
        </p>
    </div>

    <div class="disclaimer">
        This is an educational / portfolio project built on a public dataset. It was not built for, or with,
        any real financial institution, and the review queue on the previous tab uses synthetically generated
        transactions for demonstration.
    </div>
    """, unsafe_allow_html=True)