"""
Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the
Markdown and CSV working sources, so the PDFs always say the same thing.

Usage (from the repository root):
    pip install markdown playwright && playwright install chromium
    python3 docs/evidence/build/build_pdfs.py [chrome-path]
"""
import csv
import html
import pathlib
import re
import subprocess
import sys

import markdown
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[3]
DOCS = ROOT / "docs"
CHROME = sys.argv[1] if len(sys.argv) > 1 else None

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "Segoe UI", Roboto, "Noto Sans", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1c1f23; }
h1 { font-size: 20pt; color: #0f766e; border-bottom: 2px solid #0f766e; padding-bottom: 4px; page-break-before: always; }
h1.first, .cover h1 { page-break-before: avoid; border: 0; }
h2 { font-size: 13.5pt; color: #0b5c56; margin-top: 18px; }
h3 { font-size: 11.5pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 8.8pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c9c4b8; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #e8f3f1; }
code { font-family: Consolas, "SFMono-Regular", monospace; font-size: 8.8pt; background: #f2f0ea; padding: 0 3px; border-radius: 3px; }
pre { background: #f2f0ea; padding: 8px; font-size: 8.3pt; white-space: pre-wrap; word-break: break-word; border-radius: 4px; }
pre code { background: none; padding: 0; }
blockquote { border-left: 3px solid #0f766e; margin: 6px 0; padding: 2px 10px; color: #333; background: #f7faf9; }
img { max-width: 100%; border: 1px solid #ddd; }
img.diagram { max-height: 225mm; display: block; margin: 6px auto; }
.cover { text-align: center; padding-top: 60mm; }
.cover p { font-size: 12pt; }
.small { font-size: 8.5pt; color: #555; }
.toc li { margin: 2px 0; }
.meta { background: #f2f0ea; padding: 6px 10px; border-radius: 4px; font-size: 9pt; }
"""


def md(text):
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])


def csv_table(path):
    rows = list(csv.reader(open(path, encoding="utf-8")))
    out = ["<table><thead><tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"]
    for r in rows[1:]:
        out.append("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def git(*args):
    try:
        return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()
    except Exception:
        return ""


def fix_links(h, base):
    # Point relative image links at absolute file paths so Chrome can load them.
    def repl(m):
        src = m.group(1)
        if re.match(r"^[a-z]+:", src):
            return m.group(0)
        return f'src="{(base / src).resolve().as_uri()}"'
    return re.sub(r'src="([^"]+)"', repl, h)


def render(html_text, out_pdf):
    with sync_playwright() as p:
        kw = {"args": ["--no-sandbox"]}
        if CHROME:
            kw["executable_path"] = CHROME
        b = p.chromium.launch(**kw)
        page = b.new_page()
        tmp = out_pdf.with_suffix(".html")
        tmp.write_text(html_text, encoding="utf-8")
        page.goto(tmp.as_uri())
        page.wait_for_load_state("networkidle")
        page.pdf(path=str(out_pdf), format="A4", print_background=True,
                 display_header_footer=True,
                 header_template="<span></span>",
                 footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#777">'
                                 'TSIS #01 — Daniyal Nurtaza (24B031075) — <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
                 margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
        tmp.unlink()
        b.close()


def page(title, body):
    return f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>"


def report():
    import json
    sub = json.load(open(ROOT / "submission.json", encoding="utf-8"))
    head = git("rev-parse", "HEAD")
    parts = [f"""<div class="cover"><h1>TSIS #01 — Vibe-Coded Personal Website</h1>
<p><b>Report</b></p><p>Software Engineering, KBTU — Teacher-Supervised Individual Study #01</p>
<p>{sub['full_name']} · {sub['student_id']} · Group {sub['group']}</p>
<p>Website: {sub['site_url']}<br>Repository: {sub['repo_url']} (tag {sub['release_tag']})<br>Vibe-coding platform: {sub['vibe_platform']}</p>
<p class="small">Built from the repository Markdown/CSV sources at commit {head[:12]}.</p></div>"""]
    sections = [
        ("1. Requirements baseline and Agile plan (T1)", "01_requirements.md", [("Requirements, user stories and acceptance criteria (requirements.csv)", "requirements.csv")]),
        ("2. Content, privacy and ethics (T2)", "02_content_privacy.md", []),
        ("3. Software design and UML (T3)", "03_design.md", []),
        ("4. Testing, security and quality (T6)", "04_testing.md", [("Traceability and test results (tests.csv)", "tests.csv")]),
        ("5. AI workflow and agentic review (T7)", "05_ai_review.md", []),
        ("6. Deployment and launch (T8)", "06_deployment.md", []),
        ("7. Reflection", "07_reflection.md", []),
        ("8. Supervision checkpoints", "08_checkpoints.md", []),
    ]
    toc = "".join(f"<li>{t}</li>" for t, _, _ in sections) + "<li>Appendix A — Diagrams and wireframes</li><li>Appendix B — Screenshots</li>"
    parts.append(f"<h1>Contents</h1><ol class='toc' style='list-style:none'>{toc}</ol>")
    for title, f, tables in sections:
        text = (DOCS / f).read_text(encoding="utf-8")
        text = re.sub(r"^# .*\n", "", text, count=1)
        body = fix_links(md(text), DOCS)
        for cap, c in tables:
            body += f"<h2>{cap}</h2>" + csv_table(DOCS / c)
        parts.append(f"<h1>{title}</h1>{body}")
    # Appendix A: diagrams
    diag = DOCS / "diagrams"
    items = [("Sitemap", "sitemap"), ("Sequence diagram — language switching", "sequence-language-switch"),
             ("Component diagram", "component"), ("Wireframe — desktop", "wireframe-desktop"),
             ("Wireframe — mobile (375 px)", "wireframe-mobile")]
    a = "<h1>Appendix A — Diagrams and wireframes</h1>"
    for cap, n in items:
        src = (diag / f"{n}.mmd") if (diag / f"{n}.mmd").exists() else (diag / f"{n}.svg")
        a += f"<h2>{cap}</h2><p class='small'>Editable source: docs/diagrams/{src.name}</p><img class='diagram' src='{(diag / (n + '.png')).as_uri()}' alt='{cap}'>"
    parts.append(a)
    # Appendix B: screenshots
    ev = DOCS / "evidence"
    shots = []
    for sub_dir in ["deployed", "manual", "automated/local-run", "review"]:
        d = ev / sub_dir
        if d.exists():
            shots += sorted(list(d.glob("*.png")) + list(d.glob("*.jpg")))
    b = "<h1>Appendix B — Screenshots</h1>"
    for s in shots:
        rel = s.relative_to(ROOT)
        style = "max-height:240mm" if "mobile" in s.name else "max-height:240mm"
        b += f"<h2 style='page-break-before:always'>{rel}</h2><img src='{s.as_uri()}' style='{style};display:block;margin:auto' alt='{s.name}'>"
    parts.append(b)
    render(page("TSIS #01 Report", "".join(parts)), ROOT / "submission" / "01_Report.pdf")


def ai_evidence():
    files = sorted((ROOT / "ai").glob("exchange-*.md"))
    parts = [f"""<div class="cover"><h1>TSIS #01 — AI Evidence</h1>
<p>Exact prompts and complete responses of {len(files)} AI exchanges, with my evaluation</p>
<p>Daniyal Nurtaza · 24B031075 · Tool: Claude (claude.ai) · Model: Claude Opus 5.5</p>
<p class="small">Source files: ai/exchange-NN.md. Agentic review summary: docs/05_ai_review.md.</p></div>"""]
    rows = []
    for f in files:
        t = f.read_text(encoding="utf-8")
        fm = dict(re.findall(r"^(\w+):\s*(.*)$", t.split("---")[1], re.M))
        rows.append(f"<tr><td>{fm.get('id')}</td><td>{fm.get('stage')}</td><td>{fm.get('date')}</td><td>{html.escape(fm.get('tool',''))}</td><td>{html.escape(fm.get('model',''))}</td><td>{f.name}</td></tr>")
    parts.append("<h1>Index</h1><table><tr><th>#</th><th>Stage</th><th>Date</th><th>Tool</th><th>Model</th><th>File</th></tr>" + "".join(rows) + "</table>")
    for f in files:
        t = f.read_text(encoding="utf-8")
        _, front, body = t.split("---", 2)
        fm = dict(re.findall(r"^(\w+):\s*(.*)$", front, re.M))
        parts.append(f"<h1>Exchange {fm['id']} — {fm['stage']}</h1><div class='meta'>date: {fm['date']} · tool: {html.escape(fm['tool'])} · model: {html.escape(fm['model'])} · file: ai/{f.name}</div>{fix_links(md(body), ROOT / 'ai')}")
    review = (DOCS / "05_ai_review.md").read_text(encoding="utf-8")
    parts.append("<h1>Evaluation — agentic review decisions</h1>" + md(re.sub(r"^# .*\n", "", review, count=1)))
    render(page("TSIS #01 AI Evidence", "".join(parts)), ROOT / "submission" / "03_AI_Evidence.pdf")


if __name__ == "__main__":
    report()
    ai_evidence()
    print("built submission/01_Report.pdf and submission/03_AI_Evidence.pdf")
