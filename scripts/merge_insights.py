#!/usr/bin/env python3
"""Merge and deduplicate insights from multiple transcript sessions."""

import json
import os
import sys
from pathlib import Path
from typing import List, Dict, Any
from difflib import SequenceMatcher


def text_similarity(a: str, b: str) -> float:
    """Calculate text similarity ratio between two strings."""
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def merge_quotes(quotes_a: List[str], quotes_b: List[str]) -> List[str]:
    """Merge two lists of quotes, removing duplicates."""
    merged = list(quotes_a)
    for quote in quotes_b:
        # Check if quote is similar to any existing quote
        is_duplicate = any(
            text_similarity(quote, existing) > 0.8
            for existing in merged
        )
        if not is_duplicate:
            merged.append(quote)
    return merged


def merge_sessions(sessions: List[str], sessions_b: List[str]) -> List[str]:
    """Merge session lists."""
    return list(set(sessions) | set(sessions_b))


def deduplicate_insights(insights: List[Dict[str, Any]], similarity_threshold: float = 0.7) -> List[Dict[str, Any]]:
    """
    Deduplicate insights based on summary similarity.

    Args:
        insights: List of insight dicts
        similarity_threshold: Minimum similarity to consider duplicates (default 0.7)

    Returns:
        Deduplicated list with merged quotes and sessions
    """
    if not insights:
        return []

    deduplicated = []

    for insight in insights:
        # Find similar insight in deduplicated list
        merged = False
        for existing in deduplicated:
            similarity = text_similarity(insight["summary"], existing["summary"])

            if similarity >= similarity_threshold:
                # Merge into existing insight
                existing["quotes"] = merge_quotes(
                    existing.get("quotes", []),
                    insight.get("quotes", [])
                )
                existing["sessions"] = merge_sessions(
                    existing.get("sessions", []),
                    insight.get("sessions", [])
                )
                existing["frequency"] = len(existing["sessions"])

                # Keep longer detail
                if len(insight.get("detail", "")) > len(existing.get("detail", "")):
                    existing["detail"] = insight["detail"]

                merged = True
                break

        if not merged:
            # Ensure insight has required fields
            insight.setdefault("frequency", len(insight.get("sessions", [])))
            insight.setdefault("quotes", [])
            insight.setdefault("sessions", [])
            deduplicated.append(insight)

    return deduplicated


def rank_insights(insights: List[Dict[str, Any]], category: str) -> List[Dict[str, Any]]:
    """
    Rank insights by frequency and severity/priority.

    Args:
        insights: List of insight dicts
        category: Category name to determine ranking attribute

    Returns:
        Sorted list of insights
    """
    # Define ranking weights
    severity_weights = {"high": 3, "medium": 2, "med": 2, "low": 1}
    priority_weights = {"primary": 3, "secondary": 2, "aspirational": 1}
    impact_weights = {"high": 3, "medium": 2, "med": 2, "low": 1}

    def score(insight: Dict[str, Any]) -> float:
        # Base score from frequency
        freq_score = insight.get("frequency", 1) * 2

        # Category-specific attribute score
        attr_score = 0
        if category == "pain_points":
            attr_score = severity_weights.get(
                insight.get("severity", "medium").lower(), 1
            )
        elif category == "goals_motivations":
            attr_score = priority_weights.get(
                insight.get("priority", "secondary").lower(), 1
            )
        elif category == "opportunity_areas":
            attr_score = impact_weights.get(
                insight.get("potential_impact", "medium").lower(), 1
            )

        return freq_score + attr_score

    return sorted(insights, key=score, reverse=True)


def merge_insight_files(file_paths: List[str], output_path: str) -> Dict[str, Any]:
    """
    Merge multiple session insight files into consolidated output.

    Args:
        file_paths: List of paths to session insight JSON files
        output_path: Path for consolidated output JSON

    Returns:
        Consolidated insights dict
    """
    categories = {
        "pain_points": [],
        "goals_motivations": [],
        "current_workflows": [],
        "objections": [],
        "opportunity_areas": []
    }

    sessions_processed = []
    client_name = None

    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            continue

        with open(path) as f:
            data = json.load(f)

        session_name = data.get("session", path.stem)
        sessions_processed.append(session_name)

        if client_name is None:
            client_name = data.get("client")

        # Collect insights by category
        for category in categories:
            session_insights = data.get(category, [])
            for insight in session_insights:
                # Tag with session source
                insight["sessions"] = [session_name]
                categories[category].append(insight)

    # Deduplicate and rank each category
    consolidated = {
        "client": client_name,
        "sessions": sessions_processed,
        "total_sessions": len(sessions_processed)
    }

    for category, insights in categories.items():
        deduplicated = deduplicate_insights(insights)
        ranked = rank_insights(deduplicated, category)
        consolidated[category] = ranked

    # Write output
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    with open(output, 'w') as f:
        json.dump(consolidated, f, indent=2)

    return consolidated


def main():
    """CLI interface for merging insights."""
    if len(sys.argv) < 3:
        print("Usage: merge_insights.py <output_path> <file1.json> [file2.json ...]")
        sys.exit(1)

    output_path = sys.argv[1]
    file_paths = sys.argv[2:]

    result = merge_insight_files(file_paths, output_path)

    # Print summary
    print(f"Merged {result['total_sessions']} sessions")
    for category in ["pain_points", "goals_motivations", "current_workflows", "objections", "opportunity_areas"]:
        print(f"  {category}: {len(result.get(category, []))} insights")


if __name__ == "__main__":
    main()
