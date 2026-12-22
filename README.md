# RAG Agent

Retail AI Support Agent — a LangGraph + FastAPI RAG application for customer support (orders, returns, refunds, warranty) with a Streamlit UI.

## Features

- **LangGraph workflow** — intent classification, policy retrieval, tool-based returns/refunds
- **RAG pipeline** — document ingestion, embedding, ChromaDB vector store, metadata filtering
- **FastAPI API** — `/ask`, `/sources`, `/audit/{trace_id}` endpoints
- **Streamlit UI** — chat interface for customer queries
- **SQLite DB** — customers, products, orders, order items, returns, rule registry
- **Synthetic data generator** with deliberate edge cases

## Tech stack

LangGraph, LangChain, LangChain-Ollama, FastAPI, Streamlit, ChromaDB, sentence-transformers, pytest

## Quick start

```bash
# 1. Install dependencies
pip install -r retail_support_agent/requirements.txt

# 2. Generate synthetic data
cd retail_support_agent
python scripts/generate_data.py

# 3. Load data into SQLite
python scripts/load_data.py --dir data/generated

# 4. Ingest policy documents into ChromaDB
python -m app.rag.ingestion

# 5. Start the API
uvicorn app.api.main:api --reload

# 6. Run the UI
streamlit run app/ui/streamlit_app.py
```

## Configuration

Copy `.env.example` to `.env` and fill in your values (never commit `.env`):

```env
OLLAMA_BASE_URL=http://127.0.0.1:11434
OLLAMA_MODEL=llama3.1
DB_PATH=data/retail.db
CHROMA_PERSIST_DIR=data/chroma_db
```

## Testing

```bash
pytest
```

## Project status

See `PROGRESS.md` for the 60-day development plan and daily progress tracker.