import pandas as pd
import re
import streamlit as st

@st.cache_data
def _filter_by_year(selected_columns_filtered, year, data_by_year):
    """Cached helper: returns filtered dataframe for the given year."""
    return selected_columns_filtered[
        ["easting", "northing", "height"] + data_by_year[year]
    ]

def FilterByYear(selected_columns_filtered):
    if selected_columns_filtered is None or selected_columns_filtered.empty:
        st.warning("⚠️ No data available to filter.")
        return None, None

    selected_columns_filtered.columns = selected_columns_filtered.columns.map(str)

    # Identify date-like columns
    timestamp_cols = [
        col for col in selected_columns_filtered.columns
        if re.match(r'^\d{8}$', col) or re.match(r'^\d{4}-\d{2}-\d{2}$', col)
    ]

    if not timestamp_cols:
        st.error("No valid date columns found.")
        return None, None

    date_cols = pd.to_datetime(timestamp_cols, errors='coerce')

    # Separate by year
    data_by_year = {}
    for date, col in zip(date_cols, timestamp_cols):
        if pd.notnull(date):
            year = date.year
            data_by_year.setdefault(year, []).append(col)

    available_years = sorted(data_by_year.keys())
    if not available_years:
        st.error("No valid year data found.")
        return None, None

    # -----------------------------
    # Use slider or dropdown
    # -----------------------------
    if st.session_state.get("slider_enabled", False):
        # Use a select slider (shows tick marks and all values)
        selected_year = st.select_slider(
            "Select Year (Timeline View)",
            options=available_years,
            value=max(available_years),
            format_func=lambda x: str(x)
        )
    else:
        # Default dropdown mode
        selected_year = st.selectbox(
            "Select Year (Dropdown View)",
            available_years,
            index=len(available_years) - 1
        )

    # Use cached helper to extract the year-specific dataframe
    filtered_df = _filter_by_year(selected_columns_filtered, selected_year, data_by_year)

    return filtered_df, selected_year
