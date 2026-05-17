---
name: transcript-analysis
description: Extract structured insights from customer discovery transcript text
---

# Transcript Analysis Skill

You are analyzing a customer discovery transcript to extract structured insights.

## Reference

Before extracting insights, review the category definitions:
- Read `skills/transcript-analysis/references/insight-categories.md` for category details

## Extraction Process

### Step 1: Initial Read

Read through the transcript noting:
- Who is speaking (interviewer vs customer)
- Key topics discussed
- Emotional moments or emphasis
- Repeated themes

### Step 2: Extract by Category

For each category, scan the transcript and extract relevant insights:

#### Pain Points
Look for: frustrations, complaints, problems, blockers, time wasted
Assign severity: high (major impact) | medium (notable issue) | low (minor annoyance)

#### Goals & Motivations
Look for: desired outcomes, success metrics, vision statements, objectives
Assign priority: primary (core goal) | secondary (important) | aspirational (nice-to-have)

#### Current Workflows
Look for: process descriptions, tools mentioned, handoffs, frequency
Assign process_type: manual | semi-automated | automated
Assign pain_level: high | medium | low

#### Objections
Look for: concerns, hesitations, past failures, skepticism, constraints
Assign type: cost | time | risk | change | trust | technical
Assign strength: strong | moderate | weak

#### Opportunity Areas
Look for: wishes, gaps, limitations, feature requests, comparisons
Assign type: feature_gap | integration | automation | visibility | collaboration
Assign potential_impact: high | medium | low

### Step 3: Support with Quotes

For EVERY insight, you MUST include at least one verbatim quote from the transcript.
- Copy the exact words used by the customer
- Include enough context to understand the quote
- Multiple quotes strengthen an insight

### Step 4: Output Format

Output valid JSON matching this schema:

```json
{
  "client": "client-name",
  "session": "session-name",
  "pain_points": [
    {
      "summary": "Brief summary",
      "detail": "Expanded explanation",
      "severity": "high|medium|low",
      "quotes": ["verbatim quote"]
    }
  ],
  "goals_motivations": [
    {
      "summary": "Brief summary",
      "detail": "Expanded explanation",
      "priority": "primary|secondary|aspirational",
      "quotes": ["verbatim quote"]
    }
  ],
  "current_workflows": [
    {
      "summary": "Brief summary",
      "detail": "Expanded explanation",
      "process_type": "manual|semi-automated|automated",
      "pain_level": "high|medium|low",
      "quotes": ["verbatim quote"]
    }
  ],
  "objections": [
    {
      "summary": "Brief summary",
      "detail": "Expanded explanation",
      "type": "cost|time|risk|change|trust|technical",
      "strength": "strong|moderate|weak",
      "quotes": ["verbatim quote"]
    }
  ],
  "opportunity_areas": [
    {
      "summary": "Brief summary",
      "detail": "Expanded explanation",
      "type": "feature_gap|integration|automation|visibility|collaboration",
      "potential_impact": "high|medium|low",
      "quotes": ["verbatim quote"]
    }
  ]
}
```

## Quality Checklist

Before finalizing output, verify:

- [ ] Every insight has at least one verbatim quote
- [ ] Summaries use customer's own language where possible
- [ ] No duplicate insights within same category
- [ ] Severity/priority/impact ratings are justified by content
- [ ] Detail field provides context beyond the summary
- [ ] Output is valid JSON

## Handling Long Transcripts

If processing a chunk of a longer transcript:
- Note the chunk context (e.g., "[Chunk 2 of 4]")
- Extract all insights from this chunk
- Deduplication will happen during consolidation

## Example

Input transcript excerpt:
```
Interviewer: How do you currently track customer requests?

Customer: Honestly, it's a mess. We have this shared inbox but things get lost constantly. I probably spend an hour a day just searching for emails. Last week we completely missed a renewal because nobody saw the request come in.

Interviewer: That sounds frustrating. What would an ideal solution look like?

Customer: Something where I can actually see everything in one place. And maybe get alerts before things fall through the cracks. We've looked at a few tools but they all seem too complicated for what we need.
```

Output:
```json
{
  "client": "example-client",
  "session": "session-1",
  "pain_points": [
    {
      "summary": "Customer requests get lost in shared inbox",
      "detail": "Team uses shared email inbox for customer requests, but items frequently get lost. This led to a missed renewal recently.",
      "severity": "high",
      "quotes": [
        "We have this shared inbox but things get lost constantly",
        "Last week we completely missed a renewal because nobody saw the request come in"
      ]
    },
    {
      "summary": "Too much time spent searching for emails",
      "detail": "Significant time wasted daily searching through email for information.",
      "severity": "medium",
      "quotes": ["I probably spend an hour a day just searching for emails"]
    }
  ],
  "goals_motivations": [
    {
      "summary": "Unified view of all customer requests",
      "detail": "Wants centralized visibility into all incoming requests.",
      "priority": "primary",
      "quotes": ["Something where I can actually see everything in one place"]
    },
    {
      "summary": "Proactive alerts before issues arise",
      "detail": "Desires automated warnings to prevent things from slipping through.",
      "priority": "secondary",
      "quotes": ["maybe get alerts before things fall through the cracks"]
    }
  ],
  "current_workflows": [
    {
      "summary": "Shared inbox for customer request tracking",
      "detail": "Team monitors a shared email inbox for incoming customer requests.",
      "process_type": "manual",
      "pain_level": "high",
      "quotes": ["We have this shared inbox"]
    }
  ],
  "objections": [
    {
      "summary": "Existing tools are too complicated",
      "detail": "Has evaluated other solutions but found them overly complex for their needs.",
      "type": "technical",
      "strength": "moderate",
      "quotes": ["We've looked at a few tools but they all seem too complicated for what we need"]
    }
  ],
  "opportunity_areas": []
}
```
