import os
import time
import httpx
from dotenv import load_dotenv

load_dotenv()
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")

BASE_URL = "http://" + "localhost:8000"
TOKEN_ENDPOINT = BASE_URL + "/oauth/token"
DATA_ENDPOINT = BASE_URL + "/data"

class AutoRefreshClient:
    def __init__(self):
        self.access_token = None

    def fetch_new_token(self):
        print("[Client] Requesting new access token...")
        response = httpx.post(
            TOKEN_ENDPOINT,
            data={
                "grant_type": "client_credentials",
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
            },
        )
        response.raise_for_status()
        data = response.json()
        self.access_token = data["access_token"]
        print(f"[Client] Received token: {self.access_token[:8]}**** (expires in {data['expires_in']}s)")

    def get_data(self):
        if not self.access_token:
            self.fetch_new_token()

        headers = {"Authorization": f"Bearer {self.access_token}"}
        response = httpx.get(DATA_ENDPOINT, headers=headers)

        # If token expired (401), refresh token and retry once
        if response.status_code == 401:
            print("[Client] 401 Unauthorized (token expired)! Refreshing token and retrying...")
            self.fetch_new_token()
            headers = {"Authorization": f"Bearer {self.access_token}"}
            response = httpx.get(DATA_ENDPOINT, headers=headers)

        response.raise_for_status()
        return response.json()

if __name__ == "__main__":
    client = AutoRefreshClient()

    print("--- 1. First API Call (Fresh Token) ---")
    print("Response:", client.get_data())

    print("\n--- 2. Waiting 32 seconds for token to expire ---")
    time.sleep(32)

    print("\n--- 3. Second API Call (Auto-Refresh on 401) ---")
    print("Response:", client.get_data())
