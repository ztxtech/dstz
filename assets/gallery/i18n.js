(function (global) {
  'use strict';

  let messages = {};
  const locale = document.documentElement.lang || 'zh-CN';
  const strict = !/^zh(?:-|$)/i.test(locale);
  const source = document.getElementById('gallery-i18n');
  if (source) {
    try {
      const raw = source.content ? source.content.textContent : source.textContent;
      messages = JSON.parse(raw || '{}');
    } catch (error) {
      messages = {};
    }
  }

  function text(template, values) {
    let translated;
    if (Object.prototype.hasOwnProperty.call(messages, template)) {
      translated = messages[template];
    } else if (strict) {
      throw new Error(`Missing ${locale} gallery translation: ${template}`);
    } else {
      translated = template;
    }
    if (!values) return translated;
    return translated.replace(/\{([A-Za-z_][A-Za-z0-9_]*)\}/g,
      (placeholder, key) => Object.prototype.hasOwnProperty.call(values, key)
        ? String(values[key])
        : placeholder);
  }

  const languageLinks = [...document.querySelectorAll(".language-menu-list a")].map(link => ({
    link,
    href: link.getAttribute("href") || "./",
  }));

  function syncLanguageLinks() {
    const suffix = global.location.search + global.location.hash;
    for (const item of languageLinks) item.link.setAttribute("href", item.href + suffix);
  }

  function readDialogState() {
    const params = new URLSearchParams(global.location.search);
    return {
      method: params.get("method") || "",
      part: params.get("part") || "",
      tag: params.get("tag") || "",
      paper: params.get("paper") || "",
    };
  }

  function writeDialogState(state) {
    const url = new URL(global.location.href);
    for (const key of ["method", "part", "tag", "paper"]) url.searchParams.delete(key);
    if (state && state.paper) {
      url.searchParams.set("paper", state.paper);
    } else if (state && state.method) {
      url.searchParams.set("method", state.method);
      if (state.part) url.searchParams.set("part", state.part);
      if (state.tag) url.searchParams.set("tag", state.tag);
    }
    global.history.replaceState(null, "", url.pathname + url.search + url.hash);
    syncLanguageLinks();
  }

  function clearDialogState(kind, identifier) {
    const current = readDialogState();
    if ((kind === "paper" && current.paper)
        || (kind === "method" && current.method === identifier)) {
      writeDialogState({});
    }
  }

  global.DSTZGalleryText = text;
  global.DSTZGalleryLocale = locale;
  global.DSTZSyncLanguageLinks = syncLanguageLinks;
  global.DSTZGalleryDialogState = {
    read: readDialogState,
    write: writeDialogState,
    clear: clearDialogState,
  };
  global.addEventListener("hashchange", syncLanguageLinks);
  global.addEventListener("popstate", syncLanguageLinks);
  syncLanguageLinks();
})(window);
