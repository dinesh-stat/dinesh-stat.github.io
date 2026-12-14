"""Remove scheduled (future-dated) posts from the rendered site.

_quarto.yml copies everything under blogs/ into _site, so without this a
scheduled post's HTML and image would be reachable by URL before its date.
Runs after rendering (see post-render in _quarto.yml).
"""
import json
import pathlib

from build_blogs import BLOGS, is_future

SITE = pathlib.Path(__file__).resolve().parent.parent / "_site" / "blogs"


def main():
    entries = json.loads((BLOGS / "blogs.json").read_text(encoding="utf-8"))
    removed = 0
    for entry in entries:
        if not entry.get("date") or not is_future(entry):
            continue
        for name in (entry.get("file"), entry.get("image")):
            if name and (SITE / name).is_file():
                (SITE / name).unlink()
                removed += 1
    # The post list itself would reveal scheduled titles and dates; the site does not need it.
    if (SITE / "blogs.json").is_file():
        (SITE / "blogs.json").unlink()
        removed += 1
    print(f"[hide_future] removed {removed} files of scheduled posts from _site/blogs")


if __name__ == "__main__":
    main()
