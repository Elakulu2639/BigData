# transform.py
import pandas as pd

# Canonical dataset columns
CANONICAL_COLUMNS = [
    'region', 'country', 'item_type', 'sales_channel', 'order_priority',
    'order_date', 'order_id', 'ship_date', 'units_sold', 'unit_price',
    'unit_cost', 'total_revenue', 'total_cost', 'total_profit'
]

def transform_chunk(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and transform a DataFrame chunk.
    Steps:
    - Standardize column names
    - Strip whitespace
    - Remove duplicates
    - Fill missing values
    - Convert data types
    - Drop rows missing order_id
    """
    if df.shape[1] == len(CANONICAL_COLUMNS):
        df.columns = CANONICAL_COLUMNS.copy()

    # Strip whitespace
    str_cols = df.select_dtypes(include=['object']).columns
    for c in str_cols:
        df[c] = df[c].astype(str).str.strip()

    df = df.drop_duplicates()

    # Fill missing values
    df = df.fillna({
        'region': 'Unknown',
        'country': 'Unknown',
        'item_type': 'Unknown',
        'sales_channel': 'Unknown',
        'order_priority': 'Unknown',
        'order_date': pd.NaT,
        'order_id': pd.NA,
        'ship_date': pd.NaT,
        'units_sold': 0,
        'unit_price': 0.0,
        'unit_cost': 0.0,
        'total_revenue': 0.0,
        'total_cost': 0.0,
        'total_profit': 0.0
    })

    # Convert date columns
    for date_col in ['order_date', 'ship_date']:
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col], errors='coerce')

    # Convert numeric columns (excluding order_id if it’s not purely numeric)
    numeric_cols = ['units_sold', 'unit_price', 'unit_cost', 'total_revenue', 'total_cost', 'total_profit']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Drop rows with missing order_id
    if 'order_id' in df.columns:
        df = df.dropna(subset=['order_id'])
        # df = df[df['order_id'].notna()]

    return df.reset_index(drop=True)
