"""Put screenshots into the report's "Screenshot to be added" boxes.

Works on the finished .docx, so it needs no template and runs on any OS:
    pip install python-docx==1.2.0
    python add_screenshots.py            # fills RVCE_MCA462N_Internship_Report_mdIT.docx in place
    python add_screenshots.py --check    # only lists which screenshots are present or missing

Each box is matched by its figure number to a file in assets/screens/ (.png, .jpg or .jpeg).
Boxes whose file is missing stay as they are, so it can be run again as more screenshots arrive.
"""

import re
import sys
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.image.image import Image as DocxImage
from docx.oxml.ns import qn
from docx.shared import Cm

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "RVCE_MCA462N_Internship_Report_mdIT.docx"
SCREENS = ROOT / "assets" / "screens"
TEXT_WIDTH_CM, SCREEN_MAX_HEIGHT_CM = 16.4, 11.0  # same limits as build_report.py

FILES = {
    "6.1": "landing",
    "6.2": "projects",
    "6.3": "workspace_light",
    "6.4": "workspace_dark",
    "6.5": "preview_technical",
    "6.6": "settings_export",
    "6.7": "save_version",
    "6.8": "history",
    "6.9": "conflict",
    "6.10": "download",
    "6.11": "k8s_local",
    "6.12": "aks_live",
    "6.13": "github_actions",
}


def text_of(el):
    return "".join(t.text or "" for t in el.iter(qn("w:t")))


def find_image(stem):
    for ext in (".png", ".jpg", ".jpeg"):
        path = SCREENS / f"{stem}{ext}"
        if path.exists():
            return path
    return None


def main(check_only):
    doc = docx.Document(str(REPORT))
    filled, missing = [], []
    for tbl in list(doc.element.body.iterchildren(qn("w:tbl"))):
        if "Screenshot to be added" not in text_of(tbl):
            continue
        caption = tbl.getnext()
        m = re.match(r"Fig\. (\S+):", text_of(caption)) if caption is not None else None
        if not m or m.group(1) not in FILES:
            print(f"skipped a box with an unexpected caption: {text_of(caption)[:60]!r}")
            continue
        fig, stem = m.group(1), FILES[m.group(1)]
        image = find_image(stem)
        if image is None:
            missing.append(f"Fig. {fig}: assets/screens/{stem}.png")
            continue
        filled.append(f"Fig. {fig}: {image.name}")
        if check_only:
            continue
        p = doc.add_paragraph(style="ReportSmall")  # appended at the end, then moved into place
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        info = DocxImage.from_file(str(image))
        width = min(TEXT_WIDTH_CM, SCREEN_MAX_HEIGHT_CM * info.px_width / info.px_height)
        p.add_run().add_picture(str(image), width=Cm(width))
        tbl.addprevious(p._p)
        tbl.getparent().remove(tbl)
    if filled and not check_only:
        doc.save(str(REPORT))
    print(("present" if check_only else "inserted") + f" ({len(filled)}):", *filled, sep="\n  ")
    print(f"missing ({len(missing)}):", *missing, sep="\n  ")
    if filled and not check_only:
        print("\nPage numbers in the contents and lists may have moved: tell Sumanth to run the full build "
              "(README.md, 'Rebuilding'), or update them by hand in Word.")


if __name__ == "__main__":
    main("--check" in sys.argv)
