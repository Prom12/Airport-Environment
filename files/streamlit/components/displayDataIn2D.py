import matplotlib.pyplot as plt
import streamlit as st
from matplotlib.patches import Patch

def DisplayDataIn2D(df_year):
    if df_year is None or df_year.empty:
        st.warning("⚠️ No data available for visualization.")
        return

    df = df_year.copy()

    st.markdown("### Subsidence Classification Thresholds")

    # --- Initialize session state defaults ---
    default_near = 5.0
    default_critical = 10.0

    if "near_critical_min" not in st.session_state:
        st.session_state.near_critical_min = default_near
    if "critical_min" not in st.session_state:
        st.session_state.critical_min = default_critical

    # --- Layout: sliders and reset button ---
    col1, col2, col3 = st.columns([1, 1, 0.5])
    with col1:
        near_critical_min = st.slider(
            "Near-Critical Threshold (mm)",
            min_value=0.0,
            max_value=20.0,
            value=st.session_state.near_critical_min,
            step=0.1,
        )
    with col2:
        critical_min = st.slider(
            "Critical Threshold (mm)",
            min_value=0.0,
            max_value=20.0,
            value=st.session_state.critical_min,
            step=0.1,
        )
    with col3:
        if st.button("🔄 Reset Thresholds"):
            st.session_state.near_critical_min = default_near
            st.session_state.critical_min = default_critical
            st.rerun()  # clean restart to apply reset

    # --- Update session state if changed ---
    st.session_state.near_critical_min = near_critical_min
    st.session_state.critical_min = critical_min

    # --- Classification function ---
    def classify_subsidence(val):
        val = abs(val)
        if val > st.session_state.critical_min:
            return "Critical"
        elif val >= st.session_state.near_critical_min:
            return "Near-Critical"
        else:
            return "Safe"

    if "timeseries_sum" not in df.columns:
        st.error("❌ Missing 'timeseries_sum' column — cannot classify subsidence.")
        return

    df["subsidence_class"] = df["timeseries_sum"].apply(classify_subsidence)
    df["color"] = df["subsidence_class"].map({
        "Critical": "red",
        "Near-Critical": "yellow",
        "Safe": "green"
    })

    # --- Plot ---
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.scatter(
        df["easting"],
        df["northing"],
        s=20,
        c=df["color"],
        marker='s',
        edgecolors='black',
        alpha=0.8
    )

    ax.set_xlabel("Easting (km)")
    ax.set_ylabel("Northing (km)")
    ax.set_title("2D Map of Points Classified by Cumulative Subsidence")
    ax.axis('equal')

    legend_elements = [
        Patch(facecolor=color, edgecolor='black', label=label)
        for label, color in {"Critical": "red", "Near-Critical": "yellow", "Safe": "green"}.items()
    ]
    ax.legend(handles=legend_elements, title="Subsidence Class")

    st.pyplot(fig)
