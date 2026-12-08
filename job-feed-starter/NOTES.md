# NOTES
**Fixed:** fresher number parsing, city alias casing, and case-insensitive deduplication.
**Added:** `search()` plus FastAPI `/health` and `/jobs`; app reads data relative to `app.py`.
**Pinned:** FastAPI==0.115.12, httpx==0.28.1, uvicorn==0.34.0.
**Verified:** `pytest -q` — 17 passed; Docker build/run and curls passed on ports 8000 and 10000.
**Container:** runs as UID 10001 (`appuser`); `${PORT:-8000}` verified.
**Judgement call:** normalize-before-dedupe treats "Navi Mumbai" and "Mumbai" posts as duplicates.
**Not done:** deploy.
