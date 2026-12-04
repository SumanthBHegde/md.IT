"""Chapter content for the md.IT internship report.

Every fact comes from the md.IT repository: the PRD, docs/superpowers specs and plans,
decisions.md (P-NNN ids) and context.md (dated log). Block types:
  ("ch", n, title)            chapter title on a new page
  ("h", text)                 numbered heading (ReportHeading)
  ("s", text)                 sub-heading (ReportSub)
  ("p", text)                 body paragraph
  ("b", [items])              bullet list
  ("code", text)              code block
  ("tbl", caption, headers, rows, widths_cm)
  ("fig", image_or_None, caption, placeholder_hint)
"""

TITLE = "md.IT: A Local-First Technical Writing Workspace with Cloud Version History on Azure Kubernetes Service"
SHORT_TITLE = "md.IT: Technical Writing Workspace on AKS"

D = "assets/diagrams/"
S = "assets/screens/"

CH1 = [
    ("ch", 1, "INTRODUCTION"),
    ("h", "1.1 Project Description"),
    ("p", "md.IT is a web-based workspace for writing technical documents in Markdown. A writer opens the site, "
          "creates a project, arranges documents and images in folders and writes with a live preview beside the "
          "editor. The preview renders highlighted source code, mathematical notation written in LaTeX and diagrams "
          "written in Mermaid, so a single document can mix prose, code, formulas and architecture drawings. The "
          "application needs no account: all work is stored in the browser's own database and remains available "
          "offline and across visits."),
    ("p", "Signing in is optional and adds one capability: cloud version history. A signed-in writer can save an "
          "explicit version of a document with a short message, much like a commit in Git, view and restore older "
          "versions, and open the same project on another device. Versions are kept on a small FastAPI service "
          "backed by MySQL and Azure Blob Storage. If two devices save on top of the same version, the server "
          "rejects the second save and the writer chooses between loading the latest version and saving their text "
          "as a copy, so no work is silently overwritten."),
    ("p", "The project was designed to practise the cloud engineering topics of the internship on a real product. "
          "Every part runs in its own container. The same images run under Docker Compose on a laptop, on a local "
          "Kubernetes cluster and on Azure Kubernetes Service (AKS). Terraform creates the Azure resources, "
          "Kustomize describes the Kubernetes objects, and GitHub Actions checks every change and deploys merged "
          "work to the cluster."),
    ("p", "Work was planned in phases, each built on its own branch, reviewed and merged through a pull request. "
          "Every technical choice, together with the reason for it and the alternatives considered, was recorded in "
          "a decision log (121 entries, referred to in this report as P-001 to P-121), and every piece of work was "
          "recorded in a dated progress log. Table 1.2 lists the phases."),
    ("s", "Internship context"),
    ("p", "The project was carried out as part of the Internship on Cloud Technologies conducted by the Women in "
          "Cloud Center of Excellence in India at RV College of Engineering. The programme introduced application "
          "development, version control, Docker, containerisation, CI/CD, Azure Container Registry and Kubernetes. "
          "md.IT applies each of these topics, and extends them with infrastructure as code and a production-style "
          "deployment with HTTPS on AKS."),

    ("h", "1.1.1 Profile of the Internship Organization"),
    ("s", "RV College of Engineering, Bengaluru"),
    ("p", "RV College of Engineering (RVCE) was founded in 1963 by the Rashtreeya Sikshana Samithi Trust and is an "
          "autonomous institution affiliated to Visvesvaraya Technological University, Belagavi. Its campus on "
          "Mysuru Road, Bengaluru hosts undergraduate, postgraduate and doctoral programmes in engineering, "
          "architecture and computer applications. The Department of MCA offers the two-year Master of Computer "
          "Applications programme, which includes an academic internship in the third semester."),
    ("s", "Women in Cloud Center of Excellence in India"),
    ("p", "The Women in Cloud Center of Excellence (WiC CoE) operates at RVCE with the Department of Information "
          "Science and Engineering. It was set up to build practical skills in cloud computing through training, "
          "internships, digital skilling activities and student projects, and gives students hands-on access to "
          "cloud platforms and to faculty and industry practitioners who use them."),
    ("s", "Relevance to this project"),
    ("p", "The centre's August 2026 programme moved from building and versioning a web application to packaging it "
          "in containers, publishing images to a registry and running them on Kubernetes. md.IT follows the same "
          "path at a larger scale: it is a multi-container application with a database and object storage, deployed "
          "through a registry to a managed Kubernetes service on Azure, on a subscription made available to "
          "internship participants."),

    ("h", "1.1.2 Internship Programme Schedule"),
    ("p", "The programme consisted of ten sessions of two hours each, held from 2:30 PM to 4:30 PM between 10 and "
          "21 August 2026. Table 1.1 lists the sessions as published by the centre; the original schedule is "
          "reproduced in Appendix A."),
    ("tbl", "Internship session schedule", ["Date", "Session / topic", "Resource person(s)"], [
        ["10-08-2026, Monday", "Introduction to WiC CoE; application development", "Dr. Mamatha G S"],
        ["11-08-2026, Tuesday", "Web application using Python-Flask and pushing to GitHub (hands-on)", "Dr. Mamatha G S"],
        ["12-08-2026, Wednesday", "Docker essentials", "Prof. Srinivas B K"],
        ["13-08-2026, Thursday", "Containerization (hands-on)", "Dr. Mamatha G S"],
        ["14-08-2026, Friday", "Cloud-based solution using Jenkins and GitHub", "Mr. Swaraj Patil"],
        ["17-08-2026, Monday", "Paper writing skills", "Dr. Mamatha G S; Dr. I M Umesh"],
        ["18-08-2026, Tuesday", "Azure Container Registry (ACR)", "Dr. Mamatha G S"],
        ["19-08-2026, Wednesday", "Kubernetes tool for CI/CD pipelines", "Prof. Rashmi R"],
        ["20-08-2026, Thursday", "Cloud computing from industry perspective: use cases", "Dr. Shivananda Poojar"],
        ["21-08-2026, Friday", "Project selection and review instructions", "Dr. Mamatha G S; Prof. Rashmi R; Prof. Srinivas B K"],
    ], [3.6, 8.2, 4.7]),
    ("p", "After the sessions, the project was built between 26 September and 13 November 2026 in the phases "
          "shown in Table 1.2. Each phase ended with a code review of the whole branch and a merged pull request."),
    ("tbl", "Project phases and completion", ["Phase", "Scope", "Completed"], [
        ["1. Local editor", "Projects, folders, documents, CodeMirror editor, live preview, autosave in IndexedDB, container image, CI", "26-09-2026 (PR #1)"],
        ["2. Technical rendering", "Code highlighting, KaTeX math, Mermaid diagrams, images with size and alignment, outline, search, statistics", "02-10-2026 (PR #2)"],
        ["3. Customization and export", "Rendering settings; Markdown, HTML and PDF export; project export and import as .zip", "02-10-2026 (PR #3)"],
        ["4. Backend foundation", "FastAPI service, MySQL with Alembic migrations, Azurite, Docker Compose, backend CI", "08-10-2026 (PR #4)"],
        ["5. Login and versions", "OAuth sign-in, version API, blob storage; versions, history, conflicts and new-device download in the browser", "26-10-2026 (PR #5, #6)"],
        ["UI work", "Editor toolbar, find and replace, workspace clean-up, landing page and sample project", "13-11-2026 (PR #7)"],
        ["6. Kubernetes locally", "Kustomize manifests, Envoy Gateway, migration Job, limits, local cluster scripts", "13-11-2026 (PR #8)"],
        ["7. Azure", "Terraform for ACR, AKS, MySQL and Storage; HTTPS; deploy and infra workflows", "13-11-2026 (PR #9)"],
    ], [3.6, 9.4, 3.5]),

    ("h", "1.1.3 Objectives of the Project"),
    ("b", [
        "Build a Markdown workspace that works fully in the browser, offline and without an account, with a project, folder and document hierarchy and image assets.",
        "Render technical content in the preview: highlighted code, KaTeX mathematics and Mermaid diagrams, safely sanitised.",
        "Offer optional sign-in with GitHub or Google that adds explicit, linear version history across devices without storing passwords.",
        "Detect concurrent saves from two devices and let the writer resolve them without losing text.",
        "Package every component as a container and run the same images under Docker Compose, a local Kubernetes cluster and AKS.",
        "Create all Azure resources with Terraform and deploy the application with an automated GitHub Actions pipeline.",
        "Keep cloud cost under control on a shared subscription by building the deployment only when it is needed and removing it afterwards.",
    ]),
    ("h", "1.1.4 Scope of the Project"),
    ("p", "The scope covers the local workspace (editing, preview, organisation, images, rendering settings, export "
          "and import), the optional account features (sign-in, saving, listing, viewing, restoring and deleting "
          "versions, conflict handling and downloading a project on a new device) and the infrastructure to run "
          "them locally and on Azure with HTTPS, rate limits and automated deployment."),
    ("p", "Some features are deliberately outside the scope. Live working documents are never stored on the "
          "server; only versions the writer saves explicitly leave the device. There is no real-time "
          "collaboration, no branching or merging of versions, no server-side rendering and no username and "
          "password system of our own. Comparing two versions side by side, autoscaling and Azure Key Vault are "
          "planned as the next phase (Chapter 9)."),
    ("h", "1.1.5 Learning Outcomes"),
    ("p", "Each topic of the programme maps to a concrete part of md.IT:"),
    ("b", [
        "Application development and GitHub: a React and TypeScript single-page application and a Python FastAPI service, developed on feature branches and merged through pull requests.",
        "Docker essentials and containerisation: multi-stage Dockerfiles for the frontend (Node build, nginx runtime) and the backend (Python, non-root user), and a Compose stack with MySQL, Azurite, migrations and a gateway.",
        "Jenkins and GitHub CI: the same continuous-integration ideas applied with GitHub Actions, which lint, type-check, test and build every pull request.",
        "Azure Container Registry: images are pushed to ACR, tagged with the commit SHA, and pulled by AKS with an image pull secret.",
        "Kubernetes for CI/CD: Deployments, a migration Job, Gateway API routing and a deploy workflow that rolls the cluster forward on every merge to main.",
        "Industry use cases: running on a shared, billed cloud subscription taught us to design for least privilege and cost control.",
    ]),
]

CH2 = [
    ("ch", 2, "LITERATURE REVIEW"),
    ("h", "2.1 Literature Survey"),
    ("s", "2.1.1 Local-first software"),
    ("p", "Kleppmann et al. describe local-first software as applications in which the primary copy of the data "
          "lives on the user's device, so the software is fast, works offline and keeps working if the vendor's "
          "server disappears, while the cloud is used for synchronisation and backup [1]. md.IT follows this model: "
          "the browser's IndexedDB holds the working copy and the server holds only versions the user chooses to "
          "save. Dexie.js provides a typed, transactional layer over IndexedDB with live queries that update the "
          "interface when data changes [4]."),
    ("s", "2.1.2 Safe rendering of Markdown"),
    ("p", "Markdown is converted to HTML in the browser with markdown-it, a CommonMark-compliant parser with a "
          "plugin system [5]. Because a document can contain raw HTML, the output is sanitised with DOMPurify "
          "before it is shown, which removes scripts, event handlers and inline styles. KaTeX renders LaTeX "
          "mathematics without a server [6] and Mermaid turns text descriptions into flowcharts, sequence and "
          "entity-relationship diagrams [6]. Both run on demand, so an invalid formula or diagram produces a local "
          "error message instead of breaking the preview."),
    ("s", "2.1.3 Delegated sign-in and session security"),
    ("p", "OAuth 2.0 lets an application obtain a user's identity from a provider such as GitHub or Google without "
          "handling the user's password [8]. Proof Key for Code Exchange (PKCE) binds the authorisation code to the "
          "browser that started the sign-in, which prevents an intercepted code from being used elsewhere [8]. "
          "After sign-in, md.IT keeps a server-side session referenced by an httpOnly, Secure, SameSite cookie, "
          "and stores only a SHA-256 hash of the session token. Requests that change data must carry a custom "
          "header, a defence against cross-site request forgery recommended by OWASP [9]."),
    ("s", "2.1.4 Content-addressed storage and optimistic concurrency"),
    ("p", "Version control systems such as Git name every piece of content by a hash of its bytes, so identical "
          "content is stored once and can be verified on download. md.IT stores version text and images in Azure "
          "Blob Storage under their SHA-256 hash; the browser asks whether a hash exists before uploading it, which "
          "avoids uploading the same image twice. Concurrent saves are handled with optimistic concurrency: every "
          "save names the version it was based on, and the server accepts it only if that is still the latest "
          "version, answering HTTP 409 Conflict otherwise."),
    ("s", "2.1.5 Containers, Kubernetes and infrastructure as code"),
    ("p", "Containers package an application with its runtime so that the same image runs on a laptop and in the "
          "cloud [16]. Kubernetes schedules containers, restarts failed ones and rolls out new versions without "
          "downtime [10]. For routing external traffic, the Kubernetes project announced the retirement of the "
          "widely used ingress-nginx controller in November 2025 [19]; the Gateway API is its successor, and Envoy "
          "Gateway implements it with rate limiting and request buffering [11]. Terraform describes cloud resources "
          "as code, so a whole environment can be created, compared with its description and destroyed "
          "repeatably [13]."),

    ("h", "2.2 Existing and Proposed System"),
    ("s", "2.2.1 Existing System"),
    ("p", "Writers of technical notes commonly use one of three approaches. Browser editors such as StackEdit offer "
          "Markdown with a preview and store documents in the browser, but version history depends on connecting "
          "an external drive or repository [20]. Collaborative editors such as HackMD or Notion keep documents on "
          "their servers, so the writer needs an account before writing and works online. Plain Git repositories "
          "give precise history, but require tooling and command-line knowledge that many students and writers do "
          "not want for notes."),
    ("s", "2.2.2 Proposed System"),
    ("p", "md.IT combines the instant start of a browser editor with Git-like history that is optional. Writing "
          "never waits for the network; versions are explicit, linear and shared between devices only after "
          "sign-in. The system is also built as a cloud-native application, which is the focus of the internship."),
    ("tbl", "Existing and proposed system comparison", ["Aspect", "Existing tools", "md.IT"], [
        ["Start writing", "Account often required (HackMD, Notion)", "Instant, no account"],
        ["Where work lives", "Vendor servers, or browser only", "Browser first; server only for saved versions"],
        ["Offline use", "Limited or none for server-based editors", "Full editing, preview and export offline"],
        ["Version history", "Automatic snapshots, or Git with its tooling", "Explicit versions with messages, restore, linear history"],
        ["Two devices editing", "Real-time merge or last write wins", "Server detects the conflict; writer chooses load latest or save as copy"],
        ["Technical content", "Varies; often needs plugins", "Code highlighting, KaTeX and Mermaid built in"],
        ["Deployment", "Proprietary hosting", "Containers on Kubernetes (AKS) with Terraform and CI/CD"],
    ], [3.6, 6.2, 6.7]),

    ("h", "2.3 Tools and Technologies used"),
    ("tbl", "Tools and technologies", ["Tool / technology", "Role in the project"], [
        ["React 18, TypeScript 6, Vite 8", "Single-page application, strict typing and build tooling"],
        ["CodeMirror 6", "Editor with Markdown highlighting, undo history, shortcuts, find and replace"],
        ["markdown-it, DOMPurify, highlight.js", "Markdown to HTML, sanitising, code highlighting"],
        ["KaTeX, Mermaid", "Mathematics and diagrams rendered in the browser"],
        ["Dexie.js 4 (IndexedDB)", "Local storage of projects, folders, documents, images and settings"],
        ["openapi-typescript, openapi-fetch", "Typed API client generated from the backend's OpenAPI document"],
        ["Python, FastAPI, Uvicorn, Pydantic v2", "Version service: sign-in, projects, documents, versions, blobs"],
        ["SQLAlchemy 2.0, Alembic, MySQL 8.4", "Database access, schema migrations, relational storage"],
        ["Authlib", "OAuth 2.0 with PKCE for GitHub and Google"],
        ["Azure Blob Storage, Azurite", "Content-addressed version text and images; local emulator"],
        ["Docker, Docker Compose, nginx", "Container images, local multi-container stack, static file server"],
        ["Kubernetes, Kustomize", "Orchestration; shared base with local and AKS overlays"],
        ["Envoy Gateway, cert-manager", "Gateway API routing, rate limits, buffering; Let's Encrypt certificates"],
        ["Terraform, Azure CLI", "Infrastructure as code for ACR, AKS, MySQL Flexible Server and Storage"],
        ["GitHub, GitHub Actions", "Source control, pull requests, CI, infra checks and deployment"],
        ["Vitest, Testing Library, pytest", "Frontend and backend automated tests"],
    ], [5.6, 10.9]),
    ("p", "All tool versions were pinned. For the Azure tooling we chose the newest release that had been "
          "available for at least 14 days, and the Terraform and kubectl downloads are verified against their "
          "published SHA-256 checksums (P-121)."),

    ("h", "2.4 Hardware and Software Requirements"),
    ("tbl", "Hardware and software requirements", ["Category", "Requirement"], [
        ["Development machine", "64-bit computer with 16 GB RAM recommended; Docker Desktop's virtual machine had 8 GB"],
        ["Operating system", "Windows 11 (used), macOS or Linux with Docker; Git Bash for the POSIX scripts on Windows"],
        ["Development software", "Git, Docker Desktop with Compose v2, a code editor; Node 22 and Python tooling run inside containers"],
        ["Local Kubernetes", "Docker Desktop Kubernetes (kubeadm, v1.36) with Envoy Gateway v1.9.3"],
        ["Cloud compute", "AKS 1.36 (free tier) with one Standard_B2s node: 2 vCPU, 4 GiB RAM, 30 GB managed OS disk"],
        ["Cloud database", "Azure Database for MySQL Flexible Server 8.4, Burstable B1ms, 20 GB, TLS required"],
        ["Cloud storage and registry", "Storage account (Standard, LRS, TLS 1.2) and Azure Container Registry (Basic)"],
        ["Region and access", "Central India; Contributor role on the subscription, no role assignments needed"],
        ["Client", "A current browser with IndexedDB (Chrome, Edge, Firefox or Safari)"],
    ], [4.2, 12.3]),
]

CH3 = [
    ("ch", 3, "SOFTWARE REQUIREMENT SPECIFICATIONS"),
    ("h", "3.1 Introduction"),
    ("p", "This chapter specifies what md.IT must do and the qualities it must have. The requirements come from "
          "the product requirements document (PRD) written at the start of the project and were refined in a "
          "design specification for each phase."),
    ("h", "3.2 General Description"),
    ("p", "md.IT has two independent halves. The local workspace runs entirely in the browser and serves every "
          "user, signed in or not. The cloud version service is used only by signed-in users and stores the "
          "versions they save. The browser is the working copy and the server is like a Git remote that holds "
          "committed versions. Three kinds of user are expected: an anonymous writer who writes and exports, a "
          "returning local user who continues on the same browser, and a signed-in user who saves versions and "
          "works across devices."),
    ("h", "3.3 Functional Requirement"),
    ("tbl", "Functional requirements: local workspace", ["ID", "Requirement", "Expected behaviour"], [
        ["FR-01", "Projects and folders", "Create, rename, describe and delete projects; nest folders; deleting asks first and cascades"],
        ["FR-02", "Documents", "Create, rename, duplicate, move (drag and drop or menu) and delete documents"],
        ["FR-03", "Editing", "Markdown highlighting, undo and redo, formatting toolbar, find and replace; Ctrl/Cmd+S saves at once"],
        ["FR-04", "Autosave", "Text is saved locally one second after typing stops, and on switching documents or leaving"],
        ["FR-05", "Preview", "Split, editor-only and preview-only modes; preview sanitised and updated as the writer types"],
        ["FR-06", "Technical content", "Highlighted code with copy button; KaTeX inline and block math; Mermaid diagrams; errors shown inline"],
        ["FR-07", "Images", "Add by drop or picker (5 MB each); width and left, centre or right alignment"],
        ["FR-08", "Settings", "Font family, letter and line spacing, margin and padding; light and dark theme"],
        ["FR-09", "Export and import", "Markdown, HTML and PDF export; a whole project as .zip and back"],
    ], [1.6, 3.6, 11.3]),
    ("tbl", "Functional requirements: accounts and versions", ["ID", "Requirement", "Expected behaviour"], [
        ["FR-10", "Sign in", "GitHub or Google OAuth; no passwords stored; local work untouched by sign-in or sign-out"],
        ["FR-11", "Account", "Show the account, sign out, delete the account with all stored versions and images"],
        ["FR-12", "Save version", "Explicit action with an optional message; links the project to the cloud on its first version"],
        ["FR-13", "History", "List versions with number, message and time; open read-only; restore; delete"],
        ["FR-14", "Conflicts", "A save based on an old version is refused (409); offer Load latest or Save mine as a copy"],
        ["FR-15", "New device", "List cloud projects not in this browser and download their latest versions"],
        ["FR-16", "Images in versions", "Upload each image once, named by its SHA-256 hash, and skip ones already stored"],
    ], [1.6, 3.6, 11.3]),
    ("p", "If the server cannot be reached, the local workspace keeps working and the account features say so in "
          "plain words. A version is never saved automatically: autosave only writes to the browser."),
    ("h", "3.4 External Interfaces Requirements"),
    ("tbl", "External interfaces", ["Interface", "Description"], [
        ["User interface", "Responsive single-page application built from the md.IT design system (tokens, components, light and dark themes)"],
        ["Browser storage", "IndexedDB through Dexie; persistent storage is requested so the browser does not evict data"],
        ["REST API", "JSON over HTTPS under /api, described by an OpenAPI 3.1 document; typed client generated from it"],
        ["OAuth providers", "GitHub and Google authorisation endpoints with PKCE; callback at /api/auth/callback/{provider}"],
        ["Database", "MySQL 8.4 over the network, with verified TLS on Azure (DB_SSL)"],
        ["Object storage", "Azure Blob Storage (Azurite locally) through the azure-storage-blob SDK"],
        ["Container registry", "Azure Container Registry for images tagged with the commit SHA"],
    ], [3.8, 12.7]),
    ("s", "Communication requirements"),
    ("p", "The browser talks only to its own origin, so the frontend and the API share one address and no "
          "cross-origin requests are needed. The gateway sends paths under /api to the backend and everything else "
          "to the frontend. Only the sync and authentication modules of the frontend call the server; the editor "
          "and renderer never do."),
    ("h", "3.5 Non Functional Requirements"),
    ("tbl", "Non-functional requirements and how they are met", ["Requirement", "Design response"], [
        ["Responsiveness", "Typing never waits for the network; preview rendering is debounced; diagrams and math load on demand"],
        ["Availability of work", "Local-first storage; the app keeps working when the API or database is down"],
        ["Security of the page", "Content-Security-Policy without inline scripts, sanitised HTML, security headers on every response"],
        ["Security of the API", "Every route except health and sign-in needs a session; every query is scoped to the user; CSRF header on changes"],
        ["Abuse limits", "Requests buffered with a 6 MiB limit; sign-in limited to 30 and uploads to 300 requests per minute per client (P-113)"],
        ["Integrity", "Uploads verified against their SHA-256 hash; migrations run as a Job before new pods start"],
        ["Accessibility", "Keyboard access to the toolbar, tree resizer and dialogs; visible focus ring; reduced motion respected"],
        ["Maintainability", "Typed code on both sides, generated API types checked in CI, decision log for every choice"],
    ], [4.0, 12.5]),
    ("h", "3.6 Design Constraints"),
    ("b", [
        "The Azure subscription is shared with other teams and our account has the Contributor role only, so no role assignments can be created: AKS pulls from ACR with a registry credential, and GitHub never signs in to Azure (P-116).",
        "The subscription bills the college with no spending limit, so the cloud environment is built before a review and destroyed after it; only the Terraform state storage stays (P-119).",
        "One Standard_B2s node must hold the application, the gateway and cert-manager, so resource requests are kept small (P-111).",
        "The site uses a free Azure DNS name on the gateway's public IP with a Let's Encrypt certificate, so no domain is needed (P-117, P-120).",
        "The development login used for local testing must never be enabled in a cluster; CI fails if it appears in any manifest (P-058).",
    ]),
    ("h", "3.7 Other Requirements"),
    ("p", "Secrets such as the database password, the session secret and OAuth client secrets are kept out of the "
          "repository: locally in git-ignored files, in Kubernetes as a generated Secret, and in GitHub as "
          "environment secrets that require approval before use."),
]

CH4 = [
    ("ch", 4, "SYSTEM DESIGN"),
    ("h", "4.1 System Perspective / Architectural Design"),
    ("p", "Figure 4.1 shows the architecture. The browser holds the whole working copy: the React interface, the "
          "editor and renderer, and the IndexedDB store. When a signed-in user saves or loads a version, the sync "
          "module calls the API. In the cluster, Envoy Gateway receives all traffic, terminates TLS on Azure, "
          "applies limits and routes /api to the backend pods and everything else to the frontend pods. The "
          "backend keeps metadata in MySQL and bytes in Blob Storage, and talks to GitHub or Google only during "
          "sign-in. A migration Job brings the database schema up to date before new backend pods start."),
    ("fig", D + "fig4_1_architecture.png", "System architecture", None),
    ("p", "The same two application images run in every environment; only the surroundings change. Table 4.1 "
          "compares them."),
    ("tbl", "Deployment environments", ["Component", "Docker Compose", "Local Kubernetes", "Azure (AKS)"], [
        ["Entry point", "nginx gateway on :8080", "Envoy Gateway on http://localhost", "Envoy Gateway, HTTPS on mdit.centralindia.cloudapp.azure.com"],
        ["Database", "MySQL container", "MySQL StatefulSet", "MySQL Flexible Server with TLS"],
        ["Blob storage", "Azurite container", "Azurite Deployment", "Azure Storage account"],
        ["Images", "Built locally", "Built locally, tag local", "ACR, tagged with commit SHA"],
        ["Sign-in", "Development login on", "OAuth only", "OAuth only"],
    ], [3.0, 3.8, 4.2, 5.5]),
    ("h", "4.2 Context Diagram"),
    ("p", "The context diagram treats md.IT as a single process and shows who and what it exchanges data with."),
    ("fig", D + "fig4_2_context.png", "Context diagram", None),
    ("s", "Context flow description"),
    ("p", "The writer supplies documents, images, settings and commands, and receives the live preview, exports, "
          "versions and notices. The OAuth provider confirms the writer's identity during sign-in. Blob Storage "
          "holds the bytes of saved versions and MySQL holds users, projects, documents and version metadata. "
          "Developers change the system through pull requests, Terraform and the deployment scripts."),
]

CH5 = [
    ("ch", 5, "DETAILED DESIGN"),
    ("h", "5.1 System Design"),
    ("p", "The central workflow is saving a version (Figure 5.1). The editor first writes any pending autosave to "
          "IndexedDB so the saved text is exactly what is on screen. The first time a project is saved, the sync "
          "module creates the cloud project and document and stores their ids locally; this is called lazy "
          "linking (P-078). It then hashes the text and every image the document refers to, asks the server "
          "whether each hash is already stored for this user and uploads only the missing ones, four at a time. "
          "Finally it posts the version with the id of the version it was based on."),
    ("fig", D + "fig5_1_save_version.png", "Save version workflow with conflict detection", None),
    ("p", "The server locks the document row, compares the given parent with the latest version and refuses the "
          "save with 409 if they differ. The response carries the latest version, and the browser offers three "
          "choices: Load latest, Save mine as a copy (a new document next to the original, saved as its own first "
          "version) or Cancel (P-080). History therefore stays a single line and nothing is overwritten."),
    ("h", "5.2 Detailed Design"),
    ("s", "5.2.1 Frontend modules"),
    ("p", "The frontend is split into modules with one job each. Only store touches IndexedDB, and only sync and "
          "auth call the server: editor (CodeMirror setup and toolbar), renderer (Markdown, Mermaid, KaTeX, code "
          "blocks, sanitising), tree (file tree), settings, store (Dexie), sync (save, list, load, restore, "
          "download), auth (sign-in state), export (files and zip) and api (generated client)."),
    ("s", "5.2.2 Browser data model"),
    ("p", "IndexedDB holds the full working copy (Figure 5.2). A document records the cloud document it is linked "
          "to, the cloud version it is based on (headVersionId, which becomes the parent of the next save) and a "
          "dirty flag that shows whether it has changed since that version. Image bytes are kept in a separate "
          "store so that listing a project does not load them."),
    ("fig", D + "fig5_2_browser_model.png", "Browser data model (IndexedDB)", None),
    ("s", "5.2.3 Server data model"),
    ("p", "The server keeps only identities and metadata in MySQL (Figure 5.3); text and images are blobs named "
          "by their hash. Internal keys are auto-increment integers, while the API exposes random UUIDs. Deleting a "
          "user cascades to projects, documents and versions. Blobs are shared and deduplicated, so a separate "
          "user_blobs table records which user may read which blob and under which content type (P-061, P-074)."),
    ("fig", D + "fig5_3_server_model.png", "Server data model (MySQL)", None),
    ("tbl", "Server entities", ["Entity", "Purpose"], [
        ["users", "One row per provider account (github, google, or dev locally); unique (provider, provider_user_id)"],
        ["sessions", "Signed-in browsers; stores the SHA-256 of the cookie token and its expiry"],
        ["projects, documents", "Cloud identities of local projects and documents; a document keeps its path and next version number"],
        ["versions", "Number, message, parent version and content hash; unique (document_id, number)"],
        ["blobs", "Hash, size and type of each stored object; never deleted while referenced"],
        ["user_blobs", "Ownership of blobs per user, with the user's own content type"],
        ["version_images", "Images a version uses, by project-relative path and hash"],
    ], [3.8, 12.7]),
    ("s", "5.2.4 API design"),
    ("tbl", "REST API", ["Method and path", "Purpose"], [
        ["GET /api/health, /api/health/ready", "Liveness; readiness checks the database and blob storage"],
        ["GET /api/auth/providers", "Providers available for sign-in"],
        ["GET /api/auth/login/{provider}, /callback/{provider}", "Start and finish OAuth with PKCE; set the session cookie"],
        ["POST /api/auth/logout; GET, DELETE /api/me", "Sign out; current account; delete the account and its data"],
        ["GET, POST /api/projects; PATCH, DELETE /api/projects/{id}", "List, create, rename and delete cloud projects"],
        ["GET, POST /api/projects/{id}/documents; DELETE /api/documents/{id}", "List, create and delete cloud documents"],
        ["GET, POST /api/documents/{id}/versions", "List versions; save a version (409 if the parent is stale)"],
        ["GET, DELETE /api/versions/{id}", "Read or delete one version"],
        ["HEAD, PUT, GET /api/blobs/{hash}", "Check, upload (hash verified) and download content"],
    ], [7.6, 8.9]),
    ("p", "Every error uses one JSON shape with a code, a message and optional details, so the browser can show "
          "a plain-language notice. Changing requests without the X-MdIt-CSRF header are rejected with 403 before "
          "routing."),
    ("s", "5.2.5 Deployment design"),
    ("p", "Figure 5.4 shows the Azure deployment. Terraform creates one resource group with a container registry, "
          "an AKS cluster with one node, a MySQL Flexible Server whose firewall admits only the cluster's outbound "
          "address, and a storage account. Its state lives in a separate storage account that is kept between "
          "reviews. In the cluster, the mdit namespace holds two replicas each of the frontend and backend, the "
          "migration Job, the Gateway with an HTTPS listener and an HTTP to HTTPS redirect, the routes and the "
          "traffic policies. cert-manager obtains the certificate from Let's Encrypt."),
    ("fig", D + "fig5_4_deployment.png", "Azure deployment created by Terraform", None, 12.5),
    ("p", "Figure 5.5 shows the delivery pipeline. Every pull request runs the CI workflow; a merge to main starts "
          "the deploy workflow, which first checks whether a cluster exists. If it does not, the run ends green "
          "with a notice. If it does, the deployment waits for approval in the protected prod environment, then "
          "builds both images, pushes them to ACR tagged with the commit SHA and rolls the cluster forward. "
          "Rolling back means running the workflow by hand with an earlier commit."),
    ("fig", D + "fig5_5_cicd.png", "CI/CD pipeline", None, 16.4, 9.5),
]

CH6 = [
    ("ch", 6, "IMPLEMENTATION"),
    ("h", "6.1 Code Snippets / PDL"),
    ("p", "The excerpts below are taken from the repository and shortened where marked."),
    ("s", "6.1.1 Browser database schema (frontend/src/store/db.ts)"),
    ("code", """class MdItDatabase extends Dexie {
  constructor() {
    super('mdit', { cache: 'disabled' });         // P-104
    this.version(1).stores({
      projects: 'id, updatedAt',
      folders: 'id, projectId, [projectId+parentFolderId]',
      documents: 'id, projectId, [projectId+folderId]',
      images: 'id, projectId, [projectId+path]',
      settings: 'key',
    });
    // v2: images are tree items; their bytes move to imageData
    this.version(2)
      .stores({ images: 'id, projectId, [projectId+folderId]', imageData: 'id' })
      .upgrade((tx) => tx.table('images').clear());
  }
}"""),
    ("s", "6.1.2 Saving a version in the browser (frontend/src/sync/saveVersion.ts, shortened)"),
    ("code", """const contentHash = sha256Hex(content);
// HEAD /api/blobs/{hash}, then PUT only if it is missing
await ensureBlob(api, contentHash, content.buffer, 'text/markdown');
await pool(referenced, TRANSFERS, (image) =>
  ensureBlob(api, image.sha256, image.bytes, image.contentType));
try {
  version = await api.POST('/api/documents/{document_id}/versions', {
    body: { parent_version_id: parent, content_hash: contentHash,
            message, path, images },
  });
} catch (error) {
  if (error instanceof ApiError && error.status === 409)
    return { kind: 'conflict', latest: error.details?.latest ?? null };
  throw error;
}
await recordVersionSaved(doc.id,
  { cloudDocumentId, headVersionId: version.id, content: text });"""),
    ("s", "6.1.3 Conflict check on the server (backend/app/services/versions.py, shortened)"),
    ("code", """def save_version(db, user, document_id, body):
    document = get_document(db, user, document_id, for_update=True)  # row lock
    latest = latest_version(db, document, lock=True)
    if body.parent_version_id != (latest.public_id if latest else None):
        raise _conflict(latest)                                    # HTTP 409
    missing = {body.content_hash, *image_hashes} - owned_by(user)
    if missing:
        raise ApiError(422, "blob_missing", "Upload these blobs first.")
    version = Version(document_id=document.id,
                      parent_version_id=latest.id if latest else None,
                      number=document.next_number,
                      content_hash=body.content_hash, message=body.message)
    document.next_number += 1                     # numbers are never reused
    db.add(version); db.commit()"""),
    ("s", "6.1.4 Verified, race-free blob upload (backend/app/services/blobs.py)"),
    ("p", "A review found that an upload and an account deletion running at the same moment could leave a "
          "database row pointing at a deleted object. The fix locks the blob row first, which the deletion sweep "
          "also does, so the two can no longer interleave (P-073)."),
    ("code", """if hashlib.sha256(data).hexdigest() != hash:
    raise ApiError(422, "hash_mismatch", "The content doesn't match its hash.")
check_content(content_type, data)            # e.g. reject SVG with scripts
statement = insert(Blob).values(hash=hash, size=len(data), content_type=content_type)
db.execute(statement.on_duplicate_key_update(hash=statement.inserted.hash))  # lock
if not store.exists(hash):
    store.put(hash, data, content_type)
_insert_owner(db, user, hash, content_type)
db.commit()"""),
    ("s", "6.1.5 CSRF protection (backend/app/csrf.py, shortened)"),
    ("code", """MUTATING = frozenset({"POST", "PUT", "PATCH", "DELETE"})
if (scope["method"] in MUTATING and scope["path"].startswith("/api/")
        and headers.get(b"x-mdit-csrf") != b"1"):
    return error_response(403, "csrf", "This request is missing its CSRF header.")"""),
    ("s", "6.1.6 Rate limit at the gateway (k8s/base/gateway.yaml)"),
    ("code", """kind: BackendTrafficPolicy
metadata: { name: api-signin }
spec:
  targetRefs: [{ group: gateway.networking.k8s.io, kind: HTTPRoute, name: api-signin }]
  requestBuffer: { limit: 6Mi }
  rateLimit:
    type: Local
    local:
      rules:
        - clientSelectors: [{ sourceCIDR: { type: Distinct, value: 0.0.0.0/0 } }]
          limit: { requests: 30, unit: Minute }"""),
    ("s", "6.1.7 AKS cluster in Terraform (infra/terraform/modules/aks/main.tf, shortened)"),
    ("code", """resource "azurerm_kubernetes_cluster" "this" {
  kubernetes_version = "1.36"
  sku_tier           = "Free"
  default_node_pool {
    name            = "system"
    vm_size         = "Standard_B2s"
    os_disk_size_gb = 30          # not the paid 128 GB default
    node_count      = 1
  }
  identity { type = "SystemAssigned" }
  network_profile {
    network_plugin      = "azure"
    network_plugin_mode = "overlay"
  }
}"""),
    ("s", "6.1.8 Deploy job (.github/workflows/deploy.yml, shortened)"),
    ("code", """deploy:
  needs: gate
  if: needs.gate.outputs.run == 'true'       # only when a cluster exists
  environment: { name: prod }                # needs approval
  steps:
    - run: printf '%s' "$ACR_PASSWORD" | docker login "$ACR" -u "$ACR_USERNAME" --password-stdin
    - run: |
        for app in backend frontend; do
          docker build -t "$ACR/mdit-$app:$sha" "$app"
          docker push "$ACR/mdit-$app:$sha"
        done
    - run: sh scripts/k8s_deploy.sh k8s/overlays/aks "$ACR" "$SHA\""""),

    ("h", "6.2 Implementation"),
    ("s", "6.2.1 Repository organization"),
    ("code", """md.IT/
  frontend/      React + TypeScript app (258 source files, 91 test files), Dockerfile
  backend/       FastAPI service (app/, alembic/, tests/), Dockerfile
  gateway/       nginx gateway for Docker Compose
  k8s/           base/, overlays/local/, overlays/aks/, cluster/ (Kustomize)
  infra/         terraform/ (acr, aks, mysql, storage modules), tools/, tests/
  scripts/       k8s_local.sh, k8s_deploy.sh, azure.sh, export_openapi.py
  docs/          design system snapshot, phase specs and plans
  .github/       ci.yml, infra.yml, deploy.yml
  docker-compose.yml, PRD, context.md (progress log), decisions.md"""),
    ("p", "At the end of Phase 7 the frontend had about 9,000 lines of application code and the backend about "
          "2,200 lines, with 3,300 lines of backend tests. The history holds 150 commits from 26 September to 13 "
          "November 2026."),
    ("s", "6.2.2 Running locally with Docker Compose"),
    ("code", """git clone https://github.com/pavannaik2004/md.IT.git && cd md.IT
docker compose up --build        # MySQL, Azurite, migrations, backend, frontend, gateway
# open http://localhost:8080 ; API documentation at http://localhost:8080/api/docs
docker compose down              # add -v to delete local server data"""),
    ("p", "Compose enables a development-only sign-in so versions can be tried without an OAuth app. Real GitHub "
          "or Google sign-in needs the client id and secret in a git-ignored .env file."),
    ("s", "6.2.3 Running on a local Kubernetes cluster"),
    ("code", """sh scripts/k8s_local.sh up       # build images, install Envoy Gateway, apply overlay,
                                 # run the migration Job, roll out
sh scripts/k8s_local.sh smoke    # routing, headers, readiness and limit checks
sh scripts/k8s_local.sh down"""),
    ("s", "6.2.4 Building and removing the Azure deployment"),
    ("code", """sh infra/bootstrap.sh            # once: storage account for Terraform state
sh scripts/azure.sh up           # terraform apply, cert-manager, Envoy Gateway, first deploy
sh scripts/azure.sh smoke        # 12 checks including a trusted certificate
sh scripts/azure.sh down         # terraform destroy and list anything left"""),
    ("p", "The Azure CLI, Terraform and kubectl run inside a pinned tools container, so the only local "
          "requirement is Docker. The first build with a Let's Encrypt staging certificate took 12 minutes; a "
          "second build with the production certificate took 4 minutes. The script checks that the DNS name is "
          "free before building, and the down command always lists anything left behind, even after a failed "
          "destroy."),
    ("s", "6.2.5 Configuration and security"),
    ("p", "The backend reads all configuration from environment variables: DB_HOST, DB_PORT, DB_NAME, DB_USER, "
          "DB_PASSWORD, DB_SSL, BLOB_CONNECTION_STRING, BLOB_CONTAINER, PUBLIC_BASE_URL, SESSION_SECRET, "
          "SESSION_DAYS, COOKIE_SECURE, the GitHub and Google client ids and secrets, and DEV_LOGIN. In Kubernetes "
          "the non-secret values come from a generated ConfigMap and the rest from a Secret; a changed value gives "
          "the ConfigMap a new name, which rolls the Deployments. The backend and migration pods run as a non-root "
          "user with a read-only root filesystem and no Linux capabilities, and no pod gets Kubernetes service "
          "link variables (P-111)."),
    ("h", "6.2.6 Application Screenshots: Workspace"),
    ("fig", S + "landing.png", "Landing page", "Landing page at http://localhost:8080"),
    ("fig", S + "projects.png", "Project list with the sample project", "Projects page after Try a sample project"),
    ("fig", S + "workspace_light.png", "Workspace in split view (light theme)", "Workspace: tree, editor toolbar, editor and preview"),
    ("fig", S + "workspace_dark.png", "Workspace in dark theme with find and replace", "Same workspace in dark theme with the Find panel open"),
    ("h", "6.2.7 Application Screenshots: Technical Rendering and Export"),
    ("fig", S + "preview_technical.png", "Preview of code, KaTeX mathematics and a Mermaid diagram", "Sample project Guides/Code and math in preview"),
    ("fig", S + "settings_export.png", "Rendering settings and export menu", "Settings tab of the side panel and the Export menu"),
    ("h", "6.2.8 Application Screenshots: Versions"),
    ("fig", S + "save_version.png", "Sign-in menu and Save version dialog", "Account menu signed in, Save version dialog with a message"),
    ("fig", S + "history.png", "History panel and read-only version viewer", "History tab listing v1, v2; a version open with Restore and Delete"),
    ("fig", S + "conflict.png", "Conflict dialog after a save from another device", "A newer version exists: Load latest, Save mine as a copy, Cancel"),
    ("fig", S + "download.png", "In your account: downloading a project on a second device", "Second browser profile, In your account section with Download"),
    ("h", "6.2.9 Deployment Evidence"),
    ("fig", S + "k8s_local.png", "Pods, Gateway and routes on the local Kubernetes cluster", "kubectl -n mdit get pods,gateway,httproute and smoke output 9/9"),
    ("fig", S + "aks_live.png", "md.IT served over HTTPS on AKS", "https://mdit.centralindia.cloudapp.azure.com in the browser (from the hosted run)"),
    ("fig", S + "github_actions.png", "GitHub Actions checks on a pull request", "PR #9 checks: backend, frontend, compose, k8s, terraform"),
]

CH7 = [
    ("ch", 7, "SOFTWARE TESTING"),
    ("h", "7.1 Test Cases"),
    ("p", "Testing was done at four levels: automated unit and component tests, API integration tests against "
          "real MySQL and Azurite, scripted smoke tests against a running cluster, and manual checks in the "
          "browser. Table 7.1 summarises the automated suites and Table 7.2 lists representative test cases with "
          "their observed results."),
    ("tbl", "Automated test suites", ["Suite", "Tool", "Result (last recorded run)"], [
        ["Frontend unit and component tests", "Vitest, Testing Library, fake-indexeddb", "650 passed (13-11-2026)"],
        ["Backend unit and integration tests", "pytest with MySQL and Azurite", "311 passed (13-11-2026)"],
        ["Azure tool helpers", "shell test", "6 of 6 passed"],
        ["Terraform plan checks", "check_plan.py on a real plan", "19 of 19 passed; live plan shows no changes"],
        ["AKS overlay checks", "check_aks_overlay.py", "29 checks passed"],
        ["Deployment scripts", "azure_sh_test, azure_sh_failures_test, k8s_deploy_test", "4 of 4, 6 of 6 and 2 of 2 passed"],
        ["Local cluster smoke test", "k8s_local.sh smoke", "9 of 9 passed"],
        ["Azure smoke test", "azure.sh smoke", "12 of 12 passed, trusted certificate"],
    ], [5.2, 5.6, 5.7]),
    ("tbl", "Functional test cases and results", ["ID", "Test scenario", "Expected result", "Result"], [
        ["TC-01", "Write in a new document, reload the page", "Text, tree and settings are still there", "Pass"],
        ["TC-02", "Type and stop; press Ctrl+S", "Saved locally after 1 s; immediately with Ctrl+S", "Pass"],
        ["TC-03", "Enter an invalid Mermaid diagram or LaTeX formula", "Inline error; rest of preview unaffected", "Pass"],
        ["TC-04", "Document containing <script> and inline styles", "Removed by the sanitiser; nothing runs", "Pass"],
        ["TC-05", "Export a project as .zip and import it", "Same folders, documents and images", "Pass"],
        ["TC-06", "Sign in from the menu", "Returns to the same page, signed in", "Pass"],
        ["TC-07", "Save v1, then v2 with an image", "Status shows Version saved, v2; image uploaded once", "Pass"],
        ["TC-08", "Save from a second browser on top of an old version", "409; conflict dialog with three choices", "Pass"],
        ["TC-09", "Second browser: In your account, Download", "Project appears with the latest versions", "Pass"],
        ["TC-10", "Upload bytes that do not match the hash", "422 hash_mismatch", "Pass"],
        ["TC-11", "Call each API route without a session / without CSRF header", "401 / 403 for every route", "Pass"],
        ["TC-12", "Send a 7 MB request; repeat sign-in quickly", "413 at the gateway; 429 after the limit", "Pass"],
        ["TC-13", "Development login on a cluster", "404 (disabled)", "Pass"],
        ["TC-14", "Scale MySQL to zero, then back", "Backend not ready, landing page still served; recovers", "Pass"],
        ["TC-15", "Open the Azure site over HTTP and HTTPS", "301 to HTTPS; trusted Let's Encrypt certificate", "Pass"],
        ["TC-16", "Real GitHub sign-in on Azure", "Signed in through GitHub", "Not yet run"],
        ["TC-17", "Merge to main with no cluster", "Deploy workflow ends green with a notice", "Not yet run"],
    ], [1.5, 6.0, 7.0, 2.0]),
    ("p", "TC-16 and TC-17 were deferred: real sign-in on Azure needs an OAuth app registered for the Azure "
          "address, and the no-cluster deployment path was not exercised before the merge. They are listed so the "
          "results are complete."),
    ("h", "7.2 Testing and Validations"),
    ("s", "7.2.1 Continuous integration"),
    ("p", "Every pull request runs the CI workflow. It detects which parts changed and runs the matching jobs: "
          "the frontend job (lint, type-check, tests, build, and a check that the generated API files are up to "
          "date), the backend job (ruff, mypy and pytest with MySQL and Azurite as services), the compose job "
          "(build and start the whole stack and run an API smoke test) and the k8s job (render both overlays, "
          "check every image has a tag, check the AKS overlay, refuse a development login and run shellcheck on "
          "all scripts). The infra workflow runs terraform fmt and validate. All of these were green on the final "
          "commit of Phase 7."),
    ("s", "7.2.2 Code review and defects found"),
    ("p", "Each phase ended with a review of the whole branch before merging. The reviews found real defects that "
          "the tests had not covered, and each was fixed with a test written first. Examples:"),
    ("b", [
        "A race between an image upload and an account deletion could leave a version pointing at a missing image, giving a permanent error on restore. Fixed by locking the blob row (P-073).",
        "Deleting the current head version moved the head to the newest version, which could silently adopt a version saved on another device. The head now moves to the next older version (P-088).",
        "An image the server refuses, such as an SVG with a DOCTYPE, blocked every save of the document. The version is now saved without it and the image is named in the notice (P-090).",
        "Opening the History panel while signed in to another account removed the document's cloud link. Reading a list no longer changes anything (P-095).",
        "On Azure, an expired sign-in could make the scripts report that nothing was deployed. The scripts now request a token first and stop with a sign-in hint (Phase 7 review).",
    ]),
    ("s", "7.2.3 System validation"),
    ("p", "The complete system was validated end to end at three points. After Phase 5, two browser sessions "
          "signed in as the same user: one saved two versions with an image, and the other downloaded the project "
          "and then met the conflict dialog when saving on top of an old version. After Phase 6, the local cluster "
          "was built from empty, passed all smoke checks, picked up a changed backend image on a second build, and "
          "stayed partly available when MySQL was stopped. After Phase 7, the Azure environment was built twice, "
          "passed all 12 smoke checks with a trusted certificate, and a Terraform plan against the live "
          "environment reported no changes."),
    ("s", "7.2.4 Acceptance"),
    ("p", "The minimum viable product defined in the PRD is met in every environment where it was run: local "
          "writing, technical rendering, export, sign-in, versions with conflicts, new-device download, and "
          "deployment on AKS with HTTPS. The deferred cases above are the remaining gaps."),
]

CH8 = [
    ("ch", 8, "CONCLUSION"),
    ("p", "md.IT shows that a writing tool can be local-first and cloud-native at the same time. Writers start "
          "instantly, keep working offline and own their working copy, while signed-in users get explicit, linear "
          "version history that follows them across devices. Optimistic concurrency with a clear choice on "
          "conflict ensures that two devices never overwrite each other's work."),
    ("p", "On the engineering side, the project applies every topic of the internship. The application is built "
          "from two container images that run unchanged under Docker Compose, on a local Kubernetes cluster and on "
          "AKS. Terraform creates the Azure environment in a few minutes and removes it again, GitHub Actions "
          "checks every change and deploys merged work through ACR, and Envoy Gateway with cert-manager provides "
          "HTTPS, request limits and rate limiting at the edge."),
    ("p", "Working on a shared, billed subscription with limited permissions shaped the design as much as the "
          "features did. Building the environment only around reviews, using registry credentials instead of role "
          "assignments and pinning every tool version kept the deployment cheap, repeatable and within our access."),
    ("p", "The project also taught engineering habits that go beyond any single tool: writing a specification "
          "before each phase, recording every decision with its reason, writing tests first for every defect, "
          "reviewing each branch as a whole and keeping a dated log of what actually happened. These practices "
          "caught several serious defects before they reached users."),
    ("p", "The limitations are known and recorded: real OAuth sign-in on Azure and the no-cluster deployment path "
          "remain to be exercised, orphaned images are not yet cleaned up automatically, and a number of minor "
          "issues found in reviews are deferred. Chapter 9 describes the next steps."),
]

CH9 = [
    ("ch", 9, "FUTURE ENHANCEMENTS"),
    ("s", "Comparing versions"),
    ("p", "Show the differences between two versions of a document side by side, so a writer can see what "
          "changed before restoring. This is the first item of the planned Phase 8."),
    ("s", "Autoscaling"),
    ("p", "Add Horizontal Pod Autoscalers for the frontend and backend, driven by CPU use, and test them under "
          "load on a node pool that can grow."),
    ("s", "Secrets in Azure Key Vault"),
    ("p", "Move the database password, session secret and OAuth secrets from Kubernetes Secrets into Key Vault "
          "and mount them with the Secrets Store CSI driver, once the required role can be granted."),
    ("s", "Orphaned image clean-up"),
    ("p", "Run a scheduled Kubernetes CronJob that removes blobs no version or user refers to any more, as the "
          "PRD requires."),
    ("s", "Production sign-in and monitoring"),
    ("p", "Register OAuth apps for the Azure address, and add metrics, dashboards and alerts for errors, latency "
          "and database health."),
    ("s", "Collaboration features"),
    ("p", "Share a read-only link to a version, and later explore collaborative editing, which is a non-goal of "
          "the current version."),
]

APPENDIX = [
    ("ch", None, "APPENDIX"),
    ("h", "Appendix A: Internship Programme Schedule"),
    ("p", "The image below is the programme schedule issued for the Internship on Cloud Technologies by the Women "
          "in Cloud Center of Excellence in India, Department of Information Science and Engineering, RV College of "
          "Engineering, Bengaluru."),
    ("fig", "assets/schedule.png", "Official internship programme schedule", "Programme schedule issued by WiC CoE"),
    ("h", "Appendix B: Work Allocation"),
    ("p", "The project was developed by both members together through pair programming: we planned each phase "
          "together, worked at one machine with one member typing and the other reviewing, and swapped roles "
          "regularly. The work is therefore shared equally. Commit authorship in the repository shows whose "
          "machine and account was used for a session, not who did the work."),
    ("tbl", "Work allocation", ["Work area", "Members"], [
        ["Requirements, PRD and design system", "Both members, shared equally"],
        ["Local workspace: editor, tree, preview, rendering, export (Phases 1 to 3)", "Both members, shared equally"],
        ["Backend, database, migrations and Compose (Phase 4)", "Both members, shared equally"],
        ["Sign-in, versions, conflicts and sync (Phase 5)", "Both members, shared equally"],
        ["User interface work and landing page", "Both members, shared equally"],
        ["Kubernetes, Terraform, Azure and CI/CD (Phases 6 and 7)", "Both members, shared equally"],
        ["Testing, reviews, documentation and report", "Both members, shared equally"],
    ], [10.5, 6.0]),
    ("s", "Repository reference"),
    ("p", "Project: md.IT. GitHub: https://github.com/pavannaik2004/md.IT"),
]

BIBLIOGRAPHY = [
    "M. Kleppmann, A. Wiggins, P. van Hardenberg and M. McGranaghan, \"Local-first software: You own your data, in spite of the cloud,\" Onward! 2019, ACM. https://www.inkandswitch.com/local-first/",
    "React documentation. https://react.dev/  |  CodeMirror 6 documentation. https://codemirror.net/docs/",
    "TypeScript handbook. https://www.typescriptlang.org/docs/  |  Vite guide. https://vite.dev/guide/",
    "Dexie.js documentation. https://dexie.org/docs/",
    "markdown-it. https://github.com/markdown-it/markdown-it  |  DOMPurify. https://github.com/cure53/DOMPurify",
    "KaTeX documentation. https://katex.org/docs/  |  Mermaid documentation. https://mermaid.js.org/",
    "FastAPI documentation. https://fastapi.tiangolo.com/  |  SQLAlchemy 2.0. https://docs.sqlalchemy.org/en/20/  |  Alembic. https://alembic.sqlalchemy.org/",
    "D. Hardt, \"The OAuth 2.0 Authorization Framework,\" RFC 6749, IETF, 2012; N. Sakimura et al., \"Proof Key for Code Exchange,\" RFC 7636, IETF, 2015. https://www.rfc-editor.org/",
    "OWASP Cheat Sheet Series, Cross-Site Request Forgery Prevention. https://cheatsheetseries.owasp.org/",
    "Kubernetes documentation. https://kubernetes.io/docs/  |  Gateway API. https://gateway-api.sigs.k8s.io/",
    "Envoy Gateway documentation. https://gateway.envoyproxy.io/docs/",
    "cert-manager documentation. https://cert-manager.io/docs/  |  Let's Encrypt. https://letsencrypt.org/docs/",
    "HashiCorp Terraform and the azurerm provider. https://developer.hashicorp.com/terraform/docs  |  https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs",
    "Microsoft Learn: Azure Kubernetes Service, Azure Database for MySQL Flexible Server, Azure Container Registry. https://learn.microsoft.com/azure/",
    "Microsoft Learn: Azure Blob Storage and the Azurite emulator. https://learn.microsoft.com/azure/storage/",
    "Docker documentation and Docker Compose. https://docs.docker.com/",
    "GitHub Actions documentation. https://docs.github.com/actions",
    "Kustomize reference. https://kubectl.docs.kubernetes.io/references/kustomize/",
    "Kubernetes Blog, announcement of the retirement of Ingress NGINX, November 2025. https://kubernetes.io/blog/",
    "StackEdit. https://stackedit.io/  |  HackMD. https://hackmd.io/",
    "md.IT repository, product requirements document, phase specifications and decision log. https://github.com/pavannaik2004/md.IT",
    "Women in Cloud Center of Excellence in India, RV College of Engineering. Internship on Cloud Technologies: programme schedule, 10 to 21 August 2026.",
    "RV College of Engineering. https://rvce.edu.in/",
]

CHAPTERS = [CH1, CH2, CH3, CH4, CH5, CH6, CH7, CH8, CH9, APPENDIX]
