# Prompts used (condensed versions of what I sent to the coding agent)

## 1. Fix the three failing tests
Repo: jobfeed/feed.py. 3 tests fail. Don't edit tests or rename functions.
Causes: (1) normalize_city alias lookup is case-sensitive: lowercase the key.
(2) min_years returns the last number: return the first (smallest).
(3) dedupe key is case-sensitive, raw city: use (company, title, normalize_city(city)), stripped + lowercased.
Smallest diff, one commit per fix, pytest -q after each. List anything you're unsure about. No new features.

## 2. search()
jobfeed/feed.py, 3 tests pass. Don't edit tests or rename functions.
Add search(jobs, city=None, role_contains=None, fresher_only=True):
- Dedupe + normalize city first, reusing existing functions (no duplicated logic).
- fresher_only keeps is_fresher posts.
- city: match normalize_city(city); None/blank = no filter.
- role_contains: case-insensitive substring on title, stripped; None/blank = no filter.
- Return new dicts (don't mutate input), sorted by posted_on desc, id asc as tiebreak. Empty = [].
Add tests/test_search.py (new file) for each rule + edge cases. Run pytest -q. Commits: feed.py, then tests.

## 3. API
search() exists, 14 tests pass. Don't edit tests or rename functions.
Add app.py (FastAPI):
- GET /jobs?city=&q= -> search(data, city=city, role_contains=q), JSON list; both params optional.
- GET /health -> {"status":"ok"}.
- Load data once at startup from Path(__file__).parent/"data"/"jobs.json". No filtering logic in the app.
- requirements.txt with pinned fastapi, uvicorn, pytest, httpx.
- tests/test_api.py (new): /health, no params, city, q, both, alias city, blank params, no match -> [] 200.
Run pytest -q; show run command + 2 curl examples. Commits: app+requirements, then tests.

## 4. Docker + Render
app.py, jobfeed/, data/jobs.json, requirements.txt exist; tests pass. Don't edit tests.
Add Dockerfile: python:3.12-slim, copy requirements first + pip install --no-cache-dir, then code + data/, non-root user, start: sh -c "uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}".
Add .dockerignore: .git, __pycache__, .pytest_cache, .venv, tests/, *.md (keep data/, jobfeed/).
Build, run, curl /health and /jobs?city=Pune&q=analyst, show output. Give Render settings (Docker runtime, health path, env vars). One commit.
