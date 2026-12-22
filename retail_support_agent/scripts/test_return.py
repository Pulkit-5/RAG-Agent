from app.tools.return_eligibility import check_return_eligibility

result = check_return_eligibility(
    customer_id="C1001",
    order_id="O-100014",
    sku="SKU-H001",
    requested_on="2026-12-15"
)

print(result)