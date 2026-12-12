"""Render the course manuscript into separate student and TA Word documents."""
from pathlib import Path
import zipfile

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches, Pt, RGBColor

from lab_content import COMMON_RUBRIC, COMMON_SCOPE, LABS, SUBMISSION, TA_INTRO, TA_PREFLIGHT


PACKAGE = Path(__file__).resolve().parent.parent
REFERENCE_NAMES = {
    "apache": ("Apache HTTP Server security advisory", "Pinned Vulhub Apache exercise"),
    "langflow": ("Langflow public flow build advisory", "Pinned Vulhub Langflow exercise"),
    "phpmyadmin": ("phpMyAdmin PMASA-2018-4 advisory", "Pinned Vulhub phpMyAdmin exercise"),
    "cups": ("Official CVE rejection and replacement IDs", "OpenPrinting advisory", "Pinned Vulhub CUPS exercise"),
    "minio": ("MinIO cluster disclosure advisory", "Pinned Vulhub MinIO exercise"),
    "n8n": ("n8n form handling advisory", "Pinned Vulhub n8n exercise"),
}


def el(tag, **attrs):
    node = OxmlElement("w:" + tag)
    for name, value in attrs.items():
        node.set(qn("w:" + name), str(value))
    return node


def document(title, footer):
    doc = Document()
    doc.core_properties.title = title
    doc.core_properties.author = "CPEG 471 and 671"
    doc.core_properties.keywords = "CPEG 471, CPEG 671, Target Host A"
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(.76)
    section.bottom_margin = Inches(.72)
    section.left_margin = section.right_margin = Inches(.83)
    section.footer_distance = Inches(.34)
    styles = doc.styles
    for key, size, bold, before, after in (
        ("Normal", 11, False, 0, 6),
        ("Title", 26, True, 0, 11),
        ("Heading 1", 16, True, 10, 4),
        ("Heading 2", 12, True, 9, 4),
        ("Caption", 10, False, 0, 7),
    ):
        style = styles[key]
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.bold = bold
        style.font.italic = False
        style.font.color.rgb = RGBColor(0, 0, 0)
        fmt = style.paragraph_format
        fmt.space_before = Pt(before)
        fmt.space_after = Pt(after)
        fmt.line_spacing = 1.12
        fmt.widow_control = True
        if key in ("Title", "Caption"):
            fmt.keep_with_next = True
            ppr = style.element.get_or_add_pPr()
            for border in list(ppr.findall(qn("w:pBdr"))):
                ppr.remove(border)
    code = styles.add_style("Lab Command", WD_STYLE_TYPE.PARAGRAPH)
    code.base_style = styles["Normal"]
    code.font.name = "Courier New"
    code.font.size = Pt(9.5)
    code.paragraph_format.left_indent = Inches(.12)
    code.paragraph_format.line_spacing = 1.08
    code.paragraph_format.space_before = Pt(2)
    code.paragraph_format.space_after = Pt(8)
    code.paragraph_format.keep_together = True
    footer_p = section.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    footer_p.add_run(footer + "   |   ").font.size = Pt(9)
    footer_p._p.append(el("fldSimple", instr="PAGE"))
    return doc


def para(doc, text, lead=None):
    p = doc.add_paragraph()
    if lead:
        p.add_run(lead + "  ").bold = True
    p.add_run(text)
    return p


def numbered(doc, items):
    for number, item in enumerate(items, 1):
        p = para(doc, item, f"{number}.")
        p.paragraph_format.left_indent = Inches(.25)
        p.paragraph_format.first_line_indent = Inches(-.25)
        p.paragraph_format.keep_together = True


def new_page(doc, heading):
    paragraph = doc.add_heading(heading, 1)
    paragraph.paragraph_format.page_break_before = True


def commands(doc, items):
    for text in items:
        doc.add_paragraph(text.replace("\n+ ", "\n "), "Lab Command")


def hyperlink(doc, label, url):
    p = doc.add_paragraph()
    h = el("hyperlink")
    h.set(qn("r:id"), p.part.relate_to(url, RT.HYPERLINK, is_external=True))
    run = el("r")
    props = el("rPr")
    props.append(el("color", val="164E72"))
    props.append(el("u", val="single"))
    run.append(props)
    t = el("t")
    t.text = label
    run.append(t)
    h.append(run)
    p._p.append(h)
    p.paragraph_format.space_after = Pt(3)


def references(doc, lab):
    doc.add_heading("References", 2)
    for label, url in zip(REFERENCE_NAMES[lab["key"]], lab["refs"], strict=True):
        hyperlink(doc, label, url)


def grid(doc, headings, rows, widths, center=()):
    table = doc.add_table(rows=1, cols=len(headings))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for col, width in zip(table.columns, widths, strict=True):
        col.width = Inches(width)
    pr = table._tbl.tblPr
    borders = el("tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        borders.append(el(edge, val="single", sz=6, color="D9D9D9"))
    pr.append(borders)
    pad = el("tblCellMar")
    for edge, width in (("top", 95), ("bottom", 95), ("left", 120), ("right", 120)):
        pad.append(el(edge, w=width, type="dxa"))
    pr.append(pad)
    table.rows[0]._tr.get_or_add_trPr().append(el("tblHeader"))
    for i, values in enumerate((headings, *rows)):
        row = table.rows[0] if i == 0 else table.add_row()
        row._tr.get_or_add_trPr().append(el("cantSplit"))
        for j, (cell, value) in enumerate(zip(row.cells, values, strict=True)):
            cell.width = Inches(widths[j])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            tcpr = cell._tc.get_or_add_tcPr()
            tcpr.append(el("shd", fill="E8EEF2" if i == 0 else ("F7F9FA" if i % 2 == 0 else "FFFFFF")))
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.06
            if j in center:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(str(value))
            run.bold = i == 0
            run.font.size = Pt(10)
    return table


def score_rows(ta):
    student_details = (
        "Route check, assigned address and ports, and cleanup",
        "Bounded scan, baseline response, and service identification",
        "Advisory, prerequisites, cause, and limits of the result",
        "Evidence listed in the proof section for this exercise",
        "Production fix and a retest that also checks normal behavior",
        "Clear, traceable evidence and references",
    )
    return [(name, points, detail if ta else student_details[i])
            for i, (name, points, detail) in enumerate(COMMON_RUBRIC)]


def student_handout(lab):
    label = "Lab " + lab["id"]
    doc = document(label + " " + lab["title"], "CPEG 471 and 671  |  " + label)
    doc.add_paragraph("CPEG 471 and 671  •  Target Host A  •  Student assignment", "Caption")
    doc.add_paragraph(label + " " + lab["title"], "Title")
    para(doc, lab["goal"])
    para(doc, lab["context"])
    para(doc, f'{lab["url"]}   |   {lab["ports"]}', "Assigned endpoint")
    para(doc, lab["cve"], "Advisory IDs")
    doc.add_heading("Scope and setup", 1)
    para(doc, COMMON_SCOPE)
    para(doc, lab["access"])
    ports = {"minio": "9000,9001", "cups": "631"}.get(lab["key"], lab["ports"].split()[0])
    commands(doc, [f'ip route get {lab["target"]}\nnmap -sT -sV -Pn -n -p {ports} {lab["target"]}'])
    para(doc, "Expect an OpenVPN tunnel route. If the route or baseline fails, send the TA the timestamp, route output and error. Pause testing.")
    doc.add_heading("Tasks", 1)
    numbered(doc, lab["tasks"])
    new_page(doc, "Evidence and submission")
    para(doc, lab["proof"], "Proof to submit")
    para(doc, lab["extra"], "Exercise limits")
    para(doc, SUBMISSION)
    doc.add_heading("Questions for your report", 1)
    numbered(doc, lab["questions"])
    doc.add_heading("Grading out of 100 points", 1)
    grid(doc, ("Criterion", "Points", "What to show"), score_rows(False), (2.0, .65, 4.19), (1,))
    references(doc, lab)
    doc.save(PACKAGE / "student" / f'{lab["id"]} {lab["key"].replace("phpmyadmin", "phpMyAdmin").replace("apache", "Apache").replace("langflow", "Langflow").replace("cups", "CUPS").replace("minio", "MinIO")}.docx')


def teaching_guide():
    doc = document("Target Host A Solutions and Grading Guide", "CPEG 471 and 671  |  TA ONLY")
    doc.add_paragraph("CPEG 471 and 671  •  Teaching assistants only", "Caption")
    doc.add_paragraph("Target Host A Solutions and Grading Guide", "Title")
    para(doc, "Use this guide to grade six independent 100-point labs. Keep the guide, helper scripts and raw proof responses in staff channels. The instructor sets deadlines and course weighting.")
    for title, detail in TA_INTRO[1:]:
        doc.add_heading(title, 2)
        para(doc, detail)
    new_page(doc, "Preflight and common grading")
    for title, detail in TA_PREFLIGHT:
        if title == "code":
            commands(doc, [detail])
        else:
            para(doc, detail, title)
    doc.add_heading("Scoring for every assignment", 2)
    grid(doc, ("Criterion", "Points", "Point breakdown"), score_rows(True), (2.0, .65, 4.19), (1,))
    for lab in LABS:
        new_page(doc, f'{lab["id"]} {lab["title"]}')
        para(doc, f'{lab["target"]}   |   {lab["ports"]}   |   {lab["cve"]}')
        doc.add_heading("Reference solution", 2)
        numbered(doc, lab["solution"])
        commands(doc, lab["commands"])
        para(doc, lab["expected"], "Expected evidence")
        doc.add_heading("Controlled proof scoring", 2)
        grid(doc, ("Evidence", "Points"), lab["proof_rubric"], (6.07, .77), (1,))
        new_page(doc, f'{lab["id"]} answers and retest')
        numbered(doc, lab["answers"])
        doc.add_heading("Remediation", 2)
        para(doc, lab["fix"])
        doc.add_heading("Retest", 2)
        para(doc, lab["retest"])
        doc.add_heading("Troubleshooting", 2)
        para(doc, lab["troubleshoot"])
        references(doc, lab)
    path = PACKAGE / "ta" / "TA Only Target Host A Solutions and Grading Guide.docx"
    doc.save(path)
    return path


def main():
    assert sum(points for _, points, _ in COMMON_RUBRIC) == 100
    for lab in LABS:
        assert sum(points for _, points in lab["proof_rubric"]) == 35
        assert len(lab["answers"]) == len(lab["questions"])
        student_handout(lab)
    guide = teaching_guide()
    with zipfile.ZipFile(PACKAGE / "ta" / "TA Only Target Host A Grading Package.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
        # A4 is self-verifying; legacy target-marker scripts must not be packaged.
        staff_scripts = (guide.parent / "scripts" / "reference_checks.py",)
        for path in (guide, *staff_scripts):
            bundle.write(path, path.relative_to(guide.parent))


if __name__ == "__main__":
    main()
