# Adding the screenshots to the internship report

Pavan: the report (`RVCE_MCA462N_Internship_Report_mdIT.docx`) is written, but the 13 screenshot boxes in Chapter 6 are still empty. Paste the prompt below into Claude Code (or another coding agent) from the root of the md.IT repository, or follow its steps by hand. Screenshots or video frames you already have from the hosted Azure run can be used directly: save them under the file names in the table.

## Prompt

```text
You are adding screenshots to the md.IT internship report in docs/internship-report/.
Read docs/internship-report/README.md and docs/internship-report/add_screenshots.py first.

Goal: one image per row of the table below, saved in docs/internship-report/assets/screens/ under
exactly that file name (.png preferred; .jpg is accepted), then inserted into the report with
add_screenshots.py. Do not edit the report text, and do not change anything outside
docs/internship-report/ except the progress log.

| Fig  | File name             | What it must show |
|------|-----------------------|-------------------|
| 6.1  | landing.png           | The landing page at http://localhost:8080 (top of the page) |
| 6.2  | projects.png          | /projects after "Try a sample project": the "Welcome to md.IT" project in the list |
| 6.3  | workspace_light.png   | The sample project open in split view, light theme: file tree, editor toolbar, editor, preview |
| 6.4  | workspace_dark.png    | The same workspace in dark theme with the Find panel open (Ctrl/Cmd+F in the editor) |
| 6.5  | preview_technical.png | Guides/Code and math in the preview: highlighted code, KaTeX math and the Mermaid diagram |
| 6.6  | settings_export.png   | The Settings tab of the side panel and the Export menu open |
| 6.7  | save_version.png      | Signed in (account name at the top right) with the Save version dialog open and a message typed |
| 6.8  | history.png           | The History tab with at least two versions, and one version open in the read-only viewer |
| 6.9  | conflict.png          | The "A newer version exists" dialog (Load latest, Save mine as a copy, Cancel) |
| 6.10 | download.png          | A second browser profile: the "In your account" section on /projects with Download |
| 6.11 | k8s_local.png         | Terminal: `kubectl -n mdit get pods,gateway,httproute` and `sh scripts/k8s_local.sh smoke` ending in "All checks passed" |
| 6.12 | aks_live.png          | https://mdit.centralindia.cloudapp.azure.com open in a browser with the padlock visible (from the hosted run) |
| 6.13 | github_actions.png    | The checks list of PR #9: https://github.com/pavannaik2004/md.IT/pull/9/checks |

How to produce them:
1. Start the app: `docker compose up --build -d --wait`, then open http://localhost:8080.
2. Sign in with the development login: http://localhost:8080/api/auth/login/dev?name=demo
   (Compose only; never on a cluster). Use the name "demo" so no real account appears.
3. Create the sample project from the landing page ("Try a sample project").
4. Versions (6.7, 6.8): save two versions of "Start here.md" with short messages, with an edit in between.
5. Conflict and download (6.9, 6.10): open a second browser profile (or a private window), sign in
   as the same dev user "demo", and on /projects use "In your account" > Download (screenshot 6.10).
   Then edit and save a version in the first browser, and in the second edit the same document and
   press Save version: the conflict dialog appears (screenshot 6.9).
6. Kubernetes (6.11): only if Docker Desktop's Kubernetes is enabled. Follow k8s/README.md
   (`sh scripts/k8s_local.sh up`), take the terminal screenshot, then `sh scripts/k8s_local.sh down`.
7. 6.12: use an existing screenshot or video frame from the hosted Azure run. Do not build Azure
   just for this: it bills the college's subscription (scripts/azure.sh up/down, P-119).
8. Browser screenshots: window about 1440x900, zoom 100%, light theme unless the row says dark.
   Capture the page area only (no taskbar, bookmarks bar or other tabs). Nothing private may be
   visible: no real e-mail addresses, tokens, OAuth secrets, .env contents or subscription IDs.

Insert and check:
9.  `pip install python-docx==1.2.0`, then from docs/internship-report/:
    `python add_screenshots.py --check` (lists present and missing files), then `python add_screenshots.py`.
    Boxes without a file stay empty; it can be run again later.
10. Open the .docx and look at Chapter 6: every image readable, the right image above each caption.
11. Stop what you started: `docker compose down` (and `sh scripts/k8s_local.sh down` if used).

Finish:
12. Add one line to the Log in context.md (format: `- YYYY-MM-DD - what was done`) naming which
    figures were added and which are still missing.
13. On a new branch `report-screenshots`, commit assets/screens/*, the updated .docx and context.md
    with a message like `docs(report): add Chapter 6 screenshots`, push it and open a pull request
    into main. Say in the PR that the contents and list-of-figures page numbers need the full
    rebuild on Sumanth's machine (README.md, "Rebuilding").
```

## Afterwards (Sumanth)

Pull the branch and run the full build from `README.md` ("Rebuilding"). `build_report.py` picks up the same files from `assets/screens/` and recalculates every page number.
