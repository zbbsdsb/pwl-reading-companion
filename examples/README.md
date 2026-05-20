# PWL Reading Companion - Examples

This directory contains example scripts demonstrating how to use the PWL Reading Companion CLI.

## Project Overview

**PWL Reading Companion** is an AI-powered reading companion for Papers We Love (unofficial). It helps you:

- Index and search through Papers We Love repositories
- Find papers by topic, keyword, or year
- Generate personalized reading paths based on your experience level
- Create paper club meeting materials with AI-generated summaries and discussion questions
- Export search results in various formats (JSON, Markdown)

## Quick Start

### Prerequisites

- Python 3.8+
- A local clone of the [Papers We Love](https://github.com/papers-we-love/papers-we-love) repository (or use the test fixtures)

### Installation

```bash
cd pwl-reading-companion
pip install -e .
```

### Running Examples

#### Option 1: Run the Complete Demo

```powershell
.\examples\scripts\demo.ps1
```

This runs all example scripts in sequence, providing a complete overview of the tool's functionality.

#### Option 2: Run Individual Scripts

```powershell
# Step 1: Index a repository
.\examples\scripts\01-index.ps1

# Step 2: Search for papers
.\examples\scripts\02-search.ps1

# Step 3: List all categories
.\examples\scripts\03-categories.ps1

# Step 4: Generate reading paths
.\examples\scripts\04-reading-path.ps1

# Step 5: Create paper club materials
.\examples\scripts\05-paper-club.ps1

# Step 6: Export results
.\examples\scripts\06-export.ps1
```

## Script Reference

### 01-index.ps1 - Index a Repository

Indexes a local Papers We Love repository to enable fast searching.

**Usage:**
```powershell
.\examples\scripts\01-index.ps1
```

**Output:** Creates `examples/outputs/pwl_index.json`

**Expected Output:**
```json
{"status": "ok", "indexed_papers": 15, "categories": 3, "papers_with_pdf": 9, "repo_path": "..."}
```

---

### 02-search.ps1 - Search Papers

Search for papers using various queries and filters.

**Usage:**
```powershell
.\examples\scripts\02-search.ps1
```

**Features Demonstrated:**
- Text search ("Transformer", "database")
- Topic filtering
- Result limiting
- JSON output format

**Expected Output:**
```
1. **Attention Is All You Need** 📜
   Year: 2017
   Topic: machine_learning
   ...
```

---

### 03-categories.ps1 - List Categories

Lists all available topic categories from the indexed repository.

**Usage:**
```powershell
.\examples\scripts\03-categories.ps1
```

**Output:** Shows all categories with descriptions in both human-readable and JSON formats.

**Expected Output:**
```
- **machine_learning**: A curated list of classic machine learning papers.
- **distributed_systems**: Papers about distributed computing and systems.
- **databases**: Foundational database research papers.
```

---

### 04-reading-path.ps1 - Generate Reading Paths

Creates personalized reading paths based on topic and experience level.

**Usage:**
```powershell
.\examples\scripts\04-reading-path.ps1
```

**Features Demonstrated:**
- Beginner, intermediate, and advanced reading paths
- Topic-specific paths
- JSON output format

**Expected Output:**
```
Reading Path: machine_learning (Level: beginner)
==================================================

1. **Deep Learning** 📜
   Year: 2015
   Summary: Comprehensive overview of deep learning techniques.
   ...
```

---

### 05-paper-club.ps1 - Paper Club Materials

Generates paper club meeting materials with AI-powered summaries and discussion questions.

**Usage:**
```powershell
.\examples\scripts\05-paper-club.ps1
```

**Note:** Requires LLM API configuration for generating summaries and questions.

**Features Demonstrated:**
- Paper summary generation
- Discussion question generation
- Multiple output formats

**Expected Output:**
```
## Attention Is All You Need
[Link to paper]

### Summary
Generated AI summary of the paper...

### Discussion Questions
1. What is the main contribution of this paper?
2. How does the Transformer architecture compare to RNNs?
...
```

---

### 06-export.ps1 - Export Results

Exports search results, reading paths, and paper club agendas in various formats.

**Usage:**
```powershell
.\examples\scripts\06-export.ps1
```

**Features Demonstrated:**
- Export to JSON format
- Export to Markdown format
- Reading path export
- Paper club agenda export

**Output Files:**
- `outputs/search_results.json`
- `outputs/machine_learning_papers.md`
- `outputs/distributed_systems_path.json`
- `outputs/paper_club_agenda.md`

---

### demo.ps1 - Complete Demo

Runs all example scripts in sequence, providing a complete demonstration of the tool.

**Usage:**
```powershell
.\examples\scripts\demo.ps1
```

**Steps Executed:**
1. Index the test repository
2. Search for papers
3. List all categories
4. Generate reading paths
5. Create paper club materials
6. Export various formats

---

## Using Your Own Repository

To use the examples with your own Papers We Love repository:

1. Clone the repository:
   ```bash
   git clone https://github.com/papers-we-love/papers-we-love.git
   ```

2. Modify the `TestDataPath` variable in any script to point to your repository:
   ```powershell
   $TestDataPath = "path/to/your/papers-we-love"
   ```

3. Run the desired script.

## Test Data

The examples use test data from `tests/fixtures/mini_pwl/`, which contains a minimal PWL structure with three categories:

- **machine_learning**: 5 papers
- **distributed_systems**: 5 papers
- **databases**: 5 papers

## Output Directory

All generated outputs are saved to `examples/outputs/`:

```
outputs/
├── pwl_index.json              # Search index
├── search_results.json         # Search export
├── machine_learning_papers.md  # Markdown export
├── distributed_systems_path.json  # Reading path
└── paper_club_agenda.md        # Paper club agenda
```

## CLI Reference

For more advanced usage, see the full CLI reference:

```powershell
python -m pwl_companion.cli --help
```

### Available Commands

| Command | Description |
|---------|-------------|
| `index` | Index a PWL repository |
| `search` | Search for papers |
| `categories` | List all categories |
| `reading-path` | Generate a reading path |
| `paper-club` | Create paper club materials |
| `contribute-entry` | Generate a PWL contribution entry |
| `export json` | Export to JSON |
| `export markdown` | Export to Markdown |
| `export reading-path` | Export a reading path |
| `export paper-club` | Export paper club agenda |

## Troubleshooting

### "Index not found" Error

Make sure to run `01-index.ps1` before running other scripts. The index is required for all search and export operations.

### LLM API Errors

Paper club materials require LLM API configuration. If you see authentication errors:

1. Check your API credentials are set in environment variables
2. Verify the LLM configuration in `src/pwl_companion/models.py`

### Module Import Errors

If you see import errors, ensure the package is installed:

```bash
pip install -e .
```

## Further Reading

- [Main README](../README.md) - Project overview and architecture
- [CLI Source Code](../src/pwl_companion/cli.py) - Complete CLI implementation
- [Tests](../tests/) - Test cases and fixtures
