#!/usr/bin/env python3
"""
Lazy-Career Bilingual 1-Page Resume Renderer
Renders structured resume JSON into high-density ATS-selectable CN & EN 1-page A4 PDFs
using local Google Chrome headless (zero Node/LaTeX runtime dependencies).

Usage:
  python3 compile_resume.py --input resume_data.json --lang cn --out resume_cn.pdf
  python3 compile_resume.py --input resume_data.json --lang en --out resume_en.pdf
"""
import argparse
import base64
import json
import os
import re
import subprocess
import tempfile
from html import escape
from pathlib import Path

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if os.path.exists(c):
            return c
    raise RuntimeError("Google Chrome / Chromium not found. Install Chrome or set CHROME_BIN.")


def format_inline_bold(text: str) -> str:
    parts = re.split(r"(\*\*.*?\*\*)", text)
    out = []
    for p in parts:
        if p.startswith("**") and p.endswith("**"):
            out.append(f"<strong>{escape(p[2:-2])}</strong>")
        else:
            out.append(escape(p))
    return "".join(out)


def build_html(data: dict, lang: str) -> str:
    is_cn = lang.lower() == "cn"
    sec = data[lang]
    font_stack = (
        '"Songti SC", "STSong", "Noto Serif CJK SC", "PingFang SC", serif'
        if is_cn
        else 'Georgia, "Times New Roman", Times, serif'
    )
    body_size = "8.85pt" if is_cn else "8.75pt"
    line_height = "1.38" if is_cn else "1.31"

    photo_html = ""
    if is_cn and sec.get("photo_path"):
        p = Path(sec["photo_path"])
        if p.exists():
            ext = p.suffix.lstrip(".").lower()
            mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            photo_html = f'<img class="portrait" src="data:{mime};base64,{b64}" alt="Portrait"/>'

    contact_line = " | ".join(escape(x) for x in sec.get("contacts", []))

    edu_rows = []
    for e in sec.get("education", []):
        edu_rows.append(
            f'<div class="edu-row">'
            f'<div class="edu-left"><span class="org">{escape(e["school"])}</span>'
            f' <span class="sep">|</span> {escape(e["degree"])}</div>'
            f'<div class="dates">{escape(e["dates"])}</div>'
            f"</div>"
        )

    exp_blocks = []
    for job in sec.get("experience", []):
        bullets = []
        for b in job.get("bullets", []):
            lead = escape(b["lead"])
            body = format_inline_bold(b["text"])
            if is_cn:
                bullets.append(f'<li><strong class="lead">{lead}：</strong>{body}</li>')
            else:
                bullets.append(f'<li><strong class="lead">{lead}</strong> {body}</li>')
        exp_blocks.append(
            f'<div class="job">'
            f'  <div class="job-head">'
            f'    <div class="job-left">'
            f'      <span class="org">{escape(job["company"])}</span>'
            f'      <span class="sep">|</span> <span class="role">{escape(job["role"])}</span>'
            f'      <span class="sep">|</span> <span class="loc">{escape(job["location"])}</span>'
            f'    </div>'
            f'    <div class="dates">{escape(job["dates"])}</div>'
            f'  </div>'
            f'  <ul>{"".join(bullets)}</ul>'
            f'</div>'
        )

    skills_html = ""
    if sec.get("skills"):
        sk_title = "技能与补充" if is_cn else "Skills & Additional"
        sk_items = "".join(
            f'<li><strong class="lead">{escape(s["lead"])}{"：" if is_cn else " "}</strong>{format_inline_bold(s["text"])}</li>'
            for s in sec["skills"]
        )
        skills_html = f'<section><h2>{sk_title}</h2><ul class="compact-ul">{sk_items}</ul></section>'

    edu_title = "教育背景" if is_cn else "Education"
    exp_title = "工作经历" if is_cn else "Experience"

    return f"""<!DOCTYPE html>
<html lang="{'zh-CN' if is_cn else 'en'}">
<head>
<meta charset="utf-8"/>
<style>
  @page {{ size: A4; margin: 9.5mm 12.5mm; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: {font_stack};
    font-size: {body_size};
    line-height: {line_height};
    color: #1F2937;
    background: #FFFFFF;
  }}
  header {{
    position: relative;
    text-align: center;
    padding-top: 2mm;
    padding-bottom: 3.5mm;
    min-height: {'22mm' if photo_html else '13mm'};
  }}
  header h1 {{
    font-size: 17.5pt;
    font-weight: 700;
    color: #111827;
    letter-spacing: {'1.5px' if is_cn else '0.3px'};
    margin-bottom: 2mm;
  }}
  .contacts {{
    font-size: 8.6pt;
    color: #374151;
  }}
  .portrait {{
    position: absolute;
    right: 0;
    top: 0;
    width: 22mm;
    height: 27mm;
    object-fit: cover;
    border-radius: 2px;
  }}
  section {{ margin-top: 2.8mm; }}
  h2 {{
    font-size: 10.6pt;
    font-weight: 700;
    color: #0F294A;
    border-bottom: 1px solid #1E3A5F;
    padding-bottom: 0.9mm;
    margin-bottom: 1.8mm;
  }}
  .edu-row, .job-head {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
  }}
  .edu-row {{ margin-bottom: 1mm; }}
  .org {{ font-weight: 700; color: #0F294A; }}
  .role {{ font-weight: 600; color: #111827; }}
  .loc {{ color: #374151; }}
  .sep {{ color: #9CA3AF; margin: 0 2px; }}
  .dates {{ font-weight: 700; color: #111827; white-space: nowrap; font-size: 8.6pt; }}
  .job {{ margin-bottom: 2.2mm; }}
  .job-head {{ margin-bottom: 0.8mm; }}
  ul {{ padding-left: 13px; }}
  li {{
    margin-bottom: 0.7mm;
    text-align: justify;
  }}
  .lead {{ color: #111827; }}
  strong {{ color: #111827; }}
</style>
</head>
<body>
  <header>
    <h1>{escape(sec["name"])}</h1>
    <div class="contacts">{contact_line}</div>
    {photo_html}
  </header>
  <section>
    <h2>{edu_title}</h2>
    {"".join(edu_rows)}
  </section>
  <section>
    <h2>{exp_title}</h2>
    {"".join(exp_blocks)}
  </section>
  {skills_html}
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(description="Compile high-density 1-page CN/EN resume PDF")
    parser.add_argument("--input", required=True, help="Path to resume JSON")
    parser.add_argument("--lang", choices=["cn", "en"], required=True)
    parser.add_argument("--out", required=True, help="Output PDF path")
    parser.add_argument("--keep-html", action="store_true", help="Also save intermediate HTML")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    html = build_html(data, args.lang)
    chrome = os.environ.get("CHROME_BIN") or find_chrome()
    out_pdf = Path(args.out).resolve()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        html_path = out_pdf.with_suffix(".html") if args.keep_html else Path(tmp) / "resume.html"
        html_path.write_text(html, encoding="utf-8")
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--print-to-pdf-no-header",
            f"--print-to-pdf={out_pdf}",
            f"file://{html_path.resolve()}",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Chrome print-to-pdf failed: {res.stderr}")
        print(f"Generated {out_pdf} ({out_pdf.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
