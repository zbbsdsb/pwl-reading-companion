# Output Templates

This document defines the JSON output format for all CLI commands.

---

## Common Output Structure

All commands return JSON with a status field for errors:

```json
{
  "status": "ok"|"error",
  "message": "..." // Only present on error
}
```

---

## 1. `pwl index`

**Success Output:**
```json
{
  "status": "ok",
  "indexed_papers": 1234,
  "categories": 42,
  "papers_with_pdf": 312,
  "repo_path": "/path/to/papers-we-love"
}
```

**Error Output:**
```json
{
  "status": "error",
  "message": "Repository path does not exist: /invalid/path"
}
```

---

## 2. `pwl search`

**Output:**
```json
{
  "results": [
    {
      "title": "Attention Is All You Need",
      "year": 2017,
      "authors": ["Vaswani et al."],
      "link": "https://arxiv.org/abs/1706.03762",
      "topic": "machine_learning",
      "snippet": "Introduces the Transformer architecture...",
      "has_pdf": true,
      "score": 10.5
    }
  ]
}
```

**Field Definitions:**
| Field | Type | Description |
|-------|------|-------------|
| title | string | Paper title |
| year | int/null | Publication year |
| authors | array | List of author names |
| link | string/null | URL to paper |
| topic | string | Category name |
| snippet | string/null | Description/excerpt |
| has_pdf | bool | Whether PDF is available |
| score | float | Relevance score (0-10+) |

---

## 3. `pwl categories`

**Output:**
```json
{
  "categories": [
    {
      "name": "machine_learning",
      "description": "Papers about machine learning and neural networks"
    },
    {
      "name": "distributed_systems",
      "description": "Papers about distributed computing"
    }
  ]
}
```

**Field Definitions:**
| Field | Type | Description |
|-------|------|-------------|
| name | string | Category name (directory name) |
| description | string | Brief description |

---

## 4. `pwl reading-path`

**Output:**
```json
{
  "path": [
    {
      "order": 1,
      "title": "Foundations of Machine Learning",
      "year": 2012,
      "description": "Introduction to ML concepts...",
      "link": "https://...",
      "topic": "machine_learning",
      "authors": ["Mohri et al."],
      "has_pdf": false
    },
    {
      "order": 2,
      "title": "Deep Learning",
      "year": 2015,
      "description": "Comprehensive overview...",
      "link": "https://...",
      "topic": "machine_learning",
      "authors": ["LeCun et al."],
      "has_pdf": true
    }
  ]
}
```

**Field Definitions:**
| Field | Type | Description |
|-------|------|-------------|
| order | int | Recommended reading order |
| title | string | Paper title |
| year | int/null | Publication year |
| description | string/null | Summary |
| link | string/null | URL |
| topic | string | Category |
| authors | array | Author list |
| has_pdf | bool | PDF availability |

---

## 5. `pwl paper-club`

**Output:**
```json
{
  "paper_club": [
    {
      "paper": {
        "title": "Attention Is All You Need",
        "link": "https://arxiv.org/abs/1706.03762"
      },
      "summary": "This paper introduces the Transformer architecture...",
      "questions": [
        "What are the main contributions of this paper?",
        "How does the Transformer differ from RNNs?",
        "What is multi-head attention?"
      ]
    }
  ]
}
```

**For External Candidates:**
```json
{
  "paper_club": [
    {
      "paper": {
        "title": "Unknown Paper",
        "link": null
      },
      "summary": "Paper 'Unknown Paper' not found in index.",
      "questions": [],
      "status": "external_candidate"
    }
  ]
}
```

**Field Definitions:**
| Field | Type | Description |
|-------|------|-------------|
| paper.title | string | Paper title |
| paper.link | string/null | URL |
| summary | string | AI-generated summary |
| questions | array | Discussion questions |
| status | string | "external_candidate" if not in index |

---

## 6. `pwl contribute-entry`

**Output:**
```json
{
  "entry": "- **A Relational Model of Data** (E.F. Codd, 1970): A seminal work introducing relational databases.",
  "pr_message": "Adding Codd's seminal paper to databases/README.md...",
  "theme": "databases",
  "year": 1970
}
```

**Field Definitions:**
| Field | Type | Description |
|-------|------|-------------|
| entry | string | Formatted PWL entry line |
| pr_message | string | PR description draft |
| theme | string | Target category |
| year | int/null | Publication year |

---

## Error Response Format

All commands use the same error format:

```json
{
  "status": "error",
  "message": "Error description here"
}
```

**Common Error Messages:**
- "No index found. Run 'pwl index' first."
- "Repository path does not exist: <path>"
- "Invalid year format: <value>"

---

## Parsing Guidelines for Agents

1. **Check Status First**: Always verify `status == "ok"` before processing
2. **Handle Missing Fields**: All fields except `title` can be null
3. **Array Handling**: Results are always returned as arrays
4. **Score Interpretation**: Higher scores mean better matches (0-10+)
5. **External Candidates**: Look for `status: "external_candidate"`
6. **PDF Indicator**: Use `has_pdf` to show availability

---

## Output Examples

### Example 1: Search Results
```json
{
  "results": [
    {
      "title": "MapReduce: Simplified Data Processing on Large Clusters",
      "year": 2004,
      "authors": ["Dean", "Ghemawat"],
      "link": "https://static.googleusercontent.com/media/research.google.com/en//archive/mapreduce-osdi04.pdf",
      "topic": "distributed_systems",
      "snippet": "Introduces MapReduce programming model...",
      "has_pdf": true,
      "score": 9.8
    }
  ]
}
```

### Example 2: Reading Path
```json
{
  "path": [
    {
      "order": 1,
      "title": "A Relational Model of Data",
      "year": 1970,
      "description": "The foundational paper for relational databases",
      "link": "https://dl.acm.org/doi/10.1145/362384.362685",
      "topic": "databases",
      "authors": ["E.F. Codd"],
      "has_pdf": true
    }
  ]
}
```

---

## Versioning

All output formats follow semantic versioning:
- Major version changes may break compatibility
- Minor version changes add fields (backward compatible)
- Patch version changes fix bugs (no format changes)

Current version: `0.1.0`
