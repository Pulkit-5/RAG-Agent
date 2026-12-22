import sqlite3
from app.database.db import get_connection

rules = [
    (
        "RULE-001",
        "Return window",
        "return_window_days",
        "<=",
        "7",
        "ALL",
        "ALL",
        "2026-01-01",
        None,
        "RET-002",
        "Return window"
    ),
    (
        "RULE-002",
        "Grocery products are non-returnable",
        "non_returnable_category",
        "==",
        "GROCERY",
        "ALL",
        "ALL",
        "2026-01-01",
        None,
        "RET-002",
        "Non-returnable products"
    ),
(
    "RULE-003",
    "Refund approval threshold",
    "refund_approval_threshold",
    ">",
    "10000",
    "ALL",
    "ALL",
    "2025-01-01",
    None,
    "WR-001",
    "Refund approval"
)
]

conn = get_connection()

try:
    conn.executemany(
        """
        INSERT OR REPLACE INTO rule_registry
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rules
    )
    conn.commit()
    print("Rules inserted successfully!")

finally:
    conn.close()