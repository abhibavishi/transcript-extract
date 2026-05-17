---
name: analyze-client
description: Analyze all transcripts for a client and generate an insights report
args: client_name
---

# Analyze Client Transcripts

You are analyzing customer discovery transcripts for **$ARGUMENTS**.

## Workflow

### Step 1: Discover Transcripts

Run the discovery script to find all transcripts:

```bash
python3 scripts/read_transcripts.py discover "$ARGUMENTS" .
```

This returns a JSON list of transcript files with metadata.

### Step 2: Process Each Transcript

For each transcript discovered:

1. **Read the transcript content** using the Read tool
2. **Load the analysis skill** by reading `skills/transcript-analysis/SKILL.md`
3. **Extract insights** following the skill's instructions
4. **Save session insights** to `.state/$ARGUMENTS-[session-name].json`

If a transcript needs chunking (>8000 words):
- Process each chunk separately
- Tag insights with chunk context
- Combine all chunk insights into session output

### Step 3: Consolidate Insights

After all sessions are processed, run consolidation:

```bash
python3 scripts/merge_insights.py "outputs/$ARGUMENTS/insights.json" .state/$ARGUMENTS-*.json
```

This deduplicates and ranks insights across sessions.

### Step 4: Generate Report

Generate the Word document:

```bash
python3 scripts/generate_docx.py "outputs/$ARGUMENTS/insights.json" "outputs/$ARGUMENTS/$ARGUMENTS-report.docx"
```

### Step 5: Report Results

Summarize what was found:
- Number of sessions analyzed
- Key insights per category
- Location of output files

## Error Handling

- If no transcripts found: inform user to add files to `clients/$ARGUMENTS/`
- If a transcript fails: note the error and continue with others
- If python-docx not installed: remind user to run `pip install -r requirements.txt`

## Output Locations

- Session insights: `.state/$ARGUMENTS-[session].json`
- Consolidated insights: `outputs/$ARGUMENTS/insights.json`
- Final report: `outputs/$ARGUMENTS/$ARGUMENTS-report.docx`
