import pytest
from pathlib import Path

from pwl_companion.indexer import Indexer
from pwl_companion.ranking import RankingEngine


class TestRankingEngine:
    @classmethod
    def setup_class(cls):
        cls.fixture_dir = Path(__file__).parent / "fixtures" / "mini_pwl"
        cls.indexer = Indexer()
        cls.indexer.build_index(str(cls.fixture_dir))
        cls.papers = cls.indexer.get_papers()
        cls.ranking_engine = RankingEngine()

    def test_rank_papers_basic(self):
        ranked = self.ranking_engine.rank_papers(self.papers)
        
        assert len(ranked) == len(self.papers)
        assert all("title" in p for p in ranked)

    def test_rank_papers_beginner_level(self):
        ranked = self.ranking_engine.rank_papers(self.papers, level="beginner")
        
        assert len(ranked) == len(self.papers)

    def test_rank_papers_advanced_level(self):
        ranked = self.ranking_engine.rank_papers(self.papers, level="advanced")
        
        assert len(ranked) == len(self.papers)

    def test_rank_papers_invalid_level(self):
        ranked = self.ranking_engine.rank_papers(self.papers, level="invalid")
        
        assert len(ranked) == len(self.papers)

    def test_create_reading_path(self):
        path = self.ranking_engine.create_reading_path(self.papers, "intermediate", count=3)
        
        assert len(path) == 3
        for i, item in enumerate(path, 1):
            assert item["order"] == i
            assert "title" in item
            assert "year" in item

    def test_create_reading_path_default_count(self):
        path = self.ranking_engine.create_reading_path(self.papers, "intermediate")
        
        assert len(path) == 5

    def test_create_reading_path_with_less_papers(self):
        few_papers = self.papers[:2]
        path = self.ranking_engine.create_reading_path(few_papers, "intermediate", count=5)
        
        assert len(path) == 2

    def test_rank_papers_with_pdf_boost(self):
        papers_with_pdf = [p for p in self.papers if p.get("has_pdf")]
        if papers_with_pdf:
            ranked = self.ranking_engine.rank_papers(self.papers)
            top_ranked = ranked[0]
            assert "title" in top_ranked

    def test_compute_score_edge_cases(self):
        test_paper = {
            "title": "Test Paper",
            "topic": "test"
        }
        score = self.ranking_engine._compute_score(test_paper, "intermediate")
        assert score > 0
