import streamlit as st
import numpy as np
import pandas as pd

@st.cache_data
def DownScale(selected_cumulative):
    """
    Downscale easting and northing to km **in-place** without copying the DataFrame.
    Extremely memory-efficient for very large datasets.
    """
    if selected_cumulative is None or selected_cumulative.empty:
        return selected_cumulative

    # Ensure numeric types and downscale directly in-place
    for col in ["easting", "northing"]:
        selected_cumulative[col] = pd.to_numeric(selected_cumulative[col], errors='coerce')
        selected_cumulative[col] *= 1e-5  # meters -> km

    return selected_cumulative
