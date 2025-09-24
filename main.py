from fastapi import FastAPI, Request
from rate_limiter_factory import RateLimiterFactory
import os
app = FastAPI(title="Rate Limiter API", version="1.0.0")
# Configuraion
RATE_LIMITER_TYPE = os.getenv("RATE_LIMITER_TYPE", "token_bucket")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
# Init rate limter based on configuration
if RATE_LIMITER_TYPE == "token_bucket":
    rate_limiter = RateLimiterFactory.create_token_bucket(capacity=10, refill_rate=1.0)
else:
    rate_limiter = RateLimiterFactory.create_token_bucket(capacity=10, refill_rate=1.0)

def get_client_ip(request: Request) -> str:
    """Extract client IP address from request"""
    # Check for forwarded headers first