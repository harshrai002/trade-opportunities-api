from fastapi import HTTPException, Request
import time
from collections import defaultdict

# Simple in-memory rate limiting storage
request_log = defaultdict(list)


class RateLimiter:
    def __init__(self, max_requests: int = 10, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds

    def __call__(self, request: Request, token: str):
        current_time = time.time()
        window_start = current_time - self.window_seconds

        # Clean old requests
        request_log[token] = [
            req_time for req_time in request_log[token]
            if req_time > window_start
        ]

        # Check rate limit
        if len(request_log[token]) >= self.max_requests:
            raise HTTPException(
                status_code=429,
                detail=f"Rate limit exceeded. Maximum {self.max_requests} requests per {self.window_seconds} seconds. Please try again later."
            )

        # Add current request
        request_log[token].append(current_time)


# Global rate limiter: 10 requests per minute per token
rate_limiter = RateLimiter(max_requests=10, window_seconds=60)
