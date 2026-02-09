import streamlit as st
import pandas as pd
from datetime import datetime
import os

# --- CONFIGURARE PAGINĂ ---
st.set_page_config(
    page_title="CALISTHENICS_LOG.EXE",
    page_icon="📟",
    layout="centered"
)

# --- CSS PENTRU ASPECTUL RETRO TUI ---
def local_css():
    st.markdown("""
    <style>
        /* Import font retro */
        @import url('https://fonts.googleapis.com/css2?family=VT323&display=swap');

        /* Background general și text */
        .stApp {
            background-color: #0c0c0c;
            color: #33ff00;
            font-family: 'VT323', monospace;
        }

        /* Input-uri */
        .stTextInput > div > div > input, 
        .stSelectbox > div > div > div, 
        .stNumberInput > div > div > input,
        .stTextArea > div > div > textarea {
            background-color: #000000;
            color: #33ff00;
            border: 1px solid #33ff00;
            font-family: 'VT323', monospace;
            font-size: 1.2rem;
        }

        /* Butoane */
        .stButton > button {
            background-color: #000000;
            color: #33ff00;
            border: 2px solid #33ff00;
            font-family: 'VT323', monospace;
            text-transform: uppercase;
            font-size: 1.5rem;
            width: 100%;
        }
        .stButton > button:hover {
            background-color: #33ff00;
            color: #000000;
            border: 2px solid #33ff00;
        }

        /* Tabele și Dataframes */
        .stDataFrame {
            border: 1px dashed #33ff00;
        }
        
        /* Titluri */
        h1, h2, h3 {
            color: #33ff00 !important;
            font-family: 'VT323', monospace !important;
            text-transform: uppercase;
        }

        /* Ascunde elemente UI moderne Streamlit */
        header {visibility: hidden;}
        .block-container {padding-top: 1rem;}
        
        /* Cursor care clipește (efect decorativ) */
        .blinking-cursor {
            font-weight: 100;
            font-size: 20px;
            color: #33ff00;
            -webkit-animation: 1s blink step-end infinite;
            -moz-animation: 1s blink step-end infinite;
            -ms-animation: 1s blink step-end infinite;
            -o-animation: 1s blink step-end infinite;
            animation: 1s blink step-end infinite;
        }
        @keyframes blink {
            from, to { color: transparent; }
            50% { color: #33ff00; }
        }
    </style>
    """, unsafe_allow_html=True)

local_css()

# --- GESTIONARE DATE (CSV) ---
FILE_NAME = 'calisthenics_log.csv'

def load_data():
    if os.path.exists(FILE_NAME):
        return pd.read_csv(FILE_NAME)
    else:
        return pd.DataFrame(columns=["DATE", "EXERCISE", "SETS", "REPS", "NOTES"])

def save_data(df):
    df.to_csv(FILE_NAME, index=False)

# --- UI HEADER ---
st.markdown("""
```text
  ___ ___ _    ___ ___ _____ _  _ ___ _  _ ___ ___ ___ 
 / __/ __| |  |_ _/ __|_   _| || | __| \| |_ _/ __/ __|
| (_| (__| |__ | |\__ \ | | | __ | _|| .` || | (__\__ \ 
 \___\___|____|___|___/ |_| |_||_|___|_|\_|___\___|___/
 v1.0.4 [HOME EDITION] | SYSTEM READY...

""")

--- LOGICA APLICAȚIEI ---
Încărcare date

df = load_data()

Meniu stil "Tab" dar manual pentru aspect

menu_options = ["INPUT_DATA", "VIEW_LOGS", "SYSTEM_STATS"]
selection = st.radio("SELECT_MODULE:", menu_options, horizontal=True, label_visibility="collapsed")

st.markdown("---")

if selection == "INPUT_DATA":
st.subheader("> MODULE: LOG_WORKOUT")

col1, col2 = st.columns(2)

with col1:
    date_input = st.date_input("DATE", datetime.now())
    exercise = st.selectbox("SELECT_EXERCISE", 
        ["PUSH-UPS", "PULL-UPS", "DIPS", "SQUATS", "L-SIT", "PLANTCHE_PROG", "HANDSTAND", "MUSCLE-UP", "BURPEES"])

with col2:
    sets = st.number_input("SETS", min_value=1, max_value=20, value=3)
    reps = st.number_input("REPS (PER SET)", min_value=0, max_value=200, value=10)

notes = st.text_area("ADDITIONAL_NOTES", placeholder="Form check, intensity, etc.")

if st.button("[ EXECUTE SAVE ]"):
    new_entry = pd.DataFrame([{
        "DATE": date_input,
        "EXERCISE": exercise,
        "SETS": sets,
        "REPS": reps,
        "NOTES": notes
    }])
    df = pd.concat([df, new_entry], ignore_index=True)
    save_data(df)
    st.success(">> DATA WRITTEN TO MEMORY SUCCESSFULLY.")
    st.experimental_rerun()

elif selection == "VIEW_LOGS":
st.subheader("> MODULE: HISTORY_VIEWER")

if df.empty:
    st.markdown("`>> ERROR: DATABASE EMPTY. NO RECORDS FOUND.`")
else:
    # Afișare ca tabel Markdown pentru aspect retro
    st.markdown("`>> LOADING DATA STREAMS...`")
    
    # Sortare invers cronologică
    df_display = df.sort_values(by="DATE", ascending=False)
    
    # Opțiune de ștergere
    st.dataframe(df_display, use_container_width=True, hide_index=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("[ PURGE DATABASE ]"):
        if os.path.exists(FILE_NAME):
            os.remove(FILE_NAME)
            st.warning(">> SYSTEM PURGED. REBOOTING...")
            st.experimental_rerun()

elif selection == "SYSTEM_STATS":
st.subheader("> MODULE: PERFORMANCE_METRICS")


if df.empty:
     st.markdown("`>> INSUFFICIENT DATA FOR ANALYSIS.`")
else:
    total_workouts = len(df)
    most_frequent = df['EXERCISE'].mode()[0]
    total_reps = (df['SETS'] * df['REPS']).sum()

    st.markdown(f"""
    ```text
    ---------------------------------
    | STATISTIC       | VALUE       |
    |-----------------|-------------|
    | TOTAL_ENTRIES   | {total_workouts:<11} |
    | FAVORITE_MOVE   | {most_frequent:<11} |
    | TOTAL_VOLUME    | {total_reps:<11} |
    ---------------------------------
    ```
    """)
    
    st.markdown("### > REPS DISTRIBUTION")
    # Un simplu grafic bară stilizat simplu
    chart_data = df.groupby("EXERCISE")["REPS"].sum()
    st.bar_chart(chart_data, color="#33ff00")
Footer TUI

st.markdown("---")
st.markdown(f"USER@STREAMLIT:~/CALISTHENICS $ <span class='blinking-cursor'>_</span>", unsafe_allow_html=True)
