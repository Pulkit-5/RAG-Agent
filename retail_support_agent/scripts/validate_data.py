
import csv
from pathlib import Path
from datetime import date

DATA = Path("data/generated")
errors = []


def read_csv(filename):
    with open(DATA / filename, encoding="utf-8") as f:
        return list(csv.DictReader(f))


customers = read_csv("customers.csv")
products = read_csv("products.csv")
orders = read_csv("orders.csv")
items = read_csv("order_items.csv")
returns = read_csv("returns.csv")

customer_ids = {x["customer_id"] for x in customers}
product_map = {x["sku"]: x for x in products}
order_map = {x["order_id"]: x for x in orders}
item_keys = {(x["order_id"], x["sku"]) for x in items}


def check(condition, message):
    if not condition:
        errors.append(message)


check(len(customers) >= 30, "Minimum 30 customers required")
check(len(products) >= 20, "Minimum 20 products required")
check(len({p["category"] for p in products}) >= 5,
      "Minimum 5 categories required")
check(len(orders) >= 60, "Minimum 60 orders required")

for order in orders:
    check(order["customer_id"] in customer_ids,
          f"Invalid customer in {order['order_id']}")

for item in items:
    sku = item["sku"]
    order_id = item["order_id"]

    check(sku in product_map, f"Unknown SKU: {sku}")
    check(order_id in order_map, f"Unknown order: {order_id}")
    check(int(item["qty"]) >= 1, f"Invalid quantity: {order_id}")

    if sku in product_map:
        price = float(item["net_unit_price"])
        check(0 < price <= float(product_map[sku]["price"]),
              f"Invalid net price: {order_id}")

    delivered = item["delivered_on"]

    if order_id in order_map:
        order = order_map[order_id]

        if order["status"] == "DELIVERED":
            check(bool(delivered),
                  f"Missing delivery date: {order_id}")
        else:
            check(not delivered,
                  f"Undelivered order has delivery date: {order_id}")

        if delivered:
            check(
                date.fromisoformat(delivered)
                >= date.fromisoformat(order["order_date"]),
                f"Delivery before order date: {order_id}"
            )

for ret in returns:
    key = (ret["order_id"], ret["sku"])
    check(key in item_keys,
          f"Return references unknown item: {ret['return_id']}")

print("\nValidation results:")

if errors:
    for error in errors:
        print("ERROR:", error)
    print(f"\nTotal violations: {len(errors)}")
else:
    print("All validation checks passed!")
