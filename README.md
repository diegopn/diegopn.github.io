<p align="center">
  <a href="https://diegopn.github.io/">
    <img src="assets/icons/favicon-boina-risograph.png" alt="Portfolio site favicon" width="112" />
  </a>
</p>

<h1 align="center">Diego Pereira do Nascimento</h1>

<p align="center">Software engineering across digital products, team projects, desktop applications, and applied research.</p>

<p align="center">
  <a href="https://diegopn.github.io/">Website</a> ·
  <a href="https://diegopn.github.io/curriculo/">Resume</a> ·
  <a href="https://diegopn.github.io/projetos/">Projects</a> ·
  <a href="https://diegopn.github.io/pesquisa/">Research</a> ·
  <a href="https://diegopn.github.io/blog/">Blog</a>
</p>

<p align="center">
  <a href="https://jekyllrb.com/"><img alt="Jekyll" src="https://img.shields.io/badge/Jekyll-CC0000?style=for-the-badge&logo=jekyll&logoColor=white"></a>
  <a href="https://pages.github.com/"><img alt="GitHub Pages" src="https://img.shields.io/badge/GitHub%20Pages-222222?style=for-the-badge&logo=githubpages&logoColor=white"></a>
  <img alt="Portuguese, English, and Spanish" src="https://img.shields.io/badge/PT%20%E2%80%A2%20EN%20%E2%80%A2%20ES-2948C7?style=for-the-badge">
</p>

- Presents professional experience in Software Engineering, product development, and technical leadership.
- Documents desktop applications, web projects, and applied research through dedicated pages.
- Publishes long-form articles with illustrations, diagrams, tables, sources, and in-article navigation.
- Provides Portuguese, English, and Spanish versions, with shared theme and language preferences.

## Site sections

| Section | Portuguese | English | Spanish |
| --- | --- | --- | --- |
| Home | [Portfolio](https://diegopn.github.io/) | [Home](https://diegopn.github.io/en/) | [Inicio](https://diegopn.github.io/es/) |
| Resume | [Currículo](https://diegopn.github.io/curriculo/) | [Resume](https://diegopn.github.io/en/resume/) | [Currículum](https://diegopn.github.io/es/curriculum/) |
| Projects | [Projetos](https://diegopn.github.io/projetos/) | [Projects](https://diegopn.github.io/en/projects/) | [Proyectos](https://diegopn.github.io/es/proyectos/) |
| Research | [Pesquisa](https://diegopn.github.io/pesquisa/) | [Research](https://diegopn.github.io/en/research/) | [Investigación](https://diegopn.github.io/es/investigacion/) |
| Blog | [Blog](https://diegopn.github.io/blog/) | [Blog](https://diegopn.github.io/en/blog/) | [Blog](https://diegopn.github.io/es/blog/) |

## Repository structure

- `index.html`, `curriculo/`, `projetos/`, `pesquisa/`, and `blog/` contain the Portuguese home and main sections.
- `projetos/<slug>/` contains individual cases for desktop applications, websites, and platforms.
- `pesquisa/<slug>/` contains study pages describing the question, method, evidence, results, and limitations.
- `en/` and `es/` contain the translated home and section pages.
- `_posts/en/` and `_posts/es/` contain translated long-form articles; Portuguese article pages are in `blog/<slug>/`.
- `_layouts/site.html` provides the shared Jekyll layout for pages that use it. `_includes/localized-header.html` and `_includes/localized-footer.html` hold the localized shared navigation and footer.
- `_layouts/localized-post.html` provides the article layout, including its table of contents and featured media.
- `_includes/` also contains shared metadata, structured data, social preview, and analytics components.
- `assets/` contains site styles, scripts, the favicon, identity artwork, project images, and research and article illustrations.
- `assets/site.css` is the canonical stylesheet. After editing its page-family sections, regenerate the route bundles with `python3 tools/build_css_bundles.py`; verify them with `python3 tools/build_css_bundles.py --check`.
- The shared `.container` limits the outer content grid to 1340 CSS pixels, with responsive viewport gutters. Heroes, section navigation, content sections and footers use this same grid; side navigation and article/case content share it, with article and project-case body text using the full available reading column, aligned with its figures and tables. Blog and project-case reading layouts share a 200–250px sidebar and a 28–56px column gap; below 1040px they use one column.
- `_config.yml` defines the site URL, author metadata, permalinks, schema defaults, and social preview image.
- `contato/`, `trajetoria/`, and selected older article URLs remain as compatibility redirects.
- `sitemap.xml` and `robots.txt` are served from the repository root.
- `google61e14b48ea7499e3.html` is the Search Console verification file; keep it at the repository root.

### Shared pages and localization

Pages using `_layouts/site.html` reuse the same header and footer includes. Their `lang` and `translations` front matter determine the interface language and equivalent language-switcher destinations. Update the includes to change shared navigation or footer content in those pages.

Some Portuguese landing and index pages currently contain their own complete HTML instead of using the shared layout. When editing those pages, keep their navigation, footer, metadata, theme, and language behavior aligned with the shared components. New pages should use the shared layout where their design allows it.

## Branch and publishing flow

- `develop` is the working branch for site changes.
- Open a pull request from `develop` to `main` for review and merge.
- `main` is protected, requires pull requests, and rejects force pushes and branch deletion.
- GitHub Pages builds the Jekyll site from the repository root on `main`; merging to `main` triggers a new published build.
- Check the “pages build and deployment” run after each merge to confirm that publication completed.
- Changes on `develop` are not published to the live site.

## Search, analytics, and sharing

- `_includes/analytics.html` loads Google Analytics.
- `_includes/meta-tags.html` and `_includes/structured-data.html` provide page metadata and structured data.
- `sitemap.xml` and `robots.txt` support search indexing; keep both at the repository root.
- `_config.yml` points social cards to `assets/images/social-preview.png`.
- Keep the Search Console verification file at the root when reorganizing files.

### Technical search validation

- Only localized, indexable content is included in the XML sitemap, with canonical URLs, explicit content dates and reciprocal language alternatives. Public redirects, repository documentation and stylesheets are excluded.
- The shared metadata and JSON-LD distinguish author profiles, articles, case-study reports, software/research entities, collections and breadcrumbs. Case-study authorship does not imply sole authorship of a team product.
- Article bylines point to the appropriate language profile. Locale-specific search titles, descriptions, topical navigation, contextual links and visible citations are maintained in `_data/content_discovery.json`. The multilingual `llms.txt` index is generated from the same content inventory, grouped by topic. This index is supplementary, not a Google ranking signal.
- After a Jekyll build, run `python3 tools/audit_seo.py _site` to validate every canonical URL, language cluster, metadata, JSON-LD graph, internal resource and anchor, and the machine-readable index. Linked project subsites are deployed independently and should be checked on their public URLs.
- After deployment, verify the public sitemap response and Search Console's sitemap/indexing reports. Indexing and ranking remain search-engine decisions.


### Editorial discovery and release checks

- Each Portuguese canonical identifies its translated content cluster. The editorial inventory assigns specific search intent, locale-specific copy and only relevant related links. It does not claim that keywords have a measured search volume.
- The page title can differ from its on-page heading; titles stay concise while the full heading and substantive article remain intact. Research reports link to their real protocols and articles identify the author.
- Citations in structured data must be visible in the article or research report. Software source code is marked separately for public repositories; client work is never attributed as sole authorship.
- Responsive WebP derivatives of genuine case screenshots reduce transfers on smaller devices without replacing the original evidence. Variant paths and actual widths are in `_data/evidence_image_variants.json`.
- The SEO and site validation workflow runs on pushes and pull requests for the two publishing branches. It builds with the GitHub Pages Jekyll action and checks the rendered site, including unique titles/descriptions, canonical language groups, locale-matched contextual links, and schema citations against visible links.
- Search rankings, indexing, backlink acquisition and field Core Web Vitals remain external outcomes. Use lab reports to optimize controlled resources, not as a guarantee of field performance.
