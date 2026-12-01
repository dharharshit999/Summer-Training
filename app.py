import streamlit as st
import pandas as pd
import pickle
import base64
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="F1 Race Intelligence Platform", page_icon="🏎️", layout="wide"
)

# -----------------------------
# F1 Palette
# -----------------------------
F1_RED = "#E10600"
F1_RED_DARK = "#9F0400"
CARBON = "#0B0B10"
CARBON_2 = "#15151E"
SILVER = "#C8CDD0"

# -----------------------------
# Global Plotly theme (carbon + F1 red)
# -----------------------------
pio.templates["f1_racing"] = go.layout.Template(
    layout=dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(13,13,20,0.55)",
        font=dict(family="Titillium Web, Segoe UI, sans-serif", color="#EDEDED"),
        colorway=[F1_RED, "#FFFFFF", "#8C8C9A", "#FF5A4D", SILVER],
        title=dict(font=dict(color="#FFFFFF", size=18)),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#EDEDED")),
        xaxis=dict(
            gridcolor="rgba(255,255,255,0.08)",
            zerolinecolor="rgba(255,255,255,0.14)",
            linecolor="rgba(255,255,255,0.20)",
        ),
        yaxis=dict(
            gridcolor="rgba(255,255,255,0.08)",
            zerolinecolor="rgba(255,255,255,0.14)",
            linecolor="rgba(255,255,255,0.20)",
        ),
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(
                gridcolor="rgba(255,255,255,0.12)",
                linecolor="rgba(255,255,255,0.20)",
            ),
            angularaxis=dict(
                gridcolor="rgba(255,255,255,0.12)",
                linecolor="rgba(255,255,255,0.20)",
            ),
        ),
    )
)

pio.templates.default = "plotly_dark+f1_racing"


# -----------------------------
# Background Video
# -----------------------------
def set_video_background(video_file):
    with open(video_file, "rb") as f:
        video_bytes = f.read()

    video_base64 = base64.b64encode(video_bytes).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background: transparent;
        }}

        video {{
            position: fixed;
            top: 0;
            left: 0;
            min-width: 100%;
            min-height: 100%;
            object-fit: cover;
            z-index: -1;
        }}

        </style>

        <video autoplay muted loop>
            <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
        </video>
        """,
        unsafe_allow_html=True,
    )


# -----------------------------
# Play Sound
# -----------------------------
def play_sound(sound_file):

    with open(sound_file, "rb") as f:
        audio_bytes = f.read()

    audio_base64 = base64.b64encode(audio_bytes).decode()

    st.markdown(
        f"""
        <audio autoplay>
            <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
        </audio>
        """,
        unsafe_allow_html=True,
    )


# -----------------------------
# Video
# -----------------------------
set_video_background(r"F1 Intro.mp4")

# -----------------------------
# Theme Helpers
# -----------------------------
def b64_file(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def inject_f1_theme():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;700;800;900&family=Titillium+Web:ital,wght@0,300;0,400;0,600;0,700;0,900;1,600;1,700&display=swap');

        :root {
            --f1-red: #E10600;
            --f1-red-dark: #9F0400;
            --carbon: #0B0B10;
            --carbon-2: #15151E;
            --silver: #C8CDD0;
        }

        html, body, .stApp, [class*="css"] {
            font-family: 'Titillium Web', 'Segoe UI', sans-serif;
        }

        /* Carbon-fibre backdrop over the intro video */
        .stApp {
            background:
                radial-gradient(circle at 78% 0%, rgba(225,6,0,0.20), transparent 42%),
                linear-gradient(180deg, rgba(8,8,13,0.90) 0%, rgba(13,13,20,0.84) 45%, rgba(6,6,10,0.93) 100%);
            color: #EDEDED;
            backdrop-filter: blur(3px);
        }

        /* Top race stripe */
        .stApp::before {
            content: "";
            position: fixed;
            top: 0; left: 0; right: 0;
            height: 6px;
            background: linear-gradient(90deg, var(--f1-red) 0 55%, #ffffff 55% 60%, var(--carbon) 60% 100%);
            z-index: 9999;
        }

        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stToolbar"] { right: 1rem; }
        [data-testid="stMainBlockContainer"] { padding-top: 2.6rem; max-width: 1500px; }

        /* Headings */
        .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
            font-family: 'Orbitron', 'Titillium Web', sans-serif;
            color: #ffffff !important;
            letter-spacing: .02em;
        }
        .stApp h2 {
            text-transform: uppercase;
            font-style: italic;
            font-weight: 800;
            border-left: 8px solid var(--f1-red);
            padding: 6px 0 6px 16px;
            background: linear-gradient(90deg, rgba(225,6,0,.18), transparent 70%);
            border-radius: 4px;
            text-shadow: 0 3px 12px rgba(0,0,0,.65);
            margin-top: .6rem;
        }
        .stApp h3 {
            text-transform: uppercase;
            font-style: italic;
            border-bottom: 2px solid var(--f1-red);
            display: inline-block;
            padding-bottom: 4px;
        }
        .stApp h4 { text-transform: uppercase; letter-spacing: .08em; }

        /* Sidebar = race control tower */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #07070B 0%, #15151E 45%, #07070B 100%);
            border-right: 2px solid var(--f1-red);
            box-shadow: 10px 0 34px rgba(0,0,0,.65);
        }
        [data-testid="stSidebar"]::before {
            content: "";
            display: block;
            height: 10px;
            margin: -1rem -1rem 1rem -1rem;
            background-image:
                linear-gradient(45deg, #fff 25%, transparent 25%, transparent 75%, #fff 75%),
                linear-gradient(45deg, #fff 25%, transparent 25%, transparent 75%, #fff 75%);
            background-size: 20px 20px;
            background-position: 0 0, 10px 10px;
            opacity: .22;
        }
        [data-testid="stSidebar"] [data-testid="stImage"] { text-align: center; }
        [data-testid="stSidebar"] .stButton > button {
            width: 100%;
            background: linear-gradient(90deg, rgba(225,6,0,.16), rgba(255,255,255,.03));
            border: 1px solid rgba(255,255,255,.10);
            border-left: 4px solid var(--f1-red);
            border-radius: 6px;
            color: #F2F2F2;
            font-weight: 700;
            letter-spacing: .08em;
            text-transform: uppercase;
            text-align: left;
            padding: .55rem .8rem;
            box-shadow: none;
            transition: all .18s ease;
        }
        [data-testid="stSidebar"] .stButton > button:hover {
            background: linear-gradient(90deg, var(--f1-red), #FF3B2E);
            border-color: var(--f1-red);
            color: #ffffff;
            transform: translateX(4px);
            box-shadow: 0 8px 22px rgba(225,6,0,.45);
        }

        /* Main buttons */
        .stButton > button, .stLinkButton > a {
            background: linear-gradient(100deg, #E10600 0%, #FF3325 55%, #9F0400 100%);
            color: #ffffff;
            border: none;
            border-radius: 3px;
            font-family: 'Titillium Web', sans-serif;
            font-weight: 800;
            letter-spacing: .12em;
            text-transform: uppercase;
            padding: .7rem 1rem;
            box-shadow: 0 10px 24px rgba(225,6,0,.35), inset 0 0 0 1px rgba(255,255,255,.08);
            transition: all .18s ease;
        }
        .stButton > button:hover, .stLinkButton > a:hover {
            transform: translateY(-2px);
            color: #ffffff;
            box-shadow: 0 0 26px rgba(225,6,0,.65), inset 0 0 0 1px rgba(255,255,255,.18);
        }

        /* Metric cards */
        [data-testid="stMetric"] {
            background: linear-gradient(160deg, rgba(31,31,43,.96), rgba(9,9,14,.96));
            border: 1px solid rgba(255,255,255,.08);
            border-top: 3px solid var(--f1-red);
            border-radius: 8px;
            padding: 14px 18px;
            box-shadow: 0 12px 26px rgba(0,0,0,.42);
        }
        [data-testid="stMetricLabel"] p {
            color: var(--silver) !important;
            text-transform: uppercase;
            letter-spacing: .08em;
            font-size: .78rem !important;
        }
        [data-testid="stMetricValue"] {
            font-family: 'Orbitron', sans-serif;
            color: #ffffff;
            text-shadow: 0 2px 10px rgba(225,6,0,.35);
        }

        /* Inputs */
        [data-baseweb="select"] > div {
            background: #101017 !important;
            border: 1px solid rgba(255,255,255,.14) !important;
            border-radius: 6px !important;
            color: #EDEDED !important;
        }
        [data-baseweb="select"] > div:hover { border-color: var(--f1-red) !important; }
        [data-baseweb="popover"], [data-baseweb="menu"] { background: #101017 !important; }
        [data-baseweb="menu"] li:hover { background: rgba(225,6,0,.25) !important; }
        .stSlider [role="slider"] {
            background: var(--f1-red) !important;
            box-shadow: 0 0 0 4px rgba(225,6,0,.20) !important;
        }
        .stSlider [data-baseweb="slider"] > div > div { background: rgba(255,255,255,.12) !important; }
        .stTextInput input {
            background: #101017 !important;
            color: #EDEDED !important;
            border: 1px solid rgba(255,255,255,.14) !important;
            border-radius: 6px !important;
        }
        .stTextInput input:focus { border-color: var(--f1-red) !important; }

        /* Expanders, alerts, tables, progress */
        [data-testid="stExpander"] {
            background: rgba(16,16,23,.85) !important;
            border: 1px solid rgba(255,255,255,.08) !important;
            border-left: 3px solid var(--f1-red) !important;
            border-radius: 6px !important;
        }
        [data-testid="stAlert"] {
            border-radius: 6px !important;
            border-left: 5px solid var(--f1-red);
            background: rgba(20,20,28,.92) !important;
            backdrop-filter: blur(6px);
        }
        [data-testid="stAlertContainer"] {
            background: rgba(20,20,28,.92) !important;
            color: #E6E9EE !important;
        }
        [data-testid="stDataFrame"] {
            border: 1px solid rgba(255,255,255,.08);
            border-radius: 6px;
            overflow: hidden;
        }
        .stProgress > div > div > div > div {
            background-image: linear-gradient(90deg, var(--f1-red), #FF5A4D) !important;
        }
        hr { border-color: rgba(255,255,255,.08); }

        /* Checkered divider */
        .f1-divider {
            height: 10px;
            margin: 18px 0 26px 0;
            background-image:
                linear-gradient(45deg, #fff 25%, transparent 25%, transparent 75%, #fff 75%),
                linear-gradient(45deg, #fff 25%, transparent 25%, transparent 75%, #fff 75%);
            background-size: 20px 20px;
            background-position: 0 0, 10px 10px;
            opacity: .30;
            border-radius: 2px;
        }

        /* Hero banner */
        .f1-hero {
            position: relative;
            overflow: hidden;
            display: flex;
            align-items: center;
            gap: 22px;
            padding: 22px 28px;
            margin: 8px 0 18px 0;
            border-radius: 12px;
            background:
                linear-gradient(100deg, rgba(225,6,0,.92) 0%, rgba(159,4,0,.88) 34%, rgba(10,10,15,.94) 34.2%, rgba(21,21,30,.96) 100%);
            border: 1px solid rgba(255,255,255,.10);
            box-shadow: 0 20px 44px rgba(0,0,0,.50);
        }
        .f1-hero::after {
            content: "";
            position: absolute;
            right: -40px;
            top: -40px;
            width: 260px;
            height: 260px;
            background-image:
                linear-gradient(45deg, #fff 25%, transparent 25%, transparent 75%, #fff 75%),
                linear-gradient(45deg, #fff 25%, transparent 25%, transparent 75%, #fff 75%);
            background-size: 28px 28px;
            background-position: 0 0, 14px 14px;
            opacity: .05;
            transform: rotate(12deg);
        }
        .f1-hero img {
            height: 88px;
            filter: drop-shadow(0 8px 18px rgba(0,0,0,.60));
        }
        .f1-hero h1 {
            margin: 0;
            font-size: clamp(1.3rem, 3vw, 2.4rem);
            line-height: 1.05;
            font-style: italic;
            text-transform: uppercase;
        }
        .f1-hero p {
            margin: .35rem 0 0 0;
            color: #EFC9C6;
            text-transform: uppercase;
            letter-spacing: .22em;
            font-size: .72rem;
            font-weight: 700;
        }
        .f1-badge {
            margin-left: auto;
            background: #0B0B10;
            border: 1px solid rgba(255,255,255,.18);
            color: #ffffff;
            font-family: 'Orbitron', sans-serif;
            font-size: .70rem;
            letter-spacing: .16em;
            padding: .5rem .85rem;
            border-radius: 999px;
            white-space: nowrap;
        }
        .f1-badge span { color: var(--f1-red); }

        /* Home feature cards */
        .f1-card {
            background: linear-gradient(160deg, rgba(27,27,38,.96), rgba(9,9,14,.97));
            border: 1px solid rgba(255,255,255,.08);
            border-top: 3px solid var(--f1-red);
            border-radius: 10px;
            padding: 20px;
            height: 100%;
            box-shadow: 0 14px 30px rgba(0,0,0,.40);
            transition: transform .18s ease, box-shadow .18s ease;
        }
        .f1-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 18px 36px rgba(225,6,0,.28);
        }
        .f1-card .f1-card-icon { font-size: 1.6rem; }
        .f1-card h4 { margin: .5rem 0 .4rem 0; font-size: 1rem; }
        .f1-card p { margin: 0; color: #B9BEC7; font-size: .9rem; line-height: 1.55; }
        .f1-eyebrow {
            color: var(--f1-red);
            font-weight: 800;
            letter-spacing: .22em;
            text-transform: uppercase;
            font-size: .74rem;
        }

        @media (max-width: 720px) {
            .f1-hero { flex-direction: column; text-align: center; }
            .f1-badge { margin-left: 0; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_f1_theme()

# -----------------------------
# Hero Banner
# -----------------------------
hero_img = b64_file(
    r"pngtree-a-sleek-red-formula-1-race-car-with-low-profile-design-png-image_15491155.png"
)
st.markdown(
    f"""
    <div class="f1-hero">
        <img src="data:image/png;base64,{hero_img}" alt="Formula 1 car">
        <div>
            <h1>Formula 1<br>Race Intelligence</h1>
            <p>Lights out &amp; away we go — data-driven race strategy</p>
        </div>
        <div class="f1-badge">SEASON <span>2026</span> · TELEMETRY LIVE</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="f1-divider"></div>', unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "HOME"

st.sidebar.image(
    r"New_era_F1_logo.png",
    width=250,
)
st.sidebar.markdown(
    '<div class="f1-eyebrow">Race Control</div>'
    '<div style="font-size:18px; font-weight:800; font-style:italic; letter-spacing:0.10em; '
    'text-transform:uppercase; color:#ffffff; margin-top:.15rem;">Navigation</div>',
    unsafe_allow_html=True,
)

menu_items = [
    "HOME",
    "WINNER PREDICTION",
    "PODIUM PREDICTION",
    "TOP 10 PREDICTION",
    "FINISHING POSITION PREDICTION",
    "DRIVER PERFORMANCE ANALYSIS",
    "DRIVER COMPARISON",
]

for item in menu_items:
    if st.sidebar.button(item, key=f"nav_{item}"):
        st.session_state.page = item

page = st.session_state.page

# =====================================================
# HOME
# =====================================================

if page == "HOME":

    st.markdown(
        '<div class="f1-eyebrow">Round 01 · Race Weekend</div>'
        '<h2 style="margin-top:.25rem;">Welcome to the Grid</h2>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="background: linear-gradient(150deg, rgba(27,27,38,.96), rgba(9,9,14,.97));
                    padding: 26px 28px; border-radius: 12px;
                    border: 1px solid rgba(255,255,255,.08);
                    border-left: 4px solid #E10600;
                    box-shadow: 0 18px 40px rgba(0,0,0,.45);">
            <h3 style="margin: 0 0 10px 0; color:#ffffff; font-style: italic; text-transform: uppercase;">F1 Race Intelligence, reimagined.</h3>
            <p style="margin: 0; color:#C3C8D1; font-size: 16px; line-height: 1.8;">
                A premium race-strategy platform that turns raw Formula 1 data into
                predictive intelligence for every lights-out moment — winners, podiums,
                points finishes and head-to-head driver duels.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    cards = [
        ("🏆", "Winner Prediction", "Call the race winner with a model-backed probability gauge."),
        ("🥉", "Podium Forecast", "Project who sprays the champagne with podium confidence."),
        ("🔟", "Top 10 Radar", "See which drivers are predicted to bank points."),
        ("📊", "Driver Insights", "Analyse form and compare team-mates on the charts."),
    ]

    card_cols = st.columns(4)
    for col, (icon, title, text) in zip(card_cols, cards):
        col.markdown(
            '<div class="f1-card">'
            f'<div class="f1-card-icon">{icon}</div>'
            f'<h4>{title}</h4>'
            f'<p>{text}</p>'
            "</div>",
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    st.info(
        "🚦 Choose a module from Race Control on the left to begin your F1 intelligence journey."
    )

# =====================================================
# WINNER PREDICTION
# =====================================================

elif page == "WINNER PREDICTION":

    st.header("🏆 Race Winner Prediction")

    # -----------------------------
    # Load Model
    # -----------------------------
    @st.cache_resource
    def load_model():
        with open(r"rwp.pkl", "rb") as f:
            return pickle.load(f)

    winner_model = load_model()

    # -----------------------------
    # Load Dataset
    # -----------------------------
    @st.cache_data
    def load_data():
        return pd.read_csv(r"master_full.csv")

    df = load_data()

    # -----------------------------
    # Driver List
    # -----------------------------
    drivers = (
        df[["driverId", "forename", "surname"]].drop_duplicates().sort_values("surname")
    )

    drivers["driver_name"] = drivers["forename"] + " " + drivers["surname"]

    col1, col2 = st.columns(2)

    with col1:

        selected_driver = st.selectbox("🏎 Driver", drivers["driver_name"])

    driver_id = drivers.loc[drivers["driver_name"] == selected_driver, "driverId"].iloc[
        0
    ]

    # -----------------------------
    # Team
    # -----------------------------
    teams = df[df["driverId"] == driver_id][
        ["constructorId", "name_team"]
    ].drop_duplicates()

    with col2:

        selected_team = st.selectbox("🏁 Team", teams["name_team"])

    constructor_id = teams.loc[
        teams["name_team"] == selected_team, "constructorId"
    ].iloc[0]

    st.divider()

    # -----------------------------
    # Race
    # -----------------------------
    # ensure unique grand prix names (remove duplicate race names)
    circuits = (
        df[["circuitId", "name_race", "round"]]
        .drop_duplicates(subset=["name_race"])  # keep one entry per race name
        .sort_values("name_race")
        .reset_index(drop=True)
    )

    selected_race = st.selectbox("🏟 Grand Prix", circuits["name_race"])

    race_row = circuits[circuits["name_race"] == selected_race].iloc[0]

    circuit_id = race_row["circuitId"]

    round_number = race_row["round"]

    grid = st.slider("🏁 Grid Position", 1, 20, 1)

    st.divider()

    predict = st.button("PREDICT WINNER", use_container_width=True)
    if predict:

        input_data = pd.DataFrame(
            {
                "driverId": [driver_id],
                "constructorId": [constructor_id],
                "grid": [grid],
                "round": [round_number],
                "circuitId": [circuit_id],
            }
        )

        # -----------------------------
        # Loading Animation
        # -----------------------------
        progress = st.progress(0)

        status = st.empty()

        status.text("Loading race history...")

        import time

        for i in range(30):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Analyzing telemetry...")

        for i in range(30, 70):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Running AI Prediction Model...")

        for i in range(70, 100):
            progress.progress(i + 1)
            time.sleep(0.01)

        progress.empty()
        status.empty()

        # -----------------------------
        # Prediction
        # -----------------------------
        prediction = winner_model.predict(input_data)[0]

        try:
            probability = winner_model.predict_proba(input_data)[0][1]
        except:
            probability = None

        st.divider()

        st.subheader("🏁 Prediction Result")

        # -----------------------------
        # WIN
        # -----------------------------
        if prediction == 1:

            st.success(f"🏆 **{selected_driver}** is predicted to WIN!")

            if selected_driver == "Max Verstappen":

                play_sound(r"tu-tu-tu-du-max-verstappen.mp3")

            elif selected_driver == "Carlos Sainz":

                play_sound(r"smooth_operator.mp3")

            else:

                play_sound(r"F1 Car PassingBy.mp3")

        # -----------------------------
        # LOSS
        # -----------------------------
        else:

            st.error(f"❌ **{selected_driver}** is NOT predicted to win.")

        # -----------------------------
        # F1 Probability Gauge
        # -----------------------------
        if probability is not None:

            percent = probability * 100

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=percent,
                    number={"suffix": "%", "font": {"size": 42}},
                    title={"text": "Winning Probability", "font": {"size": 22}},
                    gauge={
                        "shape": "angular",
                        "axis": {"range": [0, 100], "tickwidth": 2},
                        "bar": {"color": "red", "thickness": 0.35},
                        "steps": [
                            {"range": [0, 40], "color": "#4A0000"},
                            {"range": [40, 70], "color": "#8B0000"},
                            {"range": [70, 100], "color": "#E10600"},
                        ],
                        "threshold": {
                            "line": {"color": "white", "width": 5},
                            "thickness": 0.8,
                            "value": percent,
                        },
                    },
                )
            )

            fig.update_layout(
                height=350,
                margin=dict(l=40, r=40, t=60, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="white"),
            )

            st.plotly_chart(fig, use_container_width=True)

            if percent >= 90:

                st.success("🔥 Race Favourite")

            elif percent >= 75:

                st.success("🟢 High Winning Chance")

            elif percent >= 55:

                st.warning("🟡 Moderate Winning Chance")

            elif percent >= 35:

                st.warning("🟠 Difficult Race")

            else:

                st.error("🔴 Very Low Winning Chance")

        st.divider()

        # -----------------------------
        # Input Summary
        # -----------------------------
        with st.expander("Model Inputs"):

            st.dataframe(input_data, use_container_width=True)

# =====================================================
# PODIUM PREDICTION
# =====================================================

elif page == "PODIUM PREDICTION":

    st.header("🥉 Podium Prediction")

    @st.cache_resource
    def load_podium_model():
        with open(r"pfinish.pkl", "rb") as f:
            return pickle.load(f)

    podium_model = load_podium_model()

    @st.cache_data
    def load_data():
        return pd.read_csv(r"master_full.csv")

    df = load_data()

    drivers = (
        df[["driverId", "forename", "surname"]].drop_duplicates().sort_values("surname")
    )

    drivers["driver_name"] = drivers["forename"] + " " + drivers["surname"]

    col1, col2 = st.columns(2)

    with col1:

        selected_driver = st.selectbox(
            "🏎 Driver", drivers["driver_name"], key="podium_driver"
        )

    driver_id = drivers.loc[drivers["driver_name"] == selected_driver, "driverId"].iloc[
        0
    ]

    teams = df[df["driverId"] == driver_id][
        ["constructorId", "name_team"]
    ].drop_duplicates()

    with col2:

        selected_team = st.selectbox("🏁 Team", teams["name_team"], key="podium_team")

    constructor_id = teams.loc[
        teams["name_team"] == selected_team, "constructorId"
    ].iloc[0]

    st.divider()

    # ensure unique grand prix names (remove duplicate race names)
    circuits = (
        df[["circuitId", "name_race", "round"]]
        .drop_duplicates(subset=["name_race"])  # keep one entry per race name
        .sort_values("name_race")
        .reset_index(drop=True)
    )

    selected_race = st.selectbox(
        "🏟 Grand Prix", circuits["name_race"], key="podium_race"
    )

    race_row = circuits[circuits["name_race"] == selected_race].iloc[0]

    circuit_id = race_row["circuitId"]

    round_number = race_row["round"]

    grid = st.slider("🏁 Grid Position", 1, 20, 1, key="podium_grid")

    predict = st.button("PREDICT PODIUM", use_container_width=True, key="podium_button")

    if predict:

        input_data = pd.DataFrame(
            {
                "driverId": [driver_id],
                "constructorId": [constructor_id],
                "grid": [grid],
                "round": [round_number],
                "circuitId": [circuit_id],
            }
        )

        progress = st.progress(0)

        status = st.empty()

        import time

        status.text("Loading Race Data...")

        for i in range(35):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Running AI Model...")

        for i in range(35, 70):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Calculating Podium Probability...")
        for i in range(70, 100):
            progress.progress(i + 1)
            time.sleep(0.01)

        progress.empty()
        status.empty()

        prediction = podium_model.predict(input_data)[0]

        try:
            probability = podium_model.predict_proba(input_data)[0][1]
        except:
            probability = None

        st.divider()

        st.subheader("🥉 Prediction Result")

        if prediction == 1:

            st.success(f"🥉 {selected_driver} is predicted to FINISH ON THE PODIUM!")

            if selected_driver == "Max Verstappen":

                play_sound(r"tu-tu-tu-du-max-verstappen.mp3")

            elif selected_driver == "Carlos Sainz":

                play_sound(r"smooth_operator.mp3")

            else:

                play_sound(r"F1 Car PassingBy.mp3")

        else:

            st.error(f"❌ {selected_driver} is NOT predicted to finish on the podium.")

        if probability is not None:

            percent = probability * 100

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=percent,
                    number={"suffix": "%", "font": {"size": 42}},
                    title={"text": "Podium Probability", "font": {"size": 22}},
                    gauge={
                        "shape": "angular",
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "red", "thickness": 0.35},
                        "steps": [
                            {"range": [0, 40], "color": "#4A0000"},
                            {"range": [40, 70], "color": "#8B0000"},
                            {"range": [70, 100], "color": "#E10600"},
                        ],
                        "threshold": {
                            "line": {"color": "white", "width": 5},
                            "thickness": 0.8,
                            "value": percent,
                        },
                    },
                )
            )

            fig.update_layout(
                height=350,
                margin=dict(l=40, r=40, t=60, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="white"),
            )

            st.plotly_chart(fig, use_container_width=True)

            if percent >= 90:

                st.success("🔥 Extremely High Podium Chance")

            elif percent >= 75:

                st.success("🟢 High Podium Chance")

            elif percent >= 55:

                st.warning("🟡 Moderate Podium Chance")

            elif percent >= 35:

                st.warning("🟠 Difficult Podium")

            else:

                st.error("🔴 Very Low Podium Chance")

        st.divider()

        with st.expander("Model Inputs"):

            st.dataframe(input_data, use_container_width=True)
# =====================================================
# TOP 10 PREDICTION
# =====================================================

elif page == "TOP 10 PREDICTION":

    st.header("🔟 Top 10 Prediction")

    @st.cache_resource
    def load_top10_model():
        with open(r"top10finish.pkl", "rb") as f:
            return pickle.load(f)

    top10_model = load_top10_model()

    @st.cache_data
    def load_data():
        return pd.read_csv(r"master_full.csv")

    df = load_data()

    drivers = (
        df[["driverId", "forename", "surname"]].drop_duplicates().sort_values("surname")
    )

    drivers["driver_name"] = drivers["forename"] + " " + drivers["surname"]

    col1, col2 = st.columns(2)

    with col1:

        selected_driver = st.selectbox(
            "🏎 Driver", drivers["driver_name"], key="top10_driver"
        )

    driver_id = drivers.loc[drivers["driver_name"] == selected_driver, "driverId"].iloc[
        0
    ]

    teams = df[df["driverId"] == driver_id][
        ["constructorId", "name_team"]
    ].drop_duplicates()

    with col2:

        selected_team = st.selectbox("🏁 Team", teams["name_team"], key="top10_team")

    constructor_id = teams.loc[
        teams["name_team"] == selected_team, "constructorId"
    ].iloc[0]

    st.divider()

    # ensure unique grand prix names (remove duplicate race names)
    circuits = (
        df[["circuitId", "name_race", "round"]]
        .drop_duplicates(subset=["name_race"])  # keep one entry per race name
        .sort_values("name_race")
        .reset_index(drop=True)
    )

    selected_race = st.selectbox(
        "🏟 Grand Prix", circuits["name_race"], key="top10_race"
    )

    race_row = circuits[circuits["name_race"] == selected_race].iloc[0]

    circuit_id = race_row["circuitId"]

    round_number = race_row["round"]

    grid = st.slider("🏁 Grid Position", 1, 20, 1, key="top10_grid")

    predict = st.button("PREDICT TOP 10", use_container_width=True, key="top10_button")

    if predict:

        input_data = pd.DataFrame(
            {
                "driverId": [driver_id],
                "constructorId": [constructor_id],
                "grid": [grid],
                "round": [round_number],
                "circuitId": [circuit_id],
            }
        )

        progress = st.progress(0)

        status = st.empty()

        import time

        status.text("Loading Race Data...")

        for i in range(35):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Running AI Model...")

        for i in range(35, 70):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Calculating Top 10 Probability...")

        for i in range(70, 100):
            progress.progress(i + 1)
            time.sleep(0.01)

        progress.empty()
        status.empty()

        prediction = top10_model.predict(input_data)[0]

        try:
            probability = top10_model.predict_proba(input_data)[0][1]
        except:
            probability = None

        st.divider()

        st.subheader("🔟 Prediction Result")

        if prediction == 1:

            st.success(f"🔟 {selected_driver} is predicted to FINISH IN THE TOP 10!")

            if selected_driver == "Max Verstappen":

                play_sound(r"tu-tu-tu-du-max-verstappen.mp3")

            elif selected_driver == "Carlos Sainz":

                play_sound(r"smooth_operator.mp3")

            else:

                play_sound(r"F1 Car PassingBy.mp3")

        else:

            st.error(f"❌ {selected_driver} is NOT predicted to finish in the Top 10.")

        if probability is not None:

            percent = probability * 100

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=percent,
                    number={"suffix": "%", "font": {"size": 42}},
                    title={"text": "Top 10 Probability", "font": {"size": 22}},
                    gauge={
                        "shape": "angular",
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "red", "thickness": 0.35},
                        "steps": [
                            {"range": [0, 40], "color": "#4A0000"},
                            {"range": [40, 70], "color": "#8B0000"},
                            {"range": [70, 100], "color": "#E10600"},
                        ],
                        "threshold": {
                            "line": {"color": "white", "width": 5},
                            "thickness": 0.8,
                            "value": percent,
                        },
                    },
                )
            )

            fig.update_layout(
                height=350,
                margin=dict(l=40, r=40, t=60, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="white"),
            )

            st.plotly_chart(fig, use_container_width=True)

            if percent >= 90:
                st.success("🔥 Extremely High Top 10 Chance")
            elif percent >= 75:
                st.success("🟢 High Top 10 Chance")
            elif percent >= 55:
                st.warning("🟡 Moderate Top 10 Chance")
            elif percent >= 35:
                st.warning("🟠 Difficult Top 10")
            else:
                st.error("🔴 Very Low Top 10 Chance")

        st.divider()

        with st.expander("Model Inputs"):

            st.dataframe(input_data, use_container_width=True)
# =====================================================
# FINISHING POSITION PREDICTION
# =====================================================

elif page == "FINISHING POSITION PREDICTION":

    st.header("Finishing Position Prediction📍")

    @st.cache_resource
    def load_finish_model():
        with open(r"position.pkl", "rb") as f:
            return pickle.load(f)

    finish_model = load_finish_model()

    @st.cache_data
    def load_data():
        return pd.read_csv(r"master_full.csv")

    df = load_data()

    drivers = (
        df[["driverId", "forename", "surname"]].drop_duplicates().sort_values("surname")
    )

    drivers["driver_name"] = drivers["forename"] + " " + drivers["surname"]

    col1, col2 = st.columns(2)

    with col1:

        selected_driver = st.selectbox(
            "🏎 Driver", drivers["driver_name"], key="finish_driver"
        )

    driver_id = drivers.loc[drivers["driver_name"] == selected_driver, "driverId"].iloc[
        0
    ]

    teams = df[df["driverId"] == driver_id][
        ["constructorId", "name_team"]
    ].drop_duplicates()

    with col2:

        selected_team = st.selectbox("🏁 Team", teams["name_team"], key="finish_team")

    constructor_id = teams.loc[
        teams["name_team"] == selected_team, "constructorId"
    ].iloc[0]

    st.divider()

    # ensure unique grand prix names (remove duplicate race names)
    circuits = (
        df[["circuitId", "name_race", "round"]]
        .drop_duplicates(subset=["name_race"])  # keep one entry per race name
        .sort_values("name_race")
        .reset_index(drop=True)
    )

    selected_race = st.selectbox(
        "🏟 Grand Prix", circuits["name_race"], key="finish_race"
    )

    race_row = circuits[circuits["name_race"] == selected_race].iloc[0]

    circuit_id = race_row["circuitId"]

    round_number = race_row["round"]

    grid = st.slider("🏁 Grid Position", 1, 20, 1, key="finish_grid")

    predict = st.button(
        "PREDICT FINISHING POSITION", use_container_width=True, key="finish_button"
    )

    if predict:

        input_data = pd.DataFrame(
            {
                "driverId": [driver_id],
                "constructorId": [constructor_id],
                "grid": [grid],
                "round": [round_number],
                "circuitId": [circuit_id],
            }
        )

        progress = st.progress(0)

        status = st.empty()

        import time

        status.text("Loading Race Data...")

        for i in range(35):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Running Regression Model...")

        for i in range(35, 70):
            progress.progress(i + 1)
            time.sleep(0.01)

        status.text("Predicting Finishing Position...")

        for i in range(70, 100):
            progress.progress(i + 1)
            time.sleep(0.01)

        progress.empty()
        status.empty()

        prediction = finish_model.predict(input_data)[0]

        prediction = round(float(prediction))

        if prediction < 1:
            prediction = 1

        if prediction > 20:
            prediction = 20

        st.divider()

        st.subheader("📍 Prediction Result")

        st.metric(label="Predicted Finishing Position", value=f"P{prediction}")

        if prediction == 1:

            st.success("🏆 Predicted Race Winner")

            if selected_driver == "Max Verstappen":

                play_sound(r"tu-tu-tu-du-max-verstappen.mp3")

            elif selected_driver == "Carlos Sainz":

                play_sound(r"smooth_operator.mp3")

            else:

                play_sound(r"F1 Car PassingBy.mp3")

        elif prediction <= 3:

            st.success("🥉 Predicted Podium Finish")

        elif prediction <= 10:

            st.info("🔟 Predicted Top 10 Finish")

        else:

            st.warning("Outside the Top 10 is predicted.")

        st.divider()

        with st.expander("Model Inputs"):

            st.dataframe(input_data, use_container_width=True)
# =====================================================
# DRIVER PERFORMANCE ANALYSIS
# =====================================================

elif page == "DRIVER PERFORMANCE ANALYSIS":

    st.header("📊 Driver Performance Analysis")

    @st.cache_data
    def load_data():
        return pd.read_csv(r"master_full.csv")

    df = load_data()

    drivers = (
        df[["driverId", "forename", "surname"]].drop_duplicates().sort_values("surname")
    )

    drivers["driver_name"] = drivers["forename"] + " " + drivers["surname"]

    selected_driver = st.selectbox(
        "🏎 Select Driver", drivers["driver_name"], key="analysis_driver"
    )

    driver_id = drivers.loc[drivers["driver_name"] == selected_driver, "driverId"].iloc[
        0
    ]

    driver_df = df[df["driverId"] == driver_id].copy()

    total_races = len(driver_df)

    wins = driver_df["winner"].sum() if "winner" in driver_df.columns else 0

    podiums = (
        (driver_df["positionOrder"] <= 3).sum()
        if "positionOrder" in driver_df.columns
        else 0
    )

    top10 = (
        (driver_df["positionOrder"] <= 10).sum()
        if "positionOrder" in driver_df.columns
        else 0
    )

    poles = (driver_df["grid"] == 1).sum()

    avg_finish = (
        round(driver_df["positionOrder"].mean(), 2)
        if "positionOrder" in driver_df.columns
        else "-"
    )

    avg_grid = round(driver_df["grid"].mean(), 2)

    best_finish = (
        driver_df["positionOrder"].min()
        if "positionOrder" in driver_df.columns
        else "-"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("🏁 Total Races", total_races)

    col2.metric("🏆 Wins", wins)

    col3.metric("🥉 Podiums", podiums)

    col4, col5, col6 = st.columns(3)

    col4.metric("🔟 Top 10", top10)

    col5.metric("🎯 Pole Positions", poles)

    col6.metric("⭐ Best Finish", best_finish)

    st.divider()

    col7, col8 = st.columns(2)

    col7.metric("📈 Average Finish", avg_finish)

    col8.metric("🏁 Average Grid", avg_grid)

    st.divider()

    st.subheader("Race History")

    show_cols = [
        c
        for c in ["year", "name_race", "name_team", "grid", "positionOrder", "winner"]
        if c in driver_df.columns
    ]

    st.dataframe(
        driver_df[show_cols].sort_values(by="year", ascending=False),
        use_container_width=True,
    )

    st.divider()
# =====================================================
# DRIVER COMPARISON
# =====================================================

elif page == "DRIVER COMPARISON":

    st.header("⚔ Driver Comparison")

    @st.cache_data
    def load_data():
        return pd.read_csv(r"master_full.csv")

    df = load_data()

    drivers = (
        df[["driverId", "forename", "surname"]].drop_duplicates().sort_values("surname")
    )

    drivers["driver_name"] = drivers["forename"] + " " + drivers["surname"]

    col1, col2 = st.columns(2)

    with col1:

        driver1 = st.selectbox("🏎 Driver 1", drivers["driver_name"], key="driver1")

    with col2:

        driver2 = st.selectbox(
            "🏎 Driver 2", drivers["driver_name"], index=1, key="driver2"
        )

    if driver1 == driver2:

        st.warning("Please select two different drivers.")

    else:

        id1 = drivers.loc[drivers["driver_name"] == driver1, "driverId"].iloc[0]

        id2 = drivers.loc[drivers["driver_name"] == driver2, "driverId"].iloc[0]

        df1 = df[df["driverId"] == id1].copy()
        df2 = df[df["driverId"] == id2].copy()

        def get_stats(driver_df):

            stats = {}

            stats["Total Races"] = len(driver_df)

            if "winner" in driver_df.columns:
                stats["Wins"] = int(driver_df["winner"].sum())
            else:
                stats["Wins"] = 0

            if "positionOrder" in driver_df.columns:

                stats["Podiums"] = int((driver_df["positionOrder"] <= 3).sum())

                stats["Top 10"] = int((driver_df["positionOrder"] <= 10).sum())

                stats["Best Finish"] = int(driver_df["positionOrder"].min())

                stats["Average Finish"] = round(driver_df["positionOrder"].mean(), 2)

            else:

                stats["Podiums"] = "-"

                stats["Top 10"] = "-"

                stats["Best Finish"] = "-"

                stats["Average Finish"] = "-"

            stats["Pole Positions"] = int((driver_df["grid"] == 1).sum())

            stats["Average Grid"] = round(driver_df["grid"].mean(), 2)

            return stats

        stats1 = get_stats(df1)

        stats2 = get_stats(df2)

        st.divider()

        comparison = pd.DataFrame({driver1: stats1, driver2: stats2})

        st.subheader("Comparison Statistics")

        st.dataframe(comparison, use_container_width=True)

        st.divider()

        dashboard_url = st.text_input(
            "Power BI Comparison Dashboard URL (Optional)", key="comparison_dashboard"
        )

        if dashboard_url:

            st.link_button(
                "OPEN COMPARISON DASHBOARD", dashboard_url, use_container_width=True
            )
# =====================================================
# EXTRA ANALYTICS (ADD BELOW DRIVER PERFORMANCE)
# =====================================================

if page == "DRIVER PERFORMANCE ANALYSIS" and "driver_df" in locals():

    st.divider()

    st.subheader("📈 Performance Charts")

    if "year" in driver_df.columns and "positionOrder" in driver_df.columns:

        yearly = driver_df.groupby("year")["positionOrder"].mean().reset_index()

        fig = px.line(
            yearly,
            x="year",
            y="positionOrder",
            markers=True,
            title="Average Finishing Position by Year",
        )

        fig.update_yaxes(autorange="reversed")

        st.plotly_chart(fig, use_container_width=True)

    if "positionOrder" in driver_df.columns:

        finish_count = (
            driver_df["positionOrder"].value_counts().sort_index().reset_index()
        )

        finish_count.columns = ["Position", "Count"]

        fig = px.bar(
            finish_count,
            x="Position",
            y="Count",
            title="Finishing Position Distribution",
        )

        st.plotly_chart(fig, use_container_width=True)

    if "name_team" in driver_df.columns:

        teams = driver_df["name_team"].value_counts().reset_index()

        teams.columns = ["Team", "Races"]

        fig = px.pie(teams, names="Team", values="Races", title="Races by Constructor")

        st.plotly_chart(fig, use_container_width=True)

    if "grid" in driver_df.columns and "positionOrder" in driver_df.columns:

        fig = px.scatter(
            driver_df,
            x="grid",
            y="positionOrder",
            title="Grid Position vs Finish Position",
            trendline="ols",
        )

        fig.update_yaxes(autorange="reversed")

        st.plotly_chart(fig, use_container_width=True)
# =====================================================
# EXTRA COMPARISON CHARTS (ADD BELOW DRIVER COMPARISON)
# =====================================================

if page == "DRIVER COMPARISON":

    st.divider()

    st.subheader("📊 Visual Comparison")

    radar_categories = ["Wins", "Podiums", "Top 10", "Pole Positions"]

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=[
                stats1["Wins"],
                stats1["Podiums"],
                stats1["Top 10"],
                stats1["Pole Positions"],
            ],
            theta=radar_categories,
            fill="toself",
            name=driver1,
            line=dict(color=F1_RED, width=2),
            fillcolor="rgba(225,6,0,0.28)",
            marker=dict(color=F1_RED),
        )
    )

    fig.add_trace(
        go.Scatterpolar(
            r=[
                stats2["Wins"],
                stats2["Podiums"],
                stats2["Top 10"],
                stats2["Pole Positions"],
            ],
            theta=radar_categories,
            fill="toself",
            name=driver2,
            line=dict(color="#FFFFFF", width=2),
            fillcolor="rgba(255,255,255,0.14)",
            marker=dict(color="#FFFFFF"),
        )
    )

    fig.update_layout(polar=dict(radialaxis=dict(visible=True)), showlegend=True)

    st.plotly_chart(fig, use_container_width=True)

    compare = pd.DataFrame(
        {
            "Statistic": ["Wins", "Podiums", "Top 10", "Pole Positions"],
            driver1: [
                stats1["Wins"],
                stats1["Podiums"],
                stats1["Top 10"],
                stats1["Pole Positions"],
            ],
            driver2: [
                stats2["Wins"],
                stats2["Podiums"],
                stats2["Top 10"],
                stats2["Pole Positions"],
            ],
        }
    )

    fig = px.bar(
        compare,
        x="Statistic",
        y=[driver1, driver2],
        barmode="group",
        title="Head-to-Head Statistics",
        color_discrete_sequence=[F1_RED, "#FFFFFF"],
    )

    st.plotly_chart(fig, use_container_width=True)

# =====================================================
# FOOTER
# =====================================================
st.markdown('<div class="f1-divider"></div>', unsafe_allow_html=True)
st.caption(
    "🏁 F1 Race Intelligence Platform · Summer Training Major Project · "
    "Unofficial fan project — not affiliated with Formula 1."
)
