import pytest
from pathlib import Path

from pwl_companion.indexer import Indexer
from pwl_companion.search import SearchEngine


class TestSearchEngine:
    @classmethod
    def setup_class(cls):
        cls.fixture_dir = Path(__file__).parent / "fixtures" / "mini_pwl"
        cls.indexer = Indexer()
        cls.indexer.build_index(str(cls.fixture_dir))
        cls.papers = cls.indexer.get_papers()
        cls.search_engine = SearchEngine(cls.papers)

    def test_search_with_query(self):
        results = self.search_engine.search("transformer")
        
        assert len(results) > 0
        titles = [r["title"] for r in results]
        assert "Attention Is All You Need" in titles
        assert "BERT" in str(titles)

    def test_search_with_topic_filter(self):
        results = self.search_engine.search("paper", topic="databases")
        
        assert len(results) > 0
        for r in results:
            assert r["topic"] == "databases"

    def test_search_no_results(self):
        results = self.search_engine.search("nonexistent query")
        
        assert len(results) == 0

    def test_search_by_topic(self):
        results = self.search_engine.search_by_topic("machine_learning")
        
        assert len(results) == 5
        for r in results:
            assert r["topic"] == "machine_learning"

    def test_search_case_insensitive(self):
        results_lower = self.search_engine.search("attention")
        results_upper = self.search_engine.search("ATTENTION")
        
        assert len(results_lower) == len(results_upper) > 0

    def test_get_paper_by_title(self):
        result = self.search_engine.get_paper_by_title("Attention Is All You Need")
        
        assert result is not None
        assert result["title"] == "Attention Is All You Need"

    def test_get_paper_by_title_not_found(self):
        result = self.search_engine.get_paper_by_title("Nonexistent Paper")
        
        assert result is None

    def test_search_limit(self):
        results = self.search_engine.search("learning", limit=2)
        
        assert len(results) == 2
    
    def test_fuzzy_search(self):
        # 测试模糊搜索相似拼写
        results = self.search_engine.fuzzy_search("atention")
        
        assert len(results) > 0
        titles = [r["title"].lower() for r in results]
        assert "attention is all you need" in [t.lower() for t in titles]
    
    def test_fuzzy_search_with_topic(self):
        results = self.search_engine.fuzzy_search("reltional", topic="databases")
        
        assert len(results) > 0
        for r in results:
            assert r["topic"] == "databases"
    
    def test_fuzzy_search_limit(self):
        results = self.search_engine.fuzzy_search("learn", limit=3)
        
        assert len(results) <= 3
    
    def test_fuzzy_search_no_results(self):
        results = self.search_engine.fuzzy_search("thisisnotgoingtofindanything", cutoff=0.9)
        
        assert len(results) == 0
