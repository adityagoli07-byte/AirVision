"""Shared visual theme for the AEROLYTICS Streamlit dashboard."""

import streamlit as st


def apply_theme() -> None:
    """Apply the shared navy-and-emerald dashboard styling."""
    st.markdown(
        """
        <style>
        :root {
          --navy: #102a43; --navy-deep: #0b1f33; --emerald: #16866a;
          --mint: #e9f5f0; --ink: #183247; --muted: #687d8e;
          --surface: #ffffff; --canvas: #f4f7f8; --line: #e3eaed;
        }
        html, body, [class*="css"] { font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif; }
        .stApp { background: var(--canvas); color: var(--ink); }
        [data-testid="stHeader"] { background: rgba(244,247,248,.92); }
        [data-testid="stMainBlockContainer"] { padding-top: 2rem; max-width: 1440px; }
        h1, h2, h3 { font-family: 'Manrope', 'DM Sans', sans-serif; color: var(--navy) !important; letter-spacing: -.025em; }
        h1 { font-weight: 800 !important; }
        [data-testid="stSidebar"] { background: linear-gradient(180deg, var(--navy-deep), var(--navy)); border-right: 1px solid rgba(255,255,255,.08); }
        [data-testid="stSidebar"] * { color: #edf5f6; }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #c7d9de; }
        [data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.15); }
        .kpi-card { background: linear-gradient(145deg,#fff,#f8fbfa); border: 1px solid var(--line); border-top: 3px solid var(--emerald); border-radius: 16px; padding: 18px 20px; margin: 4px 0 14px; box-shadow: 0 5px 18px rgba(16,42,67,.055); transition: transform .18s ease, box-shadow .18s ease; }
        .kpi-card:hover { transform: translateY(-2px); box-shadow: 0 10px 24px rgba(16,42,67,.10); }
        .kpi-value { font-size: 1.9rem; line-height: 1.2; font-weight: 800; color: var(--navy); }
        .kpi-label { font-size: .76rem; color: var(--muted); text-transform: uppercase; letter-spacing: .09em; font-weight: 700; }
        .kpi-sub { font-size: .8rem; color: var(--muted); margin-top: 4px; }
        .section-header { font-size: 1.05rem; font-weight: 750; color: var(--navy); border-bottom: 1px solid var(--line); padding: 0 0 10px; margin: 24px 0 14px; }
        .main-header { background: radial-gradient(circle at 90% 10%,rgba(72,190,145,.24),transparent 32%), linear-gradient(125deg,var(--navy-deep),#174b55 72%,#16866a); color: #fff; padding: 30px 34px; border: 1px solid rgba(255,255,255,.12); border-radius: 20px; margin-bottom: 26px; box-shadow: 0 14px 34px rgba(11,31,51,.16); }
        .main-header h1 { color: #fff !important; margin: 0; font-size: 2.15rem; }
        .main-header p { color: #d2e5e3 !important; margin: 8px 0 0; }
        .insight-card { background: linear-gradient(135deg,#fff,var(--mint)); border: 1px solid #d6e9e1; border-left: 4px solid var(--emerald); border-radius: 14px; padding: 16px 18px; margin: 8px 0; }
        .insight-title { font-weight: 700; color: var(--navy); }
        .insight-value { font-size: 1.3rem; font-weight: 800; color: var(--emerald); }
        .insight-detail { font-size: .86rem; color: var(--muted); }
        div[data-testid="stMetric"] { background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 14px 16px; box-shadow: 0 4px 14px rgba(16,42,67,.045); }
        div[data-testid="stMetricLabel"] p { color: var(--muted); }
        div[data-testid="stMetricValue"] { color: var(--navy); }
        .stButton > button, .stDownloadButton > button { border-radius: 10px; border: 1px solid #c7ddd5; color: var(--navy); font-weight: 650; transition: all .18s ease; }
        .stButton > button:hover, .stDownloadButton > button:hover { border-color: var(--emerald); color: var(--emerald); transform: translateY(-1px); }
        div[data-baseweb="select"] > div, div[data-baseweb="input"] > div { border-radius: 10px; }
        [data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 12px; overflow: hidden; }
        @media (max-width: 700px) { [data-testid="stMainBlockContainer"] { padding: 1rem .8rem; } .main-header { padding: 22px; border-radius: 15px; } .main-header h1 { font-size: 1.7rem; } .kpi-card { padding: 15px; } }
        @media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition-duration: .01ms !important; scroll-behavior: auto !important; } }
        </style>
        """,
        unsafe_allow_html=True,
    )
