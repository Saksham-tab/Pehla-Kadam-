## 1. Fix the three failing tests
Prompt:
Repo: jobfeed/feed.py, tests/ (do NOT edit tests, do NOT rename any function).
Three tests fail. Root causes I've identified:
1. normalize_city does a case-sensitive alias lookup; lowercase the key.
2. min_years returns the last number; must return the smallest (first) one.
3. dedupe key is case-sensitive and uses raw city; build it from
   (company, title, normalize_city(city)), all stripped and lowercased.
Apply the smallest possible diff for each, one commit per fix, run pytest -q after each.
Then tell me anything in the diff you are unsure about. Do not add features yet.

What I got: three separate commits (1817ec4, 6fd2ea4, 0d124ce); pytest -q gave 3 passed.
How I found the causes: I pasted feed.py and the failing tests into Claude chat, which
pointed to the three causes. I then checked each against the code and the data myself.
Caveat: the agent had to set PYTHONPATH to import jobfeed in its environment.


## 2. search()
Prompt:
Repo: jobfeed/feed.py. All 3 existing tests pass. Do NOT edit existing tests,
do NOT rename any existing function.

Add search(jobs, city=None, role_contains=None, fresher_only=True) to jobfeed/feed.py.

Behaviour:
- Accept raw jobs. Dedupe and normalise city (normalize_city) first, reusing the
  existing functions. Do not duplicate their logic.
- fresher_only=True keeps only posts where is_fresher(job) is true.
- city: if given and non-blank, keep jobs whose normalised city equals
  normalize_city(city). None or blank means no filter.
- role_contains: case-insensitive substring match on title, stripped.
  None or blank means no filter.
- Return NEW dicts (never mutate the input), sorted by posted_on descending,
  with id as a tiebreaker so the order is deterministic.
- Empty result returns [], never raises.

Then add tests/test_search.py (NEW file) covering: each filter alone, combined
filters, case and whitespace variations, alias city (bangalore -> Bengaluru),
fresher_only=False, empty result, sort order with equal dates, and that the
input list is not mutated. Run pytest -q and show me the output.
Smallest diff possible; one commit for feed.py, one for the tests.

What I got: search() plus 11 tests (0aba68e, 9ee1fe7); 14 passed.

## 3. API
Prompt:
Repo: jobfeed/feed.py has search(). All 14 tests pass. Do NOT edit existing tests,
do NOT rename any existing function.

Add a FastAPI app in app.py at the repo root:
- GET /jobs?city=&q= : calls search(load(path), city=city, role_contains=q),
  returns JSON (a list of job objects). Both params optional.
  fresher_only stays at its default (True).
- GET /health : returns {"status": "ok"}.
- Load the data once at startup using an absolute path built from
  Path(__file__).parent / "data" / "jobs.json". Never rely on the working directory.
- Do not put filtering logic in the app. It must only call search().
- requirements.txt with pinned versions: fastapi, uvicorn, pytest, httpx.
- Add tests/test_api.py (NEW file) using FastAPI's TestClient: /health, /jobs with no
  params, city only, q only, both, an alias city (bangalore), blank params, no matches
  returns [] with status 200.
- Run pytest -q and show me the output. Also show the exact command to run locally
  and two curl examples.
One commit for app.py + requirements.txt, one for the API tests.

What I got: app.py, requirements.txt, test_api.py (a324f02); 17 passed with one
deprecation warning. /jobs?city=Pune&q=analyst returned only J156, which I confirmed
by hand from the data.

## 4. Docker + Render
Prompt:
Repo: app.py (FastAPI), jobfeed/, data/jobs.json, requirements.txt. All tests pass.
Do NOT edit tests or rename any function.

Add:
1. Dockerfile: python:3.12-slim, WORKDIR /app, copy requirements.txt first and
   pip install --no-cache-dir (layer caching), then copy the code and data/.
   Run as a non-root user. Start command must bind 0.0.0.0 and use the PORT env
   var with a default of 8000, e.g. sh -c "uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}".
2. .dockerignore: .git, __pycache__, .pytest_cache, .venv, tests/, *.md
   (keep data/ and jobfeed/).
3. Build and run it locally, then curl /health and
   /jobs?city=Pune&q=analyst against the container. Show me the output.
4. Tell me the exact Render settings: service type, runtime = Docker,
   health check path, and any env vars.
One commit for the Docker files.

What I got: Dockerfile and .dockerignore (429fa6c). The first attempt could not build
or run the container (Docker Desktop was off, and app.py did not exist yet, because I
had run the steps out of order). After the API existed, the image built and both
endpoints worked on ports 8000 and 10000; the container runs as a non-root user.