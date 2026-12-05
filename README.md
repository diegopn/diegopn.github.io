# Diego Pereira do Nascimento — Portfolio

Personal site presenting software engineering work across digital products, desktop applications, team projects, applied research, and writing.

## Visit

- [Portfolio](https://diegopn.github.io/)
- [Curriculum](https://diegopn.github.io/curriculo/)
- [Projects](https://diegopn.github.io/projetos/)
- [Research](https://diegopn.github.io/pesquisa/)
- [Blog](https://diegopn.github.io/blog/)

## Site structure

- `index.html`: portfolio overview and contact section.
- `curriculo/`: professional experience, education, capabilities, and selected work.
- `projetos/`: application cases and web project records.
- `pesquisa/`: research overview and individual study pages.
- `blog/`: three long-form articles.
- `trajetoria/`: professional timeline.
- `assets/`: styles, scripts, illustrations, project icons, and preview image.
- `_includes/`: analytics and shared search/social metadata.
- `sitemap.xml` and `robots.txt`: search indexing.
- `google61e14b48ea7499e3.html`: Search Console verification file; keep it at the repository root.

## Build and preview

GitHub Pages builds the Jekyll site from the repository root. To preview locally, install Jekyll and run:

```sh
jekyll serve
```

Then open `http://127.0.0.1:4000/`.

## Branch and publishing flow

- `develop` is the working branch for site changes.
- Open a pull request from `develop` to `main` for review and merge.
- `main` is protected and requires pull requests; force pushes and branch deletion are disabled.
- GitHub Pages publishes from `main` at `/` only. Changes on `develop` do not publish the site.

## Search and analytics

The existing Google Analytics measurement remains in `_includes/analytics.html`. The site metadata uses `assets/images/social-preview.png` for link previews, and GitHub's repository social preview uses the same image. Keep the Search Console verification file and sitemap at the root.
