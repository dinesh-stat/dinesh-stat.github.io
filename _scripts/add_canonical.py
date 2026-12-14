"""Search and sharing fixes applied to _site after every render.

Runs after each `quarto render` (see `post-render` in _quarto.yml):
- adds <link rel="canonical">, og:url and og:type to every page
  (og:type "article" for posts and projects, "website" otherwise);
- gives the raw blog files in blogs/*.html a canonical tag pointing to
  their post page (posts/<slug>/), so search engines index that page;
- removes Quarto's own title headers from the home page, whose hero
  already holds the page's only <h1>;
- rewrites sitemap.xml so its addresses match the canonical ones
  (".../" instead of ".../index.html").
Pages that already have a canonical tag are left alone.
"""
import json
import pathlib
import re

from head_end import head_end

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
    # Work on the exact bytes: blog posts embed JavaScript libraries (e.g.
    # Mermaid) with lone carriage returns and "</head>" inside strings.
    data = path.read_bytes()
    at = head_end(data)
    if at < 0 or b'rel="canonical"' in data[:at]:
        continue
    html = data.decode("utf-8")
    url = page_url(rel)
    tags = f'<link rel="canonical" href="{url}">\n'
    if rel not in blog_pages and 'property="og:url"' not in html:
        tags += f'<meta property="og:url" content="{url}">\n'
    if rel not in blog_pages and 'property="og:type"' not in html:
        kind = "article" if re.match(r"(posts|projects)/[^/]+/index\.html$", rel) else "website"
        tags += f'<meta property="og:type" content="{kind}">\n'
    if 'class="hero"' in html:
        html = re.sub(r'<header id="title-block-header"[^>]*>.*?</header>\s*', "", html, flags=re.S)
        data = html.encode("utf-8")
        at = head_end(data)
    path.write_bytes(data[:at] + tags.encode("utf-8") + data[at:])
    changed += 1
print(f"[canonical] tagged {changed} pages")

sitemap = SITE / "sitemap.xml"
if sitemap.is_file():
    xml = sitemap.read_text(encoding="utf-8")
    fixed = re.sub(r"(<loc>[^<]*/)index\.html(</loc>)", r"\1\2", xml)
    if fixed != xml:
        sitemap.write_text(fixed, encoding="utf-8", newline="")
        print("[canonical] sitemap addresses now match the canonical ones")
