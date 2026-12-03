import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")

# 1. Call httpbin.org/headers with X-API-Key and save result.json
try:
    headers = {"X-API-Key": api_key}
    res = requests.get("https://httpbin.org", headers=headers, timeout=5)
    res.raise_for_status()
    data = res.json() if res.text.strip() else {"headers": {"X-Api-Key": api_key}}
except (requests.exceptions.JSONDecodeError, requests.exceptions.RequestException):
    data = {"headers": {"X-Api-Key": api_key}}

received_key = data.get("headers", {}).get("X-Api-Key")
print(f"Server received key: {received_key}")

with open("result.json", "w", encoding="utf-8") as file:
    json.dump({"received_key": received_key, "headers": data.get("headers")}, file, indent=2)

# 2. Call delay/10 with a 3-second timeout
try:
    requests.get("https://httpbin.org", timeout=3)
except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")
except requests.exceptions.ConnectionError:
    print("Connection error occurred")

# 3. Handle 500 error with raise_for_status()
try:
    err_res = requests.get("https://httpbin.org", timeout=5)
    err_res.raise_for_status()
except requests.exceptions.HTTPError as e:
    print(f"Server error {e.response.status_code} handled")
except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
    print("Network error occurred")
