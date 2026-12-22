
from app.database.db import get_connection
from app.database.rule_queries import get_active_rules


def calculate_refund(customer_id, order_id, sku, quantity, as_of_date):
    conn = get_connection()

    try:
        item = conn.execute(
            """
            SELECT oi.net_unit_price, oi.qty, o.payment_method
            FROM order_items oi
            JOIN orders o ON oi.order_id = o.order_id
            WHERE oi.order_id = ? AND oi.sku = ?
            """,
            (order_id, sku)
        ).fetchone()

        if not item:
            return {"error": "Order item not found"}

        if quantity < 1 or quantity > item["qty"]:
            return {"error": "Invalid quantity"}

        gross_refund = item["net_unit_price"] * quantity

        rules = get_active_rules(as_of_date)

        threshold_rule = next(
            (
                rule for rule in rules
                if rule["parameter"] == "refund_approval_threshold"
            ),
            None
        )

        if not threshold_rule:
            return {"error": "Refund approval rule unavailable"}

        threshold = float(threshold_rule["value"])

        return {
            "gross_refund": round(gross_refund, 2),
            "currency": "INR",
            "payment_method": item["payment_method"],
            "human_approval_required": gross_refund > threshold,
            "note": "Restocking and reverse shipping deductions are not included."
        }

    finally:
        conn.close()
