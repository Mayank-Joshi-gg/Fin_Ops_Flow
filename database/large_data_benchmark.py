import duckdb
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data/processed/large_billing_data.parquet"

if not DATA_FILE.exists():
    raise FileNotFoundError("Large dataset not found. Run the generator first.")

connection = duckdb.connect()

connection.execute(f"""
    CREATE VIEW billing_data AS
    SELECT *
    FROM read_parquet('{DATA_FILE.as_posix()}')
""")

print("\nFINOPSFLOW - LARGE DATA PERFORMANCE TEST")

count = connection.execute("""
    SELECT COUNT(*) FROM billing_data
""").fetchone()[0]

print("\nTotal records:", count)

queries = {
    "Total Cost": """
        SELECT SUM(BilledCost)
        FROM billing_data
    """,

    "Provider-wise Cost": """
        SELECT ProviderName, SUM(BilledCost)
        FROM billing_data
        GROUP BY ProviderName
    """,

    "Service-wise Cost": """
        SELECT ServiceName, SUM(BilledCost)
        FROM billing_data
        GROUP BY ServiceName
    """,

    "Category-wise Cost": """
        SELECT ServiceCategory, SUM(BilledCost)
        FROM billing_data
        GROUP BY ServiceCategory
    """
}

print("\nQUERY PERFORMANCE RESULTS")

for name, query in queries.items():

    start = time.perf_counter()

    for _ in range(5):
        connection.execute(query).fetchall()

    end = time.perf_counter()

    average_time = (end - start) / 5

    print("\nQuery:", name)
    print("Average execution time:", round(average_time, 6), "seconds")

connection.close()

print("\nBenchmark completed.")
