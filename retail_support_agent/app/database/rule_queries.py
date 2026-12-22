from app.database.db import get_connection


def get_active_rules(as_of_date, category="ALL", tier="ALL"):
    conn = get_connection()

    try:
        rules = conn.execute(
            """
            SELECT *
            FROM rule_registry
            WHERE effective_from <= ?
              AND (effective_to IS NULL OR effective_to >= ?)
              AND (scope_categories = 'ALL' OR scope_categories = ?)
              AND (scope_tiers = 'ALL' OR scope_tiers = ?)
            """,
            (as_of_date, as_of_date, category, tier)
        ).fetchall()

        return [dict(rule) for rule in rules]

    finally:
        conn.close()