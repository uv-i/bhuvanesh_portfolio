"""Render every resume/*.html to PDF with a headless browser and check the page count.

    python tools/resume_pdf.py            # all resumes
    python tools/resume_pdf.py --max 1    # one-page limit instead of two

Each source gives a public PDF (private spans removed). If resume/private.json exists it also
gives a *_Private.pdf with the values filled in. Output goes to resume/out/ (never committed);
the public copy of each source listed in PUBLISH is also copied to the site.

Needs: Python 3.8+, and Edge, Chrome or Chromium. Set BROWSER=<path> if none is found.
Exit 1 = a resume is over the page limit, 2 = could not run.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "resume"
OUT = SRC / "out"
PRIVATE = SRC / "private.json"
# why a table and not "publish everything": only the main resume is linked from the site.
PUBLISH = {"resume.html": ROOT / "resume.pdf"}

# <span class="private">{{PHONE}} | </span>: the whole span goes when the value is not given,
# so the separator inside it goes too and the line never shows a dangling "|".
SPAN = re.compile(r'<span class="private">(.*?)</span>', re.S)
TOKEN = re.compile(r"\{\{(\w+)\}\}")
NAME = re.compile(r'<meta name="pdf-name" content="([^"]+)"')


def find_browser():
    names = ["msedge", "chrome", "google-chrome", "chromium", "chromium-browser"]
    paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    found = [os.environ.get("BROWSER")] + [shutil.which(n) for n in names] + paths
    return next((p for p in found if p and os.path.exists(p)), None)


def fill(html, values):
    """Fill private spans from values; drop any span that still has an unfilled token."""
    def span(m):
        body = TOKEN.sub(lambda t: values.get(t.group(1), t.group(0)), m.group(1))
        return "" if TOKEN.search(body) else body
    return SPAN.sub(span, html)


def pages(pdf):
    # ponytail: counts page objects by regex; right for Chromium's output. Use pypdf if a
    # different renderer ever writes compressed object streams.
    return len(re.findall(rb"/Type\s*/Page[^s]", pdf.read_bytes()))


def render(browser, html, pdf):
    # The temp file sits beside the source so relative links and fonts still resolve.
    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=SRC, delete=False, encoding="utf-8") as f:
        f.write(html)
    tmp = pathlib.Path(f.name)
    try:
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", tmp.as_uri()],
                       check=True, capture_output=True, timeout=120)
    finally:
        tmp.unlink()
    if not pdf.exists():
        sys.exit(f"browser wrote no PDF for {pdf.name}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=2, help="page limit (default 2)")
    args = ap.parse_args()

    browser = find_browser()
    if not browser:
        print("No Edge/Chrome/Chromium found. Set BROWSER=<path to the browser>.")
        return 2
    values = json.loads(PRIVATE.read_text(encoding="utf-8")) if PRIVATE.exists() else {}
    if not values:
        print(f"note: no {PRIVATE.relative_to(ROOT)}, so only public PDFs (no phone) are made")
    OUT.mkdir(exist_ok=True)

    over = False
    for src in sorted(SRC.glob("*.html")):
        html = src.read_text(encoding="utf-8")
        name = (NAME.search(html) or [None, src.stem])[1]
        jobs = [(name, fill(html, {}))]
        if values and fill(html, values) != jobs[0][1]:
            jobs.append((name + "_Private", fill(html, values)))
        for out_name, text in jobs:
            pdf = OUT / f"{out_name}.pdf"
            pdf.unlink(missing_ok=True)
            render(browser, text, pdf)
            n = pages(pdf)
            over |= n > args.max
            print(f"{'OVER ' if n > args.max else 'ok   '} {n} page(s)  {pdf.relative_to(ROOT)}")
        if src.name in PUBLISH:
            shutil.copyfile(OUT / f"{name}.pdf", PUBLISH[src.name])
            print(f"      published -> {PUBLISH[src.name].relative_to(ROOT)}")
    if over:
        print(f"FAIL: over {args.max} pages. Shorten text; see AGENTS.md, 'When a resume runs over'.")
    return 1 if over else 0


if __name__ == "__main__":
    # Self-check: a filled span keeps its separator, an unfilled one disappears whole.
    t = 'a | <span class="private">{{PHONE}} | </span>b'
    assert fill(t, {"PHONE": "1"}) == "a | 1 | b" and fill(t, {}) == "a | b"
    sys.exit(main())
