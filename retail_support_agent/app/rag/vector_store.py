import chromadb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
CHROMA_PATH = BASE_DIR / "data" / "chroma_db"

client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

collection = client.get_or_create_collection(
    name="retail_policies",
    metadata={"hnsw:space": "cosine"}
)


def add_documents(chunks, embeddings, metadatas, ids):
    collection.upsert(
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )


def search_documents(query_embedding, top_k=4):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )