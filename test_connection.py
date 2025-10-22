# test_connection.py
from db import get_connection, get_engine

# Test psycopg2
try:
    conn = get_connection()
    print("psycopg2 connection OK")
    conn.close()
except Exception as e:
    print("psycopg2 connection FAILED:", e)

# Test SQLAlchemy
try:
    engine = get_engine()
    with engine.connect() as conn:
        print("SQLAlchemy engine OK")
except Exception as e:
    print("SQLAlchemy engine FAILED:", e)
