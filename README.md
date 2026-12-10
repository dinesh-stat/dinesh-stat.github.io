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
external-posts.yml   older posts that still live on the old site
posts/               one folder per post:    posts/<slug>/index.qmd
projects/            one folder per project: projects/<slug>/index.qmd
_templates/          copy-and-edit templates for a post and a project
assets/              favicon, social preview card, profile photo
styles/              light and dark themes (navy accent)
```

## Preview locally

```bash
quarto preview
```

This opens the site in a browser and reloads it when you save a file.

## Add a blog post

1. Copy the template folder and give it a short, lowercase name:

   ```bash
   cp -r _templates/post posts/kaplan-meier-basics
   ```

2. Edit `posts/kaplan-meier-basics/index.qmd`: set `title`, `description`, `date`
   and `categories`, then write the post. Put any images in the same folder.
3. Give every image alt text (`fig-alt:` for R plots, `![alt text](file.png)` for
   pictures).
4. Delete the `draft: true` line, then preview with `quarto preview`.

The post appears on the Blog page and in "Latest posts" on the home page.
Because `freeze: auto` is on, R code runs only when that post changes. The
results are saved in `_freeze/`, so **commit `_freeze/`** along with the post.

### Moving an old post over

The four older posts are listed in `external-posts.yml` and link to the old site.
To move one, create its folder under `posts/` with the same title and date, then
delete its entry from `external-posts.yml`.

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
