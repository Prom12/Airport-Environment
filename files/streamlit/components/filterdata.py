
def FilterDATA(df):
    
    # Pattern-based timestamp columns
    timestamp_cols = df.filter(regex=r"^\d{8}$")

    # Explicit additional columns
    other_cols = ["easting", "northing", "height"]
    selected_df = df[other_cols]

    # Combine them properly
    selected_columns = selected_df.join(timestamp_cols)

    return selected_columns, selected_df