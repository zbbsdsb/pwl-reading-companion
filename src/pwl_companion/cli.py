import json
import click

from .indexer import Indexer
from .search import SearchEngine
from .ranking import RankingEngine
from .models import LLMClient
from .verification import VerificationEngine


@click.group()
@click.version_option("0.1.0")
def cli():
    """PWL Reading Companion - AI-powered reading companion for Papers We Love (unofficial)"""
    pass


@cli.command()
@click.option("--repo", "-r", required=True, help="Path to the local Papers We Love repository")
@click.option("--force", "-f", is_flag=True, default=False, help="Force rebuild the index")
def index(repo, force):
    """Index a local Papers We Love repository"""
    try:
        indexer = Indexer()
        indexer.build_index(repo, force)
        indexer.save_index()
        
        stats = indexer.get_index_stats()
        result = {
            "status": "ok",
            "indexed_papers": stats["total_papers"],
            "categories": stats["total_categories"],
            "papers_with_pdf": stats["papers_with_pdf"],
            "repo_path": repo
        }
        
        click.echo(json.dumps(result, ensure_ascii=False))
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": str(e)}), err=True)


@cli.command()
@click.argument("query")
@click.option("--topic", "-t", help="Filter by topic")
@click.option("--limit", "-n", default=10, help="Limit number of results")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
def search(query, topic, limit, output_json):
    """Search for papers in the index"""
    indexer = Indexer()
    
    if not indexer.load_index():
        click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
        return
    
    papers = indexer.get_papers()
    search_engine = SearchEngine(papers)
    
    results = search_engine.search(query, topic, limit)
    
    if output_json:
        click.echo(json.dumps({"results": results}, ensure_ascii=False))
    else:
        for i, result in enumerate(results, 1):
            pdf_indicator = " 📜" if result.get("has_pdf") else ""
            click.echo(f"{i}. **{result['title']}**{pdf_indicator}")
            if result.get("year"):
                click.echo(f"   Year: {result['year']}")
            if result.get("topic"):
                click.echo(f"   Topic: {result['topic']}")
            if result.get("link"):
                click.echo(f"   {result['link']}")
            if result.get("snippet"):
                click.echo(f"   {result['snippet'][:100]}...")
            click.echo()


@cli.command()
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
def categories(output_json):
    """List all available topics/categories"""
    indexer = Indexer()
    
    if not indexer.load_index():
        click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
        return
    
    categories = indexer.get_categories()
    
    if output_json:
        result = [{"name": name, "description": desc} for name, desc in categories.items()]
        click.echo(json.dumps({"categories": result}, ensure_ascii=False))
    else:
        for name, desc in categories.items():
            click.echo(f"- **{name}**: {desc}")


@cli.command()
@click.option("--topic", "-t", required=True, help="Topic for the reading path")
@click.option("--level", "-l", default="intermediate", 
              type=click.Choice(["beginner", "intermediate", "advanced"]), 
              help="Reader level")
@click.option("--count", "-n", default=5, help="Number of papers in the path")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
def reading_path(topic, level, count, output_json):
    """Generate a reading path for a topic"""
    indexer = Indexer()
    
    if not indexer.load_index():
        click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
        return
    
    papers = indexer.get_papers()
    search_engine = SearchEngine(papers)
    ranking_engine = RankingEngine()
    
    topic_papers = search_engine.search_by_topic(topic, limit=count * 2)
    path = ranking_engine.create_reading_path(topic_papers, level, count)
    
    if output_json:
        click.echo(json.dumps({"path": path}, ensure_ascii=False))
    else:
        click.echo(f"Reading Path: {topic} (Level: {level})")
        click.echo("=" * 50)
        for item in path:
            pdf_indicator = " 📜" if item.get("has_pdf") else ""
            click.echo(f"\n{item['order']}. **{item['title']}**{pdf_indicator}")
            if item.get("year"):
                click.echo(f"   Year: {item['year']}")
            if item.get("description"):
                click.echo(f"   Summary: {item['description']}")
            if item.get("link"):
                click.echo(f"   {item['link']}")


@cli.command()
@click.option("--paper", "-p", required=True, multiple=True, help="Paper title(s)")
@click.option("--template", default="default", help="Agenda template style")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
def paper_club(paper, template, output_json):
    """Generate paper club meeting materials"""
    indexer = Indexer()
    llm_client = LLMClient()
    
    if not indexer.load_index():
        click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
        return
    
    papers = indexer.get_papers()
    search_engine = SearchEngine(papers)
    
    paper_club_data = []
    
    for title in paper:
        paper_info = search_engine.get_paper_by_title(title)
        
        if paper_info:
            summary = llm_client.generate_summary(title, paper_info)
            questions = llm_client.generate_discussion_questions(title, count=5)
            
            paper_club_data.append({
                "paper": {
                    "title": paper_info["title"],
                    "link": paper_info["link"]
                },
                "summary": summary,
                "questions": questions
            })
        else:
            paper_club_data.append({
                "paper": {"title": title, "link": None},
                "summary": f"Paper '{title}' not found in index.",
                "questions": [],
                "status": "external_candidate"
            })
    
    result = {"paper_club": paper_club_data}
    
    if output_json:
        click.echo(json.dumps(result, ensure_ascii=False))
    else:
        for item in paper_club_data:
            paper = item["paper"]
            click.echo(f"## {paper['title']}")
            if paper.get("link"):
                click.echo(f"[{paper['link']}]({paper['link']})")
            click.echo(f"\n### Summary\n{item['summary']}")
            click.echo("\n### Discussion Questions")
            for i, q in enumerate(item["questions"], 1):
                click.echo(f"{i}. {q}")
            if item.get("status"):
                click.echo(f"\n⚠️ Status: {item['status']}")
            click.echo("\n" + "="*50 + "\n")


@cli.command()
@click.option("--paper", "-p", required=True, help="Paper title")
@click.option("--year", "-y", type=int, help="Publication year")
@click.option("--theme", "-t", required=True, help="Theme/topic category")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
def contribute_entry(paper, year, theme, output_json):
    """Generate a contribution entry for PWL"""
    llm_client = LLMClient()
    
    authors_placeholder = "[Author Names]"
    
    entry_line = f"- **{paper}** ({authors_placeholder}"
    if year:
        entry_line += f", {year}"
    entry_line += "): "
    entry_line += f"A seminal work in {theme.replace('_', ' ')}. "
    entry_line += "[Add brief description of importance]"
    
    pr_message = llm_client.generate_pr_description(paper, theme, year)
    
    result = {
        "entry": entry_line,
        "pr_message": pr_message,
        "theme": theme,
        "year": year
    }
    
    if output_json:
        click.echo(json.dumps(result, ensure_ascii=False))
    else:
        click.echo("Generated PWL Entry:")
        click.echo("=" * 50)
        click.echo(entry_line)
        click.echo("\n\nPR Description:")
        click.echo("=" * 50)
        click.echo(pr_message)


if __name__ == "__main__":
    cli()
