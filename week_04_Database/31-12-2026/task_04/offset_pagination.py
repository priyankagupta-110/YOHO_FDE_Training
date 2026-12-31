import time
import httpx

BASE_URL = "https://" + "jsonplaceholder" + chr(46) + "typicode" + chr(46) + "com" + chr(47) + "posts"

def fetch_all_posts_offset(limit: int = 20):
    all_posts = []
    page = 1

    with httpx.Client(timeout=10.0) as client:
        while True:
            params = {"_page": page, "_limit": limit}
            response = client.get(BASE_URL, params=params)

            # Handle 429 Too Many Requests if rate-limited
            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", 5))
                print(f"[Rate Limit] 429 hit! Sleeping for {retry_after}s...")
                time.sleep(retry_after)
                continue

            response.raise_for_status()

            # Check rate limit headers (if provided by server)
            remaining = response.headers.get("X-RateLimit-Remaining")
            if remaining is not None and int(remaining) <= 1:
                reset_wait = int(response.headers.get("X-RateLimit-Reset", 2))
                print(f"[Rate Limit] Almost exhausted ({remaining} left). Pausing {reset_wait}s...")
                time.sleep(reset_wait)

            items = response.json()

            # Stop condition: empty list means no more pages
            if not items:
                print(f"Page {page}: Returned [] (empty list) -> Stopping pagination.")
                break

            all_posts.extend(items)
            print(f"Page {page}: Fetched {len(items)} posts (Total so far: {len(all_posts)})")
            page += 1

    return all_posts

if __name__ == "__main__":
    print("=== Offset Pagination (JSONPlaceholder /posts) ===")
    posts = fetch_all_posts_offset(limit=20)
    print(f"\nCompleted! Total items fetched: {len(posts)}")
