import re
from typing import List, Dict, Optional

from .parser import PaperEntry


class SearchEngine:
    def __init__(self, papers: List[PaperEntry]):
        self.papers = papers

    def search(self, query: str, topic: Optional[str] = None, limit: int = 10) -> List[Dict]:
        results = []
        
        query_lower = query.lower()
        
        for paper in self.papers:
            if topic and paper.topic.lower() != topic.lower():
                continue
            
            score = self._calculate_score(paper, query_lower)
            if score > 0:
                results.append({
                    "paper": paper,
                    "score": score
                })
        
        results.sort(key=lambda x: x["score"], reverse=True)
        
        return [self._format_result(r["paper"], r["score"]) for r in results[:limit]]

    def _calculate_score(self, paper: PaperEntry, query: str) -> int:
        score = 0
        
        if query in paper.title.lower():
            score += 10
        
        if paper.description and query in paper.description.lower():
            score += 5
        
        if query in paper.topic.lower():
            score += 3
        
        for author in paper.authors:
            if query in author.lower():
                score += 2
        
        title_tokens = paper.title.lower().split()
        query_tokens = query.split()
        
        for token in query_tokens:
            if token.lower() in title_tokens:
                score += 2
        
        return score

    def _format_result(self, paper: PaperEntry, score: float) -> Dict:
        return {
            "title": paper.title,
            "year": paper.year,
            "authors": paper.authors,
            "link": paper.link,
            "topic": paper.topic,
            "snippet": paper.description,
            "has_pdf": paper.has_pdf,
            "score": score
        }

    def search_by_topic(self, topic: str, limit: int = 10) -> List[Dict]:
        results = []
        
        for paper in self.papers:
            if paper.topic.lower() == topic.lower():
                results.append(self._format_result(paper, 1.0))
        
        results.sort(key=lambda x: x.get("year", 0) or 0)
        
        return results[:limit]

    def get_paper_by_title(self, title: str) -> Optional[Dict]:
        title_lower = title.lower()
        
        for paper in self.papers:
            if paper.title.lower() == title_lower:
                return self._format_result(paper, 1.0)
        
        return None
