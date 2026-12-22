from app.database.db import get_connection


def get_customer_orders(customer_id):
    conn = get_connection()

    try:
        orders = conn.execute(
            """
            SELECT
                o.order_id,
                o.order_date,
                o.status,
                o.payment_method,
                oi.sku,
                p.name AS product_name,
                oi.qty,
                oi.net_unit_price,
                oi.delivered_on
            FROM orders o
            JOIN order_items oi ON o.order_id = oi.order_id
            JOIN products p ON oi.sku = p.sku
            WHERE o.customer_id = ?
            ORDER BY o.order_date DESC
            """,
            (customer_id,)
        ).fetchall()

        return [dict(order) for order in orders]

    finally:
        conn.close()