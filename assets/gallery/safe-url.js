"use strict";

// 过滤来自页面数据的链接，避免 javascript: 等协议进入 href 或 iframe。
(function (global) {
  function encodeMeta(value) {
    return value.replace(/[<>"']/g, char => encodeURIComponent(char));
  }

  function safeExternalUrl(value) {
    if (typeof value !== "string" || !value) return "";
    try {
      const base = global.location && global.location.href || "https://localhost/";
      const url = new URL(value, base);
      if (url.protocol !== "https:" && url.protocol !== "http:") return "";
      return encodeMeta(url.href);
    } catch {
      return "";
    }
  }

  function safeHref(value) {
    if (typeof value !== "string" || !value) return "";
    if (value.startsWith("#")) return "#" + encodeMeta(value.slice(1));
    return safeExternalUrl(value);
  }

  function setHref(element, value) {
    const href = safeHref(value);
    if (href) element.href = href;
    return element;
  }

  const api = Object.freeze({safeExternalUrl, safeHref, setHref});
  global.DSTZUrl = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
})(typeof window !== "undefined" ? window : globalThis);
