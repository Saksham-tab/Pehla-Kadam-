from fastapi.testclient import TestClient

from app import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_jobs_endpoint_filters_by_city_and_query():
    response = client.get("/jobs?city=Pune&q=analyst")

    assert response.status_code == 200
    jobs = response.json()
    assert jobs
    assert all(job["city"] == "Pune" for job in jobs)
    assert all("analyst" in job["title"].lower() for job in jobs)


def test_jobs_endpoint_returns_a_list():
    response = client.get("/jobs")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
