# orchestrator.py
from extract import extract_chunks
from transform import transform_chunk
from load import load_chunk
from db import get_engine

CSV_PATH = r'5m-Sales-Records/5m Sales Records.csv'
READ_CHUNKSIZE = 100000
TO_SQL_CHUNKSIZE = 100000
TABLE_NAME = 'sales_records'

def run_etl():
    """
    Run the ETL pipeline:
    - Read CSV in chunks
    - Transform each chunk
    - Load into PostgreSQL incrementally
    """
    engine = get_engine()
    first_chunk = True
    total_rows = 0

    try:
        for raw_chunk in extract_chunks(CSV_PATH, chunksize=READ_CHUNKSIZE):
            clean_chunk = transform_chunk(raw_chunk)

            if first_chunk:
                load_chunk(clean_chunk, engine, TABLE_NAME, if_exists='replace', to_sql_chunksize=TO_SQL_CHUNKSIZE)
                first_chunk = False
            else:
                load_chunk(clean_chunk, engine, TABLE_NAME, if_exists='append', to_sql_chunksize=TO_SQL_CHUNKSIZE)

            total_rows += len(clean_chunk)
            print(f"Loaded chunk with {len(clean_chunk)} rows. Total loaded: {total_rows}")

    except Exception as e:
        print(f"ETL failed: {e}")
    finally:
        engine.dispose()
        print(f"ETL finished. Total rows loaded: {total_rows}")

if __name__ == "__main__":
    run_etl()
