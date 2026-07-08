There is an Apache-style access log at `/app/access.log`. Create a JSON summary report at `/app/report.json`.

Success criteria:
1. `/app/report.json` must be a valid JSON object with exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must equal the number of non-empty log lines in `/app/access.log`.
3. `unique_ips` must equal the number of distinct client IP addresses, using the first whitespace-separated field on each non-empty log line.
4. `top_path` must equal the request path that appears most often inside the quoted HTTP request, such as the `/path` part of `GET /path HTTP/1.1`.
