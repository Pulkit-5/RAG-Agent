from app.rag.retriever import RetrievalService

retriever = RetrievalService()

results = retriever.retrieve(
    query="What is the return window?",
    top_k=3
)

for result in results:
    print("\nDocument:", result["metadata"]["doc_id"])
    print("Distance:", result["distance"])
    print("Content:", result["content"])