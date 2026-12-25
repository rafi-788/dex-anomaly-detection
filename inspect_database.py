# from sqlalchemy import inspect

# from src.data.database import get_engine


# def inspect_database():
#     """Display database tables and their column definitions."""

#     engine = get_engine()
#     inspector = inspect(engine)

#     try:
#         tables = inspector.get_table_names()

#         print("\nDATABASE TABLES")
#         print("-" * 40)

#         for table in tables:
#             print(f"\nTable: {table}")

#             columns = inspector.get_columns(table)

#             for column in columns:
#                 print(
#                     f"  {column['name']:<25} "
#                     f"{column['type']}"
#                 )

#     finally:
#         engine.dispose()


# if __name__ == "__main__":
#     inspect_database()

import pandas as pd

from sqlalchemy import text

from src.data.database import get_engine


def inspect_swaps():
    """Retrieve basic statistics about the swaps dataset."""

    engine = get_engine()

    queries = {
        "record_count": """
            SELECT COUNT(*) AS total_records
            FROM swaps;
        """,

        "timestamp_coverage": """
            SELECT
                MIN(timestamp) AS earliest_swap,
                MAX(timestamp) AS latest_swap
            FROM swaps;
        """,

        "missing_values": """
            SELECT
                COUNT(*) FILTER (WHERE timestamp IS NULL) AS missing_timestamp,
                COUNT(*) FILTER (WHERE amount_usd IS NULL) AS missing_amount_usd,
                COUNT(*) FILTER (WHERE amount0 IS NULL) AS missing_amount0,
                COUNT(*) FILTER (WHERE amount1 IS NULL) AS missing_amount1
            FROM swaps;
        """,

        "duplicate_ids": """
            SELECT
                COUNT(*) - COUNT(DISTINCT id) AS duplicate_ids
            FROM swaps;
        """
    }

    try:
        for name, query in queries.items():

            print(f"\n{name.upper()}")
            print("-" * 40)

            df = pd.read_sql_query(text(query), engine)

            print(df.to_string(index=False))

    finally:
        engine.dispose()


if __name__ == "__main__":
    inspect_swaps()