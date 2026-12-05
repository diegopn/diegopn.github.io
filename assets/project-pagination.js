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
  const language = document.documentElement.lang.toLowerCase();
  const spanish = language.startsWith("es");
  const english = language.startsWith("en");
  const labels = spanish
    ? { page: "Página", showing: "Mostrando", of: "de", projects: "proyectos" }
    : english
      ? { page: "Page", showing: "Showing", of: "of", projects: "projects" }
      : { page: "Página", showing: "Mostrando", of: "de", projects: "projetos" };

  let currentPage = 1;
  const pageButtons = Array.from({ length: pageCount }, (_, index) => {
    const page = index + 1;
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = String(page);
    button.setAttribute("aria-label", `${labels.page} ${page}`);
    button.addEventListener("click", () => renderPage(page));
    pages.append(button);
    return button;
  });

  function renderPage(page) {
    currentPage = Math.min(pageCount, Math.max(1, page));
    const first = (currentPage - 1) * pageSize;
    const last = Math.min(first + pageSize, items.length);

    items.forEach((item, index) => {
      item.hidden = index < first || index >= last;
    });

    pageButtons.forEach((button, index) => {
      if (index + 1 === currentPage) button.setAttribute("aria-current", "page");
      else button.removeAttribute("aria-current");
    });

    previous.disabled = currentPage === 1;
    next.disabled = currentPage === pageCount;
    status.textContent = `${labels.showing} ${first + 1}–${last} ${labels.of} ${items.length} ${labels.projects}`;
  }

  previous.addEventListener("click", () => renderPage(currentPage - 1));
  next.addEventListener("click", () => renderPage(currentPage + 1));
  controls.hidden = false;
  renderPage(1);
})();
