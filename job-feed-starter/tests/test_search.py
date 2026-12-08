from copy import deepcopy

from jobfeed.feed import search


def make_job(id, title, city, experience="Fresher", posted_on="2026-01-01", company=None):
    return {
        "id": id,
        "title": title,
        "company": company or id,
        "city": city,
        "experience": experience,
        "posted_on": posted_on,
        "url": "https://jobs.example.com/" + id,
    }


def test_search_filters_freshers_by_default():
    jobs = [
        make_job("J1", "Analyst", "Pune"),
        make_job("J2", "Engineer", "Pune", experience="5+ years"),
    ]

    assert [job["id"] for job in search(jobs)] == ["J1"]


def test_search_city_filter_ignores_case_and_whitespace():
    jobs = [make_job("J1", "Analyst", "pune"), make_job("J2", "Analyst", "Delhi")]

    results = search(jobs, city="  PUNE  ", fresher_only=False)

    assert [job["id"] for job in results] == ["J1"]
    assert results[0]["city"] == "Pune"


def test_search_role_filter_ignores_case_and_whitespace():
    jobs = [
        make_job("J1", "  Senior Data Analyst  ", "Pune"),
        make_job("J2", "Frontend Developer", "Pune"),
    ]

    assert [job["id"] for job in search(jobs, role_contains="  ANALYST  ", fresher_only=False)] == ["J1"]


def test_search_ignores_blank_filters():
    jobs = [make_job("J1", "Analyst", "Pune"), make_job("J2", "Engineer", "Delhi")]

    assert [job["id"] for job in search(jobs, city=" ", role_contains="  ")] == ["J1", "J2"]


def test_search_combines_filters():
    jobs = [
        make_job("J1", "Data Analyst", "Bangalore"),
        make_job("J2", "Data Analyst", "Bangalore", experience="5+ years"),
        make_job("J3", "Data Analyst", "Pune"),
        make_job("J4", "Frontend Developer", "Bangalore"),
    ]

    results = search(jobs, city=" bangalore ", role_contains=" analyst ")

    assert [job["id"] for job in results] == ["J1"]


def test_search_city_filter_matches_alias_and_normalizes_output():
    jobs = [make_job("J1", "Analyst", "bangalore")]

    results = search(jobs, city="Bengaluru")

    assert [job["id"] for job in results] == ["J1"]
    assert results[0]["city"] == "Bengaluru"


def test_search_can_include_non_fresher_jobs():
    jobs = [
        make_job("J1", "Analyst", "Pune"),
        make_job("J2", "Engineer", "Pune", experience="5+ years"),
    ]

    assert [job["id"] for job in search(jobs, fresher_only=False)] == ["J1", "J2"]


def test_search_returns_empty_list_when_no_jobs_match():
    jobs = [make_job("J1", "Analyst", "Pune")]

    assert search(jobs, city="Mars") == []
    assert search([], role_contains="analyst") == []


def test_search_sorts_by_date_then_id():
    jobs = [
        make_job("J3", "Third", "Pune", posted_on="2026-12-01"),
        make_job("J2", "Second", "Pune", posted_on="2026-12-02"),
        make_job("J1", "First", "Pune", posted_on="2026-12-02"),
    ]

    assert [job["id"] for job in search(jobs)] == ["J1", "J2", "J3"]


def test_search_deduplicates_jobs():
    jobs = [
        make_job("J1", "Data Analyst", "Pune", company="Acme"),
        make_job("J2", " DATA ANALYST ", " pune ", company=" acme "),
    ]

    assert [job["id"] for job in search(jobs)] == ["J1"]


def test_search_does_not_mutate_input_and_returns_new_dicts():
    jobs = [make_job("J1", "Analyst", "bangalore")]
    original = deepcopy(jobs)

    results = search(jobs)

    assert jobs == original
    assert results[0] == dict(original[0], city="Bengaluru")
    assert results[0] is not jobs[0]
