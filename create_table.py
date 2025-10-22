# create_table.py
from db import get_connection

def create_sales_table():
    query = """
    CREATE TABLE IF NOT EXISTS sales_records (
        region TEXT,
        country TEXT,
        item_type TEXT,
        sales_channel TEXT,
        order_priority TEXT,
        order_date DATE,
        order_id BIGINT PRIMARY KEY,
        ship_date DATE,
        units_sold INTEGER,
        unit_price NUMERIC(10,2),
        unit_cost NUMERIC(10,2),
        total_revenue NUMERIC(12,2),
        total_cost NUMERIC(12,2),
        total_profit NUMERIC(12,2)
    );
    """
    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(query)
        conn.commit()
        print("✅ Table 'sales_records' created successfully.")
    except Exception as e:
        print("❌ Error creating table:", e)
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

if __name__ == "__main__":
    create_sales_table()
