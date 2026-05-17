---
name: consolidate-insights
description: Merge insights from multiple session files into a consolidated report
args: client_name
---

# Consolidate Insights

Merge session insight files for **$ARGUMENTS** into a consolidated output.

## Workflow

### Step 1: Find Session Files

Look for session insight files in `.state/`:

```bash
ls -la .state/$ARGUMENTS-*.json
```

### Step 2: Run Merge Script

Execute the merge script with all session files:

```bash
python3 scripts/merge_insights.py "outputs/$ARGUMENTS/insights.json" .state/$ARGUMENTS-*.json
```

### Step 3: Verify Output

Read the consolidated file and report:
- Total sessions merged
- Insights per category
- Top 3 insights by frequency

## What Consolidation Does

1. **Deduplication**: Insights with >70% text similarity are merged
2. **Quote Merging**: Quotes from duplicate insights are combined
3. **Frequency Calculation**: Counts sessions mentioning each insight
4. **Ranking**: Sorts by frequency + severity/priority/impact

## Output

Consolidated insights saved to: `outputs/$ARGUMENTS/insights.json`
