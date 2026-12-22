
import csv
import argparse
from pathlib import Path

from app.database.db import get_connection


TABLES = [
    ("customers", "customers.csv"),
    ("products", "products.csv"),
    ("orders", "orders.csv"),
    ("order_items", "order_items.csv"),
    ("returns", "returns.csv"),
]


def load_directory(directory):
    conn = get_connection()

    try:
        for table, filename in TABLES:
            path = Path(directory) / filename

            if not path.exists():
                continue

            with open(path, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                rows = list(reader)

            if not rows:
                continue

            columns = list(rows[0].keys())
            column_sql = ", ".join(columns)
            placeholders = ", ".join("?" for _ in columns)

            sql = (
                f"INSERT OR REPLACE INTO {table} "
                f"({column_sql}) VALUES ({placeholders})"
            )

            conn.executemany(
                sql,
                [[row[col] or None for col in columns] for row in rows]
            )

            print(f"Loaded {len(rows)} records into {table}")

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", required=True)
    args = parser.parse_args()

    load_directory(args.dir)
