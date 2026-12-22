# RAG Agent — 60-Day Development Progress Tracker

**Repository:** https://github.com/Pulkit-5/RAG-Agent  
**Project:** C:\Users\pulki\PycharmProjects\rag agent  
**Schedule:** Daily at 8:00 PM IST (Asia/Kolkata)  
**Total milestones:** 60  
**Conventional Commits:** `feat|fix|docs|test|refactor|chore(scope): description`

| # | Milestone | Phase | Status | Completed Date | Commit Hash | Push Status |
|---|-----------|-------|--------|----------------|-------------|-------------|
| 1 | Git init + `.gitignore` + sensitive-file audit; initial commit | Foundation | pending | | | |
| 2 | `README.md`: overview, features, tech stack, quickstart | Foundation | pending | | | |
| 3 | `LICENSE` (MIT) | Foundation | pending | | | |
| 4 | Pin `requirements.txt` versions + `pytest.ini` | Foundation | pending | | | |
| 5 | `tests/` package: `__init__.py`, `conftest.py`; port `scripts/test_*.py` into pytest | Foundation | pending | | | |
| 6 | `.env.example` template (no real values) | Foundation | pending | | | |
| 7 | `Dockerfile` (Python slim, deps, expose 8000) | Foundation | pending | | | |
| 8 | `docker-compose.yml` (API service + volumes) | Foundation | pending | | | |
| 9 | `scripts/init_db.py`: build `retail.db` from `schema.sql` idempotently | Foundation | pending | | | |
| 10 | `compileall` on all `app/` modules; fix import errors | Foundation | pending | | | |
| 11 | `db.py`: connection context manager, env-configurable path | Database | pending | | | |
| 12 | `customer_queries.py` + tests | Database | pending | | | |
| 13 | `order_queries.py` + tests | Database | pending | | | |
| 14 | `rule_queries.py` + tests (effective dates, tiers, categories) | Database | pending | | | |
| 15 | Referential integrity & CHECK constraint tests | Database | pending | | | |
| 16 | Parameterized-query audit (SQL injection safety) | Database | pending | | | |
| 17 | Phase-2 test run: `pytest tests/database` green | Database | pending | | | |
| 18 | DB migration smoke test | Database | pending | | | |
| 19 | `llm.py`: Ollama client wrapper (env model, timeout) + tests | RAG | pending | | | |
| 20 | `embeddings.py` + tests | RAG | pending | | | |
| 21 | `vector_store.py` (ChromaDB add/query/delete) + tests | RAG | pending | | | |
| 22 | `retriever.py` metadata filtering + tests | RAG | pending | | | |
| 23 | `policy_resolver.py` (as_of_date, authority, supersedes) + tests | RAG | pending | | | |
| 24 | `ingestion.py`: idempotent re-ingest + CLI + tests | RAG | pending | | | |
| 25 | Run ingestion on `data/policies`; verify Chroma contents | RAG | pending | | | |
| 26 | Phase-3 test run green | RAG | pending | | | |
| 27 | `classify_intent_node` + tests (structured output, parse fallback) | Graph | pending | | | |
| 28 | `retrieve_node` + tests | Graph | pending | | | |
| 29 | `resolve_policy_node` + tests | Graph | pending | | | |
| 30 | `generate_answer_node` + tests (citations enforced, refund disclaimer) | Graph | pending | | | |
| 31 | `fetch_customer_data_node` + tests | Graph | pending | | | |
| 32 | `return_eligibility_node` + tests | Graph | pending | | | |
| 33 | `refund_calculation_node` + tests | Graph | pending | | | |
| 34 | Full intent-route integration + checkpointer persistence test | Graph | pending | | | |
| 35 | `refund_calculator.py` + tests (gross refund, fee disclosure) | Tools | pending | | | |
| 36 | `return_eligibility.py` + tests (7-day window, non-returnable categories) | Tools | pending | | | |
| 37 | `order_tools.py` (status lookup) + tests | Tools | pending | | | |
| 38 | `warranty_tools.py` (warranty from order_date + warranty_months) + tests | Tools | pending | | | |
| 39 | Tools edge-case tests (expired warranty, out-of-window return) | Tools | pending | | | |
| 40 | Tools-to-graph integration test | Tools | pending | | | |
| 41 | `api/main.py` hardening: startup/shutdown, error handling, logging | API | pending | | | |
| 42 | `/ask` tests (valid, missing fields, failure → 500) | API | pending | | | |
| 43 | `/sources` + `/audit/{trace_id}` tests (incl. 404) | API | pending | | | |
| 44 | Audit log persistence test | API | pending | | | |
| 45 | API exception handlers + DB health check | API | pending | | | |
| 46 | API test suite green (TestClient) | API | pending | | | |
| 47 | API + graph end-to-end smoke test (server up, `/ask` answers) | API | pending | | | |
| 48 | README: endpoint docs with request/response examples | API | pending | | | |
| 49 | `streamlit_app.py` review/fix (error states, input validation) | UI | pending | | | |
| 50 | Sidebar config (API URL, defaults) | UI | pending | | | |
| 51 | UI smoke test (submit question, show trace) | UI | pending | | | |
| 52 | README: UI usage | UI | pending | | | |
| 53 | pytest + coverage config | CI/Release | pending | | | |
| 54 | `.github/workflows/ci.yml` (lint + test + data validation on push) | CI/Release | pending | | | |
| 55 | `scripts/validate_data.py` hardening + CI step | CI/Release | pending | | | |
| 56 | `scripts/evaluate.py`: write results to `evaluation/` | CI/Release | pending | | | |
| 57 | `scripts/run_all.py` entrypoint (ingest + start API) | CI/Release | pending | | | |
| 58 | Repo cleanup: verify `.gitignore`, no secrets staged, untracked check | CI/Release | pending | | | |
| 59 | `CHANGELOG.md` + tag `v0.1.0` | CI/Release | pending | | | |
| 60 | Final full suite + push verification; completion report | CI/Release | pending | | | |

## How this tracker works

- **Status values:** `pending` → `in-progress` → `completed` (or `failed` if a day's work couldn't finish)
- Failed milestones stay `pending` and are retried the next day — never skipped
- Each completed milestone gets a commit hash and push status (verified on GitHub)
- The tracker lives in the repo so restarting Hermes never loses the schedule
- Job auto-stops after 60 successful executions
- No empty/artificial commits — every day represents genuine development work
