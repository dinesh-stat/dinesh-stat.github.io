"""Add <link rel="canonical"> and og:url to every page in _site.

Runs after each `quarto render` (see `post-render` in _quarto.yml).
The raw blog files in blogs/*.html get a canonical tag pointing to their
post page (posts/<slug>/), so search engines index the post page instead
of the bare copy. Pages that already have a canonical tag are left alone.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
site_url = re.search(r'site-url:\s*"?([^"\s]+)', (ROOT / "_quarto.yml").read_text(encoding="utf-8")).group(1).rstrip("/")

# blogs/<file>.html -> posts/<slug>/
blog_pages = {}
blogs_json = ROOT / "blogs" / "blogs.json"
if blogs_json.is_file():
    for e in json.loads(blogs_json.read_text(encoding="utf-8")):
        if e.get("file") and e.get("slug"):
            blog_pages["blogs/" + e["file"]] = f"posts/{e['slug']}/"


def page_url(rel):
    if rel in blog_pages:
        return f"{site_url}/{blog_pages[rel]}"
    if rel == "index.html":
        return site_url + "/"
    if rel.endswith("/index.html"):
        return f"{site_url}/{rel[:-len('index.html')]}"
    return f"{site_url}/{rel}"


changed = 0
for path in SITE.rglob("*.html"):
    rel = path.relative_to(SITE).as_posix()
    if rel.startswith("site_libs/"):
        continue
    html = path.read_text(encoding="utf-8")
    if 'rel="canonical"' in html or "</head>" not in html:
        continue
    url = page_url(rel)
    tags = f'<link rel="canonical" href="{url}">\n'
    if rel not in blog_pages and 'property="og:url"' not in html:
        tags += f'<meta property="og:url" content="{url}">\n'
    html = html.replace("</head>", tags + "</head>", 1)
    path.write_text(html, encoding="utf-8", newline="")
    changed += 1
print(f"[canonical] tagged {changed} pages")
