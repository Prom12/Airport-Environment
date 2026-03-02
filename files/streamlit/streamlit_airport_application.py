import streamlit as st
import pandas as pd
from io import BytesIO

from components.loaddata import LOADCSVDATA
from components.filterdata import FilterDATA
from components.calculate_cumulative_displacement import CUM_DISPL
from components.downscale_north_n_east import DownScale
from components.filter_by_year import FilterByYear
from components.displayDataIn2D import DisplayDataIn2D
from components.calculate_cumsum_for_year import Calculate_cumsum_for_year
from components.leveldata import LevelDATA
from components.displaylevellingDataIn2D import DisplayLevellingDataIn2D

st.title("✈️ Fiumicino Airport Runway Data Processing")

# -----------------------------
# Session State Initialization
# -----------------------------
if "slider_enabled" not in st.session_state:
    st.session_state.slider_enabled = False

# -----------------------------
# 1. Load CSV (cached)
# -----------------------------
# @st.cache_data
def cached_load_csv():
    return LOADCSVDATA()

df = cached_load_csv()
if df is not None:
    st.subheader("Raw Data")
    st.data_editor(df, height=250)

# -----------------------------
# 2. Filter Data (cached)
# -----------------------------
@st.cache_data
def cached_filter(df):
    return FilterDATA(df)

selected_columns, selected_df = cached_filter(df)
if selected_columns is not None:
    st.subheader("Filtered Data")
    st.data_editor(selected_columns, height=250)

# -----------------------------
# 3. Cumulative Displacement (cached)
# -----------------------------
@st.cache_data
def cached_cumulative(selected_columns, selected_df):
    return CUM_DISPL(selected_columns, selected_df)

selected_cumulative = cached_cumulative(selected_columns, selected_df)
if selected_cumulative is not None:
    st.subheader("Cumulative Displacement")
    st.data_editor(selected_cumulative, height=250)

    # Download Cumulative Displacement
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        selected_cumulative.to_excel(writer, index=False, sheet_name='Cumulative_Displacement')
    st.download_button(
        "📥 Download Cumulative Displacement",
        buffer.getvalue(),
        file_name="cumulative_displacement.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# -----------------------------
# 4. Downscale Data (cached)
# -----------------------------
@st.cache_data
def cached_downscale(df):
    return DownScale(df)

selected_columns_filtered = cached_downscale(selected_cumulative)
if selected_columns_filtered is not None:
    st.subheader("DownScaled North and East Data")
    st.data_editor(selected_columns_filtered, height=250)

# -----------------------------
# 5. Filter Data By Year
# -----------------------------
st.markdown("---")
st.subheader("Filter Data By Year")
st.session_state.slider_enabled = st.checkbox(
    "Use Slider to Select Year",
    value=st.session_state.slider_enabled,
    help="Toggle between dropdown or slider for year selection."
)

# @st.cache_data
def cached_filter_by_year(df_filtered):
    return FilterByYear(df_filtered)

dfs_by_year, selected_year = cached_filter_by_year(selected_columns_filtered)

if not st.session_state.slider_enabled and dfs_by_year is not None:
    st.subheader(f"Filtered Data ({selected_year})")
    st.data_editor(dfs_by_year, height=250)

    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        dfs_by_year.to_excel(writer, index=False, sheet_name=f'Filtered_Data_{selected_year}')
    st.download_button(
        f"📥 Download Filtered Data ({selected_year})",
        buffer.getvalue(),
        file_name=f"Filtered_Data_{selected_year}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# -----------------------------
# 6. Calculate Cumulative Sum Per Year (cached)
# -----------------------------
@st.cache_data
def cached_cumsum(df_by_year):
    return Calculate_cumsum_for_year(df_by_year)

df_per_year = cached_cumsum(dfs_by_year)
if not st.session_state.slider_enabled and df_per_year is not None:
    st.subheader(f"Cumulative Sum Per Year ({selected_year})")
    st.data_editor(df_per_year, height=250)

    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df_per_year.to_excel(writer, index=False, sheet_name=f'Cumulative_Sum_{selected_year}')
    st.download_button(
        f"📥 Download Cumulative Sum ({selected_year})",
        buffer.getvalue(),
        file_name=f"Cumulative_Sum_{selected_year}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# -----------------------------
# 7. 2D Plot of Subsidence
# -----------------------------
if df_per_year is not None:
    st.subheader("2D Visualization of Subsidence")
    DisplayDataIn2D(df_per_year)


# -----------------------------
# 8. 2D Plot of Levelled Subsidence
# -----------------------------
df_per_year_levelled = LevelDATA(df_per_year)

if df_per_year is not None:
    st.subheader(f"Levelled Output ({selected_year})")
    st.data_editor(df_per_year_levelled, height=250)

    st.subheader("2D Visualization of Levelled Subsidence")
    DisplayLevellingDataIn2D(df_per_year_levelled)

