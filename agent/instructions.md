# Papers We Love Reading Companion - Agent Instructions

## Overview

This tool provides AI-native reading assistance for the Papers We Love (PWL) repository. It allows users and AI agents to search, discover, and generate materials for classic computer science papers.

**IMPORTANT:** This is an **unofficial** project, not affiliated with the official Papers We Love organization.

## Prerequisites

Before using this tool:
1. Clone the Papers We Love repository locally:
   ```bash
   git clone https://github.com/papers-we-love/papers-we-love ~/papers-we-love
   ```
2. Build the index:
   ```bash
   pwl index --repo ~/papers-we-love
   ```

## Core Features

- **Indexing**: Scan local PWL repository and build searchable index
- **Search**: Find papers by keywords with topic filtering
- **Categories**: List all available topics
- **Reading Path**: Generate learning paths from beginner to advanced
- **Paper Club**: Generate meeting agendas and discussion questions
- **Contribute**: Generate properly formatted entries for PWL contributions

## Security Warnings

1. **Copyright**: This tool does NOT download or store paper PDFs. It only indexes metadata and links.
2. **Hallucination Risk**: Generated summaries and questions are AI-generated and may contain inaccuracies. Always verify with the original paper.
3. **External Candidates**: Papers not found in the local index are marked as "external_candidate" and should be verified.

## Basic Usage

### CLI Commands

```bash
# Build index
pwl index --repo <path-to-pwl>

# Search for papers
pwl search "query" [--topic <topic>] [--json]

# List categories
pwl categories [--json]

# Generate reading path
pwl reading-path --topic <topic> --level <beginner|intermediate|advanced>

# Generate paper club materials
pwl paper-club --paper "<paper-title>"

# Generate contribution entry
pwl contribute-entry --paper "<title>" --theme <theme>
```

## Output Formats

All commands support `--json` flag for structured output, making them easy to parse by AI agents.

## Error Handling

- If no index exists, commands will return an error. Always ensure index is built first.
- Invalid repository paths will return appropriate error messages.
- Papers not found in index are marked as "external_candidate".

## Best Practices

1. **Update Index Regularly**: PWL repository is updated frequently. Run `pwl index` periodically.
2. **Verify Results**: Always check that recommended papers exist in the index.
3. **Use JSON Output**: For agent integration, always use `--json` flag.
4. **Handle External Candidates**: When a paper is marked as "external_candidate", either verify it manually or inform the user.

## Support

For issues or feature requests, visit the project repository.
