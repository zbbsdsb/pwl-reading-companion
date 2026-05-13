# Verification Rules

This document describes how to verify the authenticity and reliability of paper recommendations from the PWL Reading Companion.

## Core Verification Principles

1. **Local Index Priority**: All recommended papers must exist in the local PWL index
2. **Explicit Marking**: Papers not in the index must be marked as "external_candidate"
3. **Source Attribution**: Always provide references to the original source
4. **Uncertainty Disclosure**: AI-generated content should be clearly identified

## Verification Levels

### Level 1: Verified (High Confidence)
- Paper exists in the local PWL index
- Metadata matches index records
- Status: "verified"

### Level 2: External Candidate (Low Confidence)
- Paper not found in local index
- Requires manual verification
- Status: "external_candidate"

## Verification Workflow

### Step 1: Check Index
```bash
pwl search "<paper-title>" --json
```

### Step 2: Evaluate Results
- If results found: Paper is verified
- If no results: Mark as external candidate

### Step 3: Handle External Candidates
1. Inform user of verification status
2. Suggest similar papers from the index
3. Offer to generate contribution entry

## Verification API

### verify_paper(title)
Check if a paper exists in the index.

**Returns:**
```json
{
  "title": "Paper Title",
  "is_verified": true|false,
  "status": "verified"|"external_candidate",
  "message": "..."
}
```

### verify_papers(titles[])
Check multiple papers at once.

**Returns:** Array of verification results

## Rules for AI Agents

### Rule 1: Always Verify Before Recommendation
- Never recommend a paper without checking if it exists in the index
- Use `pwl search` to verify before suggesting

### Rule 2: Disclose Verification Status
- Clearly indicate when papers are verified vs external candidates
- Use visual indicators (e.g., ✅ verified, ⚠️ external)

### Rule 3: Avoid Fabrication
- Never invent papers or metadata
- If uncertain, mark as external candidate

### Rule 4: Validate Metadata
- Check year consistency
- Verify link format (http/https)
- Ensure topic exists

### Rule 5: Handle Ambiguity
- Use fuzzy matching for typos
- Suggest alternatives when exact match not found

## Error Handling

### Case 1: No Index Found
- Return clear error message
- Provide instructions to build index
- Example: "Index not found. Run `pwl index --repo <path>` first."

### Case 2: Paper Not Found
- Return empty results array
- Do NOT create fake entries
- Mark as external candidate

### Case 3: Index Outdated
- Warn user if index is older than 30 days
- Suggest updating with `pwl index --repo <path>`

## Best Practices

1. **Pre-Verify**: Check verification status before including in recommendations
2. **Be Transparent**: Always disclose verification status to users
3. **Provide Context**: Explain what "external candidate" means
4. **Offer Alternatives**: Suggest similar verified papers
5. **Log Verification**: Track verification decisions for debugging

## Example Verification Flow

```
User: "Recommend papers about quantum computing"

Agent:
1. pwl search "quantum computing" --json
2. Results found: ["Quantum Computing Survey", ...]
3. All results are verified
4. Present with ✅ indicator

Agent Response:
✅ **Quantum Computing Survey** (2020) - Verified
   Link: https://arxiv.org/abs/2001.00001
   Description: ...
```

```
User: "What about 'Quantum Supremacy'?"

Agent:
1. pwl search "Quantum Supremacy" --json
2. No results found
3. Mark as external candidate

Agent Response:
⚠️ **"Quantum Supremacy"** - External Candidate
   This paper was not found in the Papers We Love index.
   Would you like me to search for similar papers or generate a contribution entry?
```

## False Positive Prevention

- Use exact title matching first
- Apply fuzzy matching with score threshold
- Require minimum confidence score for verification
- Cross-reference with topic categories

## Audit Trail

For transparency, maintain a log of:
- Verification checks performed
- Results of each check
- Decisions made based on verification
- User notifications sent

## Legal Considerations

1. **Copyright**: Never distribute copyrighted content
2. **Trademark**: Do not use official PWL trademarks
3. **Disclaimer**: Include clear disclaimer about AI-generated content
4. **Attribution**: Always link to original sources

## Summary

Verification is critical to maintaining trust in paper recommendations. Agents must:
1. Check local index for all recommendations
2. Mark non-indexed papers as external candidates
3. Disclose verification status to users
4. Provide clear paths for users to verify externally
