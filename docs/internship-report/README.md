# md.IT internship report (RVCE MCA462N)

The academic internship report for md.IT: Sumanth B Hegde and Pavan Naik, Internship on Cloud Technologies, Women in Cloud Center of Excellence in India, RV College of Engineering, December 2026.

- **Report:** `RVCE_MCA462N_Internship_Report_mdIT.docx` (to edit and submit) and `.pdf` (to read). 42 pages: front matter, 9 chapters, appendix and bibliography.
- **Still to do:** see the next section; the parts to fill in are highlighted yellow in the .docx.

## Still to do before submitting

1. **Screenshots:** the 13 boxes in Chapter 6 (Fig. 6.1 to 6.13). See [SCREENSHOTS_PROMPT.md](SCREENSHOTS_PROMPT.md).
2. **USNs:** Sumanth's (1RV25MC103 is used, to confirm) and Pavan's. They appear on the cover, certificate, declaration and acknowledgement.
3. **Guides:** the internal guide's name and designation; confirm the external guide (B. K. Srinivas is used).
4. **CoE certificate:** a scan of the WiC CoE completion certificate, on the page after the department certificate.
5. **Programme:** confirm that both members attended the 10 to 21 August 2026 programme (Table 1.1 and Appendix A).

## Files

| Path | What it is |
|---|---|
| `content/chapters.py` | All chapter text, tables, figure captions and the bibliography. Edit text here, not in Word |
| `build_report.py` | Builds the .docx: front matter from the RVCE template, then the chapters from `content/` |
| `add_screenshots.py` | Drops screenshots from `assets/screens/` into the finished .docx; needs no template, runs anywhere |
| `render_diagrams.py` | Renders `assets/diagrams/*.mmd` (Mermaid) to PNG with headless Edge |
| `word_pages.ps1` | Uses Word to read the page number of every heading and caption (`pages.json`) and export the PDF |
| `assets/diagrams/` | Mermaid sources and rendered PNGs for Figures 4.1 to 5.5 |
| `assets/screens/` | Screenshots for Figures 6.1 to 6.13 (file names in `SCREENSHOTS_PROMPT.md`) |
| `assets/schedule.jpeg` | The official WiC CoE programme schedule (Appendix A) |

## Rebuilding

The full build needs Windows with Microsoft Word, Python with `python-docx==1.2.0`, and the RVCE report template. The template is a classmate's report, used only for its page setup, styles and front matter; it is not in the repository. Set its path in `TEMPLATE` at the top of `build_report.py`. Run it twice so the contents and lists get the right page numbers:

```powershell
cd docs\internship-report
python -I build_report.py
.\word_pages.ps1 -Docx "$PWD\RVCE_MCA462N_Internship_Report_mdIT.docx" -Json "$PWD\pages.json" -Pdf "$PWD\RVCE_MCA462N_Internship_Report_mdIT.pdf"
python -I build_report.py pages.json
.\word_pages.ps1 -Docx "$PWD\RVCE_MCA462N_Internship_Report_mdIT.docx" -Json "$PWD\pages.json" -Pdf "$PWD\RVCE_MCA462N_Internship_Report_mdIT.pdf"
```

A rebuild replaces the .docx, so changes made by hand in Word are lost. Put text changes in `content/chapters.py` and the names, USNs and guides in the constants at the top of `build_report.py`. `⟦…⟧` around text prints it highlighted yellow.

## Writing rules

- Facts come from the repository: the PRD, `docs/superpowers/` specs and plans, `decisions.md` (P-NNN) and `context.md` (dated log). Nothing is estimated or invented; tests that were not run are reported as "Not yet run".
- "We" voice, plain sentences, no em-dashes.
- Nothing from the classmate's report is reused except the template's layout and the certificate wording, which is the college's standard text.
