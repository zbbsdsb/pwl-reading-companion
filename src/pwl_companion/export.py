import json
from typing import List, Dict, Optional


class ExportManager:
    def export_json(self, data: List[Dict], output_file: Optional[str] = None) -> str:
        content = json.dumps(data, ensure_ascii=False, indent=2)
        
        if output_file:
            try:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(content)
            except OSError as e:
                raise RuntimeError(f"Failed to export JSON to {output_file}: {str(e)}") from e
        
        return content

    def export_markdown(self, papers: List[Dict], output_file: Optional[str] = None) -> str:
        lines = []
        
        for paper in papers:
            title = paper.get("title", "")
            link = paper.get("link", "")
            year = paper.get("year", "")
            authors = ", ".join(paper.get("authors", []))
            description = paper.get("description", "")
            has_pdf = paper.get("has_pdf", False)
            
            if link:
                lines.append(f"- **[{title}]({link})**")
            else:
                lines.append(f"- **{title}**")
            
            meta_parts = []
            if authors:
                meta_parts.append(authors)
            if year:
                meta_parts.append(str(year))
            if has_pdf:
                meta_parts.append("📜")
            
            if meta_parts:
                lines.append(f"  *{', '.join(meta_parts)}*")
            
            if description:
                lines.append(f"  {description}")
            
            lines.append("")
        
        content = "\n".join(lines)
        
        if output_file:
            try:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(content)
            except OSError as e:
                raise RuntimeError(f"Failed to export Markdown to {output_file}: {str(e)}") from e
        
        return content

    def export_reading_path(self, path: List[Dict], output_file: Optional[str] = None) -> str:
        lines = ["# Reading Path", ""]
        
        for item in path:
            order = item.get("order", 0)
            title = item.get("title", "")
            link = item.get("link", "")
            year = item.get("year", "")
            description = item.get("description", "")
            has_pdf = item.get("has_pdf", False)
            
            pdf_indicator = " 📜" if has_pdf else ""
            lines.append(f"## {order}. {title}{pdf_indicator}")
            
            if link:
                lines.append(f"[{link}]({link})")
            
            if year:
                lines.append(f"**Year:** {year}")
            
            if description:
                lines.append(f"**Summary:** {description}")
            
            lines.append("")
        
        content = "\n".join(lines)
        
        if output_file:
            try:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(content)
            except OSError as e:
                raise RuntimeError(f"Failed to export reading path to {output_file}: {str(e)}") from e
        
        return content

    def export_paper_club_agenda(self, agenda: Dict, output_file: Optional[str] = None) -> str:
        lines = ["# Paper Club Agenda", ""]
        
        for item in agenda.get("paper_club", []):
            paper = item.get("paper", {})
            title = paper.get("title", "")
            link = paper.get("link", "")
            
            lines.append(f"## {title}")
            if link:
                lines.append(f"[{link}]({link})")
            lines.append("")
            
            summary = item.get("summary", "")
            if summary:
                lines.append("### Summary")
                lines.append(summary)
                lines.append("")
            
            questions = item.get("questions", [])
            if questions:
                lines.append("### Discussion Questions")
                for i, q in enumerate(questions, 1):
                    lines.append(f"{i}. {q}")
                lines.append("")
        
        content = "\n".join(lines)
        
        if output_file:
            try:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(content)
            except OSError as e:
                raise RuntimeError(f"Failed to export paper club agenda to {output_file}: {str(e)}") from e
        
        return content
