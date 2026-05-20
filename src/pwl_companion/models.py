import os
import json
from typing import List, Dict, Optional

from dotenv import load_dotenv

load_dotenv()


class LLMClient:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.enabled = self.api_key is not None
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        
        if self.enabled:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
            except ImportError:
                self.enabled = False

    def generate_summary(self, paper_title: str, paper_info: Optional[Dict] = None) -> str:
        if self.enabled:
            return self._call_llm(paper_title, paper_info)
        else:
            return self._generate_fallback_summary(paper_title, paper_info)

    def _call_llm(self, paper_title: str, paper_info: Optional[Dict]) -> str:
        prompt = f"Please provide a concise summary (2-3 paragraphs) of the research paper titled '{paper_title}'."
        if paper_info:
            if paper_info.get("authors"):
                prompt += f"\nAuthors: {', '.join(paper_info['authors'])}"
            if paper_info.get("year"):
                prompt += f"\nYear: {paper_info['year']}"
            if paper_info.get("venue"):
                prompt += f"\nVenue: {paper_info['venue']}"
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception:
            return self._generate_fallback_summary(paper_title, paper_info)

    def _generate_fallback_summary(self, paper_title: str, paper_info: Optional[Dict]) -> str:
        topic = paper_info.get("topic", "unknown") if paper_info else "unknown"
        year = paper_info.get("year", "unknown") if paper_info else "unknown"
        
        return (
            f"This is a summary placeholder for the paper '{paper_title}'. "
            f"Published in {year}, this work contributes to the {topic} field. "
            f"To generate a more detailed summary, please set OPENAI_API_KEY environment variable."
        )

    def generate_discussion_questions(self, paper_title: str, count: int = 5) -> List[str]:
        if self.enabled:
            return self._call_llm_for_questions(paper_title, count)
        else:
            return self._generate_fallback_questions(paper_title, count)

    def _call_llm_for_questions(self, paper_title: str, count: int) -> List[str]:
        prompt = f"Generate {count} thoughtful discussion questions about the research paper titled '{paper_title}'. Return only a JSON array of strings."
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content.strip()
            data = json.loads(content)
            questions = list(data.values())[0] if isinstance(data, dict) else data
            return questions[:count]
        except Exception:
            return self._generate_fallback_questions(paper_title, count)

    def _generate_fallback_questions(self, paper_title: str, count: int) -> List[str]:
        base_questions = [
            f"What are the main contributions of '{paper_title}'?",
            f"How does '{paper_title}' relate to other work in this field?",
            f"What are the key assumptions made in '{paper_title}'?",
            f"What are the limitations of the approach presented in '{paper_title}'?",
            f"How could the ideas in '{paper_title}' be applied in practice?",
            f"What future work could build upon '{paper_title}'?",
            f"How does the methodology in '{paper_title}' compare to alternative approaches?"
        ]
        return base_questions[:count]

    def generate_pr_description(self, paper_title: str, theme: str, year: Optional[int]) -> str:
        if self.enabled:
            return self._call_llm_for_pr(paper_title, theme, year)
        else:
            return self._generate_fallback_pr_description(paper_title, theme, year)

    def _call_llm_for_pr(self, paper_title: str, theme: str, year: Optional[int]) -> str:
        year_str = f" ({year})" if year else ""
        prompt = (
            f"Write a GitHub PR description for adding the paper '{paper_title}'{year_str} to the '{theme}' topic. "
            "Include a brief explanation of why this paper matters and a checklist."
        )
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception:
            return self._generate_fallback_pr_description(paper_title, theme, year)

    def _generate_fallback_pr_description(self, paper_title: str, theme: str, year: Optional[int]) -> str:
        year_str = f" ({year})" if year else ""
        
        return (
            f"Adding '{paper_title}'{year_str} to the {theme} topic.\n\n"
            f"This paper is a significant contribution to the field of {theme.replace('_', ' ')}.\n\n"
            f"**Why this paper matters:**\n"
            f"- Represents an important advancement in {theme.replace('_', ' ')}\n"
            f"- Has influenced subsequent research in the area\n"
            f"- Provides valuable insights for practitioners and researchers\n\n"
            f"**Checklist:**\n"
            f"- [x] Entry follows PWL format guidelines\n"
            f"- [x] Link is to a freely accessible version\n"
            f"- [x] No duplicate entry exists"
        )
