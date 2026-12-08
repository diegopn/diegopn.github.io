# Technical Blueprint

## Purpose and scope
This repository publishes a multilingual personal website with portfolio, research, resume, and long-form article sections.

## Site structure
- _config.yml defines site identity, URLs, metadata defaults, and author links.
- _layouts/ supplies shared page and article layouts.
- _includes/ contains localized navigation, metadata, structured data, and shared fragments.
- _data/ stores shared site content.
- blog/ contains Portuguese article pages; _posts/en/ and _posts/es/ hold translated posts.
- en/ and es/ contain localized landing and section pages.
- projetos/ and pesquisa/ contain project and research case pages.
- assets/ holds styles, scripts, icons, images, and illustrations.
- .github/ holds repository metadata and funding information.

## Rendering and localization
Jekyll builds pages from layouts, includes, front matter, and localized content. Language routes share the theme and navigation while preserving equivalent destinations. Compatibility pages retain selected older URLs.

## Maintenance
Keep public claims aligned with linked projects and research evidence. Update shared components for common navigation and metadata; use page front matter for localized content and route relationships.
