import json
from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import search

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"
with DATA_PATH.open(encoding="utf-8") as jobs_file:
    JOBS = json.load(jobs_file)

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None):
    return search(JOBS, city=city, role_contains=q)
