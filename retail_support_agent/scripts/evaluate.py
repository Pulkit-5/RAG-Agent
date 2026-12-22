import json
import time
from pathlib import Path

import requests

API_URL = "http://127.0.0.1:8000/ask"

cases = json.loads(
    Path("data/evaluation_cases.json").read_text(encoding="utf-8")
)

results = []
latencies = []

for case in cases:
    payload = {
        "question": case["question"],
        "as_of_date": case.get("as_of_date", "2026-12-21"),
        "order_id": case.get("order_id"),
        "sku": case.get("sku"),
        "quantity": case.get("quantity"),
    }
    headers = {"X-Customer-Id": case["customer_id"]}
    try:
        start = time.perf_counter()
        response = requests.post(API_URL, json=payload, headers=headers)
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
        latencies.append(elapsed_ms)
        data = response.json()
        results.append({
            "id": case["id"],
            "status_code": response.status_code,
            "latency_ms": elapsed_ms,
            "trace_id": data.get("trace_id"),
            "answer": data.get("answer"),
            "status": data.get("status"),
            "citations": data.get("citations", []),
            "error": None,
        })
    except Exception as exc:
        results.append({
            "id": case["id"],
            "status_code": None,
            "latency_ms": None,
            "trace_id": None,
            "answer": None,
            "status": None,
            "citations": [],
            "error": str(exc),
        })

print(f"Ran {len(results)} cases")
print(f"Successful: {sum(1 for r in results if r['error'] is None)}")
print(f"Failed: {sum(1 for r in results if r['error'] is not None)}")
if latencies:
    print(f"Avg latency: {round(sum(latencies) / len(latencies), 2)} ms")
    print(f"Max latency: {max(latencies)} ms")
    print(f"Min latency: {min(latencies)} ms")

for r in results:
    flag = "OK" if r["error"] is None else "FAIL"
    print(f"[{flag}] Case {r['id']}: {r['latency_ms']} ms | {r['status']} | {r['error'] or r['answer'][:80]}")
