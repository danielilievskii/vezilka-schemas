"""Vezilka Schemas - Pydantic models for scraped data"""

from .models import (
    Record,
    RecordMeta,
    RecordType,
)

__version__ = "0.1.5"
__all__ = [
    "Record",
    "RecordMeta", 
    "RecordType",
]
