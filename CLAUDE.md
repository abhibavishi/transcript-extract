# Transcript Insight Extraction System

This project analyzes customer discovery transcripts and generates structured Word reports.

## Commands

The following slash commands are available:

- `/analyze-client [name]` - Full analysis workflow: discovers transcripts, extracts insights, and generates report
- `/consolidate-insights [name]` - Merge session insights into consolidated output
- `/generate-report [name]` - Generate Word document from consolidated insights

Commands are defined in the `commands/` folder.

## Skills

- `transcript-analysis` - Guides extraction of structured insights from transcript text

Skills are defined in the `skills/` folder.

## Workflow

1. Place transcripts in `clients/[client-name]/` (markdown or txt files)
2. Run `/analyze-client [client-name]`
3. Find outputs in `outputs/[client-name]/`

## Project Structure

```
commands/           # Slash command definitions
skills/             # Analysis skill definitions
scripts/            # Python utilities
templates/          # Word document templates
clients/            # INPUT: Client transcript folders
outputs/            # OUTPUT: Generated reports
.state/             # Intermediate workflow state
```
