from app.database.customer_queries import get_customer_details

customer = get_customer_details("C1001")

print(customer)