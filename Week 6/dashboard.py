import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Suggestion System",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────
# CSS — Clean light theme
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}
.stApp { background: #F5F6FA; }

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 1.8rem 2.5rem 3rem; max-width: 1280px; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E8EAF0;
}
section[data-testid="stSidebar"] .block-container { padding: 1.5rem 1.2rem; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #FFFFFF;
    border-radius: 10px;
    padding: 4px;
    gap: 2px;
    border: 1px solid #E8EAF0;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 7px;
    color: #888;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 13px;
    font-weight: 600;
    padding: 8px 22px;
    border: none;
}
.stTabs [aria-selected="true"] {
    background: #4F46E5 !important;
    color: #FFFFFF !important;
}
.stTabs [data-baseweb="tab-panel"] { padding-top: 20px; }

/* Metrics */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E8EAF0;
    border-radius: 12px;
    padding: 18px 20px !important;
}
[data-testid="stMetricValue"] {
    font-size: 26px !important;
    font-weight: 700 !important;
    color: #1A1A2E !important;
}
[data-testid="stMetricLabel"] {
    font-size: 11px !important;
    color: #9CA3AF !important;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    font-weight: 600 !important;
}

/* Dataframe */
.stDataFrame thead th {
    background: #F8F9FF !important;
    color: #6B7280 !important;
    font-size: 11px !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
.stDataFrame tbody td {
    font-size: 13px !important;
    color: #374151 !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] > div {
    border-radius: 8px !important;
    border-color: #E8EAF0 !important;
    background: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_dataset.csv")
    df['Items_List'] = df['Included_Items'].fillna('').apply(
        lambda x: [i.strip() for i in str(x).split('|')
                   if i.strip() and i.strip().lower() != 'none']
    )
    return df

@st.cache_resource
def generate_rules(df):
    transactions = df['Items_List'].tolist()
    te = TransactionEncoder()
    te_data = te.fit(transactions).transform(transactions)
    df_trans = pd.DataFrame(te_data, columns=te.columns_)
    freq  = apriori(df_trans, min_support=0.01, use_colnames=True)
    rules = association_rules(freq, metric="confidence", min_threshold=0.3)
    return rules[rules["lift"] >= 1].reset_index(drop=True)

def classify_user(row):
    if row["RAM_GB"] >= 16 and row["Final_Price"] > 80000:
        return "Premium"
    elif row["RAM_GB"] >= 8:
        return "Mid"
    return "Low"

df    = load_data()
rules = generate_rules(df)
tier_counts = df.apply(classify_user, axis=1).value_counts()

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="margin-bottom:20px;">
      <div style="font-size:20px; font-weight:700; color:#1A1A2E;">💻 SmartSuggest</div>
      <div style="font-size:12px; color:#9CA3AF; margin-top:2px;">HP Laptop Intelligence · MOVATE</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("**Dataset Overview**")
    st.markdown(f"""
    <div style="background:#F8F9FF; border:1px solid #E8EAF0; border-radius:10px;
                padding:14px 16px; margin-bottom:16px;">
      <div style="display:flex; justify-content:space-between; padding:5px 0;
                  border-bottom:1px solid #E8EAF0;">
        <span style="font-size:12px; color:#6B7280;">Total laptops</span>
        <span style="font-size:13px; font-weight:600; color:#1A1A2E;">{len(df):,}</span>
      </div>
      <div style="display:flex; justify-content:space-between; padding:5px 0;
                  border-bottom:1px solid #E8EAF0;">
        <span style="font-size:12px; color:#6B7280;">Association rules</span>
        <span style="font-size:13px; font-weight:600; color:#4F46E5;">{len(rules)}</span>
      </div>
      <div style="display:flex; justify-content:space-between; padding:5px 0;
                  border-bottom:1px solid #E8EAF0;">
        <span style="font-size:12px; color:#6B7280;">Min. support</span>
        <span style="font-size:13px; font-weight:600; color:#1A1A2E;">1%</span>
      </div>
      <div style="display:flex; justify-content:space-between; padding:5px 0;">
        <span style="font-size:12px; color:#6B7280;">Min. confidence</span>
        <span style="font-size:13px; font-weight:600; color:#1A1A2E;">100%</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**User Tier Split**")
    for tier, color, emoji in [("Premium","#7C3AED","💎"),
                                ("Mid","#2563EB","🚀"),
                                ("Low","#059669","📌")]:
        count = tier_counts.get(tier, 0)
        pct   = count / len(df) * 100
        st.markdown(f"""
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:10px;">
          <span style="font-size:14px;">{emoji}</span>
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
              <span style="font-size:12px; font-weight:600; color:#374151;">{tier}</span>
              <span style="font-size:12px; color:#6B7280;">{count:,} ({pct:.0f}%)</span>
            </div>
            <div style="background:#E8EAF0; border-radius:4px; height:5px;">
              <div style="background:{color}; width:{pct:.0f}%; height:5px; border-radius:4px;"></div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.markdown(
        '<div style="font-size:11px; color:#C0C4D0; text-align:center;">MOVATE Internship · Week 6</div>',
        unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# PAGE HEADER
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:24px;">
  <h1 style="font-size:26px; font-weight:700; color:#1A1A2E; margin:0; letter-spacing:-0.02em;">
    Smart Suggestion System
  </h1>
  <p style="font-size:14px; color:#6B7280; margin:4px 0 0;">
    Apriori cross-sell &nbsp;·&nbsp; Rule-based upsell &nbsp;·&nbsp;
    Survey population overlay &nbsp;·&nbsp; 53 HP users
  </p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([
    "💡  Recommendations",
    "📊  Survey Overlay",
    "🔍  Association Rules",
])


# ══════════════════════════════════════════════════════════════
# TAB 1 — RECOMMENDATIONS  (Notebook cells 9–12)
# ══════════════════════════════════════════════════════════════
with tab1:

    selected_name = st.selectbox(
        "Select a laptop from the HP catalog",
        options=df['Name'].unique(),
    )
    laptop = df[df['Name'] == selected_name].iloc[0]
    tier   = classify_user(laptop)

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    # Tier banner
    tier_cfg = {
        "Premium": ("#7C3AED","#F5F3FF","#DDD6FE","💎","Premium User"),
        "Mid":     ("#2563EB","#EFF6FF","#BFDBFE","🚀","Mid-Level User"),
        "Low":     ("#059669","#F0FDF4","#BBF7D0","📌","Low-Level User"),
    }
    tc = tier_cfg[tier]
    st.markdown(f"""
    <div style="background:{tc[1]}; border:1px solid {tc[2]}; border-radius:10px;
                padding:14px 20px; margin-bottom:20px; display:flex; align-items:center; gap:14px;">
      <span style="font-size:24px;">{tc[3]}</span>
      <div>
        <div style="font-size:14px; font-weight:700; color:{tc[0]};">{tc[4]}</div>
        <div style="font-size:12px; color:#6B7280; margin-top:3px;">
          {laptop['RAM_GB']} GB RAM &nbsp;·&nbsp; {laptop['Storage_GB']} GB Storage
          &nbsp;·&nbsp; {laptop['Processor_Level']} &nbsp;·&nbsp; ₹{laptop['Final_Price']:,.0f}
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col_up, col_cross = st.columns(2)

    # ── Upsell ───────────────────────────────────────────────
    with col_up:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:12px;">
                        📈 Upsell — Hardware Optimization</div>""",
                    unsafe_allow_html=True)

        if tier == "Premium":
            cards = [
                ("✨","#7C3AED","#F5F3FF","#DDD6FE",
                 "Top-tier system","Hardware meets all professional standards"),
                ("🎯","#7C3AED","#F5F3FF","#DDD6FE",
                 "Focus on accessories","Maximize productivity with peripherals"),
            ]
        elif tier == "Mid":
            cards = []
            if laptop['RAM_GB'] < 16:
                cards.append(("🧠","#2563EB","#EFF6FF","#BFDBFE",
                               "RAM Upgrade → 16GB",
                               "PRO-TIP: Helps in heavy multitasking"))
            cards.append(("⚡","#2563EB","#EFF6FF","#BFDBFE",
                           "Processor → i7 / Ryzen 7",
                           "Better for creative workloads"))
            if laptop['Storage_GB'] < 512:
                cards.append(("💾","#2563EB","#EFF6FF","#BFDBFE",
                               "Storage → 512 GB+",
                               "Recommended for modern apps"))
        else:
            cards = [
                ("⚡","#059669","#F0FDF4","#BBF7D0",
                 "RAM Upgrade → 16GB",
                 "URGENT — 2× performance boost"),
                ("💾","#059669","#F0FDF4","#BBF7D0",
                 "Switch to NVMe SSD",
                 "UPGRADE — 5× faster boot times"),
                ("🔋","#059669","#F0FDF4","#BBF7D0",
                 "Battery Replacement",
                 "Extend daily usage time"),
            ]

        for emoji, color, bg, border, title, sub in cards:
            st.markdown(f"""
            <div style="background:{bg}; border:1px solid {border}; border-radius:10px;
                        padding:14px 16px; margin-bottom:10px;
                        display:flex; align-items:flex-start; gap:12px;">
              <span style="font-size:20px; margin-top:2px;">{emoji}</span>
              <div>
                <div style="font-size:13px; font-weight:600; color:{color};">{title}</div>
                <div style="font-size:12px; color:#6B7280; margin-top:2px;">{sub}</div>
              </div>
            </div>
            """, unsafe_allow_html=True)

    # ── Cross-sell ───────────────────────────────────────────
    with col_cross:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:12px;">
                        🎁 Cross-sell — Recommended Accessories</div>""",
                    unsafe_allow_html=True)

        current_acc = list(laptop['Items_List'])
        suggested = []

        # Sort rules by lift (stronger recommendations first)
        sorted_rules = rules.sort_values(by="lift", ascending=False)

        for _, rule in sorted_rules.iterrows():
            if len(set(rule['antecedents']).intersection(set(current_acc))) > 0:
                for item in rule['consequents']:
                    if item not in current_acc and item not in suggested:
                        suggested.append(item)

        # Smart fallback (dynamic, not static)
        if len(suggested) == 0:
            all_items = [item for sublist in df['Items_List'] for item in sublist]
            common_items = pd.Series(all_items).value_counts().index.tolist()
            
            for item in common_items:
                if item not in current_acc:
                    suggested.append(item)
                if len(suggested) >= 3:
                    break

        # Limit to top 3
        suggested = suggested[:3]

        icon_map = {
            "mouse":"🖱️","bag":"🎒","backpack":"🎒","hub":"🔌",
            "office":"📄","365":"📄","xbox":"🎮","keyboard":"⌨️",
            "stand":"🪜","ssd":"📀","hard":"📀","cooling":"🌬️",
        }
        color_map = {
            "mouse":"#4F46E5","bag":"#059669","backpack":"#059669","hub":"#D97706",
            "office":"#2563EB","365":"#2563EB","xbox":"#16A34A","keyboard":"#7C3AED",
            "stand":"#EA580C","ssd":"#0891B2","hard":"#0891B2","cooling":"#0891B2",
        }

        def get_icon_color(name):
            nl = name.lower()
            for key in icon_map:
                if key in nl:
                    return icon_map[key], color_map[key]
            return "📦", "#6B7280"

        for i, item in enumerate(suggested[:3], 1):
            icon, color = get_icon_color(item)
            short = item[:65] + "…" if len(item) > 65 else item
            st.markdown(f"""
            <div style="background:#FFFFFF; border:1px solid #E8EAF0; border-radius:10px;
                        padding:14px 16px; margin-bottom:10px;
                        display:flex; align-items:center; gap:14px;">
              <div style="width:40px; height:40px; background:#F8F9FF; border-radius:9px;
                          display:flex; align-items:center; justify-content:center;
                          font-size:18px; border:1px solid #E8EAF0; flex-shrink:0;">{icon}</div>
              <div>
                <div style="font-size:11px; font-weight:700; color:{color};
                            letter-spacing:0.06em; text-transform:uppercase;">
                  Recommendation {i}
                </div>
                <div style="font-size:13px; color:#374151; font-weight:500;
                            line-height:1.4; margin-top:2px;">{short}</div>
              </div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 2 — SURVEY OVERLAY  (Notebook cells 13–14)
# ══════════════════════════════════════════════════════════════
with tab2:

    POPULATION = 53
    CONVERSION = 0.20
    MKTG_COST  = 100000

    # Exact data from notebook cell 14
    acc_data = [
        ["Wireless Mouse",   19, 1200],
        ["Laptop Bag",       24, 2500],
        ["Laptop Stand",     26, 2000],
        ["Cooling Pad",      24, 1500],
        ["External Storage", 26, 5000],
    ]
    df_acc = pd.DataFrame(acc_data, columns=["Item", "Opportunity", "Price"])
    df_acc["Est. Buyers"]  = (df_acc["Opportunity"] * CONVERSION).round(1)
    df_acc["Revenue (₹)"]  = (df_acc["Est. Buyers"] * df_acc["Price"]).astype(int)

    up_data = [
        ["Processor Upgrade (i7)", 15, 12000],
        ["Battery Replacement",    13,  3000],
        ["RAM Upgrade (16GB)",     11,  4000],
        ["Storage (NVMe SSD)",     10,  5000],
        ["GPU Upgrade",             4, 25000],
    ]
    df_up = pd.DataFrame(up_data, columns=["Item", "Survey Hits", "Price"])
    df_up["Est. Buyers"]  = (df_up["Survey Hits"] * CONVERSION).round(1)
    df_up["Revenue (₹)"]  = (df_up["Est. Buyers"] * df_up["Price"]).astype(int)

    total_acc_rev = int(df_acc["Revenue (₹)"].sum())
    total_up_rev  = int(df_up["Revenue (₹)"].sum())
    total_rev     = total_acc_rev + total_up_rev
    roi           = (total_rev - MKTG_COST) / MKTG_COST * 100
    gap           = MKTG_COST - total_rev

    # Method explainer
    st.markdown("""
    <div style="background:#F8F9FF; border:1px solid #E8EAF0; border-radius:10px;
                padding:16px 20px; margin-bottom:20px;">
      <div style="font-size:13px; font-weight:600; color:#1A1A2E; margin-bottom:8px;">
        Survey Population: 53 users &nbsp;·&nbsp; How revenue is estimated
      </div>
      <div style="display:flex; gap:32px; flex-wrap:wrap;">
        <div style="font-size:12px; color:#6B7280;">
          <span style="color:#4F46E5; font-weight:600;">Opportunity</span>
          = users who want item but don't own it yet
        </div>
        <div style="font-size:12px; color:#6B7280;">
          <span style="color:#4F46E5; font-weight:600;">Revenue</span>
          = Opportunity × 20% conversion × item price
        </div>
        <div style="font-size:12px; color:#6B7280;">
          <span style="color:#4F46E5; font-weight:600;">ROI</span>
          = (Total Revenue − ₹1,00,000) / ₹1,00,000
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # KPIs
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.metric("Survey Population", f"{POPULATION} users", "HP laptop owners")
    with k2:
        st.metric("Cross-sell Revenue", f"₹{total_acc_rev:,}", f"{len(df_acc)} accessories")
    with k3:
        st.metric("Upsell Revenue", f"₹{total_up_rev:,}", f"{len(df_up)} upgrades")
    with k4:
        st.metric("Estimated ROI", f"{roi:.1f}%",
                  f"Gap ₹{gap:,}" if roi < 0 else "Profitable ✅")

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # Charts
    col_c1, col_c2 = st.columns(2)

    with col_c1:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:10px;">
                        🛍️ Cross-sell — Opportunity & Revenue</div>""",
                    unsafe_allow_html=True)

        fig1 = go.Figure()
        fig1.add_trace(go.Bar(
            name=f"Opportunity (of {POPULATION} users)",
            x=df_acc["Item"],
            y=df_acc["Opportunity"],
            marker_color="#C7D2FE",
            text=df_acc["Opportunity"].astype(str) + " users",
            textposition="inside",
            textfont=dict(size=11, color="#3730A3"),
        ))
        fig1.add_trace(go.Scatter(
            name="Revenue (₹)",
            x=df_acc["Item"],
            y=df_acc["Revenue (₹)"],
            yaxis="y2",
            mode="lines+markers",
            line=dict(color="#059669", width=2.5),
            marker=dict(size=8, color="#059669",
                        line=dict(color="white", width=2)),
        ))
        fig1.update_layout(
            yaxis=dict(title="Opportunity (users)", gridcolor="#F3F4F6",
                       zeroline=False, color="#9CA3AF"),
            yaxis2=dict(title="Revenue (₹)", overlaying="y", side="right",
                        gridcolor="#F3F4F6", zeroline=False, color="#9CA3AF",
                        tickformat=",.0f"),
            plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
            font=dict(family="Plus Jakarta Sans", color="#6B7280", size=11),
            legend=dict(orientation="h", y=-0.30, font=dict(size=10),
                        bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=0, r=0, t=8, b=50),
            height=300,
            xaxis=dict(gridcolor="#F3F4F6", tickfont=dict(size=10)),
        )
        st.plotly_chart(fig1, use_container_width=True,
                        config={"displayModeBar": False})

    with col_c2:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:10px;">
                        ⚡ Upsell — Survey Hits & Revenue Potential</div>""",
                    unsafe_allow_html=True)

        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            name="Survey Hits",
            x=df_up["Item"],
            y=df_up["Survey Hits"],
            marker_color="#C7D2FE",
            text=df_up["Survey Hits"].astype(str) + " hits",
            textposition="inside",
            textfont=dict(size=11, color="#3730A3"),
        ))
        fig2.add_trace(go.Scatter(
            name="Revenue (₹)",
            x=df_up["Item"],
            y=df_up["Revenue (₹)"],
            yaxis="y2",
            mode="lines+markers",
            line=dict(color="#D97706", width=2.5),
            marker=dict(size=8, color="#D97706",
                        line=dict(color="white", width=2)),
        ))
        fig2.update_layout(
            yaxis=dict(title="Survey Hits", gridcolor="#F3F4F6",
                       zeroline=False, color="#9CA3AF"),
            yaxis2=dict(title="Revenue (₹)", overlaying="y", side="right",
                        gridcolor="#F3F4F6", zeroline=False, color="#9CA3AF",
                        tickformat=",.0f"),
            plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
            font=dict(family="Plus Jakarta Sans", color="#6B7280", size=11),
            legend=dict(orientation="h", y=-0.30, font=dict(size=10),
                        bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=0, r=0, t=8, b=50),
            height=300,
            xaxis=dict(gridcolor="#F3F4F6", tickfont=dict(size=10)),
        )
        st.plotly_chart(fig2, use_container_width=True,
                        config={"displayModeBar": False})

    # Detail tables
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    col_t1, col_t2 = st.columns(2)

    with col_t1:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:8px;">
                        Cross-sell Detail</div>""", unsafe_allow_html=True)
        disp_acc = df_acc.copy()
        disp_acc["Price"]       = disp_acc["Price"].apply(lambda v: f"₹{v:,}")
        disp_acc["Revenue (₹)"] = disp_acc["Revenue (₹)"].apply(lambda v: f"₹{v:,}")
        st.dataframe(disp_acc, use_container_width=True, hide_index=True)

    with col_t2:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:8px;">
                        Upsell Detail</div>""", unsafe_allow_html=True)
        disp_up = df_up.copy()
        disp_up["Price"]       = disp_up["Price"].apply(lambda v: f"₹{v:,}")
        disp_up["Revenue (₹)"] = disp_up["Revenue (₹)"].apply(lambda v: f"₹{v:,}")
        st.dataframe(disp_up, use_container_width=True, hide_index=True)

    # Final summary — mirrors notebook print block exactly
    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    result_bg     = "#F0FDF4" if total_rev > MKTG_COST else "#FFF7ED"
    result_border = "#BBF7D0" if total_rev > MKTG_COST else "#FED7AA"
    result_color  = "#15803D" if total_rev > MKTG_COST else "#C2410C"
    result_icon   = "✅" if total_rev > MKTG_COST else "⚠️"
    result_text   = "PROJECTION IS PROFITABLE" if total_rev > MKTG_COST \
                    else f"GAP OF ₹{gap:,} TO REACH BREAK-EVEN"

    st.markdown(f"""
    <div style="background:{result_bg}; border:1px solid {result_border};
                border-radius:12px; padding:22px 26px;">
      <div style="display:flex; align-items:center; gap:20px; flex-wrap:wrap;">
        <div style="text-align:center; min-width:130px;">
          <div style="font-size:11px; color:#6B7280; text-transform:uppercase;
                      letter-spacing:0.07em; font-weight:600; margin-bottom:4px;">
            Total Revenue
          </div>
          <div style="font-size:24px; font-weight:700; color:#1A1A2E;">₹{total_rev:,}</div>
        </div>
        <div style="font-size:22px; color:#D1D5DB; font-weight:300;">−</div>
        <div style="text-align:center; min-width:130px;">
          <div style="font-size:11px; color:#6B7280; text-transform:uppercase;
                      letter-spacing:0.07em; font-weight:600; margin-bottom:4px;">
            Marketing Cost
          </div>
          <div style="font-size:24px; font-weight:700; color:#1A1A2E;">₹{MKTG_COST:,}</div>
        </div>
        <div style="font-size:22px; color:#D1D5DB; font-weight:300;">=</div>
        <div style="text-align:center; min-width:110px;">
          <div style="font-size:11px; color:#6B7280; text-transform:uppercase;
                      letter-spacing:0.07em; font-weight:600; margin-bottom:4px;">
            ROI
          </div>
          <div style="font-size:24px; font-weight:700; color:{result_color};">{roi:.1f}%</div>
        </div>
        <div style="flex:1; min-width:200px;">
          <div style="background:white; border:1px solid {result_border}; border-radius:8px;
                      padding:12px 16px; font-size:13px; font-weight:600; color:{result_color};">
            {result_icon} {result_text}
          </div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 3 — ASSOCIATION RULES  (Notebook cells 6–7)
# ══════════════════════════════════════════════════════════════
with tab3:

    col_meta, col_table = st.columns([1, 2])

    with col_meta:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:12px;">
                        Algorithm Parameters</div>""", unsafe_allow_html=True)

        for label, val, desc, is_accent in [
            ("Min. Support",    "1%",          "Item appears in ≥1% of listings", False),
            ("Min. Confidence", "100%",         "Always co-bundled together",       False),
            ("Min. Lift",       "≥ 1.0",        "Non-random association",           False),
            ("Rules Found",     str(len(rules)),"Strong cross-sell signals",        True),
        ]:
            color = "#4F46E5" if is_accent else "#1A1A2E"
            st.markdown(f"""
            <div style="background:#FFFFFF; border:1px solid #E8EAF0; border-radius:10px;
                        padding:14px 16px; margin-bottom:8px;">
              <div style="font-size:11px; color:#9CA3AF; text-transform:uppercase;
                          letter-spacing:0.06em; font-weight:600;">{label}</div>
              <div style="font-size:22px; font-weight:700; color:{color}; margin:3px 0;">{val}</div>
              <div style="font-size:11px; color:#9CA3AF;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("""
        <div style="background:#FFF7ED; border:1px solid #FED7AA; border-radius:10px;
                    padding:12px 14px; margin-top:4px; font-size:12px; color:#92400E; line-height:1.6;">
          ⚠️ <strong>Data note:</strong> Rules are derived from HP's bundled accessory catalog
          (manufacturer co-packaging), not actual customer purchase history.
        </div>
        """, unsafe_allow_html=True)

    with col_table:
        st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                        text-transform:uppercase; color:#9CA3AF; margin-bottom:12px;">
                        Discovered Rules (Confidence = 1.0, Lift ≥ 1)</div>""",
                    unsafe_allow_html=True)

        if not rules.empty:
            disp_r = rules[['antecedents','consequents','support','confidence','lift']].copy()
            disp_r['antecedents'] = disp_r['antecedents'].apply(lambda x: ', '.join(list(x)))
            disp_r['consequents'] = disp_r['consequents'].apply(lambda x: ', '.join(list(x)))
            disp_r['support']     = disp_r['support'].round(4)
            disp_r['lift']        = disp_r['lift'].round(3)
            disp_r.columns = ["If Customer Has →", "Always Recommend →",
                               "Support", "Confidence", "Lift"]
            st.dataframe(disp_r, use_container_width=True, hide_index=True, height=300)

            st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
            st.markdown("""<div style="font-size:11px; font-weight:700; letter-spacing:0.08em;
                            text-transform:uppercase; color:#9CA3AF; margin-bottom:10px;">
                            Lift Score per Rule</div>""", unsafe_allow_html=True)

            rule_labels = [
                (", ".join(list(r['antecedents'])[:1]) +
                 " → " +
                 ", ".join(list(r['consequents'])[:1]))[:52]
                for _, r in rules.iterrows()
            ]
            lift_colors = ["#4F46E5" if v == rules['lift'].max() else "#A5B4FC"
                           for v in rules['lift']]

            fig3 = go.Figure(go.Bar(
                x=rules['lift'].values,
                y=rule_labels,
                orientation='h',
                marker_color=lift_colors,
                text=rules['lift'].round(2).astype(str),
                textposition="outside",
                textfont=dict(size=10, color="#6B7280"),
            ))
            fig3.update_layout(
                height=max(180, len(rules) * 38),
                plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
                font=dict(family="Plus Jakarta Sans", color="#6B7280", size=11),
                margin=dict(l=0, r=50, t=4, b=4),
                xaxis=dict(gridcolor="#F3F4F6", title="Lift Score", zeroline=False),
                yaxis=dict(gridcolor="#F3F4F6", tickfont=dict(size=10)),
                showlegend=False,
            )
            st.plotly_chart(fig3, use_container_width=True,
                            config={"displayModeBar": False})
        else:
            st.info("No rules found with confidence = 1.0 and lift ≥ 1.")


# ─────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-top:40px; padding-top:16px; border-top:1px solid #E8EAF0;
     display:flex; justify-content:space-between;">
  <span style="font-size:11px; color:#C0C4D0;">
    Smart Suggestion System · MOVATE Internship Week 6
  </span>
  <span style="font-size:11px; color:#C0C4D0;">
    Apriori + Rule-based Upsell + Survey Population Overlay
  </span>
</div>
""", unsafe_allow_html=True)