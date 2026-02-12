"""
Tests for vezilka-schemas package.
"""

import pytest
from datetime import datetime
from vezilka_schemas import Record, RecordMeta, RecordType


class TestRecordMeta:
    """Tests for RecordMeta model."""
    
    def test_create_minimal_meta(self):
        """Test creating metadata with minimal required fields."""
        meta = RecordMeta(
            source="test.pdf",
            scraped_at=datetime.now()
        )

        assert meta.source == "test.pdf"
        assert meta.tags == []
        assert meta.labels == []
        assert meta.url is None

    def test_create_full_meta(self):
        """Test creating metadata with all fields."""
        scraped_time = datetime(2026, 1, 17, 1, 40, 11)
        meta = RecordMeta(
            source="mk.wikipedia.org",
            url="https://mk.wikipedia.org/wiki/Test",
            tags=["tag1", "tag2"],
            labels=["label1"],
            scraped_at=scraped_time,
        )

        assert meta.source == "mk.wikipedia.org"
        assert len(meta.tags) == 2


class TestRecord:
    """Tests for Record model."""
    
    def test_create_valid_record(self):
        """Test creating a valid scraped record."""
        meta = RecordMeta(
            source="test.pdf",
            scraped_at=datetime.now()
        )

        record = Record(
            id="test_001",
            text="Test content",
            type=RecordType.NARRATIVE,
            last_modified_at=datetime.now(),
            meta=meta
        )

        assert record.id == "test_001"
        assert record.text == "Test content"
        assert record.type == RecordType.NARRATIVE
    
    def test_empty_text_validation(self):
        """Test that empty text raises validation error."""
        meta = RecordMeta(
            source="test.pdf",
            scraped_at=datetime.now()
        )

        with pytest.raises(ValueError, match="Text content cannot be empty"):
            Record(
                id="test_001",
                text="",
                type=RecordType.NARRATIVE,
                last_modified_at=datetime.now(),
                meta=meta
            )
    
    def test_empty_id_validation(self):
        """Test that empty ID raises validation error."""
        meta = RecordMeta(
            source="test.pdf",
            scraped_at=datetime.now()
        )

        with pytest.raises(ValueError, match="ID cannot be empty"):
            Record(
                id="",
                text="Test content",
                type=RecordType.NARRATIVE,
                last_modified_at=datetime.now(),
                meta=meta
            )
    
    def test_to_dict(self):
        """Test converting record to dictionary."""
        meta = RecordMeta(
            source="test.pdf",
            scraped_at=datetime(2026, 1, 17)
        )

        record = Record(
            id="test_001",
            text="Test content",
            type=RecordType.NARRATIVE,
            last_modified_at=datetime(2026, 2, 11),
            meta=meta
        )
        record_dict = record.to_dict()

        assert isinstance(record_dict, dict)
        assert record_dict["id"] == "test_001"
        assert record_dict["text"] == "Test content"
    
    def test_from_dict(self):
        """Test creating record from dictionary."""
        data = {
            "id": "test_001",
            "text": "Test content",
            "type": "narrative",
            "last_modified_at": "2026-02-11T00:00:00",
            "meta": {
                "source": "test.pdf",
                "scraped_at": "2026-01-17T00:00:00"
            }
        }
        record = Record.from_dict(data)

        assert record.id == "test_001"
        assert record.text == "Test content"
        assert record.type == RecordType.NARRATIVE
        assert isinstance(record.last_modified_at, datetime)
        assert isinstance(record.meta.scraped_at, datetime)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
