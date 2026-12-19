import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

AWS_FILE = BASE_DIR / "data/processed/aws_quality_checked.parquet"
AZURE_FILE = BASE_DIR / "data/processed/azure_quality_checked.parquet"

connection = duckdb.connect(
    str(BASE_DIR / "database/finopsflow.duckdb")
)

print("\nFinOpsFlow DuckDB Analysis")

print("\n1. Total AWS Cost")

aws_cost = connection.execute(f"""
    SELECT ROUND(SUM(Cost), 2)
    FROM read_parquet('{AWS_FILE.as_posix()}')
""").fetchone()

print("AWS Total Cost:", aws_cost[0])


print("\n2. Total Azure Cost")

azure_cost = connection.execute(f"""
    SELECT ROUND(SUM(Cost), 2)
    FROM read_parquet('{AZURE_FILE.as_posix()}')
""").fetchone()

print("Azure Total Cost:", azure_cost[0])


print("\n3. Provider-wise Cost")

provider_data = connection.execute(f"""
    SELECT 'AWS' AS Provider, SUM(Cost) AS Total_Cost
    FROM read_parquet('{AWS_FILE.as_posix()}')

    UNION ALL

    SELECT 'Azure' AS Provider, SUM(Cost) AS Total_Cost
    FROM read_parquet('{AZURE_FILE.as_posix()}')
""").fetchdf()

print(provider_data)


print("\n4. AWS Service-wise Cost")

aws_services = connection.execute(f"""
    SELECT ServiceName, ROUND(SUM(Cost), 2) AS Total_Cost
    FROM read_parquet('{AWS_FILE.as_posix()}')
    GROUP BY ServiceName
    ORDER BY Total_Cost DESC
""").fetchdf()

print(aws_services)


print("\n5. Azure Service-wise Cost")

azure_services = connection.execute(f"""
    SELECT ServiceName, ROUND(SUM(Cost), 2) AS Total_Cost
    FROM read_parquet('{AZURE_FILE.as_posix()}')
    GROUP BY ServiceName
    ORDER BY Total_Cost DESC
""").fetchdf()

print(azure_services)


print("\n6. Daily Cloud Expenditure")

daily_cost = connection.execute(f"""
    SELECT Date, ROUND(SUM(Cost), 2) AS Total_Cost
    FROM (
        SELECT Date, Cost
        FROM read_parquet('{AWS_FILE.as_posix()}')

        UNION ALL

        SELECT Date, Cost
        FROM read_parquet('{AZURE_FILE.as_posix()}')
    )
    GROUP BY Date
    ORDER BY Date
""").fetchdf()

print(daily_cost.to_string(index=False))

connection.close()

print("\nDuckDB analysis completed successfully!")
