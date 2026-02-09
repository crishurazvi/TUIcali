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
