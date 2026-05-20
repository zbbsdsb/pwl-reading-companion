import json
import pytest
from click.testing import CliRunner
from pathlib import Path

from pwl_companion.cli import cli


class TestCLI:
    @classmethod
    def setup_class(cls):
        cls.runner = CliRunner()
        cls.fixture_dir = Path(__file__).parent / "fixtures" / "mini_pwl"

    def test_index_command(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            result = self.runner.invoke(cli, ["index", "--repo", str(self.fixture_dir), "--index", temp_index])
            
            assert result.exit_code == 0
            output = json.loads(result.output)
            assert output["status"] == "ok"
            assert output["indexed_papers"] == 15
            assert output["categories"] == 3
        finally:
            Path(temp_index).unlink(missing_ok=True)

    def test_search_command(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            self.runner.invoke(cli, ["index", "--repo", str(self.fixture_dir), "--index", temp_index])
            
            result = self.runner.invoke(cli, ["search", "transformer", "--json", "--index", temp_index])
            
            assert result.exit_code == 0
            output = json.loads(result.output)
            assert "results" in output
            assert len(output["results"]) > 0
        finally:
            Path(temp_index).unlink(missing_ok=True)

    def test_search_command_with_topic(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            self.runner.invoke(cli, ["index", "--repo", str(self.fixture_dir), "--index", temp_index])
            
            result = self.runner.invoke(cli, ["search", "paper", "--topic", "databases", "--json", "--index", temp_index])
            
            assert result.exit_code == 0
            output = json.loads(result.output)
            assert len(output["results"]) > 0
            for r in output["results"]:
                assert r["topic"] == "databases"
        finally:
            Path(temp_index).unlink(missing_ok=True)

    def test_categories_command(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            self.runner.invoke(cli, ["index", "--repo", str(self.fixture_dir), "--index", temp_index])
            
            result = self.runner.invoke(cli, ["categories", "--json", "--index", temp_index])
            
            assert result.exit_code == 0
            output = json.loads(result.output)
            assert "categories" in output
            assert len(output["categories"]) == 3
        finally:
            Path(temp_index).unlink(missing_ok=True)

    def test_reading_path_command(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            self.runner.invoke(cli, ["index", "--repo", str(self.fixture_dir), "--index", temp_index])
            
            result = self.runner.invoke(cli, ["reading-path", "--topic", "machine_learning", "--level", "beginner", "--count", "3", "--json", "--index", temp_index])
            
            assert result.exit_code == 0
            output = json.loads(result.output)
            assert "path" in output
            assert len(output["path"]) == 3
        finally:
            Path(temp_index).unlink(missing_ok=True)

    def test_paper_club_command(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            self.runner.invoke(cli, ["index", "--repo", str(self.fixture_dir), "--index", temp_index])
            
            result = self.runner.invoke(cli, ["paper-club", "--paper", "Attention Is All You Need", "--json", "--index", temp_index])
            
            assert result.exit_code == 0
            output = json.loads(result.output)
            assert "paper_club" in output
            assert len(output["paper_club"]) == 1
        finally:
            Path(temp_index).unlink(missing_ok=True)

    def test_contribute_entry_command(self):
        result = self.runner.invoke(cli, ["contribute-entry", "--paper", "Test Paper", "--year", "2020", "--theme", "test", "--json"])
        
        assert result.exit_code == 0
        output = json.loads(result.output)
        assert "entry" in output
        assert "pr_message" in output

    def test_search_no_index(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            result = self.runner.invoke(cli, ["search", "test", "--json", "--index", temp_index])
            
            assert result.exit_code == 0
            output = json.loads(result.output)
            assert "status" in output
            assert output["status"] == "error"
        finally:
            Path(temp_index).unlink(missing_ok=True)

    def test_index_invalid_repo(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_index = f.name
        
        try:
            result = self.runner.invoke(cli, ["index", "--repo", "/nonexistent/path", "--index", temp_index])
            
            assert result.exit_code != 0 or "error" in result.output
        finally:
            Path(temp_index).unlink(missing_ok=True)
