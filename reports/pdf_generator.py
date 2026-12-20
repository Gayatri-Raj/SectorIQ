from io import BytesIO
import html
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable


def markdown_to_pdf(title: str, markdown_text: str) -> bytes:
    buffer = BytesIO()
    document = SimpleDocTemplate(
        buffer, pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm,
        topMargin=18 * mm, bottomMargin=18 * mm, title=title, author="SectorIQ"
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "SectorIQTitle", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=21, leading=26, textColor=colors.HexColor("#12356B"),
        alignment=TA_LEFT, spaceAfter=10
    )
    heading_style = ParagraphStyle(
        "SectorIQHeading", parent=styles["Heading2"], fontName="Helvetica-Bold",
        fontSize=13, leading=17, textColor=colors.HexColor("#174A91"),
        spaceBefore=12, spaceAfter=6, keepWithNext=True
    )
    subheading_style = ParagraphStyle(
        "SectorIQSubheading", parent=styles["Heading3"], fontName="Helvetica-Bold",
        fontSize=10.5, leading=14, textColor=colors.HexColor("#26364D"),
        spaceBefore=8, spaceAfter=4, keepWithNext=True
    )
    body_style = ParagraphStyle(
        "SectorIQBody", parent=styles["BodyText"], fontName="Helvetica",
        fontSize=9, leading=13, textColor=colors.HexColor("#26364D"), spaceAfter=6
    )
    bullet_style = ParagraphStyle(
        "SectorIQBullet", parent=body_style, leftIndent=14,
        firstLineIndent=-8, spaceAfter=4
    )
    story = [
        Paragraph(html.escape(title), title_style),
        Paragraph("SectorIQ | Global Sector Intelligence", body_style),
        HRFlowable(width="100%", thickness=1, color=colors.HexColor("#DCE5F1")),
        Spacer(1, 10),
    ]
    for raw_line in (markdown_text or "").splitlines():
        line = raw_line.strip()
        if not line:
            story.append(Spacer(1, 4))
        elif line.startswith("### "):
            story.append(Paragraph(html.escape(line[4:]), subheading_style))
        elif line.startswith(("## ", "# ")):
            prefix = 3 if line.startswith("## ") else 2
            story.append(Paragraph(html.escape(line[prefix:]), heading_style))
        elif line.startswith(("- ", "* ")):
            story.append(Paragraph("&#8226; " + html.escape(line[2:]), bullet_style))
        elif re.match(r"^\\d+[.)]\\s+", line):
            story.append(Paragraph(html.escape(line), bullet_style))
        else:
            content = html.escape(line)
            content = re.sub(r"\\*\\*(.*?)\\*\\*", r"<b>\\1</b>", content)
            content = re.sub(r"\\*(.*?)\\*", r"<i>\\1</i>", content)
            story.append(Paragraph(content, body_style))
    document.build(story)
    return buffer.getvalue()
