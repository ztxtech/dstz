"use strict";

const search = document.querySelector("input[type=search]");
const topics = document.querySelector(".topics");
const year = document.querySelector("select");
const methods = document.querySelector(".methods");
const papers = document.querySelector(".papers");
const empty = document.querySelector(".empty");
const subtitle = document.querySelector("#subtitle");
const methodSubtitle = subtitle.textContent;
const methodHint = search.placeholder;
const years = [...year.options].slice(1);

function normalize(text) {
  return text.toLowerCase().normalize("NFKD")
    .replace(/\p{M}/gu, "").replaceAll("œ", "oe").replace(/[-‐–—_]/g, " ");
}

// 只索引引用、说明和接口，避免搜到每个示例都带的安装命令。
const terms = new Map();
for (const row of document.querySelectorAll("article")) {
  const labels = [...row.querySelectorAll(".meta, h2, p, .original, .api, .identifier")];
  const url = row.querySelector(".original, h2 a").href;
  const citation = url.replace("https://arxiv.org/abs/", "arXiv:");
  const keywords = [row.dataset.key, url, citation, ...labels.map(label => label.textContent)];
  terms.set(row, normalize(keywords.join(" ")));
}

function filter() {
  const words = normalize(search.value).trim().split(/\s+/);
  const topic = topics.querySelector("[aria-pressed=true]").dataset.topic;
  const current = methods.hidden ? papers : methods;
  let count = 0;
  for (const row of current.children) {
    row.hidden = (year.value && row.dataset.year !== year.value)
      || (topic && row.dataset.topic !== topic)
      || !words.every(word => terms.get(row).includes(word));
    if (!row.hidden) count++;
  }
  document.querySelector("#count").textContent = `${count} ${methods.hidden ? "篇论文" : "个方法"}`;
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
  selectTopic(topics.firstElementChild);
}

function showSection() {
  const recent = location.hash === "#papers";
  for (const link of document.querySelectorAll("nav a[href^='#']")) {
    link.setAttribute("aria-current", link.hash === (recent ? "#papers" : "#methods") ? "page" : "false");
  }
  methods.hidden = recent;
  papers.hidden = !recent;
  topics.hidden = recent;
  document.querySelector(".updated").hidden = !recent || !papers.childElementCount;
  document.querySelector("h1").textContent = recent ? "论文速递" : "证据理论方法库";
  subtitle.textContent = recent ? "按题名从 arXiv 每日检索证据理论与证据学习预印本。" : methodSubtitle;
  search.placeholder = recent ? "搜索论文标题、作者或 arXiv 编号" : methodHint;
  const paperYears = [...new Set([...papers.children].map(row => row.dataset.year))];
  year.replaceChildren(year.options[0], ...(recent ? paperYears.map(y => new Option(y)) : years));
  resetFilters();
  if (recent && !papers.childElementCount) {
    empty.hidden = true;
    subtitle.textContent = "本次离线构建仅包含方法示例。";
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

async function copy(button) {
  const source = document.getElementById(button.dataset.copy);
  try {
    await navigator.clipboard.writeText(source.textContent);
    notify(`${button.textContent.slice(2)}已复制`);
  } catch {
    // 拒绝剪贴板权限时保留选区，让用户仍能手动复制。
    const dialog = source.closest("dialog");
    if (dialog && !dialog.open) dialog.showModal();
    source.classList.add("selectable");
    const selection = window.getSelection();
    selection.selectAllChildren(source);
    notify("已选中内容，请手动复制");
  }
}

search.addEventListener("input", filter);
year.addEventListener("change", filter);
empty.querySelector("button").addEventListener("click", resetFilters);
topics.addEventListener("click", event => {
  if (event.target.matches("button")) selectTopic(event.target);
});
document.addEventListener("keydown", event => {
  if (event.key === "/" && event.target !== search && !document.querySelector("dialog[open]")
      && !event.metaKey && !event.ctrlKey && !event.altKey) {
    event.preventDefault();
    search.focus();
  }
});
document.addEventListener("click", event => {
  const button = event.target.closest("button");
  if (button?.dataset.open) document.getElementById(`example-${button.dataset.open}`).showModal();
  if (button?.dataset.copy) copy(button);
  if (event.target.matches("dialog")) event.target.close();
});
window.addEventListener("hashchange", showSection);
showSection();
