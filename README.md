# dinesh-stat.github.io

Personal portfolio and blog of Dineshkumar M. It is built with [Quarto](https://quarto.org)
and served by GitHub Pages at <https://dinesh-stat.github.io>.

## What you need

- [Quarto](https://quarto.org/docs/get-started/) 1.4 or newer
- R, plus the packages a post uses (only for posts with R code)
- Git, and this repository cloned locally

## Folder layout

```
_quarto.yml          site settings: navbar, themes, SEO, freeze
index.qmd            Home page
blog.qmd             Blog listing (newest first, categories, search)
projects.qmd         Projects listing
blogs/               your blog HTML files, pictures and blogs.json
_scripts/            build_blogs.py: turns blogs.json into blog pages
posts/               one folder per post:    posts/<slug>/index.qmd
projects/            one folder per project: projects/<slug>/index.qmd
_templates/          copy-and-edit templates for a post and a project
assets/              favicon, social card, profile photo (profile.jpg)
styles/              light and dark themes (navy accent)
```

## Preview locally

```bash
quarto preview
```

This opens the site in a browser and reloads it when you save a file.

## Add a blog post (HTML or RPubs file)

Most posts are HTML files, such as a page you published on RPubs or an
R Markdown / Quarto page you rendered yourself.

1. Put the HTML file in `blogs/`, for example `blogs/kaplan-meier-basics.html`.
   For an RPubs post, open it on rpubs.com and save the page, or copy the
   `.html` you knitted in RStudio.
2. Optional: put a card picture in `blogs/images/`, for example
   `blogs/images/kaplan-meier-basics.png`.
3. Add an entry to `blogs/blogs.json`:

   ```json
   {
     "slug": "kaplan-meier-basics",
     "title": "Kaplan-Meier Basics",
     "date": "2026-12-20",
     "description": "One or two sentences shown on the card.",
     "categories": ["Statistics", "Survival analysis"],
     "type": "rpubs",
     "file": "kaplan-meier-basics.html",
     "image": "images/kaplan-meier-basics.png",
     "image_alt": "What the picture shows."
   }
   ```

   - `slug`: short, lowercase, no spaces. It becomes the address `/posts/<slug>/`.
   - `file` and `image` are paths inside `blogs/`.
   - `type` is a label for you (`rpubs` or `html`); it does not change anything.
   - Add `"draft": true` to hide a post while you work on it.
4. Run `quarto preview` (or `quarto render`).

Before every render, `_scripts/build_blogs.py` reads `blogs/blogs.json` and
writes `posts/<slug>/index.qmd` for each entry. That page shows your HTML file
full-height inside the site, and the post appears on the Blog page, the home
page, the categories and the RSS feed. Do not edit those generated pages: edit
the JSON and render again. An entry whose HTML file is missing is skipped, with
a message in the render output. Everything (pages, HTML files, pictures) is
served from GitHub Pages; nothing is loaded from another site.

## Write a post directly in Quarto

1. Copy the template folder and give it a short, lowercase name:

   ```bash
   cp -r _templates/post posts/kaplan-meier-basics
   ```

2. Edit `posts/kaplan-meier-basics/index.qmd`: set `title`, `description`, `date`
   and `categories`, then write the post. Put any images in the same folder.
3. Give every image alt text (`fig-alt:` for R plots, `![alt text](file.png)` for
   pictures).
4. Delete the `draft: true` line, then preview with `quarto preview`.

Because `freeze: auto` is on, R code runs only when that post changes. The
results are saved in `_freeze/`, so **commit `_freeze/`** along with the post.

## Add a project

1. `cp -r _templates/project projects/<project-name>`
2. Fill in Problem, Data, Method, Result and Code. Use only public or synthetic
   data. Set `featured: true` to show it on the home page (up to 3 are shown).
3. Delete `draft: true`.
4. When you add the first project, open `_quarto.yml`: delete the
   `"!projects.qmd"` line under `render:` and uncomment the **Projects** link.
   In `index.qmd`, uncomment the `featured-projects` listing in the front matter
   and the "Featured projects" section in the body.

## Add experience, education and a photo

Open `index.qmd`, where the commented blocks show where each one goes:

- **Photo:** save it as `assets/profile.jpg` and use the `<img>` line in the
  comment. Write alt text that describes the photo.
- **Experience / Education:** uncomment the block and add one `timeline-item`
  per entry, newest first.

## Publish

The first time only, after this repository has been pushed to GitHub:

```bash
quarto publish gh-pages
```

This renders the site, pushes it to a `gh-pages` branch, and sets up GitHub
Pages. Then, in the repository's **Settings → Pages**, check that the source is
the `gh-pages` branch, `/ (root)`.

After that, publish any change with the same command:

```bash
quarto publish gh-pages
```

Commit and push your source files (including `_freeze/`) to `main` as usual;
`_site/` is not committed.
