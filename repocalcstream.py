import streamlit as st

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="REPO Calculator",
    page_icon="📊",
    layout="centered",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'IBM Plex Sans', sans-serif;
    }

    /* Dark background for the whole app */
    .stApp {
        background-color: #0d1117;
        color: #e6edf3;
    }

    /* Header banner */
    .header-banner {
        background: linear-gradient(135deg, #161b22 0%, #1c2333 100%);
        border: 1px solid #30363d;
        border-left: 4px solid #58a6ff;
        border-radius: 6px;
        padding: 24px 28px;
        margin-bottom: 28px;
    }
    .header-banner h1 {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 1.7rem;
        font-weight: 600;
        color: #58a6ff;
        margin: 0 0 4px 0;
        letter-spacing: -0.5px;
    }
    .header-banner p {
        color: #8b949e;
        font-size: 0.875rem;
        margin: 0;
        font-weight: 300;
    }

    /* Section labels */
    .section-label {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #8b949e;
        margin: 24px 0 12px 0;
        padding-bottom: 6px;
        border-bottom: 1px solid #21262d;
    }

    /* Result cards */
    .result-card {
        background: #161b22;
        border: 1px solid #30363d;
        border-radius: 6px;
        padding: 20px 24px;
        margin-bottom: 12px;
    }
    .result-card .label {
        font-size: 0.75rem;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 6px;
    }
    .result-card .value {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 1.5rem;
        font-weight: 600;
        color: #58a6ff;
    }
    .result-card .value.green  { color: #3fb950; }
    .result-card .value.yellow { color: #d29922; }
    .result-card .value.red    { color: #f85149; }
    .result-card .value.white  { color: #e6edf3; }

    /* Breakdown table */
    .breakdown-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 8px 0;
        border-bottom: 1px solid #21262d;
        font-size: 0.875rem;
    }
    .breakdown-row:last-child { border-bottom: none; }
    .breakdown-row .b-label { color: #8b949e; }
    .breakdown-row .b-value {
        font-family: 'IBM Plex Mono', monospace;
        color: #e6edf3;
    }

    /* Streamlit widget overrides */
    div[data-baseweb="select"] > div {
        background-color: #161b22 !important;
        border-color: #30363d !important;
        color: #e6edf3 !important;
    }
    .stNumberInput input, .stTextInput input {
        background-color: #161b22 !important;
        border-color: #30363d !important;
        color: #e6edf3 !important;
        font-family: 'IBM Plex Mono', monospace !important;
    }
    .stButton > button {
        background-color: #1f6feb !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 6px !important;
        font-family: 'IBM Plex Sans', sans-serif !important;
        font-weight: 600 !important;
        padding: 10px 28px !important;
        width: 100% !important;
        margin-top: 8px !important;
        transition: background 0.2s ease !important;
    }
    .stButton > button:hover {
        background-color: #388bfd !important;
    }
    div[data-testid="stSelectbox"] label,
    div[data-testid="stNumberInput"] label {
        color: #8b949e !important;
        font-size: 0.8rem !important;
        font-weight: 400 !important;
    }
    .stAlert {
        background-color: #161b22 !important;
        border-color: #f85149 !important;
        color: #f85149 !important;
    }
</style>
""", unsafe_allow_html=True)


# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-banner">
    <h1>⬡ REPO CALCULATOR</h1>
    <p>Securitized Products · Haircut · Levered Yield · Borrowed Amount</p>
</div>
""", unsafe_allow_html=True)


# ── Core logic (your existing functions, unchanged) ────────────────────────────
def derive_market_values(original_face, factor, market_price, sofr_rate, repo_spread):
    current_face = original_face * factor
    market_value = current_face * (market_price / 100)
    repo_rate    = sofr_rate + (repo_spread / 100)   # bps → %
    return current_face, market_value, repo_rate


# ── Calculation selector ───────────────────────────────────────────────────────
st.markdown('<div class="section-label">Select Calculation</div>', unsafe_allow_html=True)
calc_type = st.selectbox(
    "",
    ["Calculate Haircut", "Calculate Borrowed Amount", "Calculate Levered Yield"],
    label_visibility="collapsed",
)

# ── Common inputs ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Collateral Inputs</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    original_face = st.number_input("Original Face Value ($)", min_value=0.0, value=0.0, step=1000.0, format="%.2f")
    market_price  = st.number_input("Market Price (e.g. 105.77)", min_value=0.0, value=100.0, step=0.01, format="%.4f")
with col2:
    factor        = st.number_input("Factor", min_value=0.0, value=1.0, step=0.0001, format="%.4f")
    sofr_rate     = st.number_input("1Mo SOFR Rate (%)", min_value=0.0, value=0.0, step=0.01, format="%.4f")

repo_spread = st.number_input("Repo Spread (bps)", min_value=0.0, value=0.0, step=1.0, format="%.1f")

# ── Calculation-specific inputs ────────────────────────────────────────────────
st.markdown('<div class="section-label">Calculation Inputs</div>', unsafe_allow_html=True)

if calc_type == "Calculate Haircut":
    borrowed_amount_input = st.number_input("Borrowed Amount ($)", min_value=0.0, value=0.0, step=1000.0, format="%.2f")

elif calc_type == "Calculate Borrowed Amount":
    haircut_input = st.number_input("Haircut (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.01, format="%.2f")

elif calc_type == "Calculate Levered Yield":
    col3, col4 = st.columns(2)
    with col3:
        asset_yield_input = st.number_input("Asset Yield (%)", min_value=0.0, value=0.0, step=0.01, format="%.4f")
    with col4:
        haircut_input = st.number_input("Haircut (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.01, format="%.2f")

# ── Calculate button ───────────────────────────────────────────────────────────
st.markdown("")
run = st.button("Calculate")

# ── Results ────────────────────────────────────────────────────────────────────
if run:
    current_face, market_value, repo_rate = derive_market_values(
        original_face, factor, market_price, sofr_rate, repo_spread
    )

    st.markdown('<div class="section-label">Results</div>', unsafe_allow_html=True)

    # ── Haircut ──
    if calc_type == "Calculate Haircut":
        if market_value == 0:
            st.error("Market value is zero — please check your inputs.")
        else:
            haircut = 1 - (borrowed_amount_input / market_value)
            rev_haircut = 1 - haircut

            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"""
                <div class="result-card">
                    <div class="label">Repo Haircut</div>
                    <div class="value green">{haircut:.2%}</div>
                </div>""", unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class="result-card">
                    <div class="label">Reverse Repo Haircut</div>
                    <div class="value yellow">{rev_haircut:.2%}</div>
                </div>""", unsafe_allow_html=True)

            st.markdown(f"""
            <div class="result-card">
                <div class="breakdown-row"><span class="b-label">Current Balance</span><span class="b-value">${current_face:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Market Value</span><span class="b-value">${market_value:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Borrowed Amount</span><span class="b-value">${borrowed_amount_input:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Repo Rate</span><span class="b-value">{repo_rate:.4f}%</span></div>
            </div>""", unsafe_allow_html=True)

    # ── Borrowed Amount ──
    elif calc_type == "Calculate Borrowed Amount":
        haircut_dec     = haircut_input / 100
        borrowed_amount = market_value * (1 - haircut_dec)
        equity          = market_value * haircut_dec

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"""
            <div class="result-card">
                <div class="label">Borrowed Amount</div>
                <div class="value green">${borrowed_amount:,.2f}</div>
            </div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""
            <div class="result-card">
                <div class="label">Equity (Own $)</div>
                <div class="value white">${equity:,.2f}</div>
            </div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="result-card">
            <div class="breakdown-row"><span class="b-label">Current Balance</span><span class="b-value">${current_face:,.2f}</span></div>
            <div class="breakdown-row"><span class="b-label">Market Value</span><span class="b-value">${market_value:,.2f}</span></div>
            <div class="breakdown-row"><span class="b-label">Haircut</span><span class="b-value">{haircut_input:.2f}%</span></div>
            <div class="breakdown-row"><span class="b-label">Repo Rate</span><span class="b-value">{repo_rate:.4f}%</span></div>
        </div>""", unsafe_allow_html=True)

    # ── Levered Yield ──
    elif calc_type == "Calculate Levered Yield":
        haircut_dec     = haircut_input / 100
        borrowed_amount = market_value * (1 - haircut_dec)
        equity          = market_value * haircut_dec

        if equity == 0:
            st.error("Equity is zero (haircut = 0%) — levered yield is undefined.")
        else:
            gross_income    = (asset_yield_input / 100) * market_value
            financing_cost  = (repo_rate / 100) * borrowed_amount
            net_income      = gross_income - financing_cost
            levered_yield   = net_income / equity

            color = "green" if levered_yield >= 0 else "red"

            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"""
                <div class="result-card">
                    <div class="label">Levered Yield</div>
                    <div class="value {color}">{levered_yield:.2%}</div>
                </div>""", unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class="result-card">
                    <div class="label">Net Income</div>
                    <div class="value white">${net_income:,.2f}</div>
                </div>""", unsafe_allow_html=True)

            st.markdown(f"""
            <div class="result-card">
                <div class="breakdown-row"><span class="b-label">Current Balance</span><span class="b-value">${current_face:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Market Value</span><span class="b-value">${market_value:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Borrowed Amount</span><span class="b-value">${borrowed_amount:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Equity</span><span class="b-value">${equity:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Repo Rate</span><span class="b-value">{repo_rate:.4f}%</span></div>
                <div class="breakdown-row"><span class="b-label">Gross Income</span><span class="b-value">${gross_income:,.2f}</span></div>
                <div class="breakdown-row"><span class="b-label">Financing Cost</span><span class="b-value">${financing_cost:,.2f}</span></div>
            </div>""", unsafe_allow_html=True)
