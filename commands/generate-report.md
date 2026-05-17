---
name: generate-report
description: Generate a Word document from consolidated insights
args: client_name
---

# Generate Report

Generate a Word document report for **$ARGUMENTS**.

## Prerequisites

- Consolidated insights must exist at `outputs/$ARGUMENTS/insights.json`
- If not, run `/consolidate-insights $ARGUMENTS` first

## Workflow

### Step 1: Verify Insights Exist

Check that the insights file exists:

```bash
ls -la outputs/$ARGUMENTS/insights.json
```

If not found, inform user to run analysis first.

### Step 2: Generate Document

Run the generation script:

```bash
python3 scripts/generate_docx.py "outputs/$ARGUMENTS/insights.json" "outputs/$ARGUMENTS/$ARGUMENTS-report.docx"
```

Optionally use a template:
```bash
python3 scripts/generate_docx.py "outputs/$ARGUMENTS/insights.json" "outputs/$ARGUMENTS/$ARGUMENTS-report.docx" "templates/report_template.docx"
```

### Step 3: Confirm Output

Report the output location: `outputs/$ARGUMENTS/$ARGUMENTS-report.docx`

## Report Structure

The generated document includes:

1. **Title Page** - Client name, session count, date
2. **Executive Summary** - Overview and key findings per category
3. **Pain Points** - Detailed findings with quotes
4. **Goals & Motivations** - Ranked by priority
5. **Current Workflows** - Process descriptions
6. **Objections** - Concerns and resistance
7. **Opportunity Areas** - Gaps and possibilities
8. **Appendix** - All supporting quotes

## Troubleshooting

If generation fails with "No module named 'docx'":
```bash
pip install python-docx
```
