"""Give every blog post the portfolio's look.

Runs after every `quarto render` (see `post-render` in _quarto.yml).
For each _site/blogs/*.html it adds blogs/theme/blog-theme.css and
blog-theme.js just before </head>. The source files in blogs/ are left
exactly as rendered, so a post can be replaced by a fresh render at any time.
"""
import hashlib
import pathlib

from head_end import head_end

SITE_BLOGS = pathlib.Path(__file__).resolve().parent.parent / "_site" / "blogs"
MARKER = "<!-- portfolio-blog-theme -->"


def version(name: str) -> str:
    """Short content hash, so browsers fetch the file again when it changes."""
    return hashlib.sha1((SITE_BLOGS / "theme" / name).read_bytes()).hexdigest()[:8]


TAGS = (MARKER
        + f'<link rel="stylesheet" href="theme/blog-theme.css?v={version("blog-theme.css")}">'
        + f'<script src="theme/blog-theme.js?v={version("blog-theme.js")}"></script>')

done = 0
for page in sorted(SITE_BLOGS.glob("*.html")):
    # Work on raw bytes: posts embed large JavaScript libraries (e.g. Mermaid)
    # whose string literals contain lone carriage returns, and any newline
    # translation would break them.
    data = page.read_bytes()
    if MARKER.encode() in data:
        continue
    at = head_end(data)
    if at < 0:
        print(f"[blog-theme] {page.name}: no </head>, skipped")
        continue
    page.write_bytes(data[:at] + TAGS.encode() + data[at:])
    done += 1
print(f"[blog-theme] themed {done} post(s)")
