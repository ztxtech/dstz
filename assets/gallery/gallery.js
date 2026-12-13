"use strict";

const search = document.querySelector("input[type=search]");
const topics = document.querySelector(".topics");
const year = document.querySelector("select");
const methods = document.querySelector(".methods");
const papers = document.querySelector(".papers");
const paperList = papers.querySelector(".results");
const more = papers.querySelector(".more");
const illustrated = document.querySelector("#illustrated");
const graph = document.querySelector(".map");
const nodes = new Map([...graph.querySelectorAll(".node")].map(node => [node.dataset.key, node]));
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

// 只索引引用、说明和接口，避免搜到每个示例都带的安装命令。
const terms = new Map();
for (const row of methods.children) {
  const labels = [...row.querySelectorAll(".meta, h2, .byline, .card > p, .api")];
  const url = row.querySelector(".original").href;
  const citation = url.replace("https://arxiv.org/abs/", "arXiv:");
  const keywords = [row.dataset.key, url, citation, ...labels.map(label => label.textContent)];
  terms.set(row, normalize(keywords.join(" ")));
  // 筛选隐藏卡片后，论文库和图谱仍可独立打开详情。
  const dialog = row.querySelector("dialog");
  dialog.dataset.key = row.dataset.key;
  document.body.append(dialog);
}

function loadIndex() {
  if (library) return;
  library = JSON.parse(document.querySelector("#paper-index").content.textContent);
  for (const paper of library) {
    const arxiv = paper.url.replace("https://arxiv.org/abs/", "arXiv:");
    paper.year = paper.published.slice(0, 4);
    paper.terms = normalize([paper.title, ...paper.authors, paper.venue, paper.citation,
      paper.url, arxiv, paper.source, paper.year].join(" "));
  }
}

function addElement(parent, tag, text, className) {
  const element = document.createElement(tag);
  if (text) element.textContent = text;
  if (className) element.className = className;
  parent.append(element);
  return element;
}

function showMore() {
  const start = paperList.childElementCount;
  for (const paper of matches.slice(start, start + 30)) {
    const row = addElement(paperList, "article", "", "paper");
    const citation = addElement(row, "div");
    addElement(citation, "time", paper.published).dateTime = paper.published;
    addElement(citation, "span", ` · ${paper.venue || paper.source}`, "venue");
    addElement(addElement(citation, "h2"), "a", paper.title).href = paper.url;
    addElement(citation, "p", paper.authors.join(" · "));
    const links = addElement(row, "div", "", "links");
    if (paper.module) addElement(links, "button", "方法详情").dataset.open = paper.module;
    if (paper.arxiv) {
      addElement(links, "a", "PDF ↗").href = paper.url.replace("/abs/", "/pdf/");
    } else {
      addElement(links, "a", "原文 ↗").href = paper.url;
    }
    const id = `doi-${paperList.childElementCount}`;
    addElement(links, "button", "复制 DOI", "copy").dataset.copy = id;
    addElement(links, "span", paper.citation, "identifier").id = id;
  }
  more.hidden = paperList.childElementCount >= matches.length;
}

function filter() {
  const words = normalize(search.value).trim().split(/\s+/);
  const topic = topics.querySelector("[aria-pressed=true]").dataset.topic;
  let count = 0;
  if (!papers.hidden) {
    matches = library.filter(paper => (!year.value || paper.year === year.value)
      && words.every(word => paper.terms.includes(word)));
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

function resetFilters() {
  search.value = "";
  year.value = "";
  illustrated.checked = false;
  selectTopic(topics.firstElementChild);
}

// 全图的跨行连线走不同的留白。聚焦单篇时重新排成三列。
const routes = {
  "shannon/deng-entropy": "M100 106 V116 Q100 130 114 130 H466 Q480 130 480 116 V106",
  "shannon/rps-entropy": "M100 34 Q100 12 122 12 H708 Q730 12 730 31",
  "rps/rgs": "M981 106 Q1034 106 1034 155 V293 Q1034 314 981 314",
  "deng-entropy/rgs": "M570 106 V119 Q570 130 581 130 H824 Q835 130 835 141 V294 Q835 304 852 304 L883 312",
  "yager/pcr-five": "M310 174 Q310 149 335 149 H705 Q730 149 730 171",
  "dempster/cautious": "M148 246 Q148 270 172 270 H286 Q310 270 310 311",
  "enn/ecm": "M310 454 Q310 423 341 423 H699 Q730 423 730 389",
  "idm/edl": "M100 526 Q100 547 121 547 H459 Q480 547 480 526",
  "edl/tmc": "M560 526 Q560 547 581 547 H919 Q940 547 940 529",
  "dempster/tmc": "M52 246 V280 Q52 295 67 295 H794 Q835 295 835 336 V409 Q835 423 850 423 H926 Q940 423 940 451"
};

function connector(edge, focus) {
  const {from, to} = edge.dataset;
  if (!focus && routes[`${from}/${to}`]) return routes[`${from}/${to}`];
  const [x, y] = nodes.get(from).getAttribute("transform").match(/\d+/g).map(Number);
  const [u, v] = nodes.get(to).getAttribute("transform").match(/\d+/g).map(Number);
  if (x === u) return `M${x} ${y + 36} V${v - 39}`;
  const dx = Math.sign(u - x);
  const middle = (x + u) / 2;
  return `M${x + dx * 87} ${y} C${middle} ${y} ${middle} ${v} ${u - dx * 90} ${v}`;
}

function focusMap(key) {
  const focus = nodes.has(key) ? key : "";
  const left = [];
  const right = [];
  for (const edge of graph.querySelectorAll(".edge")) {
    const {from, to} = edge.dataset;
    const visible = focus ? from === focus || to === focus : !edge.hasAttribute("data-extra");
    edge.classList.toggle("off", !visible);
    if (from === focus) right.push(to);
    if (to === focus) left.push(from);
  }
  const height = Math.max(2, left.length, right.length) * 94;
  graph.querySelector("svg").setAttribute("viewBox", focus ? `0 0 840 ${height}` : "0 0 1040 560");
  for (const [id, node] of nodes) {
    node.dataset.origin ??= node.getAttribute("transform");
    node.setAttribute("transform", node.dataset.origin);
    node.classList.toggle("off", Boolean(focus && id !== focus && !left.includes(id) && !right.includes(id)));
    node.classList.toggle("selected", id === focus);
    if (!focus) continue;
    const column = left.includes(id) ? left : right;
    const x = id === focus ? 420 : column === left ? 112 : 728;
    const y = id === focus ? height / 2 : height / 2 + (2 * column.indexOf(id) - column.length + 1) * 47;
    node.setAttribute("transform", `translate(${x},${y})`);
  }
  for (const edge of graph.querySelectorAll(".edge:not(.off)")) {
    edge.setAttribute("d", connector(edge, focus));
  }
  const detail = graph.querySelector(".map-detail");
  detail.hidden = !focus;
  const viewport = graph.querySelector(".map-scroll");
  viewport.scrollTop = 0;
  viewport.scrollLeft = 0;
  if (!focus) return;
  const dialog = document.getElementById(`example-${focus}`);
  detail.querySelector("h2").textContent = dialog.querySelector("h2").textContent;
  detail.querySelector("button").dataset.open = focus;
  detail.querySelector("ul").replaceWith(dialog.querySelector("ul").cloneNode(true));
  const bounds = nodes.get(focus).getBoundingClientRect();
  viewport.scrollLeft += bounds.left - viewport.getBoundingClientRect().left
    + (bounds.width - viewport.clientWidth) / 2;
  viewport.scrollTop = (viewport.scrollHeight - viewport.clientHeight) / 2;
}

function openMethod(key, part) {
  const dialog = document.getElementById(`example-${key}`);
  if (!dialog) return;
  const previous = document.querySelector("dialog[data-key][open]");
  if (previous && previous !== dialog) previous.close();
  if (!dialog.open) dialog.showModal();
  const frame = dialog.querySelector("iframe");
  if (frame && !frame.hasAttribute("src")) frame.src = frame.dataset.url;
  const section = [...dialog.querySelectorAll("[data-part]")].find(el => el.dataset.part === part);
  dialog.scrollTop = section ? section.offsetTop - dialog.querySelector(".jump-bar").offsetHeight - 15 : 0;
}

function showSection() {
  const [section, key] = location.hash.split("/");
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
  document.querySelector(".toolbar").hidden = map;
  document.querySelector(".search").hidden = map;
  document.querySelector(".figure-filter").hidden = recent;
  document.querySelector(".updated").hidden = !recent;
  empty.hidden = true;
  if (map) {
    document.querySelector("h1").textContent = "论文脉络";
    subtitle.textContent = "点击节点，查看这篇论文引用了谁、被谁引用，以及相关方法的区别。";
    focusMap(key);
    return;
  }
  if (recent) loadIndex();
  topics.hidden = recent;
  document.querySelector("h1").textContent = recent ? "论文库" : "证据理论方法库";
  subtitle.textContent = recent ? "每日检索 arXiv、Crossref 和 OpenAlex，按论文日期倒序排列。" : methodSubtitle;
  search.placeholder = recent ? "搜索标题、作者、刊物、DOI 或 arXiv 编号" : methodHint;
  const options = recent ? [...new Set(library.map(row => row.year))].map(y => new Option(y)) : years;
  year.replaceChildren(year.options[0], ...options);
  resetFilters();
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
illustrated.addEventListener("change", filter);
more.addEventListener("click", showMore);
empty.querySelector("button").addEventListener("click", resetFilters);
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
  if (button?.dataset.open) openMethod(button.dataset.open, button.dataset.jump);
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
  if (event.target.closest(".map-link")) event.target.closest("dialog").close();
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
