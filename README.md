# pwl-reading-companion

AI-native reading companion for Papers We Love – search, recommend, and read classic CS papers with CLI & Agent support.

**⚠️ UNOFFICIAL PROJECT**  
This tool is not affiliated with, endorsed by, or connected to the official Papers We Love organization. It is an independent open-source project that provides tools for working with the Papers We Love repository.

## Features

- **Local Indexing**: Scan your local Papers We Love repository and build a searchable index
- **Search**: Find papers by keywords, with support for topic filtering
- **Categories**: List all available topics from the PWL repository
- **Reading Path**: Generate learning paths from beginner to advanced
- **Paper Club**: Generate meeting agendas and discussion questions for paper reading groups
- **Contribute**: Generate properly formatted entries for contributing to PWL
- **Agent Support**: Works seamlessly with AI agents like ChatGPT, Claude, and WorkBuddy

## Non-Goals

- Does NOT download or store paper PDFs
- Does NOT distribute copyrighted content
- Is NOT the official Papers We Love project
- Does NOT use official PWL logos or trademarks

## Quick Start

### Prerequisites

1. Clone the Papers We Love repository to your local machine:
   ```bash
   git clone https://github.com/papers-we-love/papers-we-love ~/papers-we-love
   ```

2. Install pwl-reading-companion:
   ```bash
   pip install -e .
   ```

### Basic Usage

1. **Index your PWL repository**:
   ```bash
   pwl index --repo ~/papers-we-love
   ```

2. **Search for papers**:
   ```bash
   pwl search "transformer" --json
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

## CLI Commands

### `pwl index`
Index a local Papers We Love repository.

```bash
pwl index --repo <path-to-pwl> [--force]
```

### `pwl search`
Search for papers in the index.

```bash
pwl search <query> [--topic <topic>] [--limit <n>] [--json]
```

### `pwl categories`
List all available topics/categories.

```bash
pwl categories [--json]
```

### `pwl reading-path`
Generate a reading path for a topic.

```bash
pwl reading-path --topic <topic> [--level <beginner|intermediate|advanced>] [--count <n>] [--json]
```

### `pwl paper-club`
Generate paper club meeting materials.

```bash
pwl paper-club --paper <paper-title> [--template <template>] [--json]
```

### `pwl contribute-entry`
Generate a contribution entry for PWL.

```bash
pwl contribute-entry --paper <paper-title> [--year <year>] [--theme <theme>] [--json]
```

## Configuration

The index is stored in `~/.pwl-reading-companion/index.json` by default.

## Contributing

Contributions are welcome! Please see our contributing guidelines.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Papers We Love](https://github.com/papers-we-love/papers-we-love) for curating an amazing collection of classic CS papers.
