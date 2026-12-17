## Objective
To convert cleaned AWS and Azure billing datasets
from CSV format to Parquet format.

## Work Completed
- Read the cleaned AWS and Azure CSV files.
- Converted date columns into proper date format.
- Used PyArrow to convert CSV data into Parquet.
- Applied Snappy compression.
- Read the generated Parquet files to verify the conversion.
- Compared CSV and Parquet file sizes.

## Output Files
- aws_quality_checked.parquet
- azure_quality_checked.parquet

## Benefits of Parquet
- Efficient storage of large datasets.
- Supports compression.
- Useful for analytical queries.
- Allows efficient reading of selected columns.

## Result
Both AWS and Azure datasets were successfully
converted into Parquet format.

The record counts were checked after conversion
to ensure data was preserved.

## Tools Used
- Python
- Pandas
- PyArrow