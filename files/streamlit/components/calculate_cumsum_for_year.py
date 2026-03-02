import pandas as pd


def Calculate_cumsum_for_year(dfs_by_year):
    # Pick the 2019 DataFrame
    df_per_year = dfs_by_year.copy()

    # Identify timestamp columns (exclude easting, northing, height)
    timestamp_cols = [col for col in df_per_year.columns if col not in ["easting", "northing", "height"]]

    # Sort the timestamp columns chronologically (important if not already in order)
    sorted_cols = sorted(timestamp_cols, key=pd.to_datetime)

    # Pick the *last* column (the most recent date)
    last_col = sorted_cols[-1]
    print(f"Using last date column for cumulative displacement: {last_col}")

    # Use that column as the total displacement for the year
    df_per_year["timeseries_sum"] = df_per_year[last_col]

    # Classify points based on cumulative subsidence (in mm)
    def classify_subsidence(val):
        val = abs(val)
        if val > 10:
            return "Critical"
        elif val >= 5:
            return "Near-Critical"
        else:
            return "Safe"

    df_per_year["subsidence_class"] = df_per_year["timeseries_sum"].apply(classify_subsidence)

    # Map classes to colors
    color_map = {
        "Critical": "red",
        "Near-Critical": "yellow",
        "Safe": "green"
    }
    df_per_year["color"] = df_per_year["subsidence_class"].map(color_map)

    # Inspect the DataFrame
    return df_per_year