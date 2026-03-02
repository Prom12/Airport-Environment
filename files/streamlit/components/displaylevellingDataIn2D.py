import matplotlib.pyplot as plt
import streamlit as st
from matplotlib.patches import Patch

def DisplayLevellingDataIn2D(df_per_year_levelled):
    # Create a figure and axis
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Scatter plot of gridded points
    ax.scatter(df_per_year_levelled['easting'], 
               df_per_year_levelled['northing'], 
               s=3, 
               c='red', 
               label='Gridded Points')
    
    # Labels and title
    ax.set_xlabel('Easting')
    ax.set_ylabel('Northing')
    ax.set_title('Gridded / Reduced Point Cloud')
    
    # Optional: add a legend
    ax.legend()
    # Display the figure in Streamlit
    st.pyplot(fig)

    fig.savefig("fig_1_grid.svg")
    
    # Close figure to prevent overlap if function is called multiple times
    plt.close(fig)
