"""Domain model for a geographic location."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Location:
    """Represents a target location for intelligence gathering."""

    query: str
    city: Optional[str] = None
    state: Optional[str] = None
    address: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None
    county: Optional[str] = None

    def display_name(self) -> str:
        if self.address:
            return self.address
        if self.city and self.state:
            return f"{self.city}, {self.state}"
        return self.query

    def slug(self) -> str:
        """Safe filename slug."""
        raw = self.display_name().lower()
        return "".join(c if c.isalnum() or c in "-_" else "_" for c in raw).strip("_")
