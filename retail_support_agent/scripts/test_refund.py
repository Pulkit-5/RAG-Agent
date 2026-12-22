from app.tools.refund_calculator import calculate_refund

result = calculate_refund(
    customer_id="C1001",
    order_id="O-100014",
    sku="SKU-H001",
    quantity=1,
    as_of_date="2026-12-21"
)

print(result)