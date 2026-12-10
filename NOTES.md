# NOTES
- Broke: min_years used the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3 and freshers were dropped. Now uses the first number.
- Broke: normalize_city looked up aliases case-sensitively ("Bangalore" missed). Now lowercases for lookup, so Bangalore/bangalore -> Bengaluru.
- Broke: dedupe was case-sensitive and compared raw city. Key is now company+title+normalized city, lowercased and whitespace-trimmed. URL is not in the key, so utm_ params no longer matter.
- Added: search(jobs, city, role_contains, fresher_only=True), newest first (ties by id). City accepts aliases/any case.
- Added: GET /jobs?city=Pune&q=analyst (stdlib only) in api/jobs.py; run locally with `python server.py`; vercel.json included.
- Threw away: Flask/FastAPI (extra dependency not needed); did not build the frontend track.
- Not done: I could not deploy or push to GitHub myself. Dedupe cuts 325 posts to 231, so same company+title+city posts with different ids merge; I did not check whether that is too aggressive.
- Tests: pytest was not installable in my sandbox, so I ran the 3 test functions with a plain runner (run_tests.py); all pass. Please run pytest -q yourself.
