(() => {
  const list = document.querySelector("[data-project-pagination-list]");
  const controls = document.querySelector("[data-project-pagination-controls]");
  if (!list || !controls) return;

  const items = Array.from(list.querySelectorAll("[data-project-item]"));
  const pageSize = Math.max(1, Number(list.dataset.pageSize) || 6);
  const pageCount = Math.ceil(items.length / pageSize);
  if (pageCount <= 1) return;

  const status = controls.querySelector("[data-project-pagination-status]");
  const pages = controls.querySelector("[data-project-pagination-pages]");
  const previous = controls.querySelector("[data-project-pagination-previous]");
  const next = controls.querySelector("[data-project-pagination-next]");
  if (!status || !pages || !previous || !next) return;
  const compactViewport = window.matchMedia("(max-width: 759px)");
  const language = document.documentElement.lang.toLowerCase();
  const spanish = language.startsWith("es");
  const english = language.startsWith("en");
  const labels = spanish
    ? { page: "Página", showing: "Mostrando", of: "de", projects: "proyectos" }
    : english
      ? { page: "Page", showing: "Showing", of: "of", projects: "projects" }
      : { page: "Página", showing: "Mostrando", of: "de", projects: "projetos" };

  let currentPage = 1;
  function addPageButton(page) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "work-pagination-page";
    button.textContent = String(page);
    button.setAttribute("aria-label", `${labels.page} ${page}`);
    if (page === currentPage) button.setAttribute("aria-current", "page");
    button.addEventListener("click", () => renderPage(page));
    pages.append(button);
  }

  function renderPageNumbers() {
    const compact = compactViewport.matches;
    const visiblePages = pageCount <= (compact ? 5 : 7)
      ? Array.from({ length: pageCount }, (_, index) => index + 1)
      : compact
        ? [1, currentPage, pageCount]
        : [1, currentPage - 1, currentPage, currentPage + 1, pageCount];
    const pageNumbers = [...new Set(visiblePages.filter(page => page >= 1 && page <= pageCount))]
      .sort((a, b) => a - b);

    pages.replaceChildren();
    let lastPage = 0;

    pageNumbers.forEach(page => {
      const gap = page - lastPage;
      if (lastPage && gap === 2) addPageButton(lastPage + 1);
      else if (lastPage && gap > 2) {
        const ellipsis = document.createElement("span");
        ellipsis.className = "work-pagination-ellipsis";
        ellipsis.setAttribute("aria-hidden", "true");
        ellipsis.textContent = "…";
        pages.append(ellipsis);
      }

      addPageButton(page);
      lastPage = page;
    });
  }

  function renderPage(page) {
    currentPage = Math.min(pageCount, Math.max(1, page));
    const first = (currentPage - 1) * pageSize;
    const last = Math.min(first + pageSize, items.length);

    items.forEach((item, index) => {
      item.hidden = index < first || index >= last;
    });

    renderPageNumbers();

    previous.disabled = currentPage === 1;
    next.disabled = currentPage === pageCount;
    status.textContent = `${labels.showing} ${first + 1}–${last} ${labels.of} ${items.length} ${labels.projects}`;
  }

  previous.addEventListener("click", () => renderPage(currentPage - 1));
  next.addEventListener("click", () => renderPage(currentPage + 1));
  if (compactViewport.addEventListener) compactViewport.addEventListener("change", renderPageNumbers);
  else compactViewport.addListener(renderPageNumbers);
  controls.hidden = false;
  renderPage(1);
})();
