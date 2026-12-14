"""Give every blog post the portfolio's look.

Runs after every `quarto render` (see `post-render` in _quarto.yml).
For each _site/blogs/*.html it adds blogs/theme/blog-theme.css and
blog-theme.js just before </head>. The source files in blogs/ are left
exactly as rendered, so a post can be replaced by a fresh render at any time.
"""
import pathlib

SITE_BLOGS = pathlib.Path(__file__).resolve().parent.parent / "_site" / "blogs"
MARKER = "<!-- portfolio-blog-theme -->"
TAGS = (MARKER
        + '<link rel="stylesheet" href="theme/blog-theme.css">'
        + '<script src="theme/blog-theme.js"></script>')

done = 0
for page in sorted(SITE_BLOGS.glob("*.html")):
    text = page.read_text(encoding="utf-8")
    if MARKER in text:
        continue
    at = text.lower().rfind("</head>")
    if at < 0:
        print(f"[blog-theme] {page.name}: no </head>, skipped")
        continue
    page.write_text(text[:at] + TAGS + text[at:], encoding="utf-8", newline="")
    done += 1
print(f"[blog-theme] themed {done} post(s)")
