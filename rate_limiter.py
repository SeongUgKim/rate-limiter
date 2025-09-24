from abc import ABC, abstractmethod
from typing import Optional
class RateLimiter(ABC):
    """Abstract base class for rate limiters"""
    @abstractmethod
    def is_allowed(self, key:str) -> bool:
        """Check if request is allowed for the given key"""
        pass
    @abstractmethod
    def reset(self, key: Optional[str]=None):
        """Reset rate limiter state for key or all keys"""
        