"""Make a copy of a corpus PDF whose text layer has whole words, and prove nothing else changed.

Why: some official PDFs (e.g. the GDPR's Official Journal file) position glyphs so that the
ingest's reader (pypdf) puts spaces inside words ("super visor y author ity"). Poppler's
`pdftotext` reads the same file correctly. This script takes poppler's text page by page, lays
each page out as one printed page, and prints it to PDF with headless Chrome, so page numbers (and
every citation that uses them) stay the same.

It refuses to write the output unless:
  * the copy has the same number of pages, and
  * every page holds exactly the same letters and digits as the original (same characters, same
    counts, as read by pypdf); only spacing, punctuation spacing and reading order may differ.

Provenance goes in the PDF title, never in the body (body text would become extra chunks).
Run with the ingest's pypdf version for the check that matters (requirements.txt pins it).

Usage:
  python scripts/reextract_pdf_text_layer.py SRC.pdf OUT.pdf --title "..." [--workdir DIR]
      [--pdftotext PATH] [--chrome PATH]

See docs/refactors/GDPR_Text_Layer_refactor.md (v14).
"""
import argparse
import hashlib
import html
import os
import re
import shutil
import subprocess  # local maintenance tool only; never imported by the backend
import sys
import tempfile
from collections import Counter
from pathlib import Path

import pypdf

CHROME_DEFAULT = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CSS = """@page { size: A4; margin: 10mm; }
body { font-family: 'Times New Roman', serif; font-size: 8pt; line-height: 1.15; margin: 0; }
.p { white-space: pre-wrap; break-after: page; page-break-after: always; }
.p:last-child { break-after: auto; page-break-after: auto; }"""


def alnum(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "", text)


def page_texts(path: Path) -> list[str]:
    return [p.extract_text() or "" for p in pypdf.PdfReader(str(path)).pages]


def verify(src: Path, copy: Path) -> list[str]:
    """Return a list of problems; empty means the copy carries the same text page by page."""
    a, b = page_texts(src), page_texts(copy)
    if len(a) != len(b):
        return [f"page count {len(a)} -> {len(b)}"]
    return [f"page {i}: letters/digits differ"
            for i, (x, y) in enumerate(zip(a, b), 1) if Counter(alnum(x)) != Counter(alnum(y))]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--title", required=True, help="provenance, stored as the PDF title")
    ap.add_argument("--workdir", type=Path, help="where to print (Chrome can't print into OneDrive)")
    ap.add_argument("--pdftotext", default=shutil.which("pdftotext"))
    ap.add_argument("--chrome", default=CHROME_DEFAULT)
    args = ap.parse_args()
    if not args.pdftotext:
        sys.exit("pdftotext (poppler) not found")
    if args.out.exists():
        sys.exit(f"refusing to overwrite {args.out}")

    work = Path(args.workdir or tempfile.mkdtemp(prefix="reextract_"))
    work.mkdir(parents=True, exist_ok=True)
    raw = work / "pages.txt"
    subprocess.run([args.pdftotext, "-enc", "UTF-8", str(args.src), str(raw)], check=True)
    pages = raw.read_text(encoding="utf-8").split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    body = "".join(f'<div class="p">{html.escape(p.strip())}</div>' for p in pages)
    page_html = work / "pages.html"
    page_html.write_text(
        f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(args.title)}</title>'
        f"<style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
    printed = work / "copy.pdf"
    subprocess.run([args.chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={work / 'chrome-profile'}", f"--print-to-pdf={printed}",
                    page_html.resolve().as_uri()], check=True, capture_output=True)

    problems = verify(args.src, printed)
    if problems:
        print("NOT WRITTEN, copy differs from the original:", *problems[:20], sep="\n  ")
        return 1
    shutil.copyfile(printed, args.out)
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    print(f"pypdf {pypdf.__version__}: {len(pages)} pages, letters/digits identical on every page")
    print(f"src  sha256 {sha(args.src)}")
    print(f"copy sha256 {sha(args.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
