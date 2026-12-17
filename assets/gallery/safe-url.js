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

  const mathTags = new Set([
    "math", "mrow", "mi", "mo", "mn", "mtext", "mspace", "mfrac", "msqrt", "mroot", "mstyle",
    "merror", "mpadded", "mphantom", "mfenced", "menclose", "msub", "msup", "msubsup", "munder",
    "mover", "munderover", "mmultiscripts", "mprescripts", "none", "semantics", "annotation",
    "mtable", "mtr", "mtd",
  ]);
  const mathAttributes = new Set([
    "xmlns", "display", "displaystyle", "mathvariant", "stretchy", "fence", "separator", "lspace",
    "rspace", "minsize", "maxsize", "columnalign", "rowalign", "columnspacing", "rowspacing", "frame",
    "notation", "width", "height", "depth", "voffset", "movablelimits", "accent", "accentunder",
    "linethickness", "numalign", "denomalign", "bevelled", "open", "close", "separators", "largeop",
    "symmetric", "mathsize", "scriptsizemultiplier", "scriptminsize", "subscriptshift",
    "superscriptshift", "encoding", "form", "scriptlevel", "columnlines", "rowlines",
  ]);

  function copyMathNode(source, targetDocument) {
    if (source.nodeType === 3) return targetDocument.createTextNode(source.nodeValue || "");
    if (source.nodeType !== 1) return null;
    const name = source.localName.toLowerCase();
    if (!mathTags.has(name)) return null;
    const output = targetDocument.createElementNS("http://www.w3.org/1998/Math/MathML", name);
    for (const attribute of Array.from(source.attributes)) {
      if (mathAttributes.has(attribute.name.toLowerCase())) {
        output.setAttribute(attribute.name, attribute.value);
      }
    }
    for (const child of Array.from(source.childNodes)) {
      const copied = copyMathNode(child, targetDocument);
      if (copied) output.append(copied);
    }
    return output;
  }

  function safeVisualNodes(source) {
    if (!source || typeof source !== "string" || !global.DOMParser || !global.document) return [];
    const parsed = new global.DOMParser().parseFromString(source, "text/html");
    const image = parsed.querySelector("img");
    if (image) {
      const sourceUrl = safeExternalUrl(image.getAttribute("src"));
      if (!sourceUrl) return [];
      const output = global.document.createElement("img");
      output.setAttribute("src", sourceUrl);
      output.alt = image.getAttribute("alt") || "";
      output.loading = "lazy";
      output.decoding = "async";
      output.referrerPolicy = "no-referrer";
      return [output];
    }
    const math = parsed.querySelector("math");
    const copied = math ? copyMathNode(math, global.document) : null;
    return copied ? [copied] : [];
  }

  const api = Object.freeze({safeExternalUrl, safeHref, safeVisualNodes, setHref});
  global.DSTZUrl = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
})(typeof window !== "undefined" ? window : globalThis);
