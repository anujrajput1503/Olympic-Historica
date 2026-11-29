# FILE: preprocessor.py
import pandas as pd


def preprocess(df, region_df):
    """
    Preprocesses the Olympic data.
    - Filters for Summer Olympics
    - Merges with region data on 'NOC'
    - Drops full duplicates
    - One-hot encodes the 'Medal' column
    - Fills NaN in 'Medal' and 'region' for consistency
    """

    # 1. Filtering for Summer Olympics
    df = df[df['Season'] == 'Summer'].copy()

    # 2. Merge with region_df on 'NOC'
    df = df.merge(region_df, on='NOC', how='left')

    # 3. Dropping duplicates (Athlete participation in a specific event in a specific year)
    df.drop_duplicates(inplace=True)

    # 4. One-hot encoding medals (create Gold, Silver, Bronze columns)
    # Fill NaN in 'Medal' column with 'No Medal' before one-hot encoding for consistency
    df['Medal'].fillna('No Medal', inplace=True)
    df = pd.concat([df, pd.get_dummies(df['Medal'])], axis=1)

    # Ensure 'region' column has no NaNs after merge for consistent analysis
    # For athletes with no matching region, 'region' might be NaN.
    # It's good practice to handle these, e.g., by filling with 'Unknown'
    df['region'] = df['region'].fillna('Unknown').astype(str)

    return df