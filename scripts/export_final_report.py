from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = ROOT / "docs" / "final_report.md"
DOCX = ROOT / "docs" / "final_report.docx"
PDF = ROOT / "docs" / "final_report.pdf"


def md_lines():
    return MARKDOWN.read_text(encoding="utf-8").splitlines()


def create_docx():
    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    styles = document.styles
    styles["Normal"].font.name = "Calibri"
    styles["Normal"].font.size = Pt(11)

    for line in md_lines():
        if line.startswith("# "):
            document.add_heading(line[2:], level=1)
        elif line.startswith("## "):
            document.add_heading(line[3:], level=2)
        elif line.startswith("### "):
            document.add_heading(line[4:], level=3)
        elif line.startswith("- "):
            document.add_paragraph(line[2:], style="List Bullet")
        elif line and not line.startswith("```"):
            document.add_paragraph(line)
    document.save(DOCX)


def create_pdf():
    styles = getSampleStyleSheet()
    document = SimpleDocTemplate(str(PDF), pagesize=A4, rightMargin=45, leftMargin=45,
                                 topMargin=45, bottomMargin=45)
    story = []
    for line in md_lines():
        if line.startswith("# "):
            story.append(Paragraph(line[2:], styles["Title"]))
            story.append(Spacer(1, 10))
        elif line.startswith("## "):
            story.append(Paragraph(line[3:], styles["Heading1"]))
        elif line.startswith("### "):
            story.append(Paragraph(line[4:], styles["Heading2"]))
        elif line.startswith("- "):
            story.append(Paragraph("&#8226; " + line[2:], styles["Normal"]))
        elif line:
            story.append(Paragraph(line, styles["Normal"]))
            story.append(Spacer(1, 4))
    document.build(story)


def main():
    create_docx()
    create_pdf()
    print(f"Created {DOCX}")
    print(f"Created {PDF}")


if __name__ == "__main__":
    main()
