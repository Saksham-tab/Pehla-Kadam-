# NOTES
**What broke:** `min_years` took the last number ("0-2 yrs" read as 2, so freshers were dropped); `normalize_city` alias lookup was case-sensitive; `dedupe` key was case-sensitive and used the raw city.
**What I changed:** first number in `min_years`; lowercase alias lookup; dedupe on stripped, lowercased company/title/normalised city. One commit per fix, tests untouched.
**Added:** `search()` (dedupe, normalise, filter, newest first, `id` tiebreak, no input mutation); FastAPI `GET /jobs?city=&q=` and `/health`; Dockerfile (non-root, honours `$PORT`); 14 new tests.
**Threw away:** <<FILL: something you really discarded, or write "nothing significant">>
**Judgement calls:** dedupe normalises the city first, so "Navi Mumbai" and "Mumbai" posts with the same company and title count as duplicates; "1-3 years" counts as fresher (min 1); posts with no parseable experience are excluded.
**Verified:** `pytest -q` 17 passed; Docker image built and both endpoints worked locally on ports 8000 and 10000.
**Known limits:** <<FILL: the deprecation warning's cause, e.g. "pytest shows one FastAPI deprecation warning (on_event); left as is">>. No frontend (backend track only).
**Deploy:** <<FILL: "Live at <https://jobfeed-saksham.onrender.com/>, checked /health and /jobs">>

Free Render instance; an external monitor pings /health to keep it warm. First request after idle may still be slow.