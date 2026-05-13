from typing import List, Dict, Optional


class VerificationEngine:
    def __init__(self, papers: List[Dict]):
        self.paper_titles = {p["title"].lower() for p in papers}
        self.paper_links = {p["link"] for p in papers if p.get("link")}

    def is_in_index(self, title: str) -> bool:
        return title.lower() in self.paper_titles

    def verify_paper(self, title: str) -> Dict:
        title_lower = title.lower()
        
        is_verified = title_lower in self.paper_titles
        
        return {
            "title": title,
            "is_verified": is_verified,
            "status": "verified" if is_verified else "external_candidate",
            "message": "Paper exists in local PWL index" if is_verified 
                       else "Paper not found in local index - marked as external candidate"
        }

    def verify_papers(self, titles: List[str]) -> List[Dict]:
        return [self.verify_paper(title) for title in titles]

    def find_closest_match(self, title: str) -> Optional[Dict]:
        title_lower = title.lower()
        
        for paper in self.paper_titles:
            if title_lower in paper or paper in title_lower:
                return {"title": paper, "match_type": "partial"}
        
        return None

    def validate_entry(self, entry: Dict) -> Dict:
        errors = []
        warnings = []
        
        if not entry.get("title"):
            errors.append("Title is required")
        
        if entry.get("year"):
            try:
                year = int(entry["year"])
                if year < 1900 or year > 2100:
                    warnings.append(f"Year {year} seems unusual")
            except ValueError:
                errors.append(f"Invalid year format: {entry['year']}")
        
        link = entry.get("link")
        if link:
            if not (link.startswith("http://") or link.startswith("https://")):
                warnings.append("Link should start with http:// or https://")
        
        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings
        }
