import re
import difflib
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

    def fuzzy_search(self, query: str, topic: Optional[str] = None, limit: int = 10, cutoff: float = 0.6) -> List[Dict]:
        """Fuzzy search for papers by title and description"""
        results = []
        
        query_lower = query.lower()
        
        for paper in self.papers:
            if topic and paper.topic.lower() != topic.lower():
                continue
            
            score = self._calculate_fuzzy_score(paper, query_lower, cutoff)
            if score > 0:
                results.append({
                    "paper": paper,
                    "score": score
                })
        
        results.sort(key=lambda x: x["score"], reverse=True)
        
        return [self._format_result(r["paper"], r["score"]) for r in results[:limit]]

    def _calculate_fuzzy_score(self, paper: PaperEntry, query: str, cutoff: float) -> float:
        """Calculate fuzzy match score"""
        score = 0.0
        
        # Exact match check first
        if query in paper.title.lower():
            score += 10.0
        
        if paper.description and query in paper.description.lower():
            score += 5.0
        
        # Fuzzy match using difflib
        title_lower = paper.title.lower()
        title_ratio = difflib.SequenceMatcher(None, query, title_lower).ratio()
        if title_ratio >= cutoff:
            score += title_ratio * 8.0
        
        # Check individual words in title
        title_words = title_lower.split()
        query_words = query.split()
        
        for q_word in query_words:
            for t_word in title_words:
                word_ratio = difflib.SequenceMatcher(None, q_word, t_word).ratio()
                if word_ratio >= cutoff:
                    score += word_ratio * 2.0
        
        # Check topic
        if query in paper.topic.lower():
            score += 3.0
        
        # Check authors
        for author in paper.authors:
            if query in author.lower():
                score += 2.0
        
        return score
