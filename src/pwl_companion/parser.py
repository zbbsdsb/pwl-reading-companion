import re
from dataclasses import dataclass
from typing import List, Optional, Tuple

@dataclass
class PaperEntry:
    title: str
    link: Optional[str]
    year: Optional[int]
    authors: List[str]
    description: Optional[str]
    has_pdf: bool
    topic: str

class PaperParser:
    YEAR_PATTERN = re.compile(r'\b(\d{4})\b')
    BOLD_TITLE_PATTERN = re.compile(r'\*\*([^*]+)\*\*')
    LINK_PATTERN = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    
    def __init__(self):
        self.pdf_indicators = ['📜', 'scroll', ':scroll:', 'pdf', '[pdf]', '(pdf)']
    
    def parse_line(self, line: str, topic: str) -> Optional[PaperEntry]:
        line = line.strip()
        
        if not line or not line.startswith('-'):
            return None
        
        content = line[1:].strip()
        
        has_pdf = any(indicator.lower() in line.lower() for indicator in self.pdf_indicators)
        
        title = None
        link = None
        year = None
        authors = []
        description = None
        
        bold_match = self.BOLD_TITLE_PATTERN.search(content)
        if bold_match:
            title = bold_match.group(1).strip()
        
        links = self.LINK_PATTERN.findall(content)
        if links:
            for link_text, link_url in links:
                if title and link_text.strip() == f'**{title}**':
                    link = link_url.strip()
                elif link_text == '📜':
                    link = link_url.strip()
        
        if not title:
            if links:
                first_link_text, _ = links[0]
                if first_link_text and not first_link_text.startswith(':'):
                    title = first_link_text.strip().replace('**', '')
            else:
                colon_pos = content.find(':')
                if colon_pos != -1:
                    before_colon = content[:colon_pos].strip()
                    title = before_colon.replace('**', '').strip()
                else:
                    title = content.replace('**', '').strip()
        
        if not title:
            return None
        
        year = self._extract_year(content)
        authors = self._extract_authors(content)
        description = self._extract_description(content, title)
        
        return PaperEntry(
            title=title,
            link=link,
            year=year,
            authors=authors,
            description=description,
            has_pdf=has_pdf,
            topic=topic
        )
    
    def _extract_year(self, text: str) -> Optional[int]:
        matches = self.YEAR_PATTERN.findall(text)
        for match in matches:
            year = int(match)
            if 1900 <= year <= 2100:
                return year
        return None
    
    def _extract_authors(self, text: str) -> List[str]:
        authors = []
        paren_match = re.search(r'\(([^)]+)\)', text)
        if paren_match:
            paren_content = paren_match.group(1)
            year_match = self.YEAR_PATTERN.search(paren_content)
            if year_match:
                author_part = paren_content.replace(year_match.group(1), '').strip()
                author_part = author_part.rstrip(',').strip()
                if author_part:
                    authors = [a.strip() for a in author_part.split(',') if a.strip()]
        return authors
    
    def _extract_description(self, text: str, title: str) -> Optional[str]:
        colon_pos = text.find(':')
        if colon_pos != -1:
            description = text[colon_pos + 1:].strip()
            if description and len(description) > 3:
                return description
        return None
    
    def parse_markdown(self, content: str, topic: str) -> List[PaperEntry]:
        papers = []
        lines = content.split('\n')
        
        for line in lines:
            entry = self.parse_line(line, topic)
            if entry:
                papers.append(entry)
        
        return papers

    def parse_readme(self, readme_path: str, topic: str) -> Tuple[List[PaperEntry], Optional[str]]:
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception:
            return [], None
        
        papers = self.parse_markdown(content, topic)
        
        lines = content.split('\n')
        description = None
        for line in lines:
            if line and not line.startswith('#') and not line.startswith('-') and not line.startswith('*'):
                description = line.strip()
                if len(description) > 10:
                    break
        
        return papers, description
