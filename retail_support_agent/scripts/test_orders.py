from app.database.order_queries import get_customer_orders

orders = get_customer_orders("C1001")

for order in orders:
    print(order)