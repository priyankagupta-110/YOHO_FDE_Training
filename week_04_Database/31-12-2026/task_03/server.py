import os
import time
import secrets
from fastapi import FastAPI, Form, Header, HTTPException
from dotenv import load_dotenv

load_dotenv()
VALID_CLIENT_ID = os.getenv("CLIENT_ID")
VALID_CLIENT_SECRET = os.getenv("CLIENT_SECRET")

app = FastAPI()

# In-memory token store: { token_string: expiration_timestamp }
active_tokens = {}
TOKEN_LIFETIME_SECONDS = 30

@app.post("/oauth/token")
def issue_token(
    grant_type: str = Form(...),
    client_id: str = Form(...),
    client_secret: str = Form(...),
):
    if grant_type != "client_credentials":
        raise HTTPException(status_code=400, detail="Unsupported grant_type")

    if client_id != VALID_CLIENT_ID or client_secret != VALID_CLIENT_SECRET:
        raise HTTPException(status_code=401, detail="Invalid client credentials")

    token = f"tok_{secrets.token_hex(8)}"
    expires_at = time.time() + TOKEN_LIFETIME_SECONDS
    active_tokens[token] = expires_at

    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": TOKEN_LIFETIME_SECONDS,
    }

@app.get("/data")
def get_protected_data(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing Bearer token")

    token = authorization.split(" ", 1)[1]
    expires_at = active_tokens.get(token)

    if not expires_at:
        raise HTTPException(status_code=401, detail="Invalid token")

    if time.time() > expires_at:
        del active_tokens[token]
        raise HTTPException(status_code=401, detail="Token expired")

    return {"status": "ok", "message": "Protected machine-to-machine data accessed!"}
