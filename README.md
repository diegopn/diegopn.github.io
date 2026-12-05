# Diego Pereira do Nascimento — Portfolio

Personal site presenting software engineering work across digital products, desktop applications, team projects, applied research, and writing.

## Visit

- [Portfolio](https://diegopn.github.io/)
- [Curriculum](https://diegopn.github.io/curriculo/)
- [Projects](https://diegopn.github.io/projetos/)
- [Research](https://diegopn.github.io/pesquisa/)
- [Blog](https://diegopn.github.io/blog/)

## Site structure

- `index.html`: Portuguese homepage and contact section.
- `curriculo/`, `projetos/`, and `pesquisa/`: Portuguese curriculum, project cases, and research pages.
- `blog/`: Portuguese blog index and five canonical articles.
- `en/` and `es/`: English and Spanish versions of the homepage, curriculum, projects, research, and blog.
- `_posts/en/` and `_posts/es/`: localized versions of the three translated articles.
- `_layouts/site.html`: shared layout for localized pages; `_layouts/localized-post.html` renders translated articles.
- `_layouts/redirect.html`: shared layout for old URLs retained as redirects.
- `_includes/`: shared analytics, metadata, structured data, and localized header and footer.
- `assets/`: stylesheets, scripts, current illustrations, project images, icons, and social preview.
- `contato/`, `trajetoria/`, and selected older blog slugs: compatibility redirects excluded from the sitemap.
- `sitemap.xml` and `robots.txt`: search indexing endpoints.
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

Google Analytics is included in `_includes/analytics.html`. The site metadata and GitHub repository social preview use `assets/images/social-preview.png`. Keep the Search Console verification file and sitemap at the root.
