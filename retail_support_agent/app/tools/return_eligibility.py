from datetime import date
from app.database.db import get_connection
from app.database.rule_queries import get_active_rules


def check_return_eligibility(customer_id, order_id, sku, requested_on):

    conn = get_connection()

    try:
        item = conn.execute(
            """
            SELECT o.customer_id, o.status, oi.delivered_on,
                   p.category
            FROM orders o
            JOIN order_items oi ON o.order_id = oi.order_id
            JOIN products p ON oi.sku = p.sku
            WHERE o.order_id = ? AND oi.sku = ?
            """,
            (order_id, sku)
        ).fetchone()

        if not item or item["customer_id"] != customer_id:
            return {"eligible": False, "reason": "Order or item not found."}

        if item["status"] != "DELIVERED" or not item["delivered_on"]:
            return {"eligible": False, "reason": "Product has not been delivered."}

        existing = conn.execute(
            """
            SELECT return_id FROM returns
            WHERE order_id = ? AND sku = ?
            """,
            (order_id, sku)
        ).fetchone()

        if existing:
            return {"eligible": False, "reason": "A return already exists."}

        rules = get_active_rules(
            requested_on,
            category=item["category"]
        )

        for rule in rules:
            if (
                rule["parameter"] == "non_returnable_category"
                and item["category"] == rule["value"]
            ):
                return {"eligible": False, "reason": "This product category is non-returnable."}

        window_rule = next(
            (r for r in rules if r["parameter"] == "return_window_days"),
            None
        )

        if not window_rule:
            return {"eligible": False, "reason": "Return policy rule unavailable."}

        days = (
            date.fromisoformat(requested_on)
            - date.fromisoformat(item["delivered_on"])
        ).days

        if days < 0 or days > int(window_rule["value"]):
            return {"eligible": False, "reason": "Return window has expired."}

        return {
            "eligible": True,
            "reason": "Product is within the return window.",
            "days_since_delivery": days
        }

    finally:
        conn.close()