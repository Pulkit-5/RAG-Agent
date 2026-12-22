from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import search_documents

embedding_service = EmbeddingService()

query = "How many days do customers have to return a product?"

query_embedding = embedding_service.embed_query(query)

results = search_documents(query_embedding, top_k=3)

for document, metadata in zip(
    results["documents"][0],
    results["metadatas"][0]
):
    print("\nDocument:", metadata["doc_id"])
    print("Content:", document)