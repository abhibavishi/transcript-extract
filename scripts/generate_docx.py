#!/usr/bin/env python3
"""Generate Word documents from consolidated insights."""

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE


def create_styles(doc: Document) -> None:
    """Create custom styles for the report."""
    styles = doc.styles

    # Check if styles exist, create if not
    style_names = [s.name for s in styles]

    if "Insight Summary" not in style_names:
        style = styles.add_style("Insight Summary", WD_STYLE_TYPE.PARAGRAPH)
        style.font.bold = True
        style.font.size = Pt(11)

    if "Insight Detail" not in style_names:
        style = styles.add_style("Insight Detail", WD_STYLE_TYPE.PARAGRAPH)
        style.font.size = Pt(10)

    if "Quote" not in style_names:
        style = styles.add_style("Quote", WD_STYLE_TYPE.PARAGRAPH)
        style.font.italic = True
        style.font.size = Pt(10)
        style.paragraph_format.left_indent = Inches(0.5)

    if "Metadata" not in style_names:
        style = styles.add_style("Metadata", WD_STYLE_TYPE.PARAGRAPH)
        style.font.size = Pt(9)
        style.font.color.rgb = None  # Will use theme color


def format_category_name(category: str) -> str:
    """Convert category key to display name."""
    names = {
        "pain_points": "Pain Points",
        "goals_motivations": "Goals & Motivations",
        "current_workflows": "Current Workflows",
        "objections": "Objections",
        "opportunity_areas": "Opportunity Areas"
    }
    return names.get(category, category.replace("_", " ").title())


def get_attribute_label(category: str) -> str:
    """Get the relevant attribute label for a category."""
    labels = {
        "pain_points": "Severity",
        "goals_motivations": "Priority",
        "current_workflows": "Pain Level",
        "objections": "Strength",
        "opportunity_areas": "Potential Impact"
    }
    return labels.get(category, "")


def get_attribute_value(insight: Dict[str, Any], category: str) -> str:
    """Get the relevant attribute value from an insight."""
    attrs = {
        "pain_points": "severity",
        "goals_motivations": "priority",
        "current_workflows": "pain_level",
        "objections": "strength",
        "opportunity_areas": "potential_impact"
    }
    attr_key = attrs.get(category, "")
    value = insight.get(attr_key, "")
    return value.title() if value else ""


def add_title_page(doc: Document, client_name: str, total_sessions: int) -> None:
    """Add title page to document."""
    # Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run(f"\n\n\n\nCustomer Discovery Insights")
    run.bold = True
    run.font.size = Pt(28)

    # Client name
    client = doc.add_paragraph()
    client.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = client.add_run(f"\n{client_name}")
    run.font.size = Pt(20)

    # Metadata
    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = meta.add_run(f"\n\n\nBased on {total_sessions} discovery session{'s' if total_sessions != 1 else ''}")
    run.font.size = Pt(12)

    date_para = doc.add_paragraph()
    date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = date_para.add_run(f"Generated: {datetime.now().strftime('%B %d, %Y')}")
    run.font.size = Pt(11)

    doc.add_page_break()


def add_executive_summary(doc: Document, insights: Dict[str, Any]) -> None:
    """Add executive summary section."""
    doc.add_heading("Executive Summary", level=1)

    # Count insights by category
    categories = ["pain_points", "goals_motivations", "current_workflows", "objections", "opportunity_areas"]

    summary_text = f"Analysis of {insights['total_sessions']} discovery sessions revealed:\n\n"

    for category in categories:
        count = len(insights.get(category, []))
        if count > 0:
            summary_text += f"- {count} {format_category_name(category).lower()}\n"

    doc.add_paragraph(summary_text)

    # Top findings per category
    doc.add_heading("Key Findings", level=2)

    for category in categories:
        cat_insights = insights.get(category, [])
        if cat_insights:
            doc.add_heading(format_category_name(category), level=3)
            # Show top 3
            for insight in cat_insights[:3]:
                p = doc.add_paragraph(style="List Bullet")
                p.add_run(insight["summary"])

    doc.add_page_break()


def add_category_section(doc: Document, category: str, insights: List[Dict[str, Any]]) -> None:
    """Add detailed section for a category."""
    if not insights:
        return

    doc.add_heading(format_category_name(category), level=1)

    attr_label = get_attribute_label(category)

    for i, insight in enumerate(insights, 1):
        # Summary
        p = doc.add_paragraph()
        p.add_run(f"{i}. {insight['summary']}").bold = True

        # Metadata line
        meta_parts = []
        if insight.get("frequency", 0) > 1:
            meta_parts.append(f"Mentioned in {insight['frequency']} sessions")

        attr_value = get_attribute_value(insight, category)
        if attr_value and attr_label:
            meta_parts.append(f"{attr_label}: {attr_value}")

        if meta_parts:
            meta = doc.add_paragraph(" | ".join(meta_parts))
            meta.runs[0].font.size = Pt(9)

        # Detail
        if insight.get("detail"):
            doc.add_paragraph(insight["detail"])

        # Quotes (show up to 2)
        quotes = insight.get("quotes", [])[:2]
        if quotes:
            for quote in quotes:
                q = doc.add_paragraph()
                q.paragraph_format.left_indent = Inches(0.3)
                run = q.add_run(f'"{quote}"')
                run.italic = True
                run.font.size = Pt(10)

        # Add spacing
        doc.add_paragraph()


def add_quote_appendix(doc: Document, insights: Dict[str, Any]) -> None:
    """Add appendix with all quotes organized by category."""
    doc.add_page_break()
    doc.add_heading("Appendix: Supporting Quotes", level=1)

    categories = ["pain_points", "goals_motivations", "current_workflows", "objections", "opportunity_areas"]

    for category in categories:
        cat_insights = insights.get(category, [])
        all_quotes = []

        for insight in cat_insights:
            for quote in insight.get("quotes", []):
                all_quotes.append({
                    "quote": quote,
                    "summary": insight["summary"]
                })

        if all_quotes:
            doc.add_heading(format_category_name(category), level=2)

            for item in all_quotes:
                p = doc.add_paragraph()
                run = p.add_run(f'"{item["quote"]}"')
                run.italic = True

                # Reference to insight
                ref = doc.add_paragraph(f"  — Re: {item['summary']}")
                ref.runs[0].font.size = Pt(9)


def generate_report(insights_path: str, output_path: str, template_path: str = None) -> str:
    """
    Generate Word document from consolidated insights.

    Args:
        insights_path: Path to consolidated insights JSON
        output_path: Path for output Word document
        template_path: Optional path to Word template

    Returns:
        Path to generated document
    """
    # Load insights
    with open(insights_path) as f:
        insights = json.load(f)

    # Create document (from template if provided)
    if template_path and Path(template_path).exists():
        doc = Document(template_path)
    else:
        doc = Document()

    # Create custom styles
    create_styles(doc)

    # Build document sections
    client_name = insights.get("client", "Client")
    total_sessions = insights.get("total_sessions", 0)

    add_title_page(doc, client_name, total_sessions)
    add_executive_summary(doc, insights)

    # Detailed sections
    categories = ["pain_points", "goals_motivations", "current_workflows", "objections", "opportunity_areas"]
    for category in categories:
        add_category_section(doc, category, insights.get(category, []))

    # Quote appendix
    add_quote_appendix(doc, insights)

    # Save document
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)

    return str(output)


def main():
    """CLI interface for report generation."""
    if len(sys.argv) < 3:
        print("Usage: generate_docx.py <insights.json> <output.docx> [template.docx]")
        sys.exit(1)

    insights_path = sys.argv[1]
    output_path = sys.argv[2]
    template_path = sys.argv[3] if len(sys.argv) > 3 else None

    result = generate_report(insights_path, output_path, template_path)
    print(f"Generated report: {result}")


if __name__ == "__main__":
    main()
