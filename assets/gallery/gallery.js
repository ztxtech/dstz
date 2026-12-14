"use strict";

const search = document.querySelector("input[type=search]");
const topics = document.querySelector(".topics");
const year = document.querySelector("#year");
const paperSort = document.querySelector("#paper-sort");
const paperLabel = document.querySelector("#paper-label");
const paperProblem = document.querySelector("#paper-problem") || document.createElement("select");
const direction = document.querySelector("#direction");
const labelNames = new Map([...direction.options].map(option => [option.value, option.dataset.name]));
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
const papers = document.querySelector(".papers");
const paperList = papers.querySelector(".results");
const more = papers.querySelector(".more");
const illustrated = document.querySelector("#illustrated");
const graph = document.querySelector(".map");
const methodsById = new Map();
const lightbox = document.querySelector("#lightbox");
const empty = document.querySelector(".empty");
const subtitle = document.querySelector("#subtitle");
const methodSubtitle = subtitle.textContent;
const methodHint = search.placeholder;
const years = [...year.options].slice(1);
let library;
let matches = [];

function normalize(text) {
  return text.toLowerCase().normalize("NFKD")
    .replace(/\p{M}/gu, "").replaceAll("œ", "oe").replace(/[-‐–—_]/g, " ");
}

function titleWords(text) {
  return ` ${normalize(text).replace(/[,;，；]/gu, " | ").replace(/[^\p{L}\p{N}|]+/gu, " ")} `;
}

function tagKey(text) {
  return normalize(text).replace(/[^\p{L}\p{N}]/gu, "");
}

// 只索引引用、说明和接口，避免搜到每个示例都带的安装命令。
const terms = new Map();
for (const row of methods.children) {
  const labels = [...row.querySelectorAll(".meta, h2, .byline, .card > p, .api")];
  const url = row.querySelector(".original").href;
  const citation = url.replace("https://arxiv.org/abs/", "arXiv:");
  const tags = row.dataset.labels.split(" ");
  const keywords = [row.dataset.key, url, citation, ...tags.map(key => labelNames.get(key)),
    ...labels.map(label => label.textContent)];
  terms.set(row, normalize(keywords.join(" ")));
  // 筛选隐藏卡片后，论文库和图谱仍可独立打开详情。
  const dialog = row.querySelector("dialog");
  dialog.dataset.key = row.dataset.key;
  methodsById.set(row.dataset.key, {dialog, tags, year: row.dataset.year});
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
    addElement(parent, "small", "待归类", "venue");
    return;
  }
  for (const [kind, title] of [["technique", "技术"], ["problem", "问题"]]) {
    const keys = Object.keys(paper.tags).filter(key => catalog[key].kind === kind);
    if (!keys.length) continue;
    const group = addElement(parent, "div", "", `label-list ${kind}`);
    addElement(group, "span", title);
    for (const key of keys) {
      const link = addElement(group, "a", catalog[key].name);
      if (labelNames.has(key)) {
        link.href = `#map/paper/${key}/${encodeURIComponent(paper.citation)}`;
        link.title = "查看论文脉络";
      } else {
        const technique = papers.hidden ? "" : paperLabel.value;
        const problem = papers.hidden ? "" : paperProblem.value;
        link.href = kind === "problem" ? `#papers/${technique}/${key}` : `#papers/${key}/${problem}`;
        link.title = `筛选${title}`;
      }
    }
  }
}

function paperTitle(paper) {
  const published = methodsById.get(paper.module)?.year;
  if (paper.source === "arXiv" && published && published !== paper.year) {
    return `${paper.title}（${paper.year} 预印本，${published} 发表）`;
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
        ` · 引用 ${paper.cited_by.toLocaleString("zh-CN")}`, "quoted");
      count.title = `${paper.citation_source || "引用统计"}，统计于 ${paper.cited_at || "未知日期"}`;
    }
    if (paper.ccf) {
      const badge = addElement(citation, "span", `CCF ${paper.ccf}`, `ccf ccf-${paper.ccf.toLowerCase()}`);
      badge.title = `中国计算机学会推荐目录 ${paper.ccf_type || "会议或期刊"} ${paper.ccf} 类`;
    }
    if (paper.versions?.length) {
      const versions = addElement(citation, "span",
        ` · 另有 ${paper.versions.length} 个版本`, "versions");
      versions.title = paper.versions
        .map(version => version.doi ? `DOI:${version.doi}` : `arXiv:${version.arxiv}`).join("\n");
    }
    addElement(addElement(citation, "h2"), "a", paperTitle(paper)).href = paper.url;
    addElement(citation, "p", paper.authors.join(" · "));
    addPaperLabels(citation, paper);
    const links = addElement(row, "div", "", "links");
    if (paper.module) addElement(links, "button", "方法详情").dataset.open = paper.module;
    if (paper.repository) addElement(links, "a", "代码仓库 ↗").href = paper.repository;
    if (paper.arxiv) {
      addElement(links, "a", "PDF ↗").href = paper.url.replace("/abs/", "/pdf/");
    } else {
      addElement(links, "a", "原文 ↗").href = paper.url;
    }
    const id = `doi-${paperList.childElementCount}`;
    if (paper.doi || paper.arxiv) {
      addElement(links, "button", "复制 DOI", "copy").dataset.copy = id;
    }
    addElement(links, "span", paper.citation, "identifier").id = id;
  }
  more.hidden = paperList.childElementCount >= matches.length;
}

function filter() {
  const words = normalize(search.value).trim().split(/\s+/);
  const topic = topics.querySelector("[aria-pressed=true]").dataset.topic;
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
  } else {
    for (const row of methods.children) {
      row.hidden = (year.value && row.dataset.year !== year.value)
        || (topic && row.dataset.topic !== topic)
        || (illustrated.checked && !row.querySelector(".preview img"))
        || !words.every(word => terms.get(row).includes(word));
      if (!row.hidden) count++;
    }
  }
  document.querySelector("#count").textContent = `${count} ${papers.hidden ? "个方法" : "篇论文"}`;
  empty.hidden = count !== 0;
}

function selectTopic(selected) {
  for (const button of topics.children) {
    button.setAttribute("aria-pressed", String(button === selected));
  }
  filter();
}

function resetFilters(tag = "", problem = "") {
  paperLabel.value = catalog[tag]?.kind === "technique" ? tag : "";
  paperProblem.value = catalog[problem]?.kind === "problem" ? problem : "";
  search.value = "";
  year.value = "";
  illustrated.checked = false;
  selectTopic(topics.firstElementChild);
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
  addElement(list, "strong", "同标签论文");
  for (const item of related.slice(0, 3)) {
    const row = addElement(list, "div");
    addElement(row, "time", item.year);
    addElement(row, "a", paperTitle(item)).href = `#map/paper/${tag}/${encodeURIComponent(item.citation)}`;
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
  container.dataset.center = tag;
  container.dataset.citation = paper?.citation || "";
  container.replaceChildren(document.getElementById(`trail-${tag}`).content.cloneNode(true));
  inspectLabel(container, tag);
}

function focusMap(key, tag, citation) {
  const all = key === "all";
  const overview = document.querySelector(".all-labels");
  overview.href = all ? "#map" : "#map/all";
  overview.textContent = all ? "查看标签脉络" : "标签年表";
  graph.querySelector(".chronology").hidden = !all;
  graph.querySelector(".lineage").hidden = all;
  graph.querySelector(".map-references").hidden = all;
  if (all) {
    graph.querySelector(".focus-paper").hidden = true;
    direction.selectedIndex = -1;
    direction.hidden = true;
    return;
  }
  direction.hidden = false;
  loadIndex();
  const method = methodsById.get(key);
  let paper;
  if (method) {
    paper = library.find(item => item.module === key);
    tag = method.tags.includes(tag) ? tag : method.tags[0];
  } else if (key === "paper") {
    paper = library.find(item => encodeURIComponent(item.citation) === citation && item.labels.includes(tag));
  }
  if (!labelNames.has(tag)) tag = methodsById.get("edl").tags[0];
  direction.value = tag;
  const focus = graph.querySelector(".focus-paper");
  focus.replaceChildren();
  focus.hidden = !paper;
  if (paper) {
    const line = addElement(focus, "div");
    addElement(line, "time", paper.year);
    addElement(line, "a", paperTitle(paper) + " ↗").href = paper.url;
    if (paper.module) addElement(line, "button", "方法详情").dataset.open = paper.module;
    addPaperLabels(focus, paper);
    for (const link of focus.querySelectorAll(".label-list a")) {
      if (link.textContent === labelNames.get(tag)) link.setAttribute("aria-current", "true");
    }
  }
  const lineage = graph.querySelector(".lineage");
  showTrail(lineage, tag, paper);
  const classic = lineage.querySelector(".pair article:first-child [data-open]")?.dataset.open;
  const source = method || methodsById.get(paper ? paper.module : classic);
  const references = graph.querySelector(".map-references");
  references.replaceChildren();
  if (source) references.append(source.dialog.querySelector(".references").cloneNode(true));
}

function showMethodTrail(key, tag) {
  loadIndex();
  const {dialog, tags} = methodsById.get(key);
  const active = tag || tags[0];
  for (const button of dialog.querySelectorAll("[data-label]")) {
    button.setAttribute("aria-pressed", String(button.dataset.label === active));
  }
  dialog.querySelector(".map-link").href = `#map/${key}/${active}`;
  showTrail(dialog.querySelector(".lineage"), active, library.find(item => item.module === key));
}

function openMethod(key, part, tag) {
  const dialog = methodsById.get(key)?.dialog;
  if (!dialog) return;
  const previous = document.querySelector("dialog[data-key][open]");
  if (previous && previous !== dialog) previous.close();
  if (!dialog.open || tag) showMethodTrail(key, tag);
  if (!dialog.open) dialog.showModal();
  const frame = dialog.querySelector("iframe");
  if (frame && !frame.hasAttribute("src")) frame.src = frame.dataset.url;
  const section = [...dialog.querySelectorAll("[data-part]")].find(el => el.dataset.part === part);
  dialog.scrollTop = section ? section.offsetTop - dialog.querySelector(".jump-bar").offsetHeight - 15 : 0;
}

function showSection() {
  const [section, key, tag, citation] = location.hash.split("/");
  const recent = section === "#papers";
  const map = section === "#map";
  const active = map ? "#map" : recent ? "#papers" : "#methods";
  document.querySelector("dialog[data-key][open]")?.close();
  for (const link of document.querySelectorAll("nav a[href^='#']")) {
    link.setAttribute("aria-current", link.hash === active ? "page" : "false");
  }
  methods.hidden = recent || map;
  papers.hidden = !recent;
  graph.hidden = !map;
  document.querySelector(".hero").classList.toggle("map-hero", map);
  document.querySelector(".map-choice").hidden = !map;
  paperLabel.hidden = !recent;
  paperProblem.hidden = !recent;
  paperSort.hidden = !recent;
  document.querySelector(".toolbar").classList.toggle("paper-tools", recent);
  document.querySelector(".toolbar").hidden = map;
  document.querySelector(".search").hidden = map;
  document.querySelector(".figure-filter").hidden = recent;
  document.querySelector(".updated").hidden = !recent;
  empty.hidden = true;
  if (map) {
    document.querySelector("h1").textContent = key === "all" ? "标签年表" : "论文脉络";
    subtitle.textContent = key === "all" ? "按各标签的经典论文年份排列。选择一个标签，沿时间查看关联方向。"
      : "按经典论文年份梳理研究方向。点选标签，查看经典与最新论文。";
    focusMap(key, tag, citation);
    return;
  }
  if (recent) loadIndex();
  topics.hidden = recent;
  document.querySelector("h1").textContent = recent ? "论文库" : "证据理论方法库";
  subtitle.textContent = recent ? "每日检索 arXiv、Crossref、OpenAlex 与 Semantic Scholar，默认按引用次数排序。" : methodSubtitle;
  search.placeholder = recent ? "搜索技术、问题、论文、作者、刊物或编号" : methodHint;
  const options = recent ? [...new Set(library.map(row => row.year))].map(y => new Option(y)) : years;
  year.replaceChildren(year.options[0], ...options);
  resetFilters(recent ? key : "", recent ? tag : "");
  if (section === "#method") openMethod(key);
}

let noticeTimer;
function notify(message) {
  const notice = document.querySelector("dialog[open] .notice") || document.querySelector("body > .notice");
  clearTimeout(noticeTimer);
  for (const previous of document.querySelectorAll(".notice")) previous.textContent = "";
  notice.textContent = message;
  noticeTimer = setTimeout(() => { notice.textContent = ""; }, 2400);
}

async function copy(button) {
  const source = document.getElementById(button.dataset.copy);
  try {
    await navigator.clipboard.writeText(source.textContent);
    notify(`${button.textContent.slice(2)}已复制`);
  } catch {
    // 拒绝剪贴板权限时保留选区，让用户仍能手动复制。
    const dialog = source.closest("dialog");
    if (dialog && !dialog.open) openMethod(dialog.id.slice(8), "code");
    source.classList.add("selectable");
    const selection = window.getSelection();
    selection.selectAllChildren(source);
    notify("已选中内容，请手动复制");
  }
}

search.addEventListener("input", filter);
year.addEventListener("change", filter);
paperSort.addEventListener("change", filter);
direction.addEventListener("change", () => { location.hash = `#map/label/${direction.value}`; });
for (const select of [paperLabel, paperProblem]) {
  select.addEventListener("change", () => {
    const hash = `#papers/${paperLabel.value}/${paperProblem.value}`.replace(/\/+$/, "");
    history.replaceState(null, "", hash);
    filter();
  });
}
illustrated.addEventListener("change", filter);
more.addEventListener("click", showMore);
empty.querySelector("button").addEventListener("click", () => {
  if (!papers.hidden) history.replaceState(null, "", "#papers");
  resetFilters();
});
topics.addEventListener("click", event => {
  if (event.target.matches("button")) selectTopic(event.target);
});
document.addEventListener("keydown", event => {
  if (event.key === "/" && graph.hidden && event.target !== search && !document.querySelector("dialog[open]")
      && !event.metaKey && !event.ctrlKey && !event.altKey) {
    event.preventDefault();
    search.focus();
  }
});
document.addEventListener("click", event => {
  const button = event.target.closest("button");
  if (button?.dataset.inspect) inspectLabel(button.closest(".lineage"), button.dataset.inspect);
  else if (button?.dataset.label) openMethod(button.closest("dialog").dataset.key, "links", button.dataset.label);
  else if (button?.dataset.open) openMethod(button.dataset.open, button.dataset.jump);
  else if (button?.dataset.jump) openMethod(button.closest("dialog").dataset.key, button.dataset.jump);
  else if (!button && event.target.closest(".card") && !event.target.closest("a")) {
    openMethod(event.target.closest(".card").dataset.key);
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
    link.textContent = "在原文中查看图片 ↗";
    zoom.replaceWith(link);
    return;
  }
  const preview = image.closest(".preview");
  if (preview) preview.textContent = "查看原文图号与解读 ↗";
}
for (const image of document.querySelectorAll(".preview img, .zoom img")) {
  image.addEventListener("error", () => imageFallback(image), {once: true});
  if (image.complete && !image.naturalWidth) imageFallback(image);
}
for (const dialog of document.querySelectorAll("dialog[data-key]")) {
  dialog.addEventListener("close", () => {
    if (location.hash === `#method/${dialog.dataset.key}`) {
      history.replaceState(null, "", "#methods");
    }
  });
}
window.addEventListener("hashchange", showSection);
showSection();
