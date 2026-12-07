from jobfeed.feed import search

JOBS = [
    {"title": "Data Analyst", "company": "A", "city": "pune", "experience": "Fresher", "posted_on": "2026-01-01"},
    {"title": "Senior Analyst", "company": "B", "city": "Pune", "experience": "5+ years", "posted_on": "2026-02-01"},
    {"title": "Analyst", "company": "C", "city": "PUNE", "experience": "1-3 years", "posted_on": "2026-03-01"},
]


def test_search_filters_city_role_and_sorts_newest_first():
    r = search(JOBS, city="pune", role_contains="analyst")
    assert [j["posted_on"] for j in r] == ["2026-03-01", "2026-01-01"]


def test_search_fresher_only_off_keeps_senior():
    assert len(search(JOBS, fresher_only=False)) == 3