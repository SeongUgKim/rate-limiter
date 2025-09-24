from token_bucket_rate_limiter import TokenBucketRateLimiter
class RateLimiterFactory:
    """Factory class to create different types of rate limiters"""
    @staticmethod
    def create_token_bucket(capacity: int = 10, refill_rate: float = 1.0) -> TokenBucketRateLimiter:
        return TokenBucketRateLimiter(capacity, refill_rate)