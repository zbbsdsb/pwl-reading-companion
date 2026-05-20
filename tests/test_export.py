import pytest
from pathlib import Path
import tempfile
import json

from pwl_companion.indexer import Indexer
from pwl_companion.export import ExportManager
from pwl_companion.ranking import RankingEngine


class TestExportManager:
    @classmethod
    def setup_class(cls):
        cls.fixture_dir = Path(__file__).parent / "fixtures" / "mini_pwl"
        cls.indexer = Indexer()
        cls.indexer.build_index(str(cls.fixture_dir))
        cls.papers = cls.indexer.get_papers()
        cls.export_manager = ExportManager()
        cls.ranking_engine = RankingEngine()

    def test_export_json(self):
        content = self.export_manager.export_json(self.papers[:2])
        
        loaded = json.loads(content)
        assert len(loaded) == 2
        assert "title" in loaded[0]

    def test_export_json_to_file(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_path = f.name
        
        try:
            self.export_manager.export_json(self.papers[:2], temp_path)
            
            with open(temp_path, 'r', encoding='utf-8') as f:
                loaded = json.load(f)
            
            assert len(loaded) == 2
        finally:
            Path(temp_path).unlink()

    def test_export_markdown(self):
        content = self.export_manager.export_markdown(self.papers[:2])
        
        assert "**[" in content
        assert self.papers[0]["title"] in content

    def test_export_markdown_to_file(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            temp_path = f.name
        
        try:
            self.export_manager.export_markdown(self.papers[:2], temp_path)
            
            with open(temp_path, 'r', encoding='utf-8') as f:
                loaded = f.read()
            
            assert self.papers[0]["title"] in loaded
        finally:
            Path(temp_path).unlink()

    def test_export_reading_path(self):
        path = self.ranking_engine.create_reading_path(self.papers, "intermediate", count=3)
        content = self.export_manager.export_reading_path(path)
        
        assert "# Reading Path" in content
        assert "## 1." in content

    def test_export_reading_path_to_file(self):
        path = self.ranking_engine.create_reading_path(self.papers, "intermediate", count=3)
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            temp_path = f.name
        
        try:
            self.export_manager.export_reading_path(path, temp_path)
            
            with open(temp_path, 'r', encoding='utf-8') as f:
                loaded = f.read()
            
            assert "# Reading Path" in loaded
        finally:
            Path(temp_path).unlink()

    def test_export_paper_club_agenda(self):
        agenda = {
            "paper_club": [
                {
                    "paper": self.papers[0],
                    "summary": "Test summary",
                    "questions": ["Question 1", "Question 2"]
                }
            ]
        }
        content = self.export_manager.export_paper_club_agenda(agenda)
        
        assert "# Paper Club Agenda" in content
        assert "Test summary" in content
        assert "Question 1" in content

    def test_export_paper_club_agenda_to_file(self):
        agenda = {
            "paper_club": [
                {
                    "paper": self.papers[0],
                    "summary": "Test summary",
                    "questions": ["Question 1", "Question 2"]
                }
            ]
        }
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            temp_path = f.name
        
        try:
            self.export_manager.export_paper_club_agenda(agenda, temp_path)
            
            with open(temp_path, 'r', encoding='utf-8') as f:
                loaded = f.read()
            
            assert "# Paper Club Agenda" in loaded
        finally:
            Path(temp_path).unlink()
