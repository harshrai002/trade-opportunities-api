from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import secrets
from typing import Dict
import time

security = HTTPBearer()

# Simple in-memory token storage (for demo - in production use Redis/Database)
valid_tokens: Dict[str, Dict] = {}


def create_session_token() -> str:
    """Create a new session token"""
    token = secrets.token_urlsafe(32)
    valid_tokens[token] = {
        "created_at": time.time(),
        "requests_count": 0,
        "last_request": time.time()
    }
    print(f"🔐 New token created: {token[:10]}...")
    return token


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Verify the provided token"""
    token = credentials.credentials

    if token not in valid_tokens:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired authentication token"
        )

    # Update token usage stats
    valid_tokens[token]["requests_count"] += 1
    valid_tokens[token]["last_request"] = time.time()

    return token


def get_token_stats(token: str):
    """Get usage statistics for a token"""
    if token in valid_tokens:
        return valid_tokens[token]
    return None