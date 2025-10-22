# extract.py
import pandas as pd

def extract_chunks(csv_path: str, chunksize: int = 100000):
    """
    Read the CSV file in chunks and yield each chunk as a DataFrame.
    - csv_path: path to CSV file
    - chunksize: number of rows per chunk (tune for memory/performance)
    """
    for chunk in pd.read_csv(csv_path, chunksize=chunksize, low_memory=False):
        yield chunk
