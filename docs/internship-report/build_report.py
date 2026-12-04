"""Build the md.IT internship report from the RVCE template (the friend's V4 report).

Usage: python -I build_report.py [pages.json]
Text wrapped in ⟦ ⟧ is written highlighted yellow: facts the students must confirm.
"""

import copy
import json
import re
import sys
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.image.image import Image as DocxImage
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parent
TEMPLATE = Path(r"C:\Users\Lenovo\Downloads\RVCE_MCA462N_Internship_Report_V4.docx")
OUT = ROOT / "RVCE_MCA462N_Internship_Report_mdIT.docx"
sys.path.insert(0, str(ROOT / "content"))
from chapters import BIBLIOGRAPHY, CHAPTERS, SHORT_TITLE, TITLE  # noqa: E402

PAGES = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")) if len(sys.argv) > 1 else {}

# Students. ⟦ ⟧ = to confirm (guides).
A_NAME, A_USN = "Sumanth Bhaskar Hegde", "1RV25MC103"
B_NAME, B_USN = "Pavan Mohan Naik", "1RV25MC066"
INT_GUIDE, INT_DESIG = "⟦Internal guide name⟧", "⟦Designation⟧"
TEXT_WIDTH_CM = 16.4
MAX_FIG_HEIGHT_CM = 17.5
SCREEN_MAX_HEIGHT_CM = 11.0

doc = docx.Document(str(TEMPLATE))
body = doc.element.body
EL = list(body.iterchildren())


def P(i):
    return Paragraph(EL[i], doc)


def T(i):
    return Table(EL[i], doc)


# ---------- run helpers ----------

def add_text(p, text, proto=None, bold=None, italic=None, size=None, font=None):
    """Append `text` to p; ⟦…⟧ parts are highlighted. Copies proto's run formatting."""
    for part in re.split(r"(⟦[^⟧]*⟧)", text):
        if not part:
            continue
        hl = part.startswith("⟦")
        r = p.add_run(part.strip("⟦⟧") if hl else part)
        if proto is not None and proto._r.rPr is not None:
            r._r.insert(0, copy.deepcopy(proto._r.rPr))
        if hl:
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        if bold is not None:
            r.bold = bold
        if italic is not None:
            r.italic = italic
        if size:
            r.font.size = Pt(size)
        if font:
            r.font.name = font
            r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), font)
    return p


def set_par(p, text, proto_index=0):
    runs = p.runs
    proto = copy.deepcopy(runs[min(proto_index, len(runs) - 1)]._r) if runs else None
    for r in runs:
        r._r.getparent().remove(r._r)
    proto_run = docx.text.run.Run(proto, p) if proto is not None else None
    add_text(p, text, proto_run)


def highlight_runs(p, indexes):
    for i in indexes:
        p.runs[i].font.highlight_color = WD_COLOR_INDEX.YELLOW


def cell_par(table, r, c, pi=0):
    return table.rows[r].cells[c].paragraphs[pi]


# ---------- take the schedule image before the chapters are removed ----------

def save_schedule_image():
    for i, el in enumerate(EL):
        text = "".join(t.text or "" for t in el.iter(qn("w:t")))
        if text.startswith("Fig. A.1"):
            for j in range(i - 1, i - 4, -1):
                blips = list(EL[j].iter(qn("a:blip")))
                if blips:
                    part = doc.part.related_parts[blips[0].get(qn("r:embed"))]
                    ext = Path(str(part.partname)).suffix
                    out = ROOT / "assets" / f"schedule{ext}"
                    out.write_bytes(part.blob)
                    return out
    return None


SCHEDULE = save_schedule_image()

# ---------- front matter, edited in place ----------

set_par(P(10), TITLE)                                                     # cover title
set_par(P(15), f"{A_NAME.upper()} ({A_USN})\n{B_NAME.upper()} ({B_USN})")  # cover names
g = T(19)                                                                 # guides
set_par(cell_par(g, 0, 0, 1), f"{INT_GUIDE}\n{INT_DESIG}")
highlight_runs(cell_par(g, 0, 1, 1), [1, 4])                              # external guide: confirm

set_par(P(35),
        f"Certified that the Internship work titled “{TITLE}” carried out by {A_NAME} (USN: {A_USN}) and "
        f"{B_NAME} (USN: {B_USN}), bonafide students, is submitted in partial fulfilment for the award of Master "
        "of Computer Applications, RV College of Engineering®, Bengaluru, affiliated to Visvesvaraya Technological "
        "University, Belagavi, during the year 2026-27. It is certified that all corrections/suggestions indicated "
        "for internal assessment have been incorporated in the report deposited in the departmental library. The "
        "Internship report has been approved as it satisfies the academic requirement in respect of internship "
        "work prescribed for the said degree.")
sig = T(39)
set_par(cell_par(sig, 0, 0), INT_GUIDE)
set_par(cell_par(sig, 1, 0), INT_DESIG)

for r in T(50).rows[0].cells[0].paragraphs[0].runs:                       # CoE certificate box
    r.font.highlight_color = WD_COLOR_INDEX.YELLOW

set_par(P(53),
        f"We, {A_NAME} (USN: {A_USN}) and {B_NAME} (USN: {B_USN}), students of the Third Semester MCA, declare "
        f"that the Internship (Practice) titled “{TITLE}” was carried out and completed by us as a group project "
        "during the Internship on Cloud Technologies at the Women in Cloud Center of Excellence in India, "
        "Department of Information Science and Engineering, RV College of Engineering®, Bengaluru.")
set_par(P(54),
        "We further declare that this report describes our own work, that it has not been submitted for any other "
        "degree or diploma, and that the documentation, libraries and tools we used are acknowledged in it.")
decl = T(57)
set_par(cell_par(decl, 0, 1), f"\n____________________________\nSignature of the Student\nStudent Name: {A_NAME}\nUSN: {A_USN}")
set_par(cell_par(decl, 1, 1), f"\n____________________________\nSignature of the Student\nStudent Name: {B_NAME}\nUSN: {B_USN}")

ACK = [
    "We thank RV College of Engineering® for giving us the opportunity to carry out this internship, and the "
    "Women in Cloud Center of Excellence in India and the Department of Information Science and Engineering for "
    "the training, guidance and the Azure subscription on which md.IT was deployed.",
    f"We are grateful to Dr. Jasmine K S, Associate Professor and Director, Department of MCA, for her support "
    f"throughout the programme. We sincerely thank our internal guide, {INT_GUIDE}, {INT_DESIG}, Department of "
    "MCA, and our external guide, ⟦B. K. Srinivas, Assistant Professor, WiC CoE, Department of ISE⟧, for their "
    "direction and feedback during the project.",
    "We thank Dr. Mamatha G S, Prof. Srinivas B K, Mr. Swaraj Patil, Dr. I M Umesh, Prof. Rashmi R and Dr. "
    "Shivananda Poojar, whose sessions on application development, GitHub, Docker, containerisation, Jenkins, "
    "Azure Container Registry, Kubernetes and industry use cases gave us the foundation on which this project "
    "was built.",
    "Finally, we thank the faculty of the Department of MCA, our classmates and our families for their "
    "encouragement. Building md.IT from an empty repository to a deployment on Azure Kubernetes Service has "
    "taught us more than any single course could.",
]
for i, text in zip(range(60, 64), ACK):
    set_par(P(i), text)
set_par(P(64), f"\n{A_NAME.upper()} ({A_USN})\n{B_NAME.upper()} ({B_USN})\nDepartment of MCA\nRV College of Engineering®\nBengaluru – 560059")

ABSTRACT = [
    "Students, developers and researchers increasingly write technical documents that combine prose, source "
    "code, mathematics and diagrams. Online editors usually require an account and keep documents on their own "
    "servers, while plain Git repositories give reliable history only to users comfortable with its tools. md.IT "
    "is a local-first technical writing workspace that removes this trade-off: writing starts instantly in the "
    "browser without an account, works offline, and keeps the working copy on the user's own device.",
    "The frontend is a React and TypeScript application with a CodeMirror editor, a sanitised live preview with "
    "code highlighting, KaTeX mathematics and Mermaid diagrams, and an IndexedDB store. Optional sign-in with "
    "GitHub or Google, through OAuth 2.0 with PKCE, enables explicit, Git-like version history served by a "
    "FastAPI service with MySQL and content-addressed Azure Blob Storage. Optimistic concurrency detects saves "
    "from two devices and lets the writer resolve them without losing text.",
    "Every component runs in a container. The same images run under Docker Compose, on a local Kubernetes "
    "cluster with Envoy Gateway, and on Azure Kubernetes Service with HTTPS from Let's Encrypt. Terraform creates "
    "the Azure registry, cluster, managed MySQL server and storage; GitHub Actions tests every change and deploys "
    "merged work through Azure Container Registry. The project passed 650 frontend and 311 backend automated "
    "tests and all 12 smoke checks of the live Azure deployment.",
]
for i, text in zip(range(67, 70), ABSTRACT):
    set_par(P(i), text)
set_par(P(70), "Keywords: local-first software, Markdown, version history, React, FastAPI, Docker, Kubernetes, "
               "Azure Kubernetes Service, Terraform, CI/CD.")

for s in doc.sections:                                                    # running header
    for hp in s.header.paragraphs:
        for r in hp.runs:
            if "YouTube Content Intelligence" in r.text:
                r.text = r.text.replace("YouTube Content Intelligence", SHORT_TITLE)

# ---------- remove the template's chapters ----------

CH1_INDEX = next(i for i, el in enumerate(EL) if "CHAPTER 1" in "".join(t.text or "" for t in el.iter(qn("w:t"))))
for el in EL[CH1_INDEX:]:
    if el.tag != qn("w:sectPr"):
        body.remove(el)

# ---------- body builders ----------

toc, figures, tables = [], [], []
state = {"ch": None, "fig": 0, "tbl": 0}


def para(style, text="", **kw):
    p = doc.add_paragraph(style=style)
    if text:
        add_text(p, text, **kw)
    return p


def number(kind):
    state[kind] += 1
    prefix = "A" if state["ch"] is None else str(state["ch"])
    return f"{prefix}.{state[kind]}"


def chapter(n, title):
    state.update(ch=n, fig=0, tbl=0)
    p = doc.add_paragraph(style="ReportTitle")
    if n != 1:
        p.paragraph_format.page_break_before = True
    if n is None:
        add_text(p, title)
        toc.append((0, "Appendix", title))
    else:
        add_text(p, f"CHAPTER {n}")
        p.runs[-1].add_break()
        add_text(p, title)
        toc.append((0, f"Chapter {n}: {title.title().replace('Requirement ', 'Requirement ')}", f"CHAPTER {n}"))


def heading(text):
    p = para("ReportHeading", text)
    p.paragraph_format.keep_with_next = True
    level = 1 if state["ch"] is None else text.split(" ")[0].count(".")
    toc.append((min(level, 2), text, text))


def sub(text):
    p = para("ReportSub", text)
    p.paragraph_format.keep_with_next = True


def bullets(items):
    for item in items:
        p = para("ReportBody", "•\u00a0\u00a0" + item)
        p.paragraph_format.left_indent = Cm(0.7)
        p.paragraph_format.first_line_indent = Cm(-0.45)


def shade(el_pr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    el_pr.append(shd)


def code(text):
    p = doc.add_paragraph(style="ReportCode")
    pf = p.paragraph_format
    pf.left_indent = Cm(0.25)
    pf.space_before, pf.space_after = Pt(2), Pt(8)
    pf.line_spacing = 1.0
    pf.keep_together = True
    shade(p._p.get_or_add_pPr(), "F2F2F2")
    add_text(p, text, size=9, font="Consolas")


def caption(text):
    p = para("ReportCaption", text)
    return p


def set_cell(cell, text, bold=False, size=11):
    cell.paragraphs[0].style = doc.styles["ReportSmall"]
    cell.paragraphs[0].paragraph_format.space_after = Pt(0)
    add_text(cell.paragraphs[0], text, bold=bold, size=size)


def grid(t):
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{edge}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), "6")
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), "000000")
        borders.append(b)
    tblPr.append(borders)
    mar = OxmlElement("w:tblCellMar")
    for edge, w in (("left", "80"), ("right", "80")):
        m = OxmlElement(f"w:{edge}")
        m.set(qn("w:w"), w)
        m.set(qn("w:type"), "dxa")
        mar.append(m)
    tblPr.append(mar)


def table(cap, headers, rows, widths):
    no = number("tbl")
    tables.append((no, cap))
    c = caption(f"Table {no}: {cap}")
    c.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    grid(t)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for ci, h in enumerate(headers):
        cell = t.rows[0].cells[ci]
        set_cell(cell, h, bold=True)
        shade(cell._tc.get_or_add_tcPr(), "D9D9D9")
    trPr = t.rows[0]._tr.get_or_add_trPr()
    hdr = OxmlElement("w:tblHeader")
    hdr.set(qn("w:val"), "true")
    trPr.append(hdr)
    for tr in t.rows:
        cant = OxmlElement("w:cantSplit")
        tr._tr.get_or_add_trPr().append(cant)
    for ri, row in enumerate(rows, start=1):
        for ci, val in enumerate(row):
            set_cell(t.rows[ri].cells[ci], val)
    for row in t.rows:
        for ci, w in enumerate(widths):
            row.cells[ci].width = Cm(w)
    para("ReportSmall").paragraph_format.space_after = Pt(4)


def figure(path, cap, hint, max_w=TEXT_WIDTH_CM, max_h=MAX_FIG_HEIGHT_CM):
    no = number("fig")
    figures.append((no, cap))
    img = None
    if path:
        base = ROOT / path
        candidates = [base] + [base.with_suffix(e) for e in (".png", ".jpg", ".jpeg")]
        img = next((c for c in candidates if c.exists()), None)
    if img:
        p = para("ReportSmall")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        info = DocxImage.from_file(str(img))
        ratio = info.px_height / info.px_width
        if hint:  # a screenshot: same size limit as add_screenshots.py
            max_h = min(max_h, SCREEN_MAX_HEIGHT_CM)
        width = min(max_w, max_h / ratio)
        p.add_run().add_picture(str(img), width=Cm(width))
    else:
        t = doc.add_table(rows=1, cols=1)
        grid(t)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        row = t.rows[0]
        row.height = Cm(6.5)
        cell = row.cells[0]
        cell.width = Cm(TEXT_WIDTH_CM)
        cell.vertical_alignment = 1  # center
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_text(cell.paragraphs[0], f"⟦Screenshot to be added: {hint or cap}⟧", italic=True, size=11)
    caption(f"Fig. {no}: {cap}")


BUILD = {"h": heading, "s": sub, "p": lambda t: para("ReportBody", t), "b": bullets, "code": code,
         "tbl": table, "fig": figure, "ch": chapter}

for blocks in CHAPTERS:
    for block in blocks:
        kind, *args = block
        BUILD[kind](*args)

bib = para("ReportTitle", "BIBLIOGRAPHY")
bib.paragraph_format.page_break_before = True
toc.append((0, "Bibliography", "BIBLIOGRAPHY"))
for i, ref in enumerate(BIBLIOGRAPHY, start=1):
    para("ReportSmall", f"[{i}] {ref}").paragraph_format.space_after = Pt(5)

# ---------- table of contents, list of figures, list of tables ----------

toc_chapter_proto, toc_sub_proto = copy.deepcopy(EL[79]), copy.deepcopy(EL[80])
anchor = EL[78]
for el in EL[79:111]:
    el.getparent().remove(el)
for level, label, key in reversed(toc):
    el = copy.deepcopy(toc_chapter_proto if level == 0 else toc_sub_proto)
    p = Paragraph(el, doc)
    proto = copy.deepcopy(p.runs[0]._r)
    for r in p.runs:
        r._r.getparent().remove(r._r)
    indent = "   " * level
    add_text(p, f"{indent}{label}\t{PAGES.get(key, '')}", docx.text.run.Run(proto, p))
    anchor.addnext(el)


def fill_list(table_index, items, prefix):
    t = T(table_index)
    proto = copy.deepcopy(t.rows[1]._tr)
    for row in list(t.rows)[1:]:
        t._tbl.remove(row._tr)
    for no, cap in items:
        tr = copy.deepcopy(proto)
        t._tbl.append(tr)
        row = t.rows[-1]
        for cell, val in zip(row.cells, (no, cap, str(PAGES.get(f"{prefix} {no}", "")))):
            set_par(cell.paragraphs[0], val)


fill_list(113, figures, "Fig.")
fill_list(116, tables, "Table")

doc.save(str(OUT))
print(f"saved {OUT.name}: {len(figures)} figures, {len(tables)} tables, {len(toc)} TOC entries; "
      f"schedule image: {SCHEDULE.name if SCHEDULE else 'not found'}; pages known: {len(PAGES)}")

