import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def explain_status(code):
    """Returns a friendly message for common HTTP status codes."""
    messages = {
        200: "200 OK - Request successful",
        201: "201 Created - Resource created successfully",
        400: "400 Bad Request - Invalid syntax or parameters",
        401: "401 Unauthorized - Authentication required",
        404: "404 Not found",
        500: "500 Internal Server Error - Server encountered an error",
    }
    return messages.get(code, f"{code} - Unknown status code")


# 1. GET /users (first 5 users)
users_res = requests.get(f"{BASE_URL}/users", timeout=5)
for user in users_res.json()[:5]:
    print(f"{user['id']} - {user['name']} - {user['email']}")

# 2. POST to /posts with JSON body
new_post = {"title": "Data Engineering", "body": "Week 1 Day 2", "userId": 1}
post_res = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=5)
print(f"POST: {post_res.status_code}, id: {post_res.json().get('id')}")

# 3. PUT, PATCH, and DELETE /posts/1
put_res = requests.put(f"{BASE_URL}/posts/1", json={"title": "Updated"}, timeout=5)
patch_res = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Patched"}, timeout=5)
del_res = requests.delete(f"{BASE_URL}/posts/1", timeout=5)
print(f"PUT: {put_res.status_code} | PATCH: {patch_res.status_code} | DELETE: {del_res.status_code}")

# 4. GET /posts/9999 (404 handling)
not_found_res = requests.get(f"{BASE_URL}/posts/9999", timeout=5)
print(f"GET /posts/9999 -> {explain_status(not_found_res.status_code)}")
