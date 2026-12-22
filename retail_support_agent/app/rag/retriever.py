
from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import search_documents


class RetrievalService:

    def __init__(self):
        self.embedding_service = EmbeddingService()

    def retrieve(self, query: str, top_k: int = 4):

        query_embedding = self.embedding_service.embed_query(query)

        results = search_documents(
            query_embedding=query_embedding,
            top_k=top_k
        )

        retrieved_documents = []

        for document, metadata, distance in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ):
            retrieved_documents.append({
                "content": document,
                "metadata": metadata,
                "distance": distance
            })

        return retrieved_documents
