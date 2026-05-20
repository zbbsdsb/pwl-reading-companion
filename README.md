<div align="center">
  <h1>pwl-reading-companion</h1>
  <p><strong>AI-native reading companion for Papers We Love – search, recommend, and read classic CS papers with CLI & Agent support.</strong></p>

  ![Social Preview](social-preview.png)

  [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
  [![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
  [![PyPI version](https://img.shields.io/pypi/v/pwl-reading-companion.svg)](https://pypi.org/project/pwl-reading-companion/)
  [![Downloads](https://img.shields.io/pypi/dm/pwl-reading-companion.svg)](https://pypi.org/project/pwl-reading-companion/)
  <br>
  [![oasis-company](https://img.shields.io/badge/oasis--company-ai--powered-orange.svg)](https://github.com/zbbsdsb)
  [![Tests](https://github.com/zbbsdsb/pwl-reading-companion/workflows/CI/badge.svg)](https://github.com/zbbsdsb/pwl-reading-companion/actions)
</div>

---

**⚠️ UNOFFICIAL PROJECT**
This tool is not affiliated with, endorsed by, or connected to the official Papers We Love organization. It is an independent open-source project that provides tools for working with the Papers We Love repository.

## Features

- **Local Indexing**: Scan your local Papers We Love repository and build a searchable index
- **Search**: Find papers by keywords, with support for topic filtering
- **Categories**: List all available topics from the PWL repository
- **Reading Path**: Generate learning paths from beginner to advanced
- **Paper Club**: Generate meeting agendas and discussion questions for paper reading groups
- **Contribute**: Generate properly formatted entries for contributing to PWL
- **Export**: Export search results, reading paths, and paper club materials to JSON or Markdown
- **Agent Support**: Works seamlessly with AI agents like ChatGPT, Claude, and WorkBuddy

## Non-Goals

- Does NOT download or store paper PDFs
- Does NOT distribute copyrighted content
- Is NOT the official Papers We Love project
- Does NOT use official PWL logos or trademarks

## Installation

### Prerequisites

1. **Clone the Papers We Love repository** to your local machine:
   ```bash
   git clone https://github.com/papers-we-love/papers-we-love ~/papers-we-love
   ```

2. **Python 3.10 or newer** is required.

### Installing pwl-reading-companion

#### Basic installation (CLI only, no LLM features)
```bash
pip install pwl-reading-companion
```

#### Optional dependencies
For LLM-powered features (summary generation, discussion questions, etc.):
```bash
pip install "pwl-reading-companion[llm]"
```

For development (testing, linting, etc.):
```bash
pip install "pwl-reading-companion[dev]"
```

#### Installing from source (for development)
```bash
git clone https://github.com/yourusername/pwl-reading-companion.git
cd pwl-reading-companion
pip install -e ".[dev,llm]"
```

### LLM Configuration (Optional)

To use LLM-powered features (paper club, some generation capabilities), you'll need to set up your API key. Create a `.env` file in your project directory:

```env
OPENAI_API_KEY=your-api-key-here
```

Alternatively, you can set the environment variable directly:

```bash
export OPENAI_API_KEY=your-api-key-here
```

## Quick Start

1. **Index your PWL repository**:
   ```bash
   pwl index --repo ~/papers-we-love
   ```

2. **Search for papers**:
   ```bash
   pwl search "transformer"
   ```

3. **List all categories**:
   ```bash
   pwl categories
   ```

4. **Generate a reading path**:
   ```bash
   pwl reading-path --topic "machine_learning" --level beginner
   ```

5. **Generate paper club materials**:
   ```bash
   pwl paper-club --paper "Attention Is All You Need"
   ```

6. **Generate contribution entry**:
   ```bash
   pwl contribute-entry --paper "A Relational Model of Data" --year 1970 --theme databases
   ```

7. **Export results to Markdown**:
   ```bash
   pwl export markdown "deep learning" --topic machine_learning --output papers.md
   ```

## CLI Commands

### `pwl index`
Index a local Papers We Love repository.

```bash
pwl index --repo <path-to-pwl> [--force] [--index <index-path>]
```

**Options:**
- `--repo, -r`: Path to the local Papers We Love repository (required)
- `--force, -f`: Force rebuild the index
- `--index, -i`: Custom path to the index file

### `pwl search`
Search for papers in the index.

```bash
pwl search <query> [--topic <topic>] [--limit <n>] [--json] [--index <index-path>]
```

**Options:**
- `<query>`: Search query (required)
- `--topic, -t`: Filter by topic
- `--limit, -n`: Limit number of results (default: 10)
- `--json, -j`: Output as JSON
- `--index, -i`: Custom path to the index file

**Example:**
```bash
pwl search "transformer" --topic machine_learning --limit 5
```

### `pwl categories`
List all available topics/categories.

```bash
pwl categories [--json] [--index <index-path>]
```

### `pwl reading-path`
Generate a reading path for a topic.

```bash
pwl reading-path --topic <topic> [--level <beginner|intermediate|advanced>] [--count <n>] [--json] [--index <index-path>]
```

**Example:**
```bash
pwl reading-path --topic distributed_systems --level intermediate --count 7
```

### `pwl paper-club`
Generate paper club meeting materials.

```bash
pwl paper-club --paper <paper-title>... [--template <template>] [--json] [--index <index-path>]
```

**Example:**
```bash
pwl paper-club --paper "Attention Is All You Need" --paper "MapReduce"
```

### `pwl contribute-entry`
Generate a contribution entry for PWL.

```bash
pwl contribute-entry --paper <paper-title> [--year <year>] --theme <theme> [--json]
```

### `pwl export`
Export search results, reading paths, or paper club agendas.

#### `pwl export json`
Export papers to JSON.

```bash
pwl export json [query] [--topic <topic>] [--limit <n>] [--output <file>] [--index <index-path>]
```

#### `pwl export markdown`
Export papers to Markdown.

```bash
pwl export markdown [query] [--topic <topic>] [--limit <n>] [--output <file>] [--index <index-path>]
```

#### `pwl export reading-path`
Export a reading path.

```bash
pwl export reading-path --topic <topic> [--level <level>] [--count <n>] [--output <file>] [--index <index-path>]
```

#### `pwl export paper-club`
Export a paper club agenda.

```bash
pwl export paper-club --paper <paper-title>... [--template <template>] [--output <file>] [--index <index-path>]
```

## Configuration

The index is stored in `~/.pwl-reading-companion/index.json` by default. You can override this with the `--index` option.

## Contributing

Contributions are welcome! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

## Development

### Running Tests
```bash
pytest
```

### Code Coverage
```bash
pytest --cov=src/pwl_companion --cov-report=html
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Papers We Love](https://github.com/papers-we-love/papers-we-love) for curating an amazing collection of classic CS papers.

---

<p align="center">
  <strong>🏢 Oasis Company</strong><br>
  <a href="https://github.com/zbbsdsb">GitHub Organization</a>
</p>

<p align="center">
  Explore our ecosystem:
  <a href="https://github.com/zbbsdsb/QueueDesk">QueueDesk</a> ·
  <a href="https://github.com/zbbsdsb/muserock">MuseRock</a> ·
  <a href="https://github.com/zbbsdsb/R-U-Socrates">R U Socrates</a> ·
  <a href="https://github.com/zbbsdsb/pwl-reading-companion">pwl-reading</a>
</p>
