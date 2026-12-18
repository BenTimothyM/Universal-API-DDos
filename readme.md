# Universal API DDos

> A simple, multi-threaded stress-testing and rate-limit detection tool for HTTP APIs. Send a configurable number of concurrent requests and see whether a target enforces anti-DDoS or rate-limiting protections.

Built by **[Ben Timothy](https://github.com/BenTimothyM)** · [GitHub](https://github.com/BenTimothyM) · [Portfolio](https://nneb.is-a.dev/)

**Stack:** Python 3 · `requests` · `concurrent.futures` (ThreadPoolExecutor)

---

## What is this?

Universal API DDos is a lightweight command-line utility that sends a configurable number of HTTP GET requests to a target URL using a thread pool, then reports the status code and response time for each request. It is intended for **authorized testing only** — for example, checking whether your own API correctly returns `429 Too Many Requests` or `403 Forbidden` when hit with concurrent traffic.

It is **not** a full DDoS tool. It is a diagnostic checker for rate-limiting and anti-DDoS behavior on endpoints you own or have explicit permission to test.

---

## Quickstart

```bash
# 1. Clone the repository
git clone https://github.com/BenTimothyM/universal-api-ddos.git
cd universal-api-ddos

# 2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install requests

# 4. Run the tool
python universal-api-ddos.py
```

The script is interactive. It will prompt you for:

| Prompt | Description | Default |
|---|---|---|
| **Target URL** | Full URL starting with `http://` or `https://` | — |
| **Total Requests** | Number of requests to send | `30` |
| **Concurrency Level** | Number of worker threads | `5` |

Type `exit` at the URL prompt to quit.

---

## How it works

1. **Input validation:** The script checks that the target URL starts with `http://` or `https://` and that the numeric inputs are positive whole numbers.
2. **Concurrent requests:** A `ThreadPoolExecutor` with the chosen concurrency level sends the requested number of `GET` requests, each with a 10-second timeout.
3. **Result collection:** For every request, the script records the request ID, HTTP status code (or exception type), and elapsed time in milliseconds.
4. **Classification:** Each response is labeled:
   - `SUCCESS` → HTTP `200`
   - `FAILED` → HTTP `429` or `403`
   - `OTHER` → any other status or a request error
5. **Summary:** A status summary is printed, followed by a verdict:
   - If `429` or `403` was seen → **Rate Limiting / Anti-DDoS protection DETECTED**
   - Otherwise → **No rate limiting detected within this test threshold**

---

## Features

| Feature | Description |
|---|---|
| Interactive CLI | Guided prompts with sensible defaults and input validation. |
| Configurable load | Control both total request count and concurrency level. |
| Per-request timing | Reports latency in milliseconds for each request. |
| Status classification | Clearly separates success, rate-limit failures, and other responses. |
| Automatic verdict | Prints a clear conclusion about whether rate limiting was observed. |
| Repeatable sessions | Run multiple tests in one session without restarting. |
| Error handling | Catches `requests` exceptions and reports the exception type instead of crashing. |

---

## Usage example

```
============================================================
       UNIVERSAL API DDOS / ANTI-DDOS CHECKER
============================================================

Enter Target URL (or type 'exit' to quit): https://api.example.com/health
Total Requests [default: 30]: 50
Concurrency Level [default: 5]: 10

============================================================
Target        : https://api.example.com/health
Total Requests: 50 | Concurrency: 10
------------------------------------------------------------
[Req 01] SUCCESS (200) | Time: 142.3 ms
[Req 02] SUCCESS (200) | Time: 138.7 ms
[Req 03] FAILED (429) | Time: 95.1 ms
...
------------------------------------------------------------
Status Summary:
  - SUCCESS (200): 32x
  - FAILED (429): 18x
============================================================
[RESULT] Rate Limiting / Anti-DDoS protection DETECTED.
```

---

## Requirements

- Python 3.7 or newer
- `requests` library

Install with:

```bash
pip install requests
```

---

## Security & Ethical Use

- **Only test endpoints you own or have explicit written permission to test.** Sending concurrent requests to third-party services without authorization may violate their terms of service and, in many jurisdictions, the law.
- This tool sends only `GET` requests with no payload and no obfuscation. It is a diagnostic checker, not an attack tool.
- The script does not bypass, spoof, or evade any protection. It simply observes the responses.
- No data is stored or transmitted anywhere except to the target URL you specify.
- The code has not been independently audited. Treat it as a learning and personal-use project.

---

## About

Universal API DDos was created by **[Ben Timothy](https://github.com/BenTimothyM)**.

- **GitHub:** https://github.com/BenTimothyM
- **Portfolio:** https://nneb.is-a.dev/
