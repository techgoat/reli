"""Basic input sanitization and security helpers."""

import re
from typing import Optional


def sanitize_location_query(query: str) -> str:
    """Remove potentially dangerous characters from user location input."""
    if not query or not isinstance(query, str):
        raise ValueError("Location query must be a non-empty string")
    # Allow letters, numbers, spaces, commas, periods, hyphens, apostrophes
    cleaned = re.sub(r"[^a-zA-Z0-9\s,.\-']", "", query.strip())
    if len(cleaned) < 2 or len(cleaned) > 200:
        raise ValueError("Location query length invalid")
    return cleaned


def rate_limit_stub(key: str, max_per_minute: int = 10) -> bool:
    """Placeholder for rate limiting. Always returns True in prototype."""
    # In production: use a token bucket or Redis-based limiter
    return True
