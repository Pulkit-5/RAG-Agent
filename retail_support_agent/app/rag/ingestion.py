
import csv
import re
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import add_documents


BASE_DIR = Path(__file__).resolve().parents[2]
POLICY_DIR = BASE_DIR / "data" / "policies"
REGISTER_PATH = POLICY_DIR / "source_register.csv"


class DocumentIngestion:

    def __init__(self):
        self.embedding_service = EmbeddingService()

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

    def load_source_register(self):
        with open(REGISTER_PATH, "r", encoding="utf-8-sig") as file:
            return {
                row["doc_id"]: row
                for row in csv.DictReader(file)
            }

    def ingest_documents(self):

        source_register = self.load_source_register()

        all_chunks = []
        all_metadatas = []
        all_ids = []

        for file_path in POLICY_DIR.glob("*.txt"):

            text = file_path.read_text(encoding="utf-8")

            match = re.search(
                r"Document ID:\s*(.+)",
                text
            )

            if not match:
                print(f"Skipping {file_path.name}: missing Document ID")
                continue

            doc_id = match.group(1).strip()

            if doc_id not in source_register:
                print(f"Skipping {file_path.name}: missing source register entry")
                continue

            metadata = source_register[doc_id]

            chunks = self.text_splitter.split_text(text)

            for index, chunk in enumerate(chunks):

                all_chunks.append(chunk)

                all_metadatas.append({
                    "doc_id": doc_id,
                    "title": metadata["title"],
                    "version": metadata["version"],
                    "effective_from": metadata["effective_from"],
                    "effective_to": metadata["effective_to"],
                    "authority_level": int(metadata["authority_level"]),
                    "source_file": file_path.name,
                    "supersedes": metadata["supersedes"],
                    "scope_categories": metadata["scope_categories"],
                    "scope_tiers": metadata["scope_tiers"],
                })

                all_ids.append(f"{doc_id}_chunk_{index}")

        if not all_chunks:
            print("No documents found to ingest.")
            return

        embeddings = self.embedding_service.embed_documents(
            all_chunks
        )

        add_documents(
            chunks=all_chunks,
            embeddings=embeddings,
            metadatas=all_metadatas,
            ids=all_ids
        )

        print(f"Successfully ingested {len(all_chunks)} chunks.")


if __name__ == "__main__":
    ingestion = DocumentIngestion()
    ingestion.ingest_documents()
