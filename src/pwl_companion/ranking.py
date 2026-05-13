from typing import List, Dict, Any, Optional


class RankingEngine:
    def __init__(self):
        self.year_bonus = {
            "beginner": lambda y: 1.0 if y and y < 2000 else 0.7,
            "intermediate": lambda y: 1.0 if y and 2000 <= y < 2015 else 0.8,
            "advanced": lambda y: 1.0 if y and y >= 2015 else 0.6
        }

    def rank_papers(self, papers: List[Dict], level: str = "intermediate") -> List[Dict]:
        scored = []
        
        for paper in papers:
            score = self._compute_score(paper, level)
            scored.append({"paper": paper, "score": score})
        
        scored.sort(key=lambda x: x["score"], reverse=True)
        
        return [s["paper"] for s in scored]

    def _compute_score(self, paper: Dict, level: str) -> float:
        score = 1.0
        
        year = paper.get("year")
        if year:
            year_func = self.year_bonus.get(level, self.year_bonus["intermediate"])
            score *= year_func(year)
        
        if paper.get("has_pdf", False):
            score *= 1.1
        
        if paper.get("authors") and len(paper["authors"]) > 0:
            score *= 1.05
        
        return score

    def create_reading_path(self, papers: List[Dict], level: str, count: int = 5) -> List[Dict]:
        ranked = self.rank_papers(papers, level)
        
        path = []
        for i, paper in enumerate(ranked[:count], 1):
            path.append({
                "order": i,
                "title": paper["title"],
                "year": paper["year"],
                "description": paper.get("description"),
                "link": paper["link"],
                "topic": paper["topic"],
                "authors": paper["authors"],
                "has_pdf": paper.get("has_pdf", False)
            })
        
        return path
