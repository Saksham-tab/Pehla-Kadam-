# NOTES

**What broke**
- `min_years` took the last number in a range ("0-2 yrs" -> 2), so fresher posts were dropped.
- `normalize_city` did a case-sensitive alias lookup ("Bangalore" missed the alias).
- `dedupe` key was case-sensitive and used the raw city, so duplicates survived.

**What I changed** (one commit each: 1817ec4, 6fd2ea4, 0d124ce)
- First number in `min_years`; lowercase alias lookup; dedupe on stripped, lowercased company/title/normalised city.

**Judgement calls**
- Dedupe now goes through `normalize_city`, so "Navi Mumbai" and "Mumbai" posts with the same company and title collapse into one.

**Not done yet:** search(), GET /jobs, Docker, deploy.