Your task is to analyze the Apache-style access log located at:

/app/access.log

Generate a JSON report and save it as:

/app/report.json

The JSON report must contain the following fields:

- total_requests: the total number of requests in the log.
- unique_ips: the number of unique client IP addresses.
- top_path: the most frequently requested request path.

Success criteria:

1. Create the output file `/app/report.json`.
2. Set `total_requests` to the total number of requests in `/app/access.log`.
3. Set `unique_ips` to the number of unique client IP addresses in `/app/access.log`.
4. Set `top_path` to the most frequently requested request path in `/app/access.log`.