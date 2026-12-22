from app.graph.workflow import app

initial_state = {
    "question": "Can I return my Mixer?",
    "customer_id": "C1001",
    "order_id": "O-100014",
    "sku": "SKU-H001",
    "as_of_date": "2026-12-15",
    "intent": None,
    "retrieved_documents": [],
    "resolved_documents": [],
    "customer_details": None,
    "customer_orders": [],
    "return_result": None,
    "answer": "",
    "status": "",
    "citations": []
}

result = app.invoke(initial_state)

print("\nStatus:", result["status"])
print("\nAnswer:", result["answer"])
print("\nCitations:")

for citation in result["citations"]:
    print(citation)

print("\nCustomer:", result["customer_details"])
print("\nOrders:", result["customer_orders"])
print("\nReturn eligibility:", result["return_result"])