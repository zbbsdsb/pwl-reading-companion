import json
import click
from pathlib import Path
from typing import Optional, List, Dict

from .indexer import Indexer
from .search import SearchEngine
from .ranking import RankingEngine
from .models import LLMClient
from .verification import VerificationEngine
from .export import ExportManager


def validate_positive_int(ctx, param, value):
    if value is not None and value <= 0:
        raise click.BadParameter(f"{param.name} must be a positive integer")
    return value


def _print_header(text: str, no_color: bool = False):
    """Print a formatted header"""
    line = "=" * 60
    if no_color:
        click.echo(line)
        click.echo(text)
        click.echo(line)
    else:
        click.secho(line, fg="cyan")
        click.secho(text, fg="cyan", bold=True)
        click.secho(line, fg="cyan")


def _print_divider(no_color: bool = False):
    """Print a divider line"""
    if no_color:
        click.echo("-" * 60)
    else:
        click.secho("-" * 60, fg="dim")


def _print_search_results(results: List[Dict], no_color: bool = False, fuzzy: bool = False):
    """Print formatted search results"""
    if not results:
        if no_color:
            click.echo("No results found.")
        else:
            click.secho("No results found.", fg="yellow")
        return
    
    mode_text = " (Fuzzy Search)" if fuzzy else ""
    _print_header(f"Search Results{mode_text}", no_color)
    click.echo()
    
    for i, result in enumerate(results, 1):
        pdf_indicator = " 📜" if result.get("has_pdf") else ""
        
        if no_color:
            click.echo(f"{i}. {result['title']}{pdf_indicator}")
        else:
            click.secho(f"{i}. {result['title']}{pdf_indicator}", fg="white", bold=True)
        
        if result.get("year"):
            year_text = f"   Year: {result['year']}"
            if no_color:
                click.echo(year_text)
            else:
                click.secho(year_text, fg="blue")
        
        if result.get("topic"):
            topic_text = f"   Topic: {result['topic']}"
            if no_color:
                click.echo(topic_text)
            else:
                click.secho(topic_text, fg="green")
        
        if result.get("link"):
            link_text = f"   {result['link']}"
            if no_color:
                click.echo(link_text)
            else:
                click.secho(link_text, fg="yellow")
        
        if result.get("snippet"):
            snippet = result['snippet'][:120] + "..." if len(result['snippet']) > 120 else result['snippet']
            snippet_text = f"   {snippet}"
            if no_color:
                click.echo(snippet_text)
            else:
                click.secho(snippet_text, fg="dim")
        
        click.echo()
    _print_divider(no_color)


def _print_categories(categories: Dict[str, str], no_color: bool = False):
    """Print formatted categories list"""
    _print_header("Available Categories", no_color)
    click.echo()
    
    for name, desc in categories.items():
        if no_color:
            click.echo(f"- {name}: {desc}")
        else:
            click.secho(f"- {name}: ", fg="green", nl=False)
            click.secho(desc, fg="white")
    click.echo()


def _print_reading_path(path: List[Dict], topic: str, level: str, no_color: bool = False):
    """Print formatted reading path"""
    _print_header(f"Reading Path: {topic} (Level: {level})", no_color)
    click.echo()
    
    for item in path:
        pdf_indicator = " 📜" if item.get("has_pdf") else ""
        
        if no_color:
            click.echo(f"{item['order']}. {item['title']}{pdf_indicator}")
        else:
            click.secho(f"{item['order']}. {item['title']}{pdf_indicator}", fg="white", bold=True)
        
        if item.get("year"):
            year_text = f"   Year: {item['year']}"
            if no_color:
                click.echo(year_text)
            else:
                click.secho(year_text, fg="blue")
        
        if item.get("description"):
            desc_text = f"   Summary: {item['description']}"
            if no_color:
                click.echo(desc_text)
            else:
                click.secho(desc_text, fg="dim")
        
        if item.get("link"):
            link_text = f"   {item['link']}"
            if no_color:
                click.echo(link_text)
            else:
                click.secho(link_text, fg="yellow")
        click.echo()
    _print_divider(no_color)


def _print_paper_club(data: Dict, no_color: bool = False):
    """Print formatted paper club materials"""
    _print_header("Paper Club Materials", no_color)
    click.echo()
    
    for item in data["paper_club"]:
        paper = item["paper"]
        
        if no_color:
            click.echo(f"## {paper['title']}")
        else:
            click.secho(f"## {paper['title']}", fg="white", bold=True)
        
        if paper.get("link"):
            link_text = paper["link"]
            if no_color:
                click.echo(link_text)
            else:
                click.secho(link_text, fg="yellow")
        
        click.echo()
        
        summary_title = "### Summary"
        if no_color:
            click.echo(summary_title)
        else:
            click.secho(summary_title, fg="cyan", bold=True)
        click.echo(item["summary"])
        
        click.echo()
        
        questions_title = "### Discussion Questions"
        if no_color:
            click.echo(questions_title)
        else:
            click.secho(questions_title, fg="cyan", bold=True)
        
        for i, q in enumerate(item["questions"], 1):
            click.echo(f"{i}. {q}")
        
        if item.get("status"):
            click.echo()
            status_text = f"⚠️ Status: {item['status']}"
            if no_color:
                click.echo(status_text)
            else:
                click.secho(status_text, fg="yellow")
        
        click.echo()
        _print_divider(no_color)
        click.echo()


@click.group()
@click.version_option("0.1.0")
def cli():
    """PWL Reading Companion - AI-powered reading companion for Papers We Love (unofficial)"""
    pass


@cli.command()
@click.option("--repo", "-r", required=True, type=click.Path(exists=True, file_okay=False, readable=True), help="Path to the local Papers We Love repository")
@click.option("--force", "-f", is_flag=True, default=False, help="Force rebuild the index")
@click.option("--index", "-i", type=click.Path(file_okay=True, writable=True), help="Path to the index file")
def index(repo, force, index):
    """Index a local Papers We Love repository"""
    try:
        indexer = Indexer(index)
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
    except ValueError as e:
        click.echo(json.dumps({"status": "error", "message": str(e)}), err=True)
    except (OSError, IOError) as e:
        click.echo(json.dumps({"status": "error", "message": f"File system error: {str(e)}"}), err=True)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@cli.command()
@click.argument("query")
@click.option("--topic", "-t", help="Filter by topic")
@click.option("--limit", "-n", default=10, callback=validate_positive_int, help="Limit number of results")
@click.option("--fuzzy", "-f", is_flag=True, default=False, help="Use fuzzy search (tolerate typos")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
@click.option("--no-color", is_flag=True, default=False, help="Disable colored output")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def search(query, topic, limit, fuzzy, output_json, no_color, index):
    """Search for papers in the index"""
    try:
        indexer = Indexer(index)
        
        if not indexer.load_index():
            click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
            return
        
        papers = indexer.get_papers()
        search_engine = SearchEngine(papers)
        
        if fuzzy:
            results = search_engine.fuzzy_search(query, topic, limit)
        else:
            results = search_engine.search(query, topic, limit)
        
        if output_json:
            click.echo(json.dumps({"results": results}, ensure_ascii=False))
        else:
            _print_search_results(results, no_color, fuzzy)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@cli.command()
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
@click.option("--no-color", is_flag=True, default=False, help="Disable colored output")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def categories(output_json, no_color, index):
    """List all available topics/categories"""
    try:
        indexer = Indexer(index)
        
        if not indexer.load_index():
            click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
            return
        
        categories = indexer.get_categories()
        
        if output_json:
            result = [{"name": name, "description": desc} for name, desc in categories.items()]
            click.echo(json.dumps({"categories": result}, ensure_ascii=False))
        else:
            _print_categories(categories, no_color)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@cli.command()
@click.option("--topic", "-t", required=True, help="Topic for the reading path")
@click.option("--level", "-l", default="intermediate", 
              type=click.Choice(["beginner", "intermediate", "advanced"]), 
              help="Reader level")
@click.option("--count", "-n", default=5, callback=validate_positive_int, help="Number of papers in the path")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
@click.option("--no-color", is_flag=True, default=False, help="Disable colored output")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def reading_path(topic, level, count, output_json, no_color, index):
    """Generate a reading path for a topic"""
    try:
        indexer = Indexer(index)
        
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
            _print_reading_path(path, topic, level, no_color)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@cli.command()
@click.option("--paper", "-p", required=True, multiple=True, help="Paper title(s)")
@click.option("--template", default="default", help="Agenda template style")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
@click.option("--no-color", is_flag=True, default=False, help="Disable colored output")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def paper_club(paper, template, output_json, no_color, index):
    """Generate paper club meeting materials"""
    try:
        indexer = Indexer(index)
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
            _print_paper_club(result, no_color)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@cli.command()
@click.option("--paper", "-p", required=True, help="Paper title")
@click.option("--year", "-y", type=int, help="Publication year")
@click.option("--theme", "-t", required=True, help="Theme/topic category")
@click.option("--json", "-j", "output_json", is_flag=True, default=False, help="Output as JSON")
def contribute_entry(paper, year, theme, output_json):
    """Generate a contribution entry for PWL"""
    try:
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
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@cli.group()
def export():
    """Export search results, reading paths, or paper club agendas"""
    pass


@export.command(name="json")
@click.argument("query", required=False)
@click.option("--topic", "-t", help="Filter by topic")
@click.option("--limit", "-n", default=10, callback=validate_positive_int, help="Limit number of results")
@click.option("--output", "-o", type=click.Path(file_okay=True, writable=True), help="Output file")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def export_json(query, topic, limit, output, index):
    """Export search results or papers to JSON"""
    try:
        indexer = Indexer(index)
        
        if not indexer.load_index():
            click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
            return
        
        papers = indexer.get_papers()
        search_engine = SearchEngine(papers)
        export_manager = ExportManager()
        
        if query:
            results = search_engine.search(query, topic, limit)
        elif topic:
            results = search_engine.search_by_topic(topic, limit)
        else:
            results = papers
        
        export_manager.export_json(results, output)
        click.echo(json.dumps({"status": "ok", "exported": len(results), "file": output}, ensure_ascii=False))
    except (OSError, IOError) as e:
        click.echo(json.dumps({"status": "error", "message": f"File system error: {str(e)}"}), err=True)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@export.command(name="markdown")
@click.argument("query", required=False)
@click.option("--topic", "-t", help="Filter by topic")
@click.option("--limit", "-n", default=10, callback=validate_positive_int, help="Limit number of results")
@click.option("--output", "-o", type=click.Path(file_okay=True, writable=True), help="Output file")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def export_markdown(query, topic, limit, output, index):
    """Export search results or papers to Markdown"""
    try:
        indexer = Indexer(index)
        
        if not indexer.load_index():
            click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
            return
        
        papers = indexer.get_papers()
        search_engine = SearchEngine(papers)
        export_manager = ExportManager()
        
        if query:
            results = search_engine.search(query, topic, limit)
        elif topic:
            results = search_engine.search_by_topic(topic, limit)
        else:
            results = papers
        
        export_manager.export_markdown(results, output)
        click.echo(json.dumps({"status": "ok", "exported": len(results), "file": output}, ensure_ascii=False))
    except (OSError, IOError) as e:
        click.echo(json.dumps({"status": "error", "message": f"File system error: {str(e)}"}), err=True)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@export.command(name="reading-path")
@click.option("--topic", "-t", required=True, help="Topic for the reading path")
@click.option("--level", "-l", default="intermediate", 
              type=click.Choice(["beginner", "intermediate", "advanced"]), 
              help="Reader level")
@click.option("--count", "-n", default=5, callback=validate_positive_int, help="Number of papers in the path")
@click.option("--output", "-o", type=click.Path(file_okay=True, writable=True), help="Output file")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def export_reading_path(topic, level, count, output, index):
    """Export a reading path to a file"""
    try:
        indexer = Indexer(index)
        
        if not indexer.load_index():
            click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
            return
        
        papers = indexer.get_papers()
        search_engine = SearchEngine(papers)
        ranking_engine = RankingEngine()
        export_manager = ExportManager()
        
        topic_papers = search_engine.search_by_topic(topic, limit=count * 2)
        path = ranking_engine.create_reading_path(topic_papers, level, count)
        export_manager.export_reading_path(path, output)
        click.echo(json.dumps({"status": "ok", "exported": len(path), "file": output}, ensure_ascii=False))
    except (OSError, IOError) as e:
        click.echo(json.dumps({"status": "error", "message": f"File system error: {str(e)}"}), err=True)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@export.command(name="paper-club")
@click.option("--paper", "-p", required=True, multiple=True, help="Paper title(s)")
@click.option("--template", default="default", help="Agenda template style")
@click.option("--output", "-o", type=click.Path(file_okay=True, writable=True), help="Output file")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
def export_paper_club(paper, template, output, index):
    """Export paper club agenda to a file"""
    try:
        indexer = Indexer(index)
        llm_client = LLMClient()
        
        if not indexer.load_index():
            click.echo(json.dumps({"status": "error", "message": "No index found. Run 'pwl index' first."}), err=True)
            return
        
        papers = indexer.get_papers()
        search_engine = SearchEngine(papers)
        export_manager = ExportManager()
        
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
        export_manager.export_paper_club_agenda(result, output)
        click.echo(json.dumps({"status": "ok", "exported": len(paper_club_data), "file": output}, ensure_ascii=False))
    except (OSError, IOError) as e:
        click.echo(json.dumps({"status": "error", "message": f"File system error: {str(e)}"}), err=True)
    except Exception as e:
        click.echo(json.dumps({"status": "error", "message": f"Unexpected error: {str(e)}"}), err=True)


@cli.command(name="interactive")
@click.option("--index", "-i", type=click.Path(file_okay=True, readable=True), help="Path to the index file")
@click.option("--no-color", is_flag=True, default=False, help="Disable colored output")
def interactive(index, no_color):
    """Interactive menu-based mode"""
    indexer = Indexer(index)
    loaded = indexer.load_index()
    
    while True:
        click.echo()
        _print_header("PWL Reading Companion - Interactive Mode", no_color)
        click.echo()
        
        if not loaded:
            click.secho("⚠️ No index loaded. Please index a repository first.", fg="yellow" if not no_color else None)
        else:
            stats = indexer.get_index_stats()
            click.secho(f"✓ Index loaded: {stats['total_papers']} papers in {stats['total_categories']} categories", 
                       fg="green" if not no_color else None)
        
        click.echo()
        
        options = [
            "1. Index a repository",
            "2. Search papers",
            "3. List categories",
            "4. Generate a reading path",
            "5. Create paper club materials",
            "6. Exit"
        ]
        
        for opt in options:
            if no_color:
                click.echo(opt)
            else:
                click.secho(opt, fg="blue")
        
        click.echo()
        
        choice = click.prompt("Please select an option", type=str, default="6")
        
        if choice == "1":
            repo_path = click.prompt("Path to Papers We Love repository", 
                                     type=click.Path(exists=True, file_okay=False, readable=True))
            force_rebuild = click.confirm("Force rebuild index?", default=False)
            try:
                indexer.build_index(repo_path, force_rebuild)
                indexer.save_index()
                loaded = True
                click.secho("✓ Index built and saved!", fg="green" if not no_color else None)
            except Exception as e:
                click.secho(f"Error: {e}", fg="red" if not no_color else None)
        
        elif choice == "2" and loaded:
            query = click.prompt("Search query", type=str)
            use_fuzzy = click.confirm("Use fuzzy search?", default=False)
            limit = click.prompt("Number of results", type=int, default=10)
            
            papers = indexer.get_papers()
            search_engine = SearchEngine(papers)
            
            if use_fuzzy:
                results = search_engine.fuzzy_search(query, limit=limit)
            else:
                results = search_engine.search(query, limit=limit)
            
            _print_search_results(results, no_color, use_fuzzy)
        
        elif choice == "3" and loaded:
            categories = indexer.get_categories()
            _print_categories(categories, no_color)
        
        elif choice == "4" and loaded:
            topic = click.prompt("Topic", type=str)
            level = click.prompt("Level", type=click.Choice(["beginner", "intermediate", "advanced"]),
                                 default="intermediate")
            count = click.prompt("Number of papers", type=int, default=5)
            
            papers = indexer.get_papers()
            search_engine = SearchEngine(papers)
            ranking_engine = RankingEngine()
            
            topic_papers = search_engine.search_by_topic(topic, limit=count * 2)
            path = ranking_engine.create_reading_path(topic_papers, level, count)
            
            _print_reading_path(path, topic, level, no_color)
        
        elif choice == "5" and loaded:
            papers = indexer.get_papers()
            search_engine = SearchEngine(papers)
            categories = indexer.get_categories()
            
            click.secho("Available topics:", fg="green" if not no_color else None)
            for i, cat in enumerate(categories.keys(), 1):
                click.echo(f"{i}. {cat}")
            
            topic_idx = click.prompt("Select a topic number (or enter a custom query)", type=str, default="1")
            if topic_idx.isdigit() and 1 <= int(topic_idx) <= len(categories):
                topic = list(categories.keys())[int(topic_idx)-1]
                topic_papers = search_engine.search_by_topic(topic, limit=10)
            else:
                topic_papers = search_engine.search(topic_idx, limit=10)
            
            click.secho("Papers found:", fg="blue" if not no_color else None)
            for i, paper in enumerate(topic_papers, 1):
                click.echo(f"{i}. {paper['title']}")
            
            selected = click.prompt("Select paper numbers (comma-separated)", type=str, default="1")
            
            paper_list = []
            for idx_str in selected.split(","):
                idx = int(idx_str.strip()) - 1
                if 0 <= idx < len(topic_papers):
                    paper_list.append(topic_papers[idx]["title"])
            
            if paper_list:
                paper_club(paper=paper_list, template="default", output_json=False, no_color=no_color, index=index)
        
        elif choice == "6":
            click.secho("Goodbye! 👋", fg="cyan" if not no_color else None)
            break
        
        else:
            if not loaded and choice in ["2", "3", "4", "5"]:
                click.secho("Please index a repository first (option 1)!", fg="red" if not no_color else None)
            else:
                click.secho("Invalid option. Please try again.", fg="red" if not no_color else None)


if __name__ == "__main__":
    cli()
