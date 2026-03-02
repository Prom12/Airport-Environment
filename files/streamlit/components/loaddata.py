import streamlit as st
import pandas as pd
import os
import time

# Preloaded files dictionary
FILES = {
    "MagNimbus (Magnetic Data)": "MagNimbus.csv",
    "EGMS Cropped (2019–2023)": "Punti_Filtrati.csv",
    "Sentinel Data (2015–2021)": "sentinel_desc_def_invio.csv"
}

@st.cache_data
def load_csv(path_or_file):
    """Load CSV from file path or uploaded file object"""
    return pd.read_csv(path_or_file)

def get_preloaded_path(filename):
    """Return full path to preloaded CSV"""
    base_path = "python_airport/data/edited"
    return os.path.join(base_path, filename)

def LOADCSVDATA():
    """
    Streamlit component to load a CSV.
    Handles preloaded files and optional upload.
    Returns a DataFrame or None.
    """
    # Preloaded file selection
    selected_label = st.selectbox("Select a preloaded dataset:", ["None"] + list(FILES.keys()))
    selected_file = FILES.get(selected_label, None)

    # Upload only if no preloaded file selected
    uploaded_file = None
    if selected_label == "None":
        uploaded_file = st.file_uploader("Or upload your own CSV file", type=["csv"])

    # Load the DataFrame
    df = None
    msg_placeholder = st.empty()
    
    if uploaded_file is not None:
        df = load_csv(uploaded_file)
        msg_placeholder.info(f"✅ Loaded uploaded file: {uploaded_file.name}")
        time.sleep(5)
        msg_placeholder.empty()
    elif selected_file is not None:
        path = get_preloaded_path(selected_file)
        df = load_csv(path)
        msg_placeholder.info(f"✅ Loaded preloaded file: {selected_file}")
        time.sleep(5)
        msg_placeholder.empty()
    else:
        st.warning("Please select a preloaded file or upload your own CSV.")
    
    return df
