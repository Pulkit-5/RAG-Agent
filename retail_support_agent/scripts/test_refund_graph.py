from app.graph.workflow import app

result = app.invoke({
    "question": "Calculate my refund for Mixer order O-100014",
    "customer_id": "C1001",
    "as_of_date": "2026-12-21",
    "order_id": "O-100014",
    "sku": "SKU-H001",
    "quantity": 1,
    "retrieved_documents": [],
    "resolved_documents": [],
    "customer_orders": [],
    "citations": [],
    "answer": "",
    "status": "",
    "customer_details": None,
    "return_result": None,
    "refund_result": None,
    "intent": None
})

print("Status:", result["status"])
print("Answer:", result["answer"])
print("Refund:", result["refund_result"])
print("Detected intent:", result["intent"])
print("Refund:", result["refund_result"])