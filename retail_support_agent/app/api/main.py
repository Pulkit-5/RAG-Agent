import time
import uuid
from typing import Optional

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from app.database.db import get_connection
from app.graph.workflow import app as workflow

api = FastAPI()


class AskRequest(BaseModel):
    question: str
    as_of_date: Optional[str] = "2026-12-21"
    order_id: Optional[str] = None
    sku: Optional[str] = None
    quantity: Optional[int] = None


def _ensure_audit_schema(conn) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS audit_logs (
            trace_id TEXT PRIMARY KEY,
            customer_id TEXT,
            question TEXT,
            answer TEXT,
            status TEXT,
            latency_ms REAL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    columns = [row["name"] for row in conn.execute("PRAGMA table_info(audit_logs)")]
    if "latency_ms" not in columns:
        conn.execute("ALTER TABLE audit_logs ADD COLUMN latency_ms REAL")
    conn.commit()


@api.on_event("startup")
def _startup() -> None:
    conn = get_connection()
    try:
        _ensure_audit_schema(conn)
    finally:
        conn.close()


@api.get("/health")
def health():
    return {"status": "ok"}


@api.post("/ask")
def ask(request: AskRequest, x_customer_id: Optional[str] = Header(None)) -> dict:
    customer_id = x_customer_id or "C1001"
    trace_id = str(uuid.uuid4())

    state = {
        "question": request.question,
        "customer_id": customer_id,
        "as_of_date": request.as_of_date,
        "order_id": request.order_id,
        "sku": request.sku,
        "quantity": request.quantity,
    }

    start_time = time.perf_counter()
    try:
        result = workflow.invoke(state)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

    conn = get_connection()
    try:
        _ensure_audit_schema(conn)
        conn.execute(
            """
            INSERT INTO audit_logs
                (trace_id, customer_id, question, answer, status, latency_ms)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                trace_id,
                customer_id,
                request.question,
                result.get("answer", ""),
                result.get("status", ""),
                latency_ms,
            ),
        )
        conn.commit()
    finally:
        conn.close()

    return {
        "trace_id": trace_id,
        "answer": result.get("answer"),
        "status": result.get("status"),
        "citations": result.get("citations", []),
    }


@api.get("/sources")
def sources() -> dict:
    conn = get_connection()
    try:
        rows = conn.execute("SELECT * FROM source_register").fetchall()
        return {"sources": [dict(row) for row in rows]}
    finally:
        conn.close()


@api.get("/audit/{trace_id}")
def get_audit(trace_id: str) -> dict:
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM audit_logs WHERE trace_id = ?", (trace_id,)
        ).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Trace not found")
        return dict(row)
    finally:
        conn.close()
