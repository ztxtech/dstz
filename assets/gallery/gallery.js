"use strict";

const T = window.DSTZGalleryText || ((source) => source);
const numberLocale = window.DSTZGalleryLocale || "zh-CN";
const {safeExternalUrl, safeVisualNodes, setHref} = window.DSTZUrl;
const search = document.querySelector(".search input[type=search]");
const year = document.querySelector("#year");
const paperSort = document.querySelector("#paper-sort");
const paperLabel = document.querySelector("#paper-label");
const paperProblem = document.querySelector("#paper-problem") || document.createElement("select");
const graphIndex = document.querySelector("#graph-index");
const graphData = graphIndex ? JSON.parse(graphIndex.content.textContent) : {labels: {}, papers: [], catalog: {}};
const labelNames = new Map(Object.entries(graphData.labels).map(([key, label]) => [key, label.name]));
// 旧版缓存页面仅含脉络图标签。
const tagIndex = document.querySelector("#tag-index");
const catalog = tagIndex ? JSON.parse(tagIndex.content.textContent) : Object.fromEntries(
  [...labelNames].map(([key, name]) => [key, {name, kind: "technique", aliases: []}])
);
const aliases = new Map();
for (const [key, tag] of Object.entries(catalog)) {
  for (const term of [tag.name, ...tag.aliases]) aliases.set(tagKey(term), key);
}
const methods = document.querySelector(".methods");
const wallGrid = methods.querySelector(".paper-wall");
const wallGroups = document.querySelector(".wall-groups");
const wallCards = [...wallGrid.children];
const papers = document.querySelector(".papers");
const paperList = papers.querySelector(".results");
const more = papers.querySelector(".more");
const graph = document.querySelector(".map");
const scholarSection = document.querySelector(".scholars");
const scholarSearch = scholarSection?.querySelector("#scholar-search");
const scholarCount = scholarSection?.querySelector("#scholar-count");
const scholarEmpty = scholarSection?.querySelector(".scholar-empty");
const scholarGroups = scholarSection ? [...scholarSection.querySelectorAll("[data-scholar-group]")] : [];
const scholarLetters = scholarSection ? [...scholarSection.querySelectorAll("[data-scholar-letter]")] : [];
const scholarCards = scholarSection ? [...scholarSection.querySelectorAll("[data-scholar-card]")] : [];
const methodsById = new Map();
const lightbox = document.querySelector("#lightbox");
const paperDialog = document.querySelector("#paper-dialog");
const wallData = new Map(JSON.parse(document.querySelector("#wall-data").content.textContent)
  .map(paper => [paper.id, paper]));
const wallByCitation = new Map([...wallData.values()].map(paper => [paper.citation, paper]));
const empty = document.querySelector(".empty");
const subtitle = document.querySelector("#subtitle");
const methodSubtitle = subtitle.textContent;
const methodHint = search.placeholder;
let library;
let matches = [];
let syncingLocation = false;

function replaceLocation(hash) {
  history.replaceState(null, "", hash);
  window.DSTZSyncLanguageLinks?.();
}

function normalize(text) {
  return text.toLowerCase().normalize("NFKD")
    .replace(/\p{M}/gu, "")
    .replaceAll("ø", "o").replaceAll("ł", "l")
    .replaceAll("đ", "d").replaceAll("ð", "d")
    .replaceAll("þ", "th").replaceAll("æ", "ae")
    .replaceAll("œ", "oe").replaceAll("ı", "i")
    .replace(/[-‐–—_]/g, " ");
}

function titleWords(text) {
  return ` ${normalize(text).replace(/[,;，；]/gu, " | ").replace(/[^\p{L}\p{N}|]+/gu, " ")} `;
}

function tagKey(text) {
  return normalize(text).replace(/[^\p{L}\p{N}]/gu, "");
}

function filterScholars() {
  if (!scholarSection || !scholarSearch) return;
  const query = normalize(scholarSearch.value.trim());
  const activeLetters = new Set();
  let shown = 0;
  for (const group of scholarGroups) {
    let visible = 0;
    for (const card of group.querySelectorAll("[data-scholar-card]")) {
      const matched = !query || normalize(card.dataset.search || "").includes(query);
      card.hidden = !matched;
      if (matched) {
        visible += 1;
        shown += 1;
      }
    }
    group.hidden = visible === 0;
    if (visible) activeLetters.add(group.dataset.scholarGroup);
  }
  for (const button of scholarLetters) {
    const enabled = activeLetters.has(button.dataset.scholarLetter);
    button.disabled = !enabled;
    button.setAttribute("aria-disabled", String(!enabled));
  }
  if (scholarCount) {
    scholarCount.textContent = query
      ? T("显示 {shown} / {total} 位", {shown, total: scholarCards.length})
      : T("{count} 位学者", {count: scholarCards.length});
  }
  if (scholarEmpty) scholarEmpty.hidden = shown !== 0;
}

function clearScholarSearch() {
  if (!scholarSearch) return;
  scholarSearch.value = "";
  filterScholars();
  scholarSearch.focus();
}

function jumpToScholarLetter(letter) {
  const group = scholarGroups.find(item => item.dataset.scholarGroup === letter);
  if (!group || group.hidden) return;
  group.scrollIntoView({
    behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
    block: "start",
  });
}

for (const dialog of methods.querySelectorAll("dialog[id^=example-]")) {
  const key = dialog.id.slice(8);
  const tags = [...dialog.querySelectorAll("[data-label]")].map(button => button.dataset.label);
  const year = [...wallData.values()].find(paper => paper.method === key)?.year || "";
  dialog.dataset.key = key;
  methodsById.set(key, {dialog, tags, year});
  document.body.append(dialog);
}

function loadIndex() {
  if (library) return;
  library = JSON.parse(document.querySelector("#paper-index").content.textContent);
  for (const paper of library) {
    if (!paper.tags) paper.tags = Object.fromEntries(paper.labels.map(key => [key, true]));
    const arxiv = paper.url.replace("https://arxiv.org/abs/", "arXiv:");
    paper.year = paper.published.slice(0, 4);
    paper.titleWords = titleWords(paper.title);
    paper.terms = normalize([paper.title, ...paper.authors, paper.venue, paper.citation,
      paper.url, arxiv, paper.source, paper.year, paper.publisher, paper.repository, ...(paper.keywords || []),
      ...Object.keys(paper.tags).flatMap(key => [catalog[key].name, ...catalog[key].aliases])].join(" "));
  }
}

function addElement(parent, tag, text, className) {
  const element = document.createElement(tag);
  if (text) element.textContent = text;
  if (className) element.className = className;
  parent.append(element);
  return element;
}

function addPaperLabels(parent, paper) {
  if (!Object.keys(paper.tags).length) {
    addElement(parent, "small", T("待归类"), "venue");
    return;
  }
  for (const [kind, title] of [["technique", T("技术")], ["problem", T("问题")]]) {
    const keys = Object.keys(paper.tags).filter(key => catalog[key].kind === kind);
    if (!keys.length) continue;
    const group = addElement(parent, "div", "", `label-list ${kind}`);
    addElement(group, "span", title);
    for (const key of keys) {
      const link = addElement(group, "a", catalog[key].name);
      if (labelNames.has(key)) {
        setHref(link, `#map/paper/${key}/${encodeURIComponent(paper.citation)}`);
        link.title = T("查看论文脉络");
      } else {
        const technique = papers.hidden ? "" : paperLabel.value;
        const problem = papers.hidden ? "" : paperProblem.value;
        const path = kind === "problem"
          ? `#papers/${encodeURIComponent(technique)}/${encodeURIComponent(key)}`
          : `#papers/${encodeURIComponent(key)}/${encodeURIComponent(problem)}`;
        setHref(link, path);
        link.title = T("筛选{kind}", {kind: title});
      }
    }
  }
}

function paperTitle(paper) {
  const published = methodsById.get(paper.module)?.year;
  if (paper.source === "arXiv" && published && published !== paper.year) {
    return T("{title}（{year} 预印本，{published} 发表）",
      {title: paper.title, year: paper.year, published});
  }
  return paper.title;
}

function showMore() {
  const start = paperList.childElementCount;
  for (const paper of matches.slice(start, start + 30)) {
    const row = addElement(paperList, "article", "", "paper");
    const citation = addElement(row, "div");
    addElement(citation, "time", paper.published).dateTime = paper.published;
    addElement(citation, "span", ` · ${paper.venue || paper.publisher || paper.source}`, "venue");
    if (paper.cited_by != null) {
      const count = addElement(citation, "span",
        T(" · 引用 {count}", {count: paper.cited_by.toLocaleString(numberLocale)}), "quoted");
      const source = paper.citation_source || T("引用统计");
      const date = paper.cited_at || T("未知日期");
      count.title = T("{source}，统计于 {date}", {source, date});
    }
    if (paper.ccf) {
      const badge = addElement(citation, "span", `CCF ${paper.ccf}`, `ccf ccf-${paper.ccf.toLowerCase()}`);
      badge.title = T("中国计算机学会推荐目录 {type} {rank} 类",
        {type: T(paper.ccf_type || "会议或期刊"), rank: paper.ccf});
    }
    if (paper.versions?.length) {
      const versions = addElement(citation, "span",
        T(" · 另有 {count} 个版本", {count: paper.versions.length}), "versions");
      versions.title = paper.versions
        .map(version => version.doi ? `DOI:${version.doi}` : `arXiv:${version.arxiv}`).join("\n");
    }
    setHref(addElement(addElement(citation, "h2"), "a", paperTitle(paper)), paper.url);
    addElement(citation, "p", paper.authors.join(" · "));
    addPaperLabels(citation, paper);
    const links = addElement(row, "div", "", "links");
    if (paper.module) addElement(links, "button", T("方法详情")).dataset.open = paper.module;
    if (paper.repository) setHref(addElement(links, "a", T("代码仓库 ↗")), paper.repository);
    if (paper.arxiv) {
      setHref(addElement(links, "a", T("PDF ↗")), paper.url.replace("/abs/", "/pdf/"));
    } else {
      setHref(addElement(links, "a", T("原文 ↗")), paper.url);
    }
    const id = `doi-${paperList.childElementCount}`;
    if (paper.doi || paper.arxiv) {
      const label = "DOI";
      const copyButton = addElement(links, "button", T("复制 {label}", {label}), "copy");
      copyButton.dataset.copy = id;
      copyButton.dataset.copyLabel = label;
    }
    addElement(links, "span", paper.citation, "identifier").id = id;
  }
  more.hidden = paperList.childElementCount >= matches.length;
}

function filter() {
  const words = normalize(search.value).trim().split(/\s+/);
  let count = 0;
  if (!papers.hidden) {
    const tag = aliases.get(tagKey(search.value));
    // 具体技术可能已取代通用任务标签。查任一别名时也查题名中的完整词组。
    const phrases = tag ? [catalog[tag].name, ...catalog[tag].aliases].flatMap(term => [
      titleWords(term), titleWords(term + "s"),
    ]) : [];
    matches = library.filter(paper => (!year.value || paper.year === year.value)
      && (!paperLabel.value || Object.hasOwn(paper.tags, paperLabel.value))
      && (!paperProblem.value || Object.hasOwn(paper.tags, paperProblem.value))
      && (tag ? Object.hasOwn(paper.tags, tag) || phrases.some(phrase => paper.titleWords.includes(phrase))
        : words.every(word => paper.terms.includes(word))));
    matches.sort(paperSort.value === "recent"
      ? (a, b) => b.published.localeCompare(a.published)
        || (b.cited_by ?? 0) - (a.cited_by ?? 0)
      : (a, b) => (b.cited_by ?? 0) - (a.cited_by ?? 0)
        || b.published.localeCompare(a.published));
    count = matches.length;
    paperList.replaceChildren();
    showMore();
  } else if (!methods.hidden) {
    const group = wallGroups.querySelector("[aria-pressed=true]").dataset.wall;
    for (const card of wallCards) {
      card.hidden = (year.value && card.dataset.year !== year.value)
        || (group !== "all" && !card.dataset.groups.split(" ").includes(group))
        || !words.every(word => normalize(card.dataset.search).includes(word));
      if (!card.hidden) count++;
    }
    const sorted = [...wallCards].sort((left, right) => paperSort.value === "recent"
      ? right.dataset.published.localeCompare(left.dataset.published)
      : Number(right.dataset.citations) - Number(left.dataset.citations));
    wallGrid.append(...sorted);
  }
  document.querySelector("#count").textContent = T("{count} 篇论文", {count});
  empty.hidden = count !== 0;
}

function selectWallGroup(selected) {
  for (const button of wallGroups.children) {
    button.setAttribute("aria-pressed", String(button === selected));
  }
  filter();
}

function resetFilters(tag = "", problem = "", query = "") {
  paperLabel.value = catalog[tag]?.kind === "technique" ? tag : "";
  paperProblem.value = catalog[problem]?.kind === "problem" ? problem : "";
  search.value = query;
  year.value = "";
  paperSort.value = "cited";
  filter();
}

function resetWall() {
  for (const button of wallGroups.children) {
    button.setAttribute("aria-pressed", String(button.dataset.wall === "all"));
  }
  search.value = "";
  year.value = "";
  paperSort.value = "cited";
  filter();
}

// 优先推荐与选中论文共享更多标签的文章。同分时沿用论文库的日期顺序。
function showSimilar(parent, tag, paper) {
  if (!paper) return;
  const seen = new Set([...parent.querySelectorAll(".paper-title")].map(link => link.href));
  const modules = new Set([...parent.querySelectorAll("[data-open]")].map(button => button.dataset.open));
  const related = library.filter(item => item !== paper && item.labels.includes(tag)
    && !seen.has(item.url) && !modules.has(item.module));
  if (!related.length) return;
  const shared = item => Object.keys(item.tags).filter(value => Object.hasOwn(paper.tags, value)).length;
  related.sort((a, b) => shared(b) - shared(a));
  const list = addElement(parent, "div", "", "similar-papers");
  addElement(list, "strong", T("同标签论文"));
  for (const item of related.slice(0, 3)) {
    const row = addElement(list, "div");
    addElement(row, "time", item.year);
    setHref(addElement(row, "a", paperTitle(item)),
      `#map/paper/${encodeURIComponent(tag)}/${encodeURIComponent(item.citation)}`);
  }
}

function inspectLabel(container, tag) {
  const reading = container.querySelector(".reading");
  reading.replaceChildren(document.getElementById(`reading-${tag}`).content.cloneNode(true));
  reading.querySelector(".refocus").hidden = container.dataset.center === tag && graph.contains(container);
  for (const button of container.querySelectorAll("[data-inspect]")) {
    button.setAttribute("aria-pressed", String(button.dataset.inspect === tag));
  }
  const selected = library.find(item => item.citation === container.dataset.citation);
  const classic = reading.querySelector(".paper-title").href;
  const method = reading.querySelector(".pair article:first-child [data-open]")?.dataset.open;
  const representative = library.find(item => item.url === classic || item.module === method);
  if (tag !== container.dataset.center && method) {
    const template = document.getElementById(`reading-${container.dataset.center}`).content;
    const origin = template.querySelector(".pair article:first-child [data-open]")?.dataset.open;
    const relation = methodsById.get(origin)?.dialog.querySelector(`.connections [data-open="${method}"]`)?.parentElement;
    if (relation?.querySelector("p")) {
      const note = relation.querySelector("p").cloneNode(true);
      note.className = "relation-note";
      const reference = relation.querySelector("a");
      if (reference) note.append(" ", reference.cloneNode(true));
      reading.querySelector(".pair").before(note);
    }
  }
  showSimilar(reading, tag, selected || representative);
}

function showTrail(container, tag, paper) {
  const template = document.getElementById(`trail-${tag}`);
  if (!template) return false;
  container.dataset.center = tag;
  container.dataset.citation = paper?.citation || "";
  container.replaceChildren(template.content.cloneNode(true));
  inspectLabel(container, tag);
  return true;
}

function focusMap(key, tag, citation) {
  graphController?.focus(location.hash);
}

function showMethodTrail(key, tag) {
  loadIndex();
  const {dialog, tags} = methodsById.get(key);
  const active = tags.includes(tag) ? tag : tags[0];
  if (!active) return "";
  dialog.dataset.activeTag = active;
  for (const button of dialog.querySelectorAll("[data-label]")) {
    button.setAttribute("aria-pressed", String(button.dataset.label === active));
  }
  setHref(dialog.querySelector(".map-link"), `#map/label/${encodeURIComponent(active)}`);
  showTrail(dialog.querySelector(".lineage"), active, library.find(item => item.module === key));
  return active;
}

function openMethod(key, part, tag, updateLocation = true) {
  const dialog = methodsById.get(key)?.dialog;
  if (!dialog) {
    window.DSTZGalleryDialogState?.clear("method", key);
    return;
  }
  const previous = document.querySelector("dialog[data-key][open]");
  if (previous && previous !== dialog) previous.close();
  let activeTag = dialog.dataset.activeTag;
  if (!dialog.open || tag) activeTag = showMethodTrail(key, tag);
  if (!dialog.open) dialog.showModal();
  const frame = dialog.querySelector("iframe");
  if (frame && !frame.hasAttribute("src")) {
    const source = safeExternalUrl(frame.dataset.url);
    if (source) frame.src = source;
  }
  const section = [...dialog.querySelectorAll("[data-part]")].find(el => el.dataset.part === part);
  dialog.scrollTop = section ? section.offsetTop - dialog.querySelector(".jump-bar").offsetHeight - 15 : 0;
  if (updateLocation) {
    window.DSTZGalleryDialogState?.write({method: key, part, tag: activeTag});
  }
}

function openPaper(id, updateLocation = true) {
  const paper = wallData.get(id) || wallByCitation.get(id);
  if (!paper) {
    window.DSTZGalleryDialogState?.clear("paper", id);
    return;
  }
  const paperKey = wallData.has(id) ? id : paper.id;
  for (const dialog of document.querySelectorAll("dialog[open]")) dialog.close();
  const panel = paperDialog.querySelector(".paper-detail");
  panel.replaceChildren();
  const header = addElement(panel, "div", "", "paper-detail-head");
  const badges = addElement(header, "div", "", "paper-badges");
  for (const badge of paper.badges) addElement(badges, "span", badge.label, `paper-badge badge-${badge.kind}`);
  const title = addElement(header, "h2", paper.title);
  title.id = "paper-dialog-title";
  addElement(header, "p", `${paper.authors_text} · ${paper.year}${paper.venue ? ` · ${paper.venue}` : ""}`, "paper-detail-byline");
  if (paper.ccf) {
    addElement(header, "span", `CCF ${paper.ccf}`,
      `ccf ccf-${paper.ccf.toLowerCase()}`).title = T("中国计算机学会推荐目录 {type} {rank} 类",
      {type: T(paper.ccf_type || "会议或期刊"), rank: paper.ccf});
  }
  const figure = addElement(panel, "figure", "", "paper-detail-visual");
  const preview = addElement(figure, "div", "", `paper-detail-preview visual-${paper.visual.kind}`);
  preview.replaceChildren(...safeVisualNodes(paper.visual.html));
  attachVisualFallback(preview, paper.visual, false);
  const caption = addElement(figure, "figcaption");
  if (paper.visual.source) {
    const label = paper.visual.label || T("图片出处");
    setHref(addElement(caption, "a", T("{label} ↗", {label})), paper.visual.source);
    addElement(caption, "span", paper.visual.caption || "");
  } else {
    addElement(caption, "span", paper.visual.label || T("自动封面"));
    if (paper.visual.caption) addElement(caption, "span", T(" · {caption}", {caption: paper.visual.caption}));
  }
  const stats = addElement(panel, "dl", "", "paper-detail-stats");
  addElement(addElement(stats, "div"), "dt", T("引用量"));
  const citation = addElement(stats.lastElementChild, "dd",
    paper.stats.count == null ? T("待统计") : paper.stats.count.toLocaleString(numberLocale));
  if (paper.stats.source || paper.stats.date) {
    const source = paper.stats.source || T("引用统计");
    citation.append(paper.stats.date
      ? T(" · {source}，{date}", {source, date: paper.stats.date})
      : T(" · {source}", {source}));
  }
  addElement(addElement(stats, "div"), "dt", T("论文标识"));
  addElement(stats.lastElementChild, "dd", paper.identifier);
  if (paper.tags.length) {
    const section = addElement(panel, "section", "", "paper-detail-section");
    addElement(section, "h3", T("研究与技术标签"));
    const tags = addElement(section, "div", "", "detail-tags");
    for (const tag of paper.tags) setHref(addElement(tags, "a", tag.name), tag.link);
  }
  if (paper.keywords.length) {
    const section = addElement(panel, "section", "", "paper-detail-section");
    addElement(section, "h3", T("关键词"));
    addElement(section, "p", paper.keywords.join(" · "), "paper-keywords");
  }
  const links = addElement(panel, "div", "", "paper-detail-actions");
  setHref(addElement(links, "a", T("论文原文 ↗")), paper.original_url);
  if (paper.pdf_url) setHref(addElement(links, "a", T("PDF ↗")), paper.pdf_url);
  if (paper.repository) setHref(addElement(links, "a", T("代码仓库 ↗")), paper.repository);
  if (paper.method) addElement(links, "button", T("方法详情")).dataset.open = paper.method;
  setHref(addElement(links, "a", T("论文脉络 ↗")), paper.map_url);
  const libraryLink = addElement(links, "a", T("在论文库中查看 ↗"));
  setHref(libraryLink, `#papers/search/${encodeURIComponent(paper.citation)}`);
  const identifier = addElement(links, "span", paper.identifier, "identifier");
  identifier.id = "paper-dialog-identifier";
  const copyButton = addElement(links, "button",
    T("复制 {label}", {label: paper.identifier_label}), "copy");
  copyButton.dataset.copy = identifier.id;
  copyButton.dataset.copyLabel = paper.identifier_label;
  addElement(panel, "div", "", "notice");
  paperDialog.dataset.key = paperKey;
  paperDialog.showModal();
  if (updateLocation) window.DSTZGalleryDialogState?.write({paper: paperKey});
}

function showSection() {
  const [section, key, tag, citation] = location.hash.split("/");
  const recent = section === "#papers";
  const map = section === "#map";
  const scholars = section === "#scholars";
  const active = scholars ? "#scholars" : map ? "#map" : recent ? "#papers" : "#methods";
  for (const dialog of document.querySelectorAll("dialog[open]")) dialog.close();
  for (const link of document.querySelectorAll("nav a[href^='#']")) {
    link.setAttribute("aria-current", link.hash === active ? "page" : "false");
  }
  const hero = document.querySelector(".hero");
  hero.hidden = scholars;
  hero.classList.toggle("map-hero", map);
  methods.hidden = recent || map || scholars;
  papers.hidden = !recent;
  graph.hidden = !map;
  if (scholarSection) scholarSection.hidden = !scholars;
  paperLabel.hidden = !recent;
  paperProblem.hidden = !recent;
  paperSort.hidden = map;
  wallGroups.hidden = recent || map;
  document.querySelector(".toolbar").classList.toggle("paper-tools", recent);
  document.querySelector(".toolbar").hidden = map || scholars;
  document.querySelector(".search").hidden = map || scholars;
  document.querySelector(".updated").hidden = !recent;
  empty.hidden = true;
  if (map) {
    document.querySelector("h1").textContent = T("论文脉络");
    subtitle.textContent = T("整张知识图谱：拖动、缩放、搜索，或点选标签与论文查看相关工作和公式。");
    mountGraph();
    focusMap(key, tag, citation);
    return;
  }
  if (scholars) {
    filterScholars();
    return;
  }
  if (recent) loadIndex();
  document.querySelector("h1").textContent = recent ? T("论文库") : T("证据理论论文墙");
  subtitle.textContent = recent
    ? T("每日检索 arXiv、Crossref、OpenAlex 与 Semantic Scholar，默认按引用次数排序。")
    : methodSubtitle;
  search.placeholder = recent ? T("搜索技术、问题、论文、作者、刊物或编号") : methodHint;
  const availableYears = recent
    ? [...new Set(library.map(row => row.year))].map(value => new Option(value))
    : [...new Set(wallCards.map(card => card.dataset.year).filter(Boolean))].sort().reverse().map(value => new Option(value));
  year.replaceChildren(year.options[0], ...availableYears);
  if (recent && key === "search") {
    resetFilters("", "", decodeURIComponent(tag || ""));
  } else if (recent) {
    resetFilters(key, tag);
  } else {
    resetWall();
  }
  if (section === "#method") {
    const state = window.DSTZGalleryDialogState?.read();
    if (state?.method === key) openMethod(key, state.part, state.tag);
    else openMethod(key);
  }
}
let noticeTimer;
function notify(message) {
  const notice = document.querySelector("dialog[open] .notice") || document.querySelector("body > .notice");
  clearTimeout(noticeTimer);
  for (const previous of document.querySelectorAll(".notice")) previous.textContent = "";
  notice.textContent = message;
  noticeTimer = setTimeout(() => { notice.textContent = ""; }, 2400);
}

function copyLabel(button) {
  if (button.dataset.copyLabel) return button.dataset.copyLabel;
  const target = button.dataset.copy || "";
  if (target.startsWith("code-")) return T("代码");
  if (target.startsWith("implementation-")) return T("实现");
  if (target.startsWith("install-")) return T("命令");
  if (target.endsWith("-identifier")) {
    return wallData.get(target.slice(0, -"-identifier".length))?.identifier_label || "";
  }
  return "";
}

async function copy(button) {
  const source = document.getElementById(button.dataset.copy);
  try {
    await navigator.clipboard.writeText(source.textContent);
    const label = copyLabel(button);
    notify(label ? T("{label}已复制", {label}) : T("已复制"));
  } catch {
    // 拒绝剪贴板权限时保留选区，让用户仍能手动复制。
    const dialog = source.closest("dialog");
    if (dialog && !dialog.open) openMethod(dialog.id.slice(8), "code");
    source.classList.add("selectable");
    const selection = window.getSelection();
    selection.selectAllChildren(source);
    notify(T("已选中内容，请手动复制"));
  }
}

search.addEventListener("input", filter);
year.addEventListener("change", filter);
paperSort.addEventListener("change", filter);
scholarSearch?.addEventListener("input", filterScholars);
scholarSection?.querySelector(".scholar-empty button")?.addEventListener("click", clearScholarSearch);
for (const button of scholarLetters) {
  button.addEventListener("click", () => jumpToScholarLetter(button.dataset.scholarLetter || ""));
}
for (const select of [paperLabel, paperProblem]) {
  select.addEventListener("change", () => {
    const hash = `#papers/${paperLabel.value}/${paperProblem.value}`.replace(/\/+$/, "");
    replaceLocation(hash);
    filter();
  });
}
more.addEventListener("click", showMore);
empty.querySelector("button").addEventListener("click", () => {
  if (!papers.hidden) {
    replaceLocation("#papers");
    resetFilters();
  } else {
    resetWall();
  }
});
wallGroups.addEventListener("click", event => {
  if (event.target.matches("button")) selectWallGroup(event.target);
});
document.addEventListener("keydown", event => {
  const scholarActive = Boolean(scholarSection && !scholarSection.hidden);
  const target = scholarActive ? scholarSearch : search;
  if (event.key === "/" && graph.hidden && target && event.target !== search
      && event.target !== scholarSearch && !document.querySelector("dialog[open]")
      && !event.metaKey && !event.ctrlKey && !event.altKey) {
    event.preventDefault();
    target.focus();
  }
});
document.addEventListener("click", event => {
  const button = event.target.closest("button");
  if (button?.dataset.inspect) inspectLabel(button.closest(".lineage"), button.dataset.inspect);
  else if (button?.dataset.label) openMethod(button.closest("dialog").dataset.key, "links", button.dataset.label);
  else if (button?.dataset.open) openMethod(button.dataset.open, button.dataset.jump);
  else if (button?.dataset.paper) openPaper(button.dataset.paper);
  else if (button?.dataset.jump) openMethod(button.closest("dialog").dataset.key, button.dataset.jump);
  else if (!button && event.target.closest(".paper-card") && !event.target.closest("a")) {
    const card = event.target.closest(".paper-card");
    if (card.dataset.method) openMethod(card.dataset.method);
    else openPaper(card.dataset.paper);
  }
  if (button?.dataset.copy) copy(button);
  if (button?.classList.contains("zoom")) {
    const image = button.querySelector("img");
    const enlarged = lightbox.querySelector("img");
    enlarged.src = image.src;
    enlarged.alt = image.alt;
    lightbox.showModal();
  }
  const navigation = event.target.closest('a[href^="#"]');
  if (navigation && !event.metaKey && !event.ctrlKey && !event.shiftKey) {
    navigation.closest("dialog")?.close();
    if (navigation.hash === location.hash && navigation.hash.startsWith("#map")) {
      event.preventDefault();
      showSection();
    }
    if (navigation.hash.startsWith("#map") || navigation.hash.startsWith("#papers")) {
      document.documentElement.scrollTop = 0;
    }
  }
  if (event.target.matches("dialog")) event.target.close();
});
function imageFallback(image) {
  const zoom = image.closest(".zoom");
  if (zoom) {
    const link = zoom.closest("figure").querySelector("figcaption a").cloneNode(true);
    link.textContent = T("在原文中查看图片 ↗");
    zoom.replaceWith(link);
    return;
  }
  const preview = image.closest(".preview");
  if (preview) preview.textContent = T("查看原文图号与解读 ↗");
}
function attachVisualFallback(holder, visual, includeTag) {
  const image = holder.querySelector("img");
  if (!image || !visual || !visual.fallback_html) return;
  const replace = () => {
    holder.replaceChildren(...safeVisualNodes(visual.fallback_html));
    if (includeTag && visual.fallback_label) {
      addElement(holder, "span", visual.fallback_label, "figure-tag");
    }
  };
  image.addEventListener("error", replace, {once: true});
  if (image.complete && !image.naturalWidth) replace();
}
for (const image of document.querySelectorAll(".preview img, .zoom img")) {
  image.addEventListener("error", () => imageFallback(image), {once: true});
  if (image.complete && !image.naturalWidth) imageFallback(image);
}
for (const card of wallCards) {
  const visual = wallData.get(card.dataset.paper)?.visual;
  const holder = card.querySelector(".paper-visual");
  if (holder) attachVisualFallback(holder, visual, true);
}
for (const dialog of document.querySelectorAll("dialog[data-key]")) {
  dialog.addEventListener("close", () => {
    if (!dialog.open && !syncingLocation) {
      if (location.hash === `#method/${dialog.dataset.key}`) {
        replaceLocation("#methods");
      }
      window.DSTZGalleryDialogState?.clear("method", dialog.dataset.key);
    }
  });
}
paperDialog.addEventListener("close", () => {
  if (!paperDialog.open && !syncingLocation) {
    window.DSTZGalleryDialogState?.clear("paper", paperDialog.dataset.key);
  }
});
function restoreDialogState() {
  const state = window.DSTZGalleryDialogState?.read();
  if (state?.paper && !paperDialog.open) openPaper(state.paper, false);
  else if (state?.method && !methodsById.get(state.method)?.dialog.open) {
    openMethod(state.method, state.part, state.tag, false);
  }
}

function syncFromLocation() {
  syncingLocation = true;
  try {
    showSection();
    restoreDialogState();
  } finally {
    syncingLocation = false;
  }
}

window.addEventListener("hashchange", () => {
  window.DSTZSyncLanguageLinks?.();
  syncFromLocation();
});
window.addEventListener("popstate", syncFromLocation);
let graphController = null;
function mountGraph() {
  if (graphController || !window.DSTZGraph) return;
  const root = document.querySelector("#knowledge-graph");
  if (!root) return;
  graphController = window.DSTZGraph.mount(root, graphData, {
    openMethod: id => openMethod(id),
    openPaper: citation => openPaper(citation),
    openLibrary: hash => { location.hash = hash; },
  });
}
window.DSTZSyncLanguageLinks?.();
syncFromLocation();
