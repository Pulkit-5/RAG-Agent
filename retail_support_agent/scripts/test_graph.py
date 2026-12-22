
from app.graph.workflow import app

initial_state = {
    "question": "What is the return window?",
    "customer_id": None,
    "as_of_date": "2026-12-21",
    "retrieved_documents": [],
    "resolved_documents": [],
    "answer": "",
    "status": "",
    "citations": []
}

result = app.invoke(initial_state)

print("Status:", result["status"])

print("\nResolved Documents:")

for doc in result["resolved_documents"]:
    print(
        doc["metadata"]["doc_id"],
        doc["metadata"]["version"]
    )
