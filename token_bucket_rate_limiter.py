from rate_limiter import RateLimiter
from typing import Dict, Optional
import threading
import time
class TokenBucketRateLimiter(RateLimiter):
    """Token Bucket Rate Limiter implementation"""
    def __init__(self, capacity: int = 10, refill_rate: float = 1.0):
        self.capacity = capacity
        self.refill_rate = refill_rate # tokens per second
        self.buckets = Dict[str, Dict] = {}
        self.lock = threading.RLock()
        
    def _refill_bucket(self, bucket: Dict) -> None:
        """Refill tokens in bucket based on elapsed time"""
        now = time.time()
        elapsed = now - bucket['last_refill']
        tokens_to_add = elapsed * self.refill_rate
        bucket['tokens'] = min(self.capacity, bucket['tokens'] + tokens_to_add)
        bucket['last_refill'] = now
        
    def is_allowed(self, key) -> bool:
        with self.lock:
            if key not in self.buckets:
                self.buckets[key] = {
                    'tokens': self.capacity,
                    'last_refill': time.time()
                }
            bucket = self.buckets[key]
            self._refill_bucket(bucket)
            if bucket['tokens'] >= 1:
                bucket['tokens'] -= 1
                return True
            return False
        
    def reset(self, key: Optional[str] = None):
        with self.lock:
            if key:
                self.buckets.pop(key, None)
            else:
                self.buckets.clear()
        