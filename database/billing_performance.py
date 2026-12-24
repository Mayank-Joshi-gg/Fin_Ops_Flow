import duckdb
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data/processed/unified_focus.parquet"
DB_FILE = BASE_DIR / "database/finopsflow.duckdb"

if not DATA_FILE.exists():
    raise FileNotFoundError("Unified Parquet file not found. Complete Day 11 first.")

connection = duckdb.connect(str(DB_FILE))

connection.execute("""
    CREATE OR REPLACE VIEW billing_data AS
    SELECT *
    FROM read_parquet(?)
""", [str(DATA_FILE)])

print("\nFINOPSFLOW - SQL BILLING ANALYSIS")

print("\n1. Total Cloud Cost")

result = connection.execute("""
    SELECT ROUND(SUM(BilledCost), 2) AS TotalCost
    FROM billing_data
""").fetchdf()

print(result)

print("\n2. Provider-wise Cost")

result = connection.execute("""
    SELECT
        ProviderName,
        ROUND(SUM(BilledCost), 2) AS TotalCost
    FROM billing_data
    GROUP BY ProviderName
    ORDER BY TotalCost DESC
""").fetchdf()

print(result)

print("\n3. Service-wise Cost")

result = connection.execute("""
    SELECT
        ServiceName,
        ROUND(SUM(BilledCost), 2) AS TotalCost
    FROM billing_data
    GROUP BY ServiceName
    ORDER BY TotalCost DESC
""").fetchdf()

print(result)

print("\n4. Service Category-wise Cost")

result = connection.execute("""
    SELECT
        ServiceCategory,
        ROUND(SUM(BilledCost), 2) AS TotalCost
    FROM billing_data
    GROUP BY ServiceCategory
    ORDER BY TotalCost DESC
""").fetchdf()

print(result)

print("\n5. Daily Cloud Cost")

result = connection.execute("""
    SELECT
        CAST(ChargePeriodStart AS DATE) AS UsageDate,
        ROUND(SUM(BilledCost), 2) AS DailyCost
    FROM billing_data
    GROUP BY UsageDate
    ORDER BY UsageDate
""").fetchdf()

print(result)

print("\n6. Provider and Service Comparison")

result = connection.execute("""
    SELECT
        ProviderName,
        ServiceName,
        ROUND(SUM(BilledCost), 2) AS TotalCost
    FROM billing_data
    GROUP BY ProviderName, ServiceName
    ORDER BY ProviderName, TotalCost DESC
""").fetchdf()

print(result)

print("\n7. Query Performance Test")

query = """
    SELECT
        ProviderName,
        ServiceCategory,
        SUM(BilledCost) AS TotalCost
    FROM billing_data
    GROUP BY ProviderName, ServiceCategory
"""

start_time = time.perf_counter()

for i in range(10):
    connection.execute(query).fetchall()

end_time = time.perf_counter()

total_time = end_time - start_time
average_time = total_time / 10

print("Number of executions:", 10)
print("Total time:", round(total_time, 6), "seconds")
print("Average query time:", round(average_time, 6), "seconds")

print("\nSQL analysis completed.")

connection.close()
