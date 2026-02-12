"""Vezilka Schemas"""

from datetime import datetime
from enum import Enum
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, field_validator, ConfigDict


class RecordType(str, Enum):
    """Type of scraped record."""
    NARRATIVE = "narrative"
    HUMAN = "human"

class RecordMeta(BaseModel):
    """Metadata associated with a scraped record."""
    
    source: str = Field(
        ...,
        description="Source identifier (e.g., filename, website domain)"
    )
    url: Optional[str] = Field(
        None,
        description="Original URL of the content, if applicable"
    )
    tags: List[str] = Field(
        default_factory=list,
        description="Categorical tags for content classification"
    )
    labels: List[str] = Field(
        default_factory=list,
        description="Additional labels for content organization"
    )
    scraped_at: datetime = Field(
        ...,
        description="Timestamp when the content was scraped"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "source": "mk.wikipedia.org",
                "url": "https://mk.wikipedia.org/wiki/Ѓаваткол",
                "tags": ["Историско-географски области", "Битола"],
                "labels": [],
                "scraped_at": "2026-01-17T01:40:11",
            }
        }
    )


class Record(BaseModel):
    """Main model for scraped data records."""
    
    id: str = Field(
        ...,
        description="Unique identifier for the record (e.g., wiki_1068030, speech_9f8e7d6c5b4a)"
    )
    text: str = Field(
        ...,
        description="The main content text of the scraped record"
    )
    type: RecordType = Field(
        ...,
        description="Type of the record (narrative, human speech)"
    )
    last_modified_at: datetime = Field(
        ...,
        description="Timestamp of the last modification to this record"
    )
    meta: RecordMeta = Field(
        ...,
        description="Metadata associated with this record"
    )

    @field_validator('text')
    def text_not_empty(cls, v: str) -> str:
        """Ensure text content is not empty."""
        if not v or not v.strip():
            raise ValueError("Text content cannot be empty")
        return v

    @field_validator('id')
    def id_not_empty(cls, v: str) -> str:
        """Ensure ID is not empty."""
        if not v or not v.strip():
            raise ValueError("ID cannot be empty")
        return v

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "wiki_1068030",
                "text": "Наслов: Ѓаваткол\n\nТекст: Ѓаваткол е историско-географска област...",
                "type": "narrative",
                "last_modified_at": "2026-01-17T01:40:11",
                "meta": {
                    "source": "mk.wikipedia.org",
                    "url": "https://mk.wikipedia.org/wiki/Ѓаваткол",
                    "tags": ["Историско-географски области", "Битола"],
                    "labels": [],
                    "scraped_at": "2026-01-17T01:40:11",
                }
            }
        }
    )

    def to_dict(self, json_safe: bool = True) -> Dict[str, Any]:
        """Convert record to dictionary. By default, makes it JSON-safe."""
        if json_safe:
            return self.model_dump(mode="json")
        return self.model_dump()
    
    def to_json(self) -> str:
        """Convert the record to a JSON string."""
        return self.model_dump_json(indent=2)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Record":
        """Create a Record from a dictionary."""
        return cls(**data)
