from app.database.db import get_connection


def get_customer_details(customer_id):
    conn = get_connection()

    try:
        customer = conn.execute(
            """
            SELECT customer_id, full_name, tier, city
            FROM customers
            WHERE customer_id = ?
            """,
            (customer_id,)
        ).fetchone()

        if customer is None:
            return None

        return dict(customer)

    finally:
        conn.close()