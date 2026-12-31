import time
from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse

app = FastAPI()

# Mock dataset of 18 items
ITEMS = [{"id": i, "name": f"Record_{i}"} for i in range(1, 19)]
request_counter = 0

@app.get("/items")
def get_items(response: Response, cursor: int = 0, limit: int = 5):
    global request_counter
    request_counter += 1

    # Simulate hitting rate limit (429) on the 3rd request
    if request_counter == 3:
        return JSONResponse(
            status_code=429,
            content={"detail": "Rate limit exceeded"},
            headers={
                "Retry-After": "2",
                "X-RateLimit-Remaining": "0",
                "X-RateLimit-Reset": str(int(time.time()) + 2),
            },
        )

    # Slice the dataset using the cursor position
    batch = ITEMS[cursor : cursor + limit]
    next_cursor = cursor + limit if (cursor + limit) < len(ITEMS)

    # Attach rate-limit headers
    remaining = max(0, 5 - (request_counter % 5))
    response.headers["X-RateLimit-Remaining"] = str(remaining)
    response.headers["X-RateLimit-Reset"] = str(int(time.time()) + 5)

    return {
        "data": batch,
        "next_cursor": next_cursor,
    }
