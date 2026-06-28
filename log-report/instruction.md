An Apache-style access log is at `/app/access.log`. Parse it and write a JSON summary report to `/app/report.json`.

The report must be a JSON object with exactly these keys:
- `total_requests` — integer count of non-empty log lines
- `unique_ips` — integer count of distinct client IP addresses (the first field on each line)
- `top_path` — string path that appears most often in HTTP request lines (if tied, any one of the tied paths is acceptable)

Success criteria:
1. `/app/report.json` exists and contains valid JSON with the three keys above.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
