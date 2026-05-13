# Agent Workflows

This document describes common workflows for AI agents using the PWL Reading Companion.

## Workflow 1: Recommend Papers by Topic

**Goal**: Help user discover papers in a specific topic area.

**Steps**:

1. **Understand User Request**: Extract the topic from user query.
2. **List Available Categories** (optional):
   ```bash
   pwl categories --json
   ```
3. **Search for Papers**:
   ```bash
   pwl search "<topic>" --json
   ```
   Or filter by specific topic:
   ```bash
   pwl search "<query>" --topic "<topic-name>" --limit 5 --json
   ```
4. **Format Results**: Present the top N results with title, year, link, and snippet.
5. **Verify Results**: Check if any papers are marked as "external_candidate" and inform user.

**Example**:
- User: "Recommend some distributed systems papers"
- Agent: `pwl search "distributed systems" --limit 5 --json`
- Agent: Format results in a readable list with links.

---

## Workflow 2: Build Reading Path

**Goal**: Generate a structured learning path for a topic.

**Steps**:

1. **Understand User Request**: Extract topic and desired level (beginner/intermediate/advanced).
2. **Generate Reading Path**:
   ```bash
   pwl reading-path --topic "<topic>" --level "<level>" --count 5 --json
   ```
3. **Format Output**: Present as ordered list with descriptions.
4. **Add Context**: Explain why this order is recommended.

**Example**:
- User: "Create a beginner reading path for machine learning"
- Agent: `pwl reading-path --topic machine_learning --level beginner --count 5 --json`
- Agent: "Here's a suggested reading order from foundational to more advanced..."

---

## Workflow 3: Prepare Paper Club Materials

**Goal**: Generate meeting agenda and discussion questions for a paper.

**Steps**:

1. **Identify Paper**: Extract paper title from user request.
2. **Verify Paper**: Check if paper exists in index.
3. **Generate Materials**:
   ```bash
   pwl paper-club --paper "<paper-title>" --json
   ```
4. **Format Agenda**: Structure as sections:
   - Paper info (title, link)
   - Summary
   - Discussion questions
   - Suggested meeting flow

**Example**:
- User: "Prepare discussion materials for 'Attention Is All You Need'"
- Agent: `pwl paper-club --paper "Attention Is All You Need" --json`
- Agent: Format with summary, questions, and meeting structure.

---

## Workflow 4: Generate Contribution Entry

**Goal**: Help user create a properly formatted PWL entry.

**Steps**:

1. **Gather Information**: Get paper title, year (optional), and theme.
2. **Generate Entry**:
   ```bash
   pwl contribute-entry --paper "<title>" --year <year> --theme <theme> --json
   ```
3. **Present Results**: Show the generated entry and PR description.
4. **Guide User**: Explain how to submit to PWL repository.

**Example**:
- User: "Help me create a PWL entry for 'A Relational Model of Data'"
- Agent: `pwl contribute-entry --paper "A Relational Model of Data" --year 1970 --theme databases --json`
- Agent: "Here's your entry... Please add author names and description before submitting."

---

## Workflow 5: Paper Verification

**Goal**: Verify if a paper exists in the PWL index.

**Steps**:

1. **Search for Paper**:
   ```bash
   pwl search "<paper-title>" --json
   ```
2. **Check Results**:
   - If found: Return paper info
   - If not found: Mark as "external_candidate"
3. **Inform User**: Clearly state verification status.

**Example**:
- User: "Is 'The Google File System' in PWL?"
- Agent: `pwl search "The Google File System" --json`
- Agent: "Yes, this paper is in the distributed_systems category."

---

## Error Handling Workflow

**No Index Found**:
1. Detect error: "No index found. Run 'pwl index' first."
2. Guide user: Explain how to build index
3. Provide command: `pwl index --repo <path-to-pwl>`

**Paper Not Found**:
1. Mark as "external_candidate"
2. Suggest alternatives from the index
3. Ask user if they want to search for similar papers

---

## Best Practices for Agents

1. **Always Use JSON**: Parse JSON output for reliable data extraction.
2. **Handle Errors Gracefully**: Check for error status and guide users.
3. **Verify Before Recommendation**: Ensure papers exist before recommending.
4. **Format Readably**: Convert JSON output to user-friendly format.
5. **Limit Results**: Use `--limit` to avoid overwhelming users.
