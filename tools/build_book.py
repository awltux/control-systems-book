#!/usr/bin/env python3
"""Render a compiled book as one HTML file and one PDF.

The Markdown source is expected to be the compiled single-file edition
(`book.md`). Internal chapter links are rewritten to in-document anchors
when the target chapter is present in the source.

Usage:
    python tools/build_book.py
    python tools/build_book.py --input book.md --html book.html --pdf book.pdf
    python tools/build_book.py --input book.math.md --math-map book.math.json
    python tools/build_book.py --no-pdf
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:
    from markdown_it import MarkdownIt
except ImportError:  # pragma: no cover - friendly CLI error
    print(
        "error: markdown-it-py is required.\n"
        "Install it with:  python -m pip install markdown-it-py",
        file=sys.stderr,
    )
    raise SystemExit(2)


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = ROOT / "book.md"
DEFAULT_HTML = ROOT / "book.html"
DEFAULT_PDF = ROOT / "book.pdf"


def protect_inline_math_punctuation(rendered: str) -> str:
    """Keep trailing punctuation attached to an inline MathML span on narrow pages."""
    return re.sub(
        r'(<span class="math-inline">(?:(?!<span class="math-inline">).)*?</span></span>)([,.;:!?])',
        r'<span class="math-no-break">\1\2</span>',
        rendered,
        flags=re.DOTALL,
    )


def page_size_css(trim: str) -> str:
    """Return a CSS page-size value for a manifest trim such as ``6x9``."""
    value = trim.strip().lower().replace("×", "x").replace(" ", "")
    aliases = {
        "a3": "A3",
        "a4": "A4",
        "a5": "A5",
        "letter": "Letter",
        "legal": "Legal",
        "tabloid": "Tabloid",
    }
    if value in aliases:
        return aliases[value]
    match = re.fullmatch(r"(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)", value)
    if match:
        return f"{match.group(1)}in {match.group(2)}in"
    raise ValueError(f"unsupported trim value: {trim!r}")


DEFAULT_CSS = r"""
:root {
  --ink: #1f2328;
  --muted: #57606a;
  --rule: #d0d7de;
  --accent: #0b5cad;
  --code-bg: #f6f8fa;
  --callout: #f1f6fb;
}

* { box-sizing: border-box; }

html {
  font-size: 16px;
  -webkit-text-size-adjust: 100%;
}

body {
  margin: 0;
  color: var(--ink);
  background: #fff;
  font-family: "Iowan Old Style", "Palatino Linotype", "Book Antiqua", Georgia, serif;
  line-height: 1.62;
  text-rendering: optimizeLegibility;
}

main.book {
  max-width: 900px;
  margin: 0 auto;
  padding: 48px 28px 80px;
}

h1, h2, h3, h4, h5, h6 {
  font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  color: #111;
  line-height: 1.25;
  font-weight: 650;
}

h1 {
  font-size: 2.05rem;
  margin: 2.2em 0 0.8em;
  padding-bottom: 0.3em;
  border-bottom: 2px solid var(--rule);
}

h1:first-of-type { margin-top: 0; }

h2 {
  font-size: 1.42rem;
  margin: 1.8em 0 0.55em;
}

h3 {
  font-size: 1.16rem;
  margin: 1.5em 0 0.45em;
}

h4 {
  font-size: 1.02rem;
  margin: 1.3em 0 0.4em;
}

p { margin: 0 0 0.9em; }

a {
  color: var(--accent);
  text-decoration: none;
}

a:hover { text-decoration: underline; }

.no-link { color: inherit; text-decoration: none; }

strong { font-weight: 700; }

code {
  font-family: "Cascadia Code", Consolas, "Liberation Mono", monospace;
  font-size: 0.88em;
  background: #eef1f5;
  padding: 0.12em 0.32em;
  border-radius: 4px;
}

pre {
  background: var(--code-bg);
  border: 1px solid var(--rule);
  border-radius: 8px;
  padding: 14px 16px;
  overflow-x: auto;
  line-height: 1.45;
  font-size: 0.84rem;
  page-break-inside: avoid;
  break-inside: avoid;
}

pre code {
  background: none;
  padding: 0;
  font-size: inherit;
  white-space: inherit;
}

blockquote {
  margin: 1.2em 0;
  padding: 0.7em 1em;
  border-left: 4px solid #7aa7d9;
  background: var(--callout);
  color: #243447;
  border-radius: 0 6px 6px 0;
  page-break-inside: avoid;
  break-inside: avoid;
}

blockquote p:last-child { margin-bottom: 0; }

table {
  width: 100%;
  border-collapse: collapse;
  margin: 1.1em 0 1.3em;
  font-size: 0.88rem;
  page-break-inside: auto;
}

thead { display: table-header-group; }

th, td {
  border: 1px solid var(--rule);
  padding: 6px 9px;
  vertical-align: top;
  text-align: left;
}

th {
  background: #f2f5f8;
  font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  font-weight: 650;
}

tr { page-break-inside: avoid; break-inside: avoid; }

hr {
  border: 0;
  border-top: 1px solid var(--rule);
  margin: 2.2em 0;
}

ul, ol {
  padding-left: 1.5em;
  margin: 0.6em 0 1em;
}

li { margin: 0.3em 0; }
li > p { margin: 0.25em 0; }

img {
  max-width: 100%;
  height: auto;
}

.book-figure {
  margin: 2em auto;
  max-width: 100%;
  text-align: center;
  break-inside: avoid;
  page-break-inside: avoid;
}

.book-figure img {
  display: block;
  width: 100%;
  max-width: 100%;
  height: auto;
  margin: 0 auto;
  border: 1px solid var(--rule);
  background: #fff;
}

.book-figure figcaption {
  max-width: 88%;
  margin: 0.7em auto 0;
  color: var(--muted);
  font-size: 0.85rem;
  font-style: italic;
  line-height: 1.45;
}

sup, sub { line-height: 0; }

@media screen and (max-width: 640px) {
  html { font-size: 15px; }
  main.book { padding: 28px 18px 60px; }
  h1 { font-size: 1.7rem; }
  table { font-size: 0.8rem; }
}

@media print {
  @page {
    size: __PAGE_SIZE__;
    margin: 18mm 16mm 18mm;
  }

  html { font-size: 10.5pt; }

  body {
    background: #fff;
    color: #000;
  }

  main.book {
    max-width: none;
    margin: 0;
    padding: 0;
  }

  h1 {
    break-before: page;
    page-break-before: always;
    font-size: 1.9rem;
    margin-top: 0;
  }

  h1:first-of-type {
    break-before: avoid;
    page-break-before: avoid;
  }

  h2, h3, h4 {
    break-after: avoid;
    page-break-after: avoid;
  }

  p, li {
    orphans: 3;
    widows: 3;
  }

  pre, blockquote, figure {
    break-inside: avoid;
    page-break-inside: avoid;
  }

  table {
    break-inside: auto;
    page-break-inside: auto;
  }

  tr {
    break-inside: avoid;
    page-break-inside: avoid;
  }

  pre {
    white-space: pre-wrap;
    word-break: break-word;
    font-size: 8.2pt;
  }

  a { color: #0b4f9c; }

  hr { display: none; }
}
"""


HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="tools/build_book.py">
<title>__TITLE__</title>
<style>
__CSS__
</style>
</head>
<body>
<main class="book">
__BODY__
</main>
</body>
</html>
"""


def slugify(text: str) -> str:
    """Turn a heading into a stable, readable HTML anchor."""
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[-\s]+", "-", text).strip("-")
    return text or "section"


def first_h1(markdown_text: str) -> str:
    match = re.search(r"(?m)^#\s+(.+?)\s*$", markdown_text)
    return match.group(1).strip() if match else ""


def chapter_slug_map(book_dir: Path) -> dict[str, str]:
    """Map chapter file names (and book/ names) to their H1 anchors."""
    mapping: dict[str, str] = {}
    if not book_dir.is_dir():
        return mapping
    for path in sorted(book_dir.glob("*.md")):
        title = first_h1(path.read_text(encoding="utf-8"))
        if not title:
            continue
        slug = slugify(title)
        mapping[path.name] = slug
        mapping[f"book/{path.name}"] = slug
        mapping[f"./book/{path.name}"] = slug
    return mapping


def rewrite_internal_links(markdown_text: str, mapping: dict[str, str], available: set[str]) -> str:
    """Rewrite links to chapter Markdown files as in-document anchors."""
    pattern = re.compile(r"\]\(([^)\s]+\.md)(#[^)]*)?\)")

    def replace(match: re.Match[str]) -> str:
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:")):
            return match.group(0)
        name = Path(target.replace("\\", "/")).name
        slug = mapping.get(name)
        if slug and slug in available:
            return f"](#{slug})"
        return match.group(0)

    return pattern.sub(replace, markdown_text)


def add_h1_ids(rendered: str) -> tuple[str, list[str]]:
    """Add ids to H1 elements so rewritten TOC links resolve."""
    seen: dict[str, int] = {}
    ids: list[str] = []

    def replace(match: re.Match[str]) -> str:
        inner = match.group(1)
        text = re.sub(r"<[^>]+>", "", inner)
        slug = slugify(html.unescape(text))
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        if count:
            slug = f"{slug}-{count + 1}"
        ids.append(slug)
        return f'<h1 id="{slug}">{inner}</h1>'

    return re.sub(r"(?s)<h1>(.*?)</h1>", replace, rendered), ids


def open_experiment_links_in_new_tab(fragment: str) -> str:
    """Open links to the companion figure experiments in a new tab."""
    def replace(match: re.Match[str]) -> str:
        tag = match.group(0)
        if "control-systems-lab/figure-labs/" not in tag:
            return tag
        if re.search(r"\s(?:target|rel)=", tag, flags=re.I):
            return tag
        return tag[:-1] + ' target="_blank" rel="noopener">'

    return re.sub(r"<a\b[^>]*>", replace, fragment, flags=re.I)


def strip_links(fragment: str) -> str:
    """Replace anchors with non-clickable spans, preserving their text."""
    return re.sub(r"<a\b[^>]*>(.*?)</a>", r'<span class="no-link">\1</span>', fragment, flags=re.S | re.I)


def find_browser(explicit: str | None) -> Path | None:
    """Locate Chrome/Edge/Chromium for the PDF print step."""
    if explicit:
        path = Path(explicit).expanduser()
        if path.is_file():
            return path
        print(f"error: browser not found: {path}", file=sys.stderr)
        return None

    env_candidates = [
        os.environ.get("DSH_BOOK_BROWSER"),
        os.environ.get("CHROME_PATH"),
        os.environ.get("EDGE_PATH"),
    ]
    for value in env_candidates:
        if value:
            path = Path(value).expanduser()
            if path.is_file():
                return path

    candidates: list[Path] = []
    if os.name == "nt":
        roots = [
            os.environ.get("ProgramFiles", r"C:\Program Files"),
            os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
            os.environ.get("LocalAppData", ""),
        ]
        for root in filter(None, roots):
            base = Path(root)
            candidates.extend(
                [
                    base / "Microsoft" / "Edge" / "Application" / "msedge.exe",
                    base / "Google" / "Chrome" / "Application" / "chrome.exe",
                ]
            )
    elif sys.platform == "darwin":
        candidates.extend(
            [
                Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
                Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
                Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
            ]
        )
    else:
        for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "microsoft-edge-stable"):
            found = shutil.which(name)
            if found:
                candidates.append(Path(found))

    for candidate in candidates:
        if candidate.is_file():
            return candidate

    for name in ("chrome", "msedge", "chromium", "google-chrome", "microsoft-edge"):
        found = shutil.which(name)
        if found:
            return Path(found)
    return None


def print_pdf(html_path: Path, pdf_path: Path, browser: Path, timeout: int = 180) -> None:
    """Print a local HTML file to PDF with headless Chrome/Edge."""
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    if pdf_path.exists():
        pdf_path.unlink()

    profile = pdf_path.parent / f".book-pdf-{os.getpid()}-{int(time.time())}"
    profile.mkdir(parents=True, exist_ok=True)
    try:
        base_cmd = [
            str(browser),
            "--disable-gpu",
            "--disable-extensions",
            "--no-first-run",
            "--no-default-browser-check",
            "--no-pdf-header-footer",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=8000",
            f"--user-data-dir={profile}",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ]

        errors: list[str] = []
        for headless_flag in ("--headless=new", "--headless"):
            cmd = [base_cmd[0], headless_flag, *base_cmd[1:]]
            try:
                result = subprocess.run(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    timeout=timeout,
                )
            except subprocess.TimeoutExpired as exc:
                errors.append(f"{headless_flag}: timed out after {timeout}s")
                if exc.stdout:
                    errors.append(str(exc.stdout)[-500:])
                if exc.stderr:
                    errors.append(str(exc.stderr)[-500:])
                continue

            # Chrome can return before the PDF is fully flushed.
            for _ in range(50):
                if pdf_path.is_file() and pdf_path.stat().st_size > 1024:
                    return
                time.sleep(0.1)

            detail = (result.stderr or result.stdout or "").strip()
            errors.append(f"{headless_flag}: exit {result.returncode}" + (f"\n{detail[-1500:]}" if detail else ""))

        raise RuntimeError(
            "could not generate PDF with headless Chrome/Edge.\n"
            + "\n".join(errors)
            + "\nPass --browser <path> or set DSH_BOOK_BROWSER."
        )
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def build(
    input_path: Path,
    html_path: Path,
    pdf_path: Path | None,
    title: str | None,
    browser_path: str | None,
    book_dir: Path,
    extra_css: str | None,
    verbose: bool,
    no_links: bool = False,
    math_map: Path | None = None,
    trim: str = "A4",
) -> tuple[Path, Path | None]:
    markdown_text = input_path.read_text(encoding="utf-8")
    if not markdown_text.strip():
        raise ValueError(f"input is empty: {input_path}")

    mapping = chapter_slug_map(book_dir)
    available = {slugify(first_h1(markdown_text))} if first_h1(markdown_text) else set()
    for match in re.finditer(r"(?m)^#\s+(.+?)\s*$", markdown_text):
        available.add(slugify(match.group(1)))
    markdown_text = rewrite_internal_links(markdown_text, mapping, available)

    md = MarkdownIt("commonmark", {"html": True, "breaks": False})
    md.enable(["table", "strikethrough"])
    rendered = md.render(markdown_text)
    rendered, _ = add_h1_ids(rendered)
    # Local build extension: tools/prepare_math.mjs replaces LaTeX with
    # placeholders, and this restores the static MathML after Markdown parsing.
    if math_map:
        replacements = json.loads(math_map.read_text(encoding="utf-8"))
        for token, replacement in replacements.get("tokens", {}).items():
            rendered = rendered.replace(token, replacement)
        rendered = protect_inline_math_punctuation(rendered)
    rendered = open_experiment_links_in_new_tab(rendered)
    if no_links:
        rendered = strip_links(rendered)

    doc_title = title or first_h1(markdown_text) or input_path.stem
    css = DEFAULT_CSS.replace("__PAGE_SIZE__", page_size_css(trim))
    if extra_css:
        css += "\n\n/* User CSS */\n" + Path(extra_css).read_text(encoding="utf-8")

    document = (
        HTML_TEMPLATE.replace("__TITLE__", html.escape(doc_title))
        .replace("__CSS__", css)
        .replace("__BODY__", rendered)
    )
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(document, encoding="utf-8")

    if verbose:
        print(f"HTML: {html_path} ({html_path.stat().st_size / 1024:.1f} KB)")

    if pdf_path is None:
        return html_path, None

    browser = find_browser(browser_path)
    if browser is None:
        raise RuntimeError(
            "could not find Chrome, Edge, or Chromium for PDF generation.\n"
            "Pass --browser <path>, set DSH_BOOK_BROWSER, or use --no-pdf."
        )

    if verbose:
        print(f"Browser: {browser}")
        print(f"PDF: {pdf_path}")

    print_pdf(html_path, pdf_path, browser)
    if not pdf_path.is_file() or pdf_path.stat().st_size <= 1024:
        raise RuntimeError(f"PDF was not produced: {pdf_path}")
    return html_path, pdf_path


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render the compiled DSH book to a single HTML file and a single PDF.",
    )
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help=f"Markdown input (default: {DEFAULT_INPUT.name})")
    parser.add_argument("--html", type=Path, default=DEFAULT_HTML, help=f"HTML output (default: {DEFAULT_HTML.name})")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF, help=f"PDF output (default: {DEFAULT_PDF.name})")
    parser.add_argument("--title", help="HTML/PDF title (default: the first H1)")
    parser.add_argument("--browser", help="Path to Chrome/Edge/Chromium")
    parser.add_argument("--book-dir", type=Path, default=ROOT / "book", help="Chapter directory used to resolve internal links")
    parser.add_argument("--css", help="Extra CSS file appended to the built-in print stylesheet")
    parser.add_argument(
        "--trim",
        default="A4",
        help="Print trim in CSS terms: A4, A5, Letter, or WxH inches (default: A4)",
    )
    parser.add_argument(
        "--math-map",
        type=Path,
        help="JSON token-to-html map produced by tools/prepare_math.mjs",
    )
    parser.add_argument("--no-pdf", action="store_true", help="Write HTML only")
    parser.add_argument("--no-links", action="store_true", help="Remove all hyperlinks from HTML/PDF (KDP interior)")
    parser.add_argument("--verbose", action="store_true", help="Print paths and browser details")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    input_path = args.input.expanduser().resolve()
    html_path = args.html.expanduser().resolve()
    pdf_path = None if args.no_pdf else args.pdf.expanduser().resolve()

    if not input_path.is_file():
        print(f"error: input not found: {input_path}", file=sys.stderr)
        return 1

    try:
        html_out, pdf_out = build(
            input_path=input_path,
            html_path=html_path,
            pdf_path=pdf_path,
            title=args.title,
            browser_path=args.browser,
            book_dir=args.book_dir.expanduser().resolve(),
            extra_css=args.css,
            verbose=args.verbose,
            no_links=args.no_links,
            math_map=args.math_map.expanduser().resolve() if args.math_map else None,
            trim=args.trim,
        )
    except Exception as exc:  # noqa: BLE001 - CLI boundary
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"HTML: {html_out}")
    if pdf_out:
        print(f"PDF:  {pdf_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
