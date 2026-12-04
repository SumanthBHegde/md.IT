"""Render assets/diagrams/*.mmd to PNG with headless Edge and a local mermaid.min.js.

Usage (Windows, Edge installed): python -I render_diagrams.py ["fig5_*.mmd"]
mermaid.min.js is downloaded once on first use (git-ignored).
"""
import html, json, re, subprocess, sys, urllib.request
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
DIR = Path(__file__).resolve().parent / "assets" / "diagrams"
MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@11.12.0/dist/mermaid.min.js"
if not (DIR / "mermaid.min.js").exists():
    urllib.request.urlretrieve(MERMAID, DIR / "mermaid.min.js")
CONFIG = json.loads((DIR / "config.json").read_text())
CONFIG.update(startOnLoad=False)

PAGE = """<!doctype html><html><head><meta charset="utf-8"><title>pending</title>
<style>html,body{{margin:0;padding:0;background:#fff}}#d{{display:inline-block;padding:12px}}</style>
<script src="mermaid.min.js"></script></head><body><div id="d"></div><script>
mermaid.initialize({config});
mermaid.render('g', {src}).then(function (r) {{
  document.getElementById('d').innerHTML = r.svg;
  var s = document.querySelector('#d svg'); s.style.maxWidth = 'none';
  var box = document.getElementById('d').getBoundingClientRect();
  document.title = Math.ceil(box.width) + 'x' + Math.ceil(box.height);
}}).catch(function (e) {{ document.title = 'error ' + e; }});
</script></body></html>"""


def edge(*args):
    return subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                           "--no-first-run", "--virtual-time-budget=20000", *args],
                          capture_output=True, text=True, timeout=120)


for src in sorted(DIR.glob(sys.argv[1] if len(sys.argv) > 1 else "*.mmd")):
    page = DIR / f"_{src.stem}.html"
    page.write_text(PAGE.format(config=json.dumps(CONFIG), src=json.dumps(src.read_text(encoding="utf-8"))),
                    encoding="utf-8")
    dom = edge("--dump-dom", "--window-size=4000,4000", page.as_uri()).stdout
    title = re.search(r"<title>(.*?)</title>", dom, re.S)
    size = html.unescape(title.group(1)) if title else "no title"
    m = re.fullmatch(r"(\d+)x(\d+)", size)
    if not m:
        print(f"{src.name}: FAILED ({size[:200]})")
        continue
    w, h = int(m.group(1)), int(m.group(2))
    out = DIR / f"{src.stem}.png"
    edge(f"--screenshot={out}", f"--window-size={w + 16},{h + 48}", "--force-device-scale-factor=3", page.as_uri())
    print(f"{src.name}: {w}x{h} -> {out.name} {'ok' if out.exists() else 'MISSING'}")
    page.unlink()
