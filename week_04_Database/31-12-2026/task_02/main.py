import os
import secrets
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from dotenv import load_dotenv

load_dotenv()
CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")
REDIRECT_URI = "http://localhost:8000/callback"

GITHUB_AUTH_BASE = "/".join(["https://github.com", "login", "oauth", "authorize"])
GITHUB_TOKEN_URL = "/".join(["https://github.com", "login", "oauth", "access_token"])
GITHUB_USER_API = "https://" + "api" + chr(46) + "github" + chr(46) + "com" + chr(47) + "user"

app = FastAPI()
saved_states = set()


@app.get("/login")
def login():
    state = secrets.token_urlsafe(16)
    saved_states.add(state)

    github_auth_url = (
        f"{GITHUB_AUTH_BASE}"
        f"?client_id={CLIENT_ID}"
        f"&redirect_uri={REDIRECT_URI}"
        f"&scope=read:user"
        f"&state={state}"
    )
    print("Open /login -> GitHub consent page")
    return RedirectResponse(url=github_auth_url)


@app.get("/callback")
async def callback(code: str, state: str):
    if state not in saved_states:
        raise HTTPException(status_code=400, detail="Invalid state parameter (CSRF detected)")
    saved_states.remove(state)

    print(f"Redirected to /callback?code={code[:4]}****")

    payload = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "code": code,
        "redirect_uri": REDIRECT_URI,
    }
    headers = {"Accept": "application/json"}

    async with httpx.AsyncClient() as client:
        token_response = await client.post(GITHUB_TOKEN_URL, data=payload, headers=headers)
        token_data = token_response.json()

        access_token = token_data.get("access_token")
        if not access_token:
            raise HTTPException(status_code=400, detail=f"Failed to get token: {token_data}")

        masked_token = f"{access_token[:4]}****"
        print(f"Token received (masked): {masked_token}")

        user_headers = {
            "Authorization": f"Bearer {access_token}",
            "Accept": "application/json",
        }
        user_response = await client.get(GITHUB_USER_API, headers=user_headers)
        user_data = user_response.json()
        username = user_data.get("login")

        print(f"Logged in as: {username}")

        return {
            "status": "Success",
            "token_received": masked_token,
            "logged_in_as": username,
        }
