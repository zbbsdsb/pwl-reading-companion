import json
import os
from pathlib import Path
from typing import Dict, List, Optional

from .parser import PaperEntry, PaperParser


class Indexer:
    DEFAULT_INDEX_DIR = Path.home() / ".pwl-reading-companion"
    DEFAULT_INDEX_PATH = DEFAULT_INDEX_DIR / "index.json"

    def __init__(self):
        self.parser = PaperParser()
        self.index = {}
        self.categories = {}
        self.index_path = self.DEFAULT_INDEX_PATH

    def _get_index_dir(self) -> Path:
        return self.DEFAULT_INDEX_DIR

    def _ensure_index_dir(self):
        self._get_index_dir().mkdir(parents=True, exist_ok=True)

    def scan_repo(self, repo_path: str) -> List[PaperEntry]:
        repo = Path(repo_path)
        all_papers = []

        if not repo.exists() or not repo.is_dir():
            raise ValueError(f"Repository path does not exist: {repo_path}")

        for item in repo.iterdir():
            if item.is_dir() and not item.name.startswith('.'):
                readme_path = item / "README.md"
                topic = item.name

                if readme_path.exists():
                    papers, description = self.parser.parse_readme(str(readme_path), topic)
                    all_papers.extend(papers)
                    
                    if description:
                        self.categories[topic] = description
                    elif topic not in self.categories:
                        self.categories[topic] = f"Papers related to {topic.replace('_', ' ')}"

        return all_papers

    def build_index(self, repo_path: str, force: bool = False) -> Dict:
        if self.index and not force:
            return self.index

        papers = self.scan_repo(repo_path)
        self.index = {
            "papers": [self._paper_to_dict(p) for p in papers],
            "categories": self.categories,
            "repo_path": repo_path,
            "version": "0.1.0"
        }
        return self.index

    def _paper_to_dict(self, paper: PaperEntry) -> Dict:
        return {
            "title": paper.title,
            "link": paper.link,
            "year": paper.year,
            "authors": paper.authors,
            "description": paper.description,
            "has_pdf": paper.has_pdf,
            "topic": paper.topic
        }

    def _dict_to_paper(self, data: Dict) -> PaperEntry:
        return PaperEntry(
            title=data["title"],
            link=data.get("link"),
            year=data.get("year"),
            authors=data.get("authors", []),
            description=data.get("description"),
            has_pdf=data.get("has_pdf", False),
            topic=data["topic"]
        )

    def save_index(self, path: Optional[str] = None):
        self._ensure_index_dir()
        save_path = Path(path) if path else self.index_path
        
        with open(save_path, 'w', encoding='utf-8') as f:
            json.dump(self.index, f, ensure_ascii=False, indent=2)

    def load_index(self, path: Optional[str] = None) -> bool:
        load_path = Path(path) if path else self.index_path
        
        if load_path.exists():
            try:
                with open(load_path, 'r', encoding='utf-8') as f:
                    self.index = json.load(f)
                return True
            except Exception:
                return False
        return False

    def get_papers(self) -> List[PaperEntry]:
        return [self._dict_to_paper(p) for p in self.index.get("papers", [])]

    def get_categories(self) -> Dict[str, str]:
        return self.index.get("categories", {})

    def get_index_stats(self) -> Dict:
        papers = self.get_papers()
        return {
            "total_papers": len(papers),
            "total_categories": len(self.get_categories()),
            "papers_with_pdf": sum(1 for p in papers if p.has_pdf),
            "repo_path": self.index.get("repo_path", "")
        }
