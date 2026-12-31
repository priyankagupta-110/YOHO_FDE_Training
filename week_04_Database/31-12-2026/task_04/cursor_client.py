import time
import httpx

CURSOR_URL = "http://" + "localhost:8000" + "/items"

def fetch_all_cursor(limit: int = 5):
    all_records = []
    cursor = 0

    with httpx.Client(timeout=10.0) as client:
        while cursor is not None:
            response = client.get(CURSOR_URL, params={"cursor": cursor, "limit": limit})

            # Handle 429 Too Many Requests
            if response.status_code == 429:
                wait_seconds = int(response.headers.get("Retry-After", 2))
                print(f"[Rate Limit] 429 Too Many Requests! Waiting {wait_seconds}s before retry...")
                time.sleep(wait_seconds)
                continue

            response.raise_for_status()

            # Read rate-limit headers proactively
            remaining = int(response.headers.get("X-RateLimit-Remaining", 5))
            body = response.json()
            batch = body["data"]
            next_cursor = body["next_cursor"]

            all_records.extend(batch)
            print(
                f"Cursor {cursor} -> Fetched {len(batch)} items | "
                f"next_cursor={next_cursor} | X-RateLimit-Remaining={remaining}"
            )

            # Proactive pause if remaining quota is low
            if remaining == 0 and next_cursor is not None:
                print("[Rate Limit] Quota reached 0. Sleeping 2s for rate limit reset...")
                time.sleep(2)

            cursor = next_cursor

    return all_records

if __name__ == "__main__":
    print("=== Cursor Pagination & Rate Limit Demo ===")
    records = fetch_all_cursor(limit=5)
    print(f"\nCompleted! Total cursor records fetched: {len(records)}")
