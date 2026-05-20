import pytest
from pathlib import Path

from pwl_companion.indexer import Indexer
from pwl_companion.verification import VerificationEngine


class TestVerificationEngine:
    @classmethod
    def setup_class(cls):
        cls.fixture_dir = Path(__file__).parent / "fixtures" / "mini_pwl"
        cls.indexer = Indexer()
        cls.indexer.build_index(str(cls.fixture_dir))
        cls.papers = cls.indexer.get_papers()
        cls.verification_engine = VerificationEngine(cls.papers)

    def test_is_in_index_true(self):
        result = self.verification_engine.is_in_index("Attention Is All You Need")
        
        assert result is True

    def test_is_in_index_false(self):
        result = self.verification_engine.is_in_index("Nonexistent Paper Title")
        
        assert result is False

    def test_is_in_index_case_insensitive(self):
        result = self.verification_engine.is_in_index("attention is all you need")
        
        assert result is True

    def test_verify_paper_verified(self):
        result = self.verification_engine.verify_paper("Attention Is All You Need")
        
        assert result["is_verified"] is True
        assert result["status"] == "verified"

    def test_verify_paper_external(self):
        result = self.verification_engine.verify_paper("Nonexistent Paper")
        
        assert result["is_verified"] is False
        assert result["status"] == "external_candidate"

    def test_verify_papers(self):
        titles = ["Attention Is All You Need", "Nonexistent Paper"]
        results = self.verification_engine.verify_papers(titles)
        
        assert len(results) == 2
        assert results[0]["is_verified"] is True
        assert results[1]["is_verified"] is False

    def test_find_closest_match(self):
        result = self.verification_engine.find_closest_match("attention")
        
        assert result is not None
        assert "attention" in result["title"].lower()

    def test_find_closest_match_none(self):
        result = self.verification_engine.find_closest_match("xyz123nonexistent")
        
        assert result is None

    def test_validate_entry_valid(self):
        entry = {
            "title": "Test Paper",
            "year": 2023,
            "link": "https://example.com/paper"
        }
        result = self.verification_engine.validate_entry(entry)
        
        assert result["valid"] is True
        assert len(result["errors"]) == 0
        assert len(result["warnings"]) == 0

    def test_validate_entry_missing_title(self):
        entry = {
            "year": 2023
        }
        result = self.verification_engine.validate_entry(entry)
        
        assert result["valid"] is False
        assert "Title is required" in result["errors"]

    def test_validate_entry_invalid_year(self):
        entry = {
            "title": "Test Paper",
            "year": "invalid"
        }
        result = self.verification_engine.validate_entry(entry)
        
        assert result["valid"] is False
        assert "Invalid year format" in result["errors"][0]

    def test_validate_entry_unusual_year(self):
        entry = {
            "title": "Test Paper",
            "year": 1800
        }
        result = self.verification_engine.validate_entry(entry)
        
        assert result["valid"] is True
        assert len(result["errors"]) == 0
        assert len(result["warnings"]) == 1
        assert "unusual" in result["warnings"][0]

    def test_validate_entry_link_without_http(self):
        entry = {
            "title": "Test Paper",
            "link": "example.com/paper"
        }
        result = self.verification_engine.validate_entry(entry)
        
        assert result["valid"] is True
        assert "should start with http" in result["warnings"][0]
