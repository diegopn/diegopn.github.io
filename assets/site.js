const pathname = window.location.pathname.replace(/\/$/, "") || "/";
const siteHeader = document.querySelector("[data-site-header]");
const themeToggle = document.querySelector("[data-theme-toggle]");

const applyTheme = (theme, persist = false) => {
  const isDark = theme === "dark";
  document.documentElement.dataset.theme = isDark ? "dark" : "light";
  document.documentElement.style.colorScheme = isDark ? "dark" : "light";

  document.querySelectorAll("[data-brand-mark]").forEach((image) => {
    image.src = isDark ? image.dataset.logoDark : image.dataset.logoLight;
  });

  document.querySelectorAll("[data-site-icon]").forEach((icon) => {
    icon.href = isDark ? icon.dataset.iconDark : icon.dataset.iconLight;
  });

  const themeColor = document.querySelector("[data-theme-color]");
  if (themeColor) themeColor.content = isDark ? "#202a2b" : "#ffffff";

  if (themeToggle) {
    const actionLabel = isDark ? "Ativar modo claro" : "Ativar modo escuro";
    themeToggle.setAttribute("aria-label", "Alternar tema claro e escuro");
    themeToggle.setAttribute("aria-pressed", String(isDark));
    themeToggle.title = actionLabel;
  }

  if (persist) {
    try {
      localStorage.setItem("personal-site-theme", isDark ? "dark" : "light");
    } catch {
      // The selected theme remains active for this page when storage is unavailable.
    }
  }
};

applyTheme(document.documentElement.dataset.theme === "dark" ? "dark" : "light");
themeToggle?.addEventListener("click", () => {
  applyTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark", true);
});

document.querySelectorAll("[data-site-link]").forEach((link) => {
  const href = link.getAttribute("href").replace(/\/$/, "") || "/";
  if (href === pathname || (href !== "/" && pathname.startsWith(`${href}/`))) {
    link.setAttribute("aria-current", "page");
  }
});

document.querySelectorAll("[data-year]").forEach((node) => {
  node.textContent = new Date().getFullYear();
});

if (siteHeader) {
  const menuToggle = siteHeader.querySelector("[data-menu-toggle]");
  const menuLabel = siteHeader.querySelector("[data-menu-label]");
  const primaryNavigation = siteHeader.querySelector("[data-primary-navigation]");
  const closeMobileMenu = () => {
    siteHeader.classList.remove("is-menu-open");
    if (menuToggle) {
      menuToggle.setAttribute("aria-expanded", "false");
      menuToggle.setAttribute("aria-label", "Abrir menu de navegação");
    }
    if (menuLabel) menuLabel.textContent = "Menu";
  };

  if (menuToggle && primaryNavigation) {
    menuToggle.addEventListener("click", () => {
      const isOpening = menuToggle.getAttribute("aria-expanded") !== "true";
      siteHeader.classList.toggle("is-menu-open", isOpening);
      siteHeader.classList.remove("is-nav-hidden");
      menuToggle.setAttribute("aria-expanded", String(isOpening));
      menuToggle.setAttribute("aria-label", isOpening ? "Fechar menu de navegação" : "Abrir menu de navegação");
      if (menuLabel) menuLabel.textContent = isOpening ? "Fechar" : "Menu";
    });

    primaryNavigation.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", closeMobileMenu);
    });

    document.addEventListener("click", (event) => {
      if (siteHeader.classList.contains("is-menu-open") && !siteHeader.contains(event.target)) {
        closeMobileMenu();
      }
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && siteHeader.classList.contains("is-menu-open")) {
        closeMobileMenu();
        menuToggle.focus();
      }
    });

    window.addEventListener("resize", () => {
      if (window.innerWidth >= 960) closeMobileMenu();
    }, { passive: true });
  }

  let previousScrollY = window.scrollY;
  let directionDistance = 0;

  const updateNavigationVisibility = () => {
    const currentScrollY = window.scrollY;
    if (siteHeader.classList.contains("is-menu-open")) {
      siteHeader.classList.remove("is-nav-hidden");
      previousScrollY = currentScrollY;
      directionDistance = 0;
      return;
    }
    const scrollDelta = currentScrollY - previousScrollY;

    if (scrollDelta !== 0) {
      directionDistance = Math.sign(scrollDelta) === Math.sign(directionDistance)
        ? directionDistance + scrollDelta
        : scrollDelta;
    }

    if (currentScrollY < 48 || directionDistance < -10) {
      siteHeader.classList.remove("is-nav-hidden");
      directionDistance = 0;
    } else if (directionDistance > 10 && currentScrollY > 112) {
      siteHeader.classList.add("is-nav-hidden");
      directionDistance = 0;
    }

    previousScrollY = currentScrollY;
  };

  window.addEventListener("scroll", updateNavigationVisibility, { passive: true });

  siteHeader.addEventListener("focusin", () => {
    siteHeader.classList.remove("is-nav-hidden");
  });
}
