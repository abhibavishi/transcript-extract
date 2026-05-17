#!/usr/bin/env python3
"""Create the base Word template for reports."""

from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.style import WD_STYLE_TYPE


def create_template(output_path: str = "templates/report_template.docx") -> None:
    """Create a basic branded Word template."""
    doc = Document()

    # Set up document margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.25)
        section.right_margin = Inches(1.25)

    styles = doc.styles

    # Modify Heading 1
    h1 = styles['Heading 1']
    h1.font.size = Pt(18)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)  # Dark blue-gray

    # Modify Heading 2
    h2 = styles['Heading 2']
    h2.font.size = Pt(14)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0x34, 0x49, 0x5E)

    # Modify Heading 3
    h3 = styles['Heading 3']
    h3.font.size = Pt(12)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor(0x5D, 0x6D, 0x7E)

    # Modify Normal
    normal = styles['Normal']
    normal.font.size = Pt(11)
    normal.font.name = 'Calibri'

    # Create custom styles
    style_names = [s.name for s in styles]

    if "Insight Summary" not in style_names:
        style = styles.add_style("Insight Summary", WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = styles['Normal']
        style.font.bold = True
        style.font.size = Pt(11)

    if "Insight Detail" not in style_names:
        style = styles.add_style("Insight Detail", WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = styles['Normal']
        style.font.size = Pt(10)

    if "Quote" not in style_names:
        style = styles.add_style("Quote", WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = styles['Normal']
        style.font.italic = True
        style.font.size = Pt(10)
        style.font.color.rgb = RGBColor(0x7F, 0x8C, 0x8D)
        style.paragraph_format.left_indent = Inches(0.5)

    if "Metadata" not in style_names:
        style = styles.add_style("Metadata", WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = styles['Normal']
        style.font.size = Pt(9)
        style.font.color.rgb = RGBColor(0x95, 0xA5, 0xA6)

    # Save template
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)
    print(f"Template created: {output_path}")


if __name__ == "__main__":
    create_template()
