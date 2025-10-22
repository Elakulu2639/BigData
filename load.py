# load.py
import pandas as pd
from sqlalchemy.engine import Engine
from db import get_engine

def load_chunk(
    df: pd.DataFrame,
    engine: Engine,
    table_name: str,
    if_exists: str = 'append',
    to_sql_chunksize: int = 100000
):
    """
    Load a DataFrame chunk into PostgreSQL.
    """
    df.to_sql(
        table_name,
        engine,
        if_exists=if_exists,
        index=False,
        method='multi',
        chunksize=to_sql_chunksize
    )
