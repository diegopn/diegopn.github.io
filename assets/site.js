const pathname = window.location.pathname.replace(/\/$/, "") || "/";
const siteHeader = document.querySelector("[data-site-header]");
const themeToggle = document.querySelector("[data-theme-toggle]");
const language = document.documentElement.lang.toLowerCase();
const isSpanish = language.startsWith("es");
const isEnglish = language.startsWith("en");
const pageLanguage = isSpanish ? "es" : isEnglish ? "en" : "pt";
const languageStorageKey = "personal-site-language";
const localizedRoutes = {
  "/": { pt: "/", en: "/en/", es: "/es/" },
  "/curriculo/": { pt: "/curriculo/", en: "/en/resume/", es: "/es/curriculum/" },
  "/projetos/": { pt: "/projetos/", en: "/en/projects/", es: "/es/proyectos/" },
  "/pesquisa/": { pt: "/pesquisa/", en: "/en/research/", es: "/es/investigacion/" },
  "/blog/": { pt: "/blog/", en: "/en/blog/", es: "/es/blog/" },
  "/blog/nixos-reprodutibilidade/": {
    pt: "/blog/nixos-reprodutibilidade/",
    en: "/en/blog/nixos-the-revolution-of-reproducibility-and-declarative-management-in-the-linux-world/",
    es: "/es/blog/nixos-reproducibilidad/"
  },
  "/blog/bellbird-documentos-latex/": {
    pt: "/blog/bellbird-documentos-latex/",
    en: "/en/blog/bellbird-document-to-latex-converter/",
    es: "/es/blog/bellbird-documentos-latex/"
  },
  "/blog/ovenbird-editor-latex/": {
    pt: "/blog/ovenbird-editor-latex/",
    en: "/en/blog/ovenbird-native-latex-workspace-gnome/",
    es: "/es/blog/ovenbird-editor-latex-gnome/"
  },
  "/en/": { pt: "/", en: "/en/", es: "/es/" },
  "/es/": { pt: "/", en: "/en/", es: "/es/" },
  "/en/resume/": { pt: "/curriculo/", en: "/en/resume/", es: "/es/curriculum/" },
  "/es/curriculum/": { pt: "/curriculo/", en: "/en/resume/", es: "/es/curriculum/" },
  "/en/projects/": { pt: "/projetos/", en: "/en/projects/", es: "/es/proyectos/" },
  "/es/proyectos/": { pt: "/projetos/", en: "/en/projects/", es: "/es/proyectos/" },
  "/en/research/": { pt: "/pesquisa/", en: "/en/research/", es: "/es/investigacion/" },
  "/es/investigacion/": { pt: "/pesquisa/", en: "/en/research/", es: "/es/investigacion/" },
  "/en/blog/": { pt: "/blog/", en: "/en/blog/", es: "/es/blog/" },
  "/es/blog/": { pt: "/blog/", en: "/en/blog/", es: "/es/blog/" },
  "/en/blog/nixos-the-revolution-of-reproducibility-and-declarative-management-in-the-linux-world/": {
    pt: "/blog/nixos-reprodutibilidade/",
    en: "/en/blog/nixos-the-revolution-of-reproducibility-and-declarative-management-in-the-linux-world/",
    es: "/es/blog/nixos-reproducibilidad/"
  },
  "/es/blog/nixos-reproducibilidad/": {
    pt: "/blog/nixos-reprodutibilidade/",
    en: "/en/blog/nixos-the-revolution-of-reproducibility-and-declarative-management-in-the-linux-world/",
    es: "/es/blog/nixos-reproducibilidad/"
  },
  "/en/blog/bellbird-document-to-latex-converter/": {
    pt: "/blog/bellbird-documentos-latex/",
    en: "/en/blog/bellbird-document-to-latex-converter/",
    es: "/es/blog/bellbird-documentos-latex/"
  },
  "/es/blog/bellbird-documentos-latex/": {
    pt: "/blog/bellbird-documentos-latex/",
    en: "/en/blog/bellbird-document-to-latex-converter/",
    es: "/es/blog/bellbird-documentos-latex/"
  },
  "/en/blog/ovenbird-native-latex-workspace-gnome/": {
    pt: "/blog/ovenbird-editor-latex/",
    en: "/en/blog/ovenbird-native-latex-workspace-gnome/",
    es: "/es/blog/ovenbird-editor-latex-gnome/"
  },
  "/es/blog/ovenbird-editor-latex-gnome/": {
    pt: "/blog/ovenbird-editor-latex/",
    en: "/en/blog/ovenbird-native-latex-workspace-gnome/",
    es: "/es/blog/ovenbird-editor-latex-gnome/"
  }
};
const normalizedPath = `${pathname.replace(/\/$/, "") || ""}/`;
const pageTranslations = {
  pt: document.documentElement.dataset.translationPt,
  en: document.documentElement.dataset.translationEn,
  es: document.documentElement.dataset.translationEs
};
if (Object.values(pageTranslations).every(Boolean)) {
  localizedRoutes[normalizedPath] = pageTranslations;
}
const storedLanguage = (() => {
  try {
    const saved = localStorage.getItem(languageStorageKey);
    return ["pt", "en", "es"].includes(saved) ? saved : null;
  } catch {
    return null;
  }
})();
const hasLocalizedPage = Object.prototype.hasOwnProperty.call(localizedRoutes, normalizedPath);
const preferredLanguage = hasLocalizedPage ? pageLanguage : storedLanguage || pageLanguage;
if (hasLocalizedPage) {
  try {
    localStorage.setItem(languageStorageKey, preferredLanguage);
  } catch {
    // Navigation still follows the current page when storage is unavailable.
  }
}
const normalizeRoutePath = (path) => path === "/" ? "/" : path.endsWith("/") ? path : path + "/";
const localizedFallbacks = {
  pt: { home: "/", projects: "/projetos/", research: "/pesquisa/", blog: "/blog/", resume: "/curriculo/" },
  en: { home: "/en/", projects: "/en/projects/", research: "/en/research/", blog: "/en/blog/", resume: "/en/resume/" },
  es: { home: "/es/", projects: "/es/proyectos/", research: "/es/investigacion/", blog: "/es/blog/", resume: "/es/curriculum/" }
};
const routeForLanguage = (targetLanguage) => {
  const explicit = localizedRoutes[normalizedPath]?.[targetLanguage];
  if (explicit) return explicit;
  if (normalizedPath.startsWith("/projetos/") || normalizedPath.startsWith("/en/projects/") || normalizedPath.startsWith("/es/proyectos/")) return localizedFallbacks[targetLanguage].projects;
  if (normalizedPath.startsWith("/pesquisa/") || normalizedPath.startsWith("/en/research/") || normalizedPath.startsWith("/es/investigacion/")) return localizedFallbacks[targetLanguage].research;
  if (normalizedPath.startsWith("/blog/") || normalizedPath.startsWith("/en/blog/") || normalizedPath.startsWith("/es/blog/")) return localizedFallbacks[targetLanguage].blog;
  if (normalizedPath.startsWith("/curriculo/") || normalizedPath.startsWith("/en/resume/") || normalizedPath.startsWith("/es/curriculum/")) return localizedFallbacks[targetLanguage].resume;
  return localizedFallbacks[targetLanguage].home;
};

document.querySelectorAll("[data-language-choice]").forEach((link) => {
  const targetLanguage = link.dataset.languageChoice;
  if (targetLanguage) {
    link.href = routeForLanguage(targetLanguage);
    link.addEventListener("click", () => {
      try {
        localStorage.setItem(languageStorageKey, targetLanguage);
      } catch {
        // The language still changes for this navigation when storage is unavailable.
      }
    });
  }
});

const contactHashByLanguage = { pt: "#contato", en: "#contact", es: "#contacto" };
const knownContactHashes = new Set(Object.values(contactHashByLanguage));
document.querySelectorAll("a[href]").forEach((link) => {
  if (link.hasAttribute("data-language-choice")) return;

  const href = link.getAttribute("href");
  if (!href || href.startsWith("#")) return;

  let destination;
  try {
    destination = new URL(href, window.location.href);
  } catch {
    return;
  }
  if (destination.origin !== window.location.origin) return;
  if (destination.hash && !knownContactHashes.has(destination.hash)) return;

  const destinationPath = normalizeRoutePath(destination.pathname);
  const translatedPath = localizedRoutes[destinationPath]?.[preferredLanguage];
  if (translatedPath) {
    const translatedHash = destination.hash ? contactHashByLanguage[preferredLanguage] : "";
    link.href = translatedPath + destination.search + translatedHash;
  }
});

const interfaceText = isSpanish
  ? { dark: "Activar el tema oscuro", light: "Activar el tema claro", menu: "Menú", close: "Cerrar", openMenu: "Abrir menú de navegación", closeMenu: "Cerrar menú de navegación" }
  : isEnglish
    ? { dark: "Enable dark theme", light: "Enable light theme", menu: "Menu", close: "Close", openMenu: "Open navigation menu", closeMenu: "Close navigation menu" }
    : { dark: "Ativar modo escuro", light: "Ativar modo claro", menu: "Menu", close: "Fechar", openMenu: "Abrir menu de navegação", closeMenu: "Fechar menu de navegação" };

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
    const actionLabel = isDark ? interfaceText.light : interfaceText.dark;
    themeToggle.setAttribute("aria-label", actionLabel);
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

const savedTheme = (() => {
  try {
    const saved = localStorage.getItem("personal-site-theme");
    return saved === "dark" || saved === "light" ? saved : null;
  } catch {
    return null;
  }
})();
applyTheme(savedTheme || (document.documentElement.dataset.theme === "dark" ? "dark" : "light"));
themeToggle?.addEventListener("click", () => {
  applyTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark", true);
});

const currentNavigationPath = routeForLanguage(preferredLanguage);
document.querySelectorAll("[data-site-link]").forEach((link) => {
  const destination = new URL(link.href, window.location.href);
  if (destination.origin !== window.location.origin || destination.hash) return;

  const linkPath = normalizeRoutePath(destination.pathname);
  const currentPath = normalizeRoutePath(currentNavigationPath);
  if (linkPath === currentPath || (linkPath !== "/" && currentPath.startsWith(linkPath))) {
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
      menuToggle.setAttribute("aria-label", interfaceText.openMenu);
    }
    if (menuLabel) menuLabel.textContent = interfaceText.menu;
  };

  if (menuToggle && primaryNavigation) {
    menuToggle.addEventListener("click", () => {
      const isOpening = menuToggle.getAttribute("aria-expanded") !== "true";
      siteHeader.classList.toggle("is-menu-open", isOpening);
      siteHeader.classList.remove("is-nav-hidden");
      menuToggle.setAttribute("aria-expanded", String(isOpening));
      menuToggle.setAttribute("aria-label", isOpening ? interfaceText.closeMenu : interfaceText.openMenu);
      if (isOpening) primaryNavigation.querySelector("a")?.focus();
      if (menuLabel) menuLabel.textContent = isOpening ? interfaceText.close : interfaceText.menu;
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

const blogReadingLayout = document.querySelector(".blog-reading-layout");
const blogToc = blogReadingLayout?.querySelector(":scope > .blog-toc");
const blogArticle = blogReadingLayout?.querySelector(":scope > .blog-article");
const firstBlogHeading = blogArticle?.querySelector("h2");

if (blogToc && blogArticle && firstBlogHeading) {
  const desktopTocPosition = document.createComment("desktop article navigation position");
  blogToc.after(desktopTocPosition);

  const mobileTocBreakpoint = window.matchMedia("(max-width: 759px)");
  const positionBlogToc = () => {
    if (mobileTocBreakpoint.matches) {
      firstBlogHeading.before(blogToc);
    } else {
      desktopTocPosition.before(blogToc);
    }
  };

  positionBlogToc();
  mobileTocBreakpoint.addEventListener("change", positionBlogToc);
}

const backToTopButton = document.querySelector("[data-back-to-top]");

if (backToTopButton) {
  let scrollUpdatePending = false;

  const updateBackToTop = () => {
    const scrollableDistance = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
    const scrollPosition = Math.max(0, window.scrollY || document.documentElement.scrollTop);
    const progress = scrollableDistance > 0 ? Math.min(1, scrollPosition / scrollableDistance) : 0;
    const isVisible = scrollPosition > 120;

    backToTopButton.style.setProperty("--scroll-progress", `${progress * 360}deg`);
    backToTopButton.classList.toggle("is-visible", isVisible);
    backToTopButton.tabIndex = isVisible ? 0 : -1;
  };

  const scheduleBackToTopUpdate = () => {
    if (scrollUpdatePending) return;
    scrollUpdatePending = true;
    window.requestAnimationFrame(() => {
      updateBackToTop();
      scrollUpdatePending = false;
    });
  };

  backToTopButton.addEventListener("click", () => {
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
  });

  window.addEventListener("scroll", scheduleBackToTopUpdate, { passive: true });
  window.addEventListener("resize", scheduleBackToTopUpdate, { passive: true });
  window.addEventListener("pageshow", scheduleBackToTopUpdate);
  updateBackToTop();
}
