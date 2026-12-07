# Notes

- Bug: the feed dropped freshers. `min_years` read the last number ("0-2 yrs" gave 2). It now reads the first number.
- Bug: city aliases were case-sensitive. "Bangalore" and "PUNE" did not match. `normalize_city` now trims spaces, collapses them, and lowercases the input.
- Bug: `dedupe` compared raw company, title, and city. It now ignores case and compares canonical city names.
- Result: the feed has 164 posts. All "0-2 yrs" and "1-3 years" posts are in the feed.
- Added `search(jobs, city=None, role_contains=None, fresher_only=True)`. It returns the newest post first.
- Added `server.py`. It serves `GET /jobs?city=&q=` with the Python standard library.
- Added `tests/test_search.py`. The existing tests did not change. The public function names did not change.
- I removed a static frontend page and its filtered JSON file.