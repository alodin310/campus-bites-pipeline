import psycopg2
import os

# Connection details for the local PostgreSQL database running in Docker
DB = dict(
    host="localhost",
    port=5432,
    dbname="campus_bites",
    user="postgres",
    password="postgres",
)

# Path to the CSV file, relative to this script's location
CSV_PATH = os.path.join(os.path.dirname(__file__), "data", "campus_bites_orders.csv")

# SQL to create the orders table if it doesn't already exist
CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS orders (
    order_id            INTEGER PRIMARY KEY,
    order_date          DATE,
    order_time          TIME,
    customer_segment    TEXT,
    order_value         NUMERIC(8, 2),
    cuisine_type        TEXT,
    delivery_time_mins  INTEGER,
    promo_code_used     BOOLEAN,
    is_reorder          BOOLEAN
);
"""

# SQL to bulk-load the CSV into the orders table.
# COPY ... FROM STDIN is faster than row-by-row inserts and handles
# type conversion (dates, booleans, decimals) automatically.
COPY_SQL = """
COPY orders (
    order_id, order_date, order_time, customer_segment, order_value,
    cuisine_type, delivery_time_mins, promo_code_used, is_reorder
)
FROM STDIN
DELIMITER ','
CSV HEADER
NULL '';
"""

# Connect to the database, create the table, load the CSV, and confirm the row count
with psycopg2.connect(**DB) as conn, conn.cursor() as cur:
    cur.execute(CREATE_TABLE)
    # Clear existing rows so the script can be re-run without duplicate key errors
    cur.execute("TRUNCATE TABLE orders;")
    with open(CSV_PATH) as f:
        cur.copy_expert(COPY_SQL, f)
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM orders;")
    count = cur.fetchone()[0]
    print(f"Loaded {count} rows into orders.")
