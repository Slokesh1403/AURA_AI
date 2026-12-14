
import html
import streamlit as st


def apply_theme():

    st.markdown(
        """
        <style>

        :root {
            --aura-bg: #0b1020;
            --aura-sidebar: #10182a;
            --aura-card: #151f33;
            --aura-card-hover: #1b2942;
            --aura-border: #26354d;
            --aura-text: #f1f5f9;
            --aura-muted: #94a3b8;
            --aura-primary: #8b5cf6;
            --aura-blue: #3b82f6;
            --aura-cyan: #06b6d4;
            --aura-green: #10b981;
        }

        /* Application background */

        .stApp {
            background:
                radial-gradient(
                    ellipse at 15% 0%,
                    rgba(91, 55, 180, 0.13),
                    transparent 35%
                ),
                var(--aura-bg);
            color: var(--aura-text);
        }

        .main .block-container {
            max-width: 1450px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        /* Typography */

        html, body, [class*="css"] {
            font-family: Inter, -apple-system,
                BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        h1, h2, h3 {
            color: var(--aura-text) !important;
            letter-spacing: -0.5px;
            font-weight: 700 !important;
        }

        /* Sidebar */

        section[data-testid="stSidebar"] {
            background: var(--aura-sidebar);
            border-right: 1px solid var(--aura-border);
        }

        section[data-testid="stSidebar"] > div {
            padding-top: 1.5rem;
        }

        section[data-testid="stSidebar"] [data-testid="stRadio"] label {
            padding: 0.45rem 0.65rem;
            border-radius: 9px;
        }

        section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
            background: var(--aura-card-hover);
        }

        /* Buttons */

        .stButton > button {
            background: linear-gradient(
                120deg,
                var(--aura-primary),
                var(--aura-blue)
            );
            color: white;
            border: 1px solid transparent;
            border-radius: 10px;
            padding: 0.55rem 1rem;
            font-weight: 600;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            border-color: #a78bfa;
            box-shadow: 0 5px 20px rgba(124, 58, 237, 0.2);
            transform: translateY(-1px);
        }

        .stButton > button:disabled {
            opacity: 0.5;
        }

        /* Inputs */

        .stTextInput input,
        .stTextArea textarea,
        .stNumberInput input {
            background: var(--aura-card);
            color: var(--aura-text);
            border: 1px solid var(--aura-border);
            border-radius: 10px;
        }

        [data-baseweb="select"] > div {
            background: var(--aura-card);
            border-color: var(--aura-border);
            border-radius: 10px;
        }

        /* File uploader */

        [data-testid="stFileUploader"] {
            background: var(--aura-card);
            border: 1px dashed #475569;
            border-radius: 14px;
            padding: 12px;
        }

        /* Metrics */

        [data-testid="stMetric"] {
            background: linear-gradient(
                145deg,
                #18243a,
                #121c30
            );
            border: 1px solid var(--aura-border);
            border-radius: 14px;
            padding: 18px;
        }

        [data-testid="stMetricLabel"] {
            color: var(--aura-muted);
        }

        [data-testid="stMetricValue"] {
            color: var(--aura-text);
        }

        /* Chat */

        [data-testid="stChatMessage"] {
            background: var(--aura-card);
            border: 1px solid var(--aura-border);
            border-radius: 14px;
            padding: 14px;
            margin-bottom: 12px;
        }

        /* Expanders */

        [data-testid="stExpander"] {
            background: rgba(21, 31, 51, 0.8);
            border: 1px solid var(--aura-border);
            border-radius: 12px;
        }

        /* Dataframes */

        [data-testid="stDataFrame"] {
            border: 1px solid var(--aura-border);
            border-radius: 12px;
            overflow: hidden;
        }

        /* Tabs */

        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
            border-bottom: 1px solid var(--aura-border);
        }

        .stTabs [data-baseweb="tab"] {
            background: transparent;
            color: var(--aura-muted);
        }

        .stTabs [aria-selected="true"] {
            color: #c4b5fd !important;
            border-bottom-color: var(--aura-primary) !important;
        }

        /* Alerts and dividers */

        [data-testid="stAlert"] {
            border-radius: 12px;
        }

        hr {
            border-color: var(--aura-border);
        }

        /* Scrollbar */

        ::-webkit-scrollbar {
            width: 7px;
            height: 7px;
        }

        ::-webkit-scrollbar-track {
            background: var(--aura-bg);
        }

        ::-webkit-scrollbar-thumb {
            background: #334155;
            border-radius: 10px;
        }

        /* Footer */

        footer {
            visibility: hidden;
        }

        /* Responsive layout */

        @media (max-width: 768px) {
            .main .block-container {
                padding: 1rem;
            }

            h1 {
                font-size: 1.8rem !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True
    )


def render_brand():

    st.html("""
    <div style="
        padding: 12px 4px 20px 4px;
        border-bottom: 1px solid #26354d;
        margin-bottom: 18px;
    ">
        <div style="
            font-size: 27px;
            font-weight: 800;
            letter-spacing: -1px;
            background: linear-gradient(90deg, #c4b5fd, #60a5fa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        ">
           ✨ Aura AI
        </div>

        <div style="
            color: #94a3b8;
            font-size: 11px;
            margin-top: 5px;
            letter-spacing: 1px;
        ">
            INTELLIGENT AI WORKSPACE
        </div>
    </div>
    """)


def render_page_header(title, subtitle, icon="✨"):

    safe_title = html.escape(str(title))
    safe_subtitle = html.escape(str(subtitle))
    safe_icon = html.escape(str(icon))

    st.html(f"""
    <div style="
        margin-bottom: 25px;
        padding-bottom: 18px;
        border-bottom: 1px solid #26354d;
    ">
        <div style="
            font-size: 13px;
            color: #a78bfa;
            font-weight: 600;
            margin-bottom: 8px;
        ">
            {safe_icon} / AURA AI WORKSPACE
        </div>

        <div style="
            font-size: 30px;
            font-weight: 750;
            color: #f8fafc;
            letter-spacing: -0.8px;
        ">
            {safe_title}
        </div>

        <div style="
            font-size: 14px;
            color: #94a3b8;
            margin-top: 7px;
        ">
            {safe_subtitle}
        </div>
    </div>
    """)


def render_section_title(title, subtitle=None):

    safe_title = html.escape(str(title))
    safe_subtitle = html.escape(str(subtitle or ""))

    st.html(f"""
    <div style="margin-top: 22px; margin-bottom: 14px;">
        <div style="
            font-size: 19px;
            font-weight: 700;
            color: #f1f5f9;
        ">
            {safe_title}
        </div>

        <div style="
            font-size: 12px;
            color: #94a3b8;
            margin-top: 4px;
        ">
            {safe_subtitle}
        </div>
    </div>
    """)
