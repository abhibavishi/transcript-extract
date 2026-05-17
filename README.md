# Transcript Insight Extraction System

A Claude Code skill-based system that processes customer discovery transcripts and generates structured Word reports.

## Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Place transcripts in `clients/[client-name]/`:
   ```
   clients/
   └── acme-corp/
       ├── session-1.md
       └── session-2.md
   ```

3. Run analysis:
   ```
   /analyze-client acme-corp
   ```

4. Find outputs in `outputs/[client-name]/`:
   - `insights.json` - structured insight data
   - `[client-name]-report.docx` - formatted Word report

## Folder Structure

```
transcript-extract/
├── commands/           # Claude Code slash commands
├── skills/             # Analysis skills
├── scripts/            # Python utilities
├── templates/          # Word templates
├── clients/            # INPUT: transcript folders
├── outputs/            # OUTPUT: reports
└── .state/             # Workflow state files
```

## Insight Categories

| Category | Description |
|----------|-------------|
| Pain Points | Frustrations, problems, blockers |
| Goals & Motivations | Desired outcomes, priorities |
| Current Workflows | Existing processes, tools |
| Objections | Concerns, resistance, hesitations |
| Opportunity Areas | Unmet needs, gaps, possibilities |
