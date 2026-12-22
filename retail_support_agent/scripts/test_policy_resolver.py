
from app.rag.retriever import RetrievalService
from app.rag.policy_resolver import PolicyResolver

retriever = RetrievalService()
resolver = PolicyResolver()

documents = retriever.retrieve(
    query="What is the return window?",
    top_k=4
)

result = resolver.resolve(
    documents=documents,
    as_of_date="2026-12-21"
)

print("Status:", result["status"])

for doc in result["documents"]:
    print("Selected:", doc["metadata"]["doc_id"])
    print("Version:", doc["metadata"]["version"])
