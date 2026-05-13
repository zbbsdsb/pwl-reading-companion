import pytest
from pathlib import Path

from pwl_companion.parser import PaperParser


class TestPaperParser:
    @classmethod
    def setup_class(cls):
        cls.parser = PaperParser()
        cls.fixture_dir = Path(__file__).parent / "fixtures" / "mini_pwl"

    def test_parse_line_with_link_and_year(self):
        line = "- **Attention Is All You Need** (Vaswani et al., 2017) [📜](https://arxiv.org/abs/1706.03762): Introduces the Transformer architecture."
        entry = self.parser.parse_line(line, "machine_learning")
        
        assert entry is not None
        assert entry.title == "Attention Is All You Need"
        assert entry.link == "https://arxiv.org/abs/1706.03762"
        assert entry.year == 2017
        assert entry.has_pdf == True
        assert entry.topic == "machine_learning"
        assert "Introduces the Transformer architecture" in entry.description

    def test_parse_line_without_link(self):
        line = "- **Deep Learning** (LeCun et al., 2015): Comprehensive overview."
        entry = self.parser.parse_line(line, "machine_learning")
        
        assert entry is not None
        assert entry.title == "Deep Learning"
        assert entry.link is None
        assert entry.year == 2015
        assert entry.has_pdf == False

    def test_parse_line_without_year(self):
        line = "- **Some Paper** (Author): Description here."
        entry = self.parser.parse_line(line, "test")
        
        assert entry is not None
        assert entry.title == "Some Paper"
        assert entry.year is None

    def test_parse_non_list_line(self):
        line = "This is not a list item"
        entry = self.parser.parse_line(line, "test")
        
        assert entry is None

    def test_parse_empty_line(self):
        line = ""
        entry = self.parser.parse_line(line, "test")
        
        assert entry is None

    def test_parse_readme(self):
        readme_path = self.fixture_dir / "machine_learning" / "README.md"
        papers, description = self.parser.parse_readme(str(readme_path), "machine_learning")
        
        assert len(papers) == 5
        assert description == "A curated list of classic machine learning papers."
        
        titles = [p.title for p in papers]
        assert "Attention Is All You Need" in titles
        assert "Deep Learning" in titles
