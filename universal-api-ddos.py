import time
import requests
from concurrent.futures import ThreadPoolExecutor

# ==========================================================
# Developed By Ben Timothy
# GitHub: https://github.com/BenTimothyM | https://nneb.is-a.dev/
# ==========================================================

DEFAULT_REQUESTS = 30
DEFAULT_WORKERS = 5

def send_request(req_id, target_url):
    start = time.time()
    try:
        resp = requests.get(target_url, timeout=10)
        elapsed_ms = round((time.time() - start) * 1000, 1)
        return req_id, resp.status_code, elapsed_ms
    except requests.exceptions.RequestException as e:
        return req_id, f"ERROR ({type(e).__name__})", 0

def get_int_input(prompt_text, default_value):
    while True:
        val = input(f"{prompt_text} [default: {default_value}]: ").strip()
        if not val:
            return default_value
        if val.isdigit() and int(val) > 0:
            return int(val)
        print("  [!] Please enter a whole number greater than 0.")

def run_test(target_url, total_requests, max_workers):
    print("\n" + "=" * 60)
    print(f"Target        : {target_url}")
    print(f"Total Requests: {total_requests} | Concurrency: {max_workers}")
    print("-" * 60)

    status_counts = {}
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(
            executor.map(lambda i: send_request(i, target_url), range(1, total_requests + 1))
        )

    for req_id, status, elapsed in results:
        if status == 200:
            label = "SUCCESS"
        elif status in (429, 403):
            label = "FAILED"
        else:
            label = "OTHER"

        print(f"[Req {req_id:02d}] {label} ({status}) | Time: {elapsed} ms")
        status_counts[status] = status_counts.get(status, 0) + 1

    print("-" * 60)
    print("Status Summary:")
    for status, count in status_counts.items():
        if status == 200:
            note = "SUCCESS"
        elif status in (429, 403):
            note = "FAILED"
        else:
            note = "OTHER"
        print(f"  - {note} ({status}): {count}x")
    print("=" * 60)

    if 429 in status_counts or 403 in status_counts:
        print("[RESULT] Rate Limiting / Anti-DDoS protection DETECTED.")
    else:
        print("[RESULT] No rate limiting detected within this test threshold (all passed).")

def main():
    print("=" * 60)
    print("       UNIVERSAL API DDOS / ANTI-DDOS CHECKER")
    print("=" * 60)

    while True:
        target_url = input("\nEnter Target URL (or type 'exit' to quit): ").strip()
        if target_url.lower() == "exit":
            print("Done.")
            break
        if not (target_url.startswith("http://") or target_url.startswith("https://")):
            print("  [!] URL must start with http:// or https://")
            continue

        total_requests = get_int_input("Total Requests", DEFAULT_REQUESTS)
        max_workers = get_int_input("Concurrency Level", DEFAULT_WORKERS)

        run_test(target_url, total_requests, max_workers)

        again = input("\nTest another API? (y/n): ").strip().lower()
        if again != "y":
            print("Done.")
            break

if __name__ == "__main__":
    main()