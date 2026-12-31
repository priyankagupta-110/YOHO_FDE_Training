import os
from fastapi import FastAPI, Depends, Header, HTTPException
from dotenv import load_dotenv

# 1. Load the secret key from the .env file
load_dotenv()
EXPECTED_API_KEY = os.getenv("API_KEY")

app = FastAPI()

# 2. Reusable dependency to check the X-API-Key header
def verify_api_key(x_api_key: str | None = Header(default=None)):
    # Case 1: The header is missing or empty -> Return 401
    if not x_api_key:
        raise HTTPException(status_code=401, detail="API key missing")
    
    # Case 2: The header is present, but the key does not match -> Return 403
    if x_api_key != EXPECTED_API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API key")
    
    # Case 3: Key is valid
    return x_api_key

# 3. Apply the reusable dependency to two endpoints
@app.get("/secure-data", dependencies=[Depends(verify_api_key)])
def get_secure_data():
    return {"data": "secret"}

@app.get("/another-secure-endpoint", dependencies=[Depends(verify_api_key)])
def get_more_data():
    return {"data": "more secret info"}
