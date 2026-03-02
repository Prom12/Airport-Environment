import matplotlib.pyplot as plt
import pandas as pd

# Function to compute cumulative displacement for a row
def calculate_cumulative_displacement(df):
    # Identify the date-like columns (assuming YYYYMMDD format)
    date_cols = [col for col in df.columns if col.isdigit() and len(col) == 8]

    # Convert those to numeric once
    disp = df[date_cols].apply(pd.to_numeric, errors='coerce')

    # Compute cumulative displacement relative to the first column
    first_col = disp.iloc[:, 0]
    cumulative = disp.sub(first_col, axis=0).round(2)

    # Replace column names with datetime
    cumulative.columns = pd.to_datetime(cumulative.columns, format="%Y%m%d").date

    return cumulative


def CUM_DISPL(selected_columns, selected_df):
    cumulative_df = calculate_cumulative_displacement(selected_columns)
    selected_cumulative = selected_df.join(cumulative_df)
    return selected_cumulative
