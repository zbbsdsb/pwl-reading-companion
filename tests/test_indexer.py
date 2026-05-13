import pytest
from pathlib import Path
import tempfile
import json

from pwl_companion.indexer import Indexer


class TestIndexer:
    @classmethod
    def setup_class(cls):
        cls.fixture_dir = Path(__file__).parent / "fixtures" / "mini_pwl"

    def test_build_index(self):
        indexer = Indexer()
        indexer.build_index(str(self.fixture_dir))
        
        assert len(indexer.get_papers()) == 15
        assert len(indexer.get_categories()) == 3

    def test_save_and_load_index(self):
        indexer = Indexer()
        indexer.build_index(str(self.fixture_dir))
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_path = f.name
        
        try:
            indexer.save_index(temp_path)
            
            new_indexer = Indexer()
            loaded = new_indexer.load_index(temp_path)
            
            assert loaded is True
            assert len(new_indexer.get_papers()) == 15
            assert len(new_indexer.get_categories()) == 3
        finally:
            Path(temp_path).unlink()

    def test_get_index_stats(self):
        indexer = Indexer()
        indexer.build_index(str(self.fixture_dir))
        
        stats = indexer.get_index_stats()
        
        assert stats["total_papers"] == 15
        assert stats["total_categories"] == 3
        assert stats["papers_with_pdf"] >= 1
        assert stats["repo_path"] == str(self.fixture_dir)

    def test_build_index_invalid_path(self):
        indexer = Indexer()
        
        with pytest.raises(ValueError):
            indexer.build_index("/nonexistent/path")

    def test_load_nonexistent_index(self):
        indexer = Indexer()
        loaded = indexer.load_index("/nonexistent/path/index.json")
        
        assert loaded is False
        assert indexer.get_papers() == []
