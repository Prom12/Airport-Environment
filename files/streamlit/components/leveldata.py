import pandas as pd
import numpy as np
from pykrige.ok import OrdinaryKriging 

def LevelDATA(df, n_cells=10):
    """
    Convert PS-InSAR points into a regular orthogonal grid with automatic grid sizing.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Must contain columns: 'easting', 'northing', 'height', optional displacements
    n_cells : int
        Approximate number of grid cells along the maximum axis
    
    Returns:
    --------
    df_grid : pd.DataFrame
        Grid representation with one row per grid cell (averaged values)
    """
    
    df = df.copy()
    print(df)
    # Ensure coordinates and numeric columns are numeric
    for col in ['easting','northing','2023-01-05']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    df = df.dropna(subset=['easting','northing','2023-01-05'])
    print("....................................")
    print(df['easting'])
   
    # Require at least 3 points for kriging
    if df is None or len(df) < 3:
        raise ValueError("Not enough data points for kriging. Need at least 3.")

    

    

         # Compute ranges
    x_range = df['easting'].max() - df['easting'].min()
    y_range = df['northing'].max() - df['northing'].min()
    
    x = df['easting']
    y = df['northing']
    values = df['2023-01-05']
    
    # Drop NaN rows
    # df = df.dropna(subset=['x', 'y', 'value'])
    # if len(df) < 3:
            # raise ValueError("After removing NaNs, not enough data points for kriging.")
    

    print(f'y: {y.size}')
    print(f'values: {values.size}')


    OK = OrdinaryKriging(
        x,
        y,
        values,
        variogram_model='gaussian',  # <--- Linear variogram model
        verbose=True,
        enable_plotting=False
    )
    

    
    # Determine grid size automatically
    grid_size = max(x_range, y_range) / n_cells
    if grid_size == 0:
        grid_size = 1e-5  # fallback for very small ranges
    
    # Compute grid indices
    df['x_idx'] = ((df['easting'] - df['easting'].min()) // grid_size).astype(int)
    df['y_idx'] = ((df['northing'] - df['northing'].min()) // grid_size).astype(int)
    
    # Identify numeric columns to average
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    numeric_cols = [c for c in numeric_cols if c not in ['x_idx','y_idx']]
    
    # Group by grid cell and compute mean
    df_grid = df.groupby(['x_idx','y_idx'])[numeric_cols].mean().reset_index()
    
    # Convert back to approximate real coordinates (center of each cell)
    df_grid['easting'] = df_grid['x_idx'] * grid_size + df['easting'].min() + grid_size/2
    df_grid['northing'] = df_grid['y_idx'] * grid_size + df['northing'].min() + grid_size/2

    z_pred, z_var = OK.execute('grid', df_grid, df_grid)
    
    df_grid = df_grid.drop(columns=['x_idx','y_idx'])
    
    print(f"Auto grid_size used: {grid_size:.6f}")
    print(f"Number of gridded points: {len(df_grid)}")
    
    return z_pred
