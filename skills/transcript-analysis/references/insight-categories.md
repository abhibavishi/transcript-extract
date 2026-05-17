# Insight Categories Reference

This document defines the predefined categories for extracting insights from customer discovery transcripts.

## Categories

### 1. Pain Points

Frustrations, problems, and blockers the customer experiences.

**Attributes:**
- `severity`: high | medium | low

**Signals to look for:**
- Explicit complaints or frustrations
- "I hate when...", "It's frustrating that...", "The problem is..."
- Time wasted on workarounds
- Emotional language about difficulties
- Recurring issues mentioned multiple times

**Example:**
```json
{
  "summary": "Manual data entry takes too long",
  "detail": "Customer spends 2+ hours daily copying data between systems",
  "severity": "high",
  "quotes": ["I spend half my day just copying numbers from one spreadsheet to another"]
}
```

---

### 2. Goals & Motivations

What the customer wants to achieve, their desired outcomes.

**Attributes:**
- `priority`: primary | secondary | aspirational

**Signals to look for:**
- "I want to...", "We need to...", "Our goal is..."
- Success metrics they care about
- Vision of ideal future state
- What would make them successful

**Example:**
```json
{
  "summary": "Reduce time-to-close on deals",
  "detail": "Primary business objective is shortening the sales cycle",
  "priority": "primary",
  "quotes": ["If we could close deals even a week faster, that would be huge"]
}
```

---

### 3. Current Workflows

How the customer does things today, their existing processes and tools.

**Attributes:**
- `process_type`: manual | semi-automated | automated
- `pain_level`: high | medium | low

**Signals to look for:**
- Step-by-step descriptions of how things work
- Tools and systems mentioned
- Handoffs between people or systems
- Frequency and timing of activities

**Example:**
```json
{
  "summary": "Uses spreadsheets for project tracking",
  "detail": "Team maintains a shared Google Sheet updated weekly by each team member",
  "process_type": "manual",
  "pain_level": "medium",
  "quotes": ["Every Monday we all update the master spreadsheet with our status"]
}
```

---

### 4. Objections

Concerns, resistance, and hesitations about changing or adopting solutions.

**Attributes:**
- `type`: cost | time | risk | change | trust | technical
- `strength`: strong | moderate | weak

**Signals to look for:**
- "But...", "The concern is...", "What worries me..."
- References to past failed initiatives
- Budget or resource constraints
- Fear of disruption
- Skepticism about claims

**Example:**
```json
{
  "summary": "Concerned about team adoption",
  "detail": "Previous tools were abandoned because team didn't use them",
  "type": "change",
  "strength": "strong",
  "quotes": ["We've tried three different tools and nobody actually uses them"]
}
```

---

### 5. Opportunity Areas

Unmet needs, gaps in current solutions, and areas for improvement.

**Attributes:**
- `type`: feature_gap | integration | automation | visibility | collaboration
- `potential_impact`: high | medium | low

**Signals to look for:**
- "It would be great if...", "What we really need is..."
- Limitations of current tools
- Wishes and hypotheticals
- Comparisons to competitors or other solutions

**Example:**
```json
{
  "summary": "Need real-time visibility into team workload",
  "detail": "Cannot currently see who has capacity for new work",
  "type": "visibility",
  "potential_impact": "high",
  "quotes": ["I never know who's overloaded until things start slipping"]
}
```

---

## Output Schema

Each insight extracted should follow this structure:

```json
{
  "summary": "Brief one-line summary of the insight",
  "detail": "Expanded explanation with context",
  "quotes": ["Verbatim quote 1", "Verbatim quote 2"],
  "sessions": ["session-name"],
  "frequency": 1,
  // Category-specific attributes (severity, priority, etc.)
}
```

## Quality Guidelines

1. **Verbatim quotes are required** - Every insight must have at least one supporting quote
2. **No interpretation without evidence** - Don't infer emotions or intent not supported by text
3. **Distinguish symptoms from causes** - Pain points should capture the root issue when possible
4. **One insight per distinct issue** - Don't combine multiple unrelated points
5. **Use customer's language** - Preserve their terminology in summaries
