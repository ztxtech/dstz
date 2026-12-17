(function (global) {
  'use strict';

  const T = global.DSTZGalleryText || ((source) => source);
  const LOCALE = global.DSTZGalleryLocale || 'zh-CN';
  const TAU = Math.PI * 2;
  const GOLDEN = Math.PI * (3 - Math.sqrt(5));
  const UNCLASSIFIED_ID = 'group:unclassified';
  const UNCLASSIFIED_HASH = '#map/unclassified';
  const TOP_TIER_KEYS = ['top-10', 'top-20', 'top-50', 'top-200'];
  const reducedMotion = global.matchMedia && global.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function element(tag, properties, ...children) {
    const node = document.createElement(tag);
    for (const [key, value] of Object.entries(properties || {})) {
      if (value === false || value == null) continue;
      if (key === 'text') node.textContent = value;
      else if (key === 'className') node.className = value;
      else if (key === 'dataset') Object.assign(node.dataset, value);
      else if (key.startsWith('on') && typeof value === 'function') node.addEventListener(key.slice(2).toLowerCase(), value);
      else node.setAttribute(key, value === true ? '' : String(value));
    }
    for (const child of children.flat()) {
      if (child == null) continue;
      node.append(child instanceof Node ? child : document.createTextNode(String(child)));
    }
    return node;
  }

  function clear(node) {
    node.replaceChildren();
    return node;
  }

  function appendContent(parent, ...children) {
    for (const child of children.flat()) {
      if (child != null) parent.append(child instanceof Node ? child : document.createTextNode(String(child)));
    }
    return parent;
  }

  function count(value, fallback) {
    const parsed = Number(value);
    return Number.isFinite(parsed) ? parsed : fallback;
  }

  function clamp(value, minimum, maximum) {
    return Math.max(minimum, Math.min(maximum, value));
  }

  function list(value) {
    return Array.isArray(value) ? value.filter(Boolean) : [];
  }

  function names(value) {
    if (Array.isArray(value)) return value.filter(Boolean).join(T('、'));
    return value || T('作者未注明');
  }

  function displayedAliases(catalog) {
    const source = catalog && Object.prototype.hasOwnProperty.call(catalog, 'displayAliases')
      ? catalog.displayAliases
      : catalog && catalog.aliases;
    return list(source);
  }

  function hashNumber(value) {
    let hash = 2166136261;
    for (let index = 0; index < value.length; index += 1) {
      hash ^= value.charCodeAt(index);
      hash = Math.imul(hash, 16777619);
    }
    return hash >>> 0;
  }

  function decodePart(value) {
    try { return decodeURIComponent(value); }
    catch (error) { return value; }
  }

  function encodePart(value) {
    return encodeURIComponent(String(value));
  }

  function parseHash(rawHash) {
    const raw = String(rawHash || '').replace(/^#/, '').replace(/^\/+/, '').split(/[?]/)[0];
    if (!raw) return { type: 'other' };
    const parts = raw.split('/');
    if (parts[0] !== 'map') return { type: 'other' };
    if (parts.length === 1 || !parts[1]) return { type: 'map' };
    if (parts[1] === 'all') return { type: 'all' };
    if (parts[1] === 'label') return { type: 'label', tag: decodePart(parts[2] || '') };
    if (parts[1] === 'paper') return { type: 'paper', tag: decodePart(parts[2] || ''), citation: decodePart(parts.slice(3).join('/')) };
    if (parts[1] === 'unclassified') return { type: 'unclassified' };
    return { type: 'method', method: decodePart(parts.slice(1).join('/')) };
  }

  function safeExternalUrl(value) {
    if (!value || typeof value !== 'string') return null;
    try {
      const url = new URL(value, global.location.href);
      return url.protocol === 'https:' || url.protocol === 'http:' ? url.href : null;
    } catch (error) { return null; }
  }

  function safeImageUrl(value) {
    if (!value || typeof value !== 'string') return null;
    if (/^data:image\/(?:png|jpeg|webp|gif);base64,/i.test(value)) return value;
    try {
      const url = new URL(value, global.location.href);
      return url.protocol === 'https:' || url.protocol === 'http:' ? url.href : null;
    } catch (error) { return null; }
  }

  const MATH_TAGS = new Set([
    'math', 'mrow', 'mi', 'mo', 'mn', 'mtext', 'mspace', 'mfrac', 'msqrt', 'mroot', 'mstyle',
    'merror', 'mpadded', 'mphantom', 'mfenced', 'menclose', 'msub', 'msup', 'msubsup', 'munder',
    'mover', 'munderover', 'mmultiscripts', 'mprescripts', 'none', 'semantics', 'annotation',
    'mtable', 'mtr', 'mtd'
  ]);
  const MATH_ATTRIBUTES = new Set([
    'xmlns', 'display', 'displaystyle', 'mathvariant', 'stretchy', 'fence', 'separator', 'lspace',
    'rspace', 'minsize', 'maxsize', 'columnalign', 'rowalign', 'columnspacing', 'rowspacing', 'frame',
    'notation', 'width', 'height', 'depth', 'voffset', 'movablelimits', 'accent', 'accentunder',
    'linethickness', 'numalign', 'denomalign', 'bevelled', 'open', 'close', 'separators', 'largeop',
    'symmetric', 'mathsize', 'scriptsizemultiplier', 'scriptminsize', 'subscriptshift',
    'superscriptshift', 'encoding', 'form', 'scriptlevel', 'columnalign', 'columnlines', 'rowlines'
  ]);

  function copyMathNode(source, targetDocument) {
    if (source.nodeType === Node.TEXT_NODE) return targetDocument.createTextNode(source.nodeValue || '');
    if (source.nodeType !== Node.ELEMENT_NODE) return null;
    const name = source.localName.toLowerCase();
    if (!MATH_TAGS.has(name)) return null;
    const output = targetDocument.createElementNS('http://www.w3.org/1998/Math/MathML', name);
    for (const attribute of Array.from(source.attributes)) {
      const key = attribute.name.toLowerCase();
      if (MATH_ATTRIBUTES.has(key)) output.setAttribute(attribute.name, attribute.value);
    }
    for (const child of Array.from(source.childNodes)) {
      const copied = copyMathNode(child, targetDocument);
      if (copied) output.append(copied);
    }
    return output;
  }

  function sanitizedMath(source) {
    if (!source || typeof DOMParser !== 'function') return null;
    const parsed = new DOMParser().parseFromString(String(source), 'text/html');
    const math = parsed.querySelector('math');
    return math ? copyMathNode(math, document) : null;
  }

  function buildModel(input) {
    const data = input && typeof input === 'object' ? input : {};
    const rawLabels = data.labels && typeof data.labels === 'object' ? data.labels : {};
    const catalog = data.catalog && typeof data.catalog === 'object' ? data.catalog : {};
    const labels = Object.entries(rawLabels).map(([tag, raw]) => ({
      ...raw,
      tag,
      name: raw.name || tag,
      year: count(raw.year || (raw.classic && raw.classic.year), 0),
      count: count(raw.count, 0),
      previous: list(raw.previous),
      next: list(raw.next),
      similar: list(raw.similar),
      methods: list(raw.methods),
      classic: raw.classic || null,
      latest: raw.latest || null,
      catalog: catalog[tag] || {}
    }));
    const labelMap = new Map(labels.map((label) => [label.tag, label]));
    const papers = list(data.papers).map((raw, index) => {
      const paperLabels = list(raw.labels).filter((tag) => labelMap.has(tag));
      const topTiers = list(raw.top_tiers).filter((tier) => TOP_TIER_KEYS.includes(tier));
      if (!topTiers.length && raw.is_top) topTiers.push('top-200');
      return {
        ...raw,
        index,
        id: `paper:${index}`,
        citation: raw.citation || raw.url || raw.title || `paper-${index + 1}`,
        title: raw.title || T('未命名论文'),
        authors: raw.authors || [],
        year: raw.year || (raw.published ? String(raw.published).slice(0, 4) : ''),
        venue: raw.venue || '',
        cited_by: count(raw.cited_by, 0),
        labels: paperLabels,
        tags: raw.tags && typeof raw.tags === 'object' ? raw.tags : {},
        top_tiers: topTiers,
        is_top: Boolean(raw.is_top),
        is_docs: Boolean(raw.is_docs),
        is_rule: Boolean(raw.is_rule),
        is_method: Boolean(raw.is_method),
        visual: raw.visual && typeof raw.visual === 'object' ? raw.visual : null
      };
    });
    const labelNodes = labels.map((label) => ({ ...label, id: `label:${label.tag}`, type: 'label' }));
    const labelNodeMap = new Map(labelNodes.map((label) => [label.tag, label]));
    const paperNodes = papers.map((paper) => ({ ...paper, type: 'paper' }));
    const unclassifiedPapers = paperNodes.filter((paper) => !paper.labels.length);
    const unclassifiedNode = unclassifiedPapers.length ? {
      id: UNCLASSIFIED_ID, type: 'unclassified', tag: 'unclassified', name: T('未归类论文'), count: unclassifiedPapers.length,
      paperIds: unclassifiedPapers.map((paper) => paper.id)
    } : null;
    const paperMap = new Map(paperNodes.map((paper) => [paper.citation, paper]));
    const relationNotes = new Map();
    for (const relation of list(data.relations)) {
      if (!relation || !relation.from || !relation.to) continue;
      relationNotes.set(`${relation.from}\u0000${relation.to}`, relation);
      relationNotes.set(`${relation.to}\u0000${relation.from}`, relation);
    }
    const lineage = new Map();
    function addLineage(from, to, channel) {
      if (!labelNodeMap.has(from) || !labelNodeMap.has(to) || from === to) return;
      const key = `${from}\u0000${to}`;
      if (!lineage.has(key)) lineage.set(key, { id: `lineage:${from}:${to}`, source: `label:${from}`, target: `label:${to}`, kind: 'lineage', channels: new Set() });
      lineage.get(key).channels.add(channel);
    }
    for (const label of labels) {
      for (const previous of label.previous) addLineage(previous, label.tag, 'previous');
      for (const next of label.next) addLineage(label.tag, next, 'next');
    }
    const labelEdges = Array.from(lineage.values()).map((edge) => ({ ...edge, note: relationNotes.get(`${edge.source.slice(6)}\u0000${edge.target.slice(6)}`) }));
    const similarKeys = new Map();
    for (const label of labels) {
      for (const similar of label.similar) {
        if (!labelNodeMap.has(similar) || similar === label.tag) continue;
        const pair = [label.tag, similar].sort();
        const key = pair.join('\u0000');
        if (!similarKeys.has(key)) similarKeys.set(key, { id: `similar:${pair[0]}:${pair[1]}`, source: `label:${pair[0]}`, target: `label:${pair[1]}`, kind: 'similar', channels: new Set(['similar']) });
      }
    }
    labelEdges.push(...similarKeys.values());
    const membershipEdges = [];
    for (const paper of paperNodes) {
      if (paper.labels.length) {
        for (const tag of paper.labels) membershipEdges.push({ id: `member:${paper.id}:${tag}`, source: paper.id, target: `label:${tag}`, kind: 'membership', channels: new Set(['membership']) });
      } else if (unclassifiedNode) {
        membershipEdges.push({ id: `member:${paper.id}:unclassified`, source: paper.id, target: unclassifiedNode.id, kind: 'membership', channels: new Set(['membership']), virtual: true });
      }
    }
    const adjacency = new Map();
    function connect(edge) {
      if (!adjacency.has(edge.source)) adjacency.set(edge.source, new Set());
      if (!adjacency.has(edge.target)) adjacency.set(edge.target, new Set());
      adjacency.get(edge.source).add(edge.target);
      adjacency.get(edge.target).add(edge.source);
    }
    labelEdges.forEach(connect);
    membershipEdges.forEach(connect);
    const allNodes = [...labelNodes, ...(unclassifiedNode ? [unclassifiedNode] : []), ...paperNodes];
    return { labels, labelNodes, labelMap, labelNodeMap, papers, paperNodes, paperMap, unclassifiedNode, labelEdges, membershipEdges, adjacency, allNodes, catalog };
  }

  function mount(root, data, handlers) {
    if (!(root instanceof Element)) throw new TypeError(T('DSTZGraph.mount 需要一个有效的容器元素。'));
    const model = buildModel(data);
    const actions = handlers && typeof handlers === 'object' ? handlers : {};
    root.classList.add('dstz-graph');
    root.innerHTML = `
      <div class="dg-head">
        <div class="dg-heading">
          <div><h3>${T('研究知识图谱')}</h3><p>${T('从方向、论文和连线出发，查看整个研究脉络。')}</p></div>
          <div class="dg-view-switch" role="tablist" aria-label="${T('图谱视图')}">
            <button type="button" role="tab" data-view="graph" aria-selected="true">${T('全图')}</button>
            <button type="button" role="tab" data-view="all" aria-selected="false">${T('标签年表')}</button>
          </div>
        </div>
        <div class="dg-search-row">
          <div class="dg-search">
            <input type="search" role="combobox" aria-label="${T('搜索标签或论文')}" aria-autocomplete="list" aria-expanded="false" aria-controls="dg-search-results" autocomplete="off" placeholder="${T('搜索标签、题名、作者或关键词')}">
            <span class="dg-search-count" aria-hidden="true"></span>
            <button type="button" class="dg-search-clear" aria-label="${T('清空搜索')}" hidden>${T('清除')}</button>
          </div>
          <button type="button" class="dg-head-action" data-open-browser>${T('节点列表')}</button>
          <div class="dg-search-results" id="dg-search-results" role="listbox" hidden></div>
        </div>
        <div class="dg-controls" aria-label="${T('图谱筛选与布局')}">
          <label class="dg-control"><span>${T('布局')}</span><select data-layout aria-label="${T('图谱布局')}"><option value="force">${T('关系聚类')}</option><option value="time">${T('年代排列')}</option></select></label>
          <label class="dg-check"><input type="checkbox" data-show-papers checked>${T('显示论文')}</label>
          <label class="dg-control"><span>${T('引用排名')}</span><select data-paper-type aria-label="${T('引用排名')}"><option value="all">${T('全部论文')}</option><option value="top-10">Top 10</option><option value="top-20">Top 20</option><option value="top-50">Top 50</option><option value="top-200">Top 200</option></select></label>
          <div class="dg-checks" role="group" aria-label="${T('显示哪些连线')}">
            <label class="dg-check"><input type="checkbox" data-edge="previous" checked>${T('前序')}</label>
            <label class="dg-check"><input type="checkbox" data-edge="next" checked>${T('后续')}</label>
            <label class="dg-check"><input type="checkbox" data-edge="similar" checked>${T('相似')}</label>
            <label class="dg-check"><input type="checkbox" data-edge="membership" checked>${T('论文归属')}</label>
          </div>
          <button type="button" class="dg-button" data-neighborhood hidden>${T('只看相邻节点')}</button>
        </div>
      </div>
      <div class="dg-main">
        <div class="dg-stage">
          <canvas tabindex="0" role="application" aria-label="${T('研究知识图谱。使用方向键切换节点，Enter 打开，加减号缩放，0 适配全图，Esc 清除选择。')}"></canvas>
          <div class="dg-empty" hidden></div>
          <div class="dg-stage-tools" aria-label="${T('视图工具')}">
            <div class="dg-zoom-row"><button type="button" data-zoom="in" aria-label="${T('放大')}" title="${T('放大')}">+</button><button type="button" data-zoom="out" aria-label="${T('缩小')}" title="${T('缩小')}">−</button><button type="button" data-fit aria-label="${T('适配全图')}" title="${T('适配全图')}">⌂</button><button type="button" data-reset aria-label="${T('重置节点位置与视图')}" title="${T('重置节点位置与视图')}">↺</button></div>
          </div>
          <div class="dg-legend" aria-label="${T('图例')}">
            <span><i class="dg-dot is-top-10"></i>Top 10</span><span><i class="dg-dot is-top-20"></i>Top 20</span>
            <span><i class="dg-dot is-top-50"></i>Top 50</span><span><i class="dg-dot is-top-200"></i>Top 200</span>
            <span><i class="dg-dot is-other"></i>${T('其他论文')}</span>
            <span><i class="dg-line-sample"></i>${T('前后继')}</span><span><i class="dg-line-sample is-similar"></i>${T('相似方向')}</span>
            <span><i class="dg-line-sample is-paper"></i>${T('论文归属')}</span>
          </div>
          <div class="dg-help">${T('滚轮缩放 · 拖动平移或移动节点')}</div>
          <div class="dg-tooltip" hidden></div>
        </div>
        <aside class="dg-inspector" aria-label="${T('节点详情')}"></aside>
        <section class="dg-chronology" aria-label="${T('研究标签年表')}" hidden></section>
      </div>
      <div class="dg-browser-layer" hidden>
        <section class="dg-browser" role="dialog" aria-modal="true" aria-labelledby="dg-browser-title">
          <div class="dg-browser-head"><h4 id="dg-browser-title">${T('浏览全部节点')}</h4><button type="button" data-close-browser aria-label="${T('关闭节点列表')}">×</button></div>
          <div class="dg-browser-tools"><input type="search" aria-label="${T('在节点列表中筛选')}" placeholder="${T('筛选当前图谱中的节点')}"></div>
          <div class="dg-browser-list"></div>
        </section>
      </div>
      <div class="dg-live dg-sr-only" aria-live="polite" aria-atomic="true"></div>`;
    const refs = {
      canvas: root.querySelector('canvas'), stage: root.querySelector('.dg-stage'), empty: root.querySelector('.dg-empty'),
      tooltip: root.querySelector('.dg-tooltip'), inspector: root.querySelector('.dg-inspector'),
      chronology: root.querySelector('.dg-chronology'), main: root.querySelector('.dg-main'), controls: root.querySelector('.dg-controls'),
      search: root.querySelector('.dg-search input'), searchResults: root.querySelector('.dg-search-results'),
      searchClear: root.querySelector('.dg-search-clear'), searchCount: root.querySelector('.dg-search-count'),
      layout: root.querySelector('[data-layout]'), paperType: root.querySelector('[data-paper-type]'),
      showPapers: root.querySelector('[data-show-papers]'), neighborhood: root.querySelector('[data-neighborhood]'),
      edgeInputs: Array.from(root.querySelectorAll('[data-edge]')), viewButtons: Array.from(root.querySelectorAll('[data-view]')),
      browserLayer: root.querySelector('.dg-browser-layer'), browser: root.querySelector('.dg-browser'),
      browserInput: root.querySelector('.dg-browser-tools input'), browserList: root.querySelector('.dg-browser-list'),
      live: root.querySelector('.dg-live'), browserButton: root.querySelector('[data-open-browser]')
    };
    const context = refs.canvas.getContext('2d');
    const state = {
      view: 'graph', selected: null, hovered: null, contextTag: null, tagFilter: null,
      showPapers: true, paperType: 'all', layout: 'force', edgeKinds: { previous: true, next: true, similar: true, membership: true },
      neighborhood: false, query: '', searchResults: [], searchIndex: 0, browserQuery: '', browserOpen: false,
      expandedLabel: null, positions: new Map(), viewport: { x: 0, y: 0, k: 1 }, fitted: false, userAdjusted: false,
      canvasWidth: 0, canvasHeight: 0, dpr: 1, draggedNode: null
    };
    let drawRequested = false;
    let viewAnimation = null;
    let lastGraph = { nodes: [], edges: [] };
    let pointerDrag = null;
    let pinch = null;
    let tooltipNodeId = null;
    const pointers = new Map();

    function say(message) {
      refs.live.textContent = '';
      requestAnimationFrame(() => { refs.live.textContent = message; });
    }

    function labelNode(tag) { return model.labelNodeMap.get(tag) || null; }
    function paperNode(citation) { return model.paperMap.get(citation) || null; }
    function selectedNode() {
      if (!state.selected) return null;
      if (state.selected.type === 'label') return labelNode(state.selected.id);
      if (state.selected.type === 'unclassified') return model.unclassifiedNode && model.unclassifiedNode.id === state.selected.id ? model.unclassifiedNode : null;
      return model.paperNodes.find((paper) => paper.id === state.selected.id) || null;
    }
    function nodeById(id) {
      if (id && id.startsWith('label:')) return labelNode(id.slice(6));
      if (model.unclassifiedNode && id === model.unclassifiedNode.id) return model.unclassifiedNode;
      return model.paperNodes.find((paper) => paper.id === id) || null;
    }
    function paperMatches(paper) {
      if (!state.showPapers) return false;
      if (state.tagFilter && !paper.labels.includes(state.tagFilter)) return false;
      if (state.paperType !== 'all' && !paper.top_tiers.includes(state.paperType)) return false;
      return true;
    }
    function matchingUnclassifiedCount() {
      return model.unclassifiedNode ? model.paperNodes.filter((paper) => !paper.labels.length && paperMatches(paper)).length : 0;
    }
    function edgeEnabled(edge) {
      if (edge.kind === 'lineage') return (edge.channels.has('previous') && state.edgeKinds.previous) || (edge.channels.has('next') && state.edgeKinds.next);
      if (edge.kind === 'similar') return state.edgeKinds.similar;
      return state.edgeKinds.membership && state.showPapers;
    }
    function visibleGraph() {
      let labelsAllowed = null;
      if (state.neighborhood && state.selected) {
        const selected = selectedNode();
        const selectedId = selected ? selected.id : state.selected.id;
        labelsAllowed = new Set([selectedId]);
        for (const neighbor of model.adjacency.get(selectedId) || []) labelsAllowed.add(neighbor);
      }
      const nodes = [];
      for (const label of model.labelNodes) if (!labelsAllowed || labelsAllowed.has(label.id)) nodes.push(label);
      if (model.unclassifiedNode && model.paperNodes.some((paper) => !paper.labels.length && paperMatches(paper)) && (!labelsAllowed || labelsAllowed.has(model.unclassifiedNode.id))) nodes.push(model.unclassifiedNode);
      for (const paper of model.paperNodes) {
        if (!paperMatches(paper)) continue;
        if (labelsAllowed && !labelsAllowed.has(paper.id)) continue;
        nodes.push(paper);
      }
      const visibleIds = new Set(nodes.map((node) => node.id));
      const edges = [...model.labelEdges, ...model.membershipEdges].filter((edge) => edgeEnabled(edge) && visibleIds.has(edge.source) && visibleIds.has(edge.target));
      return { nodes, edges, visibleIds };
    }

    function cardSize(label) {
      if (label.type === 'unclassified') return { width: 168, height: 62 };
      let width = 0;
      for (const character of label.name) width += character.charCodeAt(0) > 255 ? 14 : 7.2;
      return { width: clamp(width + 34, 142, 224), height: 62 };
    }

    function resolveLabelOverlaps(labelPositions, iterations) {
      for (let pass = 0; pass < iterations; pass += 1) {
        for (let first = 0; first < labelPositions.length; first += 1) {
          for (let second = first + 1; second < labelPositions.length; second += 1) {
            const a = labelPositions[first];
            const b = labelPositions[second];
            const overlapX = (a.width + b.width) / 2 + 28 - Math.abs(b.x - a.x);
            const overlapY = (a.height + b.height) / 2 + 28 - Math.abs(b.y - a.y);
            if (overlapX <= 0 || overlapY <= 0) continue;
            if (overlapX < overlapY) {
              const direction = b.x >= a.x ? 1 : -1;
              a.x -= direction * overlapX * 0.5;
              b.x += direction * overlapX * 0.5;
            } else {
              const direction = b.y >= a.y ? 1 : -1;
              a.y -= direction * overlapY * 0.5;
              b.y += direction * overlapY * 0.5;
            }
          }
        }
      }
    }

    function forceLabelLayout() {
      const sorted = [...model.labelNodes].sort((a, b) => a.year - b.year || a.name.localeCompare(b.name, 'zh-CN'));
      const labelPositions = sorted.map((label, index) => {
        const size = cardSize(label);
        const radius = 180 + Math.sqrt(index + 1) * 105;
        return {
          id: label.id, label, x: Math.cos(index * GOLDEN) * radius, y: Math.sin(index * GOLDEN) * radius,
          vx: 0, vy: 0, width: size.width, height: size.height
        };
      });
      const byId = new Map(labelPositions.map((item) => [item.id, item]));
      for (let pass = 0; pass < 230; pass += 1) {
        for (const item of labelPositions) {
          item.vx -= item.x * 0.0011;
          item.vy -= item.y * 0.0011;
        }
        for (const edge of model.labelEdges) {
          const a = byId.get(edge.source);
          const b = byId.get(edge.target);
          if (!a || !b) continue;
          const dx = b.x - a.x;
          const dy = b.y - a.y;
          const distance = Math.hypot(dx, dy) || 1;
          const desired = edge.kind === 'similar' ? 330 : 265;
          const pull = (distance - desired) * (edge.kind === 'similar' ? 0.00055 : 0.00095);
          const fx = (dx / distance) * pull;
          const fy = (dy / distance) * pull;
          a.vx += fx;
          a.vy += fy;
          b.vx -= fx;
          b.vy -= fy;
        }
        resolveLabelOverlaps(labelPositions, 1);
        for (const item of labelPositions) {
          item.vx = clamp(item.vx * 0.86, -22, 22);
          item.vy = clamp(item.vy * 0.86, -22, 22);
          item.x += item.vx;
          item.y += item.vy;
        }
      }
      resolveLabelOverlaps(labelPositions, 12);
      return labelPositions;
    }

    function timelineLabelLayout() {
      const sorted = [...model.labelNodes].sort((a, b) => a.year - b.year || a.name.localeCompare(b.name, 'zh-CN'));
      return sorted.map((label, index) => {
        const size = cardSize(label);
        return { id: label.id, label, x: (index % 4) * 310, y: Math.floor(index / 4) * 190, vx: 0, vy: 0, width: size.width, height: size.height };
      });
    }

    function computeLayout(mode) {
      const labelPositions = mode === 'time' ? timelineLabelLayout() : forceLabelLayout();
      const positions = new Map();
      for (const item of labelPositions) positions.set(item.id, { x: item.x, y: item.y, fixed: false, type: 'label' });
      const groupCounter = new Map();
      const labelBounds = labelPositions.reduce((bounds, item) => ({
        minX: Math.min(bounds.minX, item.x - item.width / 2), maxX: Math.max(bounds.maxX, item.x + item.width / 2),
        minY: Math.min(bounds.minY, item.y - item.height / 2), maxY: Math.max(bounds.maxY, item.y + item.height / 2)
      }), { minX: Infinity, maxX: -Infinity, minY: Infinity, maxY: -Infinity });
      const unclassifiedPosition = model.unclassifiedNode ? {
        id: model.unclassifiedNode.id, node: model.unclassifiedNode,
        x: labelPositions.length ? (labelBounds.minX + labelBounds.maxX) / 2 : 0,
        y: labelPositions.length ? labelBounds.maxY + 100 : 0,
        width: cardSize(model.unclassifiedNode).width, height: cardSize(model.unclassifiedNode).height
      } : null;
      if (unclassifiedPosition) positions.set(unclassifiedPosition.id, { x: unclassifiedPosition.x, y: unclassifiedPosition.y, fixed: false, type: 'unclassified' });
      const cardPositions = unclassifiedPosition ? [...labelPositions, unclassifiedPosition] : labelPositions;
      const paperPositions = model.paperNodes.map((paper, index) => {
        const centers = paper.labels.map((tag) => positions.get(`label:${tag}`)).filter(Boolean);
        let anchorX = 0;
        let anchorY = 0;
        let radius = 44;
        let startX = 0;
        let startY = 0;
        let angle = (hashNumber(paper.citation) / 4294967295) * TAU;
        if (!centers.length && unclassifiedPosition) {
          anchorX = unclassifiedPosition.x;
          anchorY = unclassifiedPosition.y;
          const order = groupCounter.get(unclassifiedPosition.id) || 0;
          groupCounter.set(unclassifiedPosition.id, order + 1);
          angle = (order * GOLDEN + (hashNumber(paper.citation) % 628) / 100) % TAU;
          startX = anchorX + Math.cos(angle) * (104 + Math.sqrt(order + 1) * 12);
          startY = anchorY + Math.sin(angle) * (62 + Math.sqrt(order + 1) * 8);
        } else if (centers.length) {
          anchorX = centers.reduce((sum, point) => sum + point.x, 0) / centers.length;
          anchorY = centers.reduce((sum, point) => sum + point.y, 0) / centers.length;
          const primary = paper.labels[0];
          const order = groupCounter.get(primary) || 0;
          groupCounter.set(primary, order + 1);
          angle = (order * GOLDEN + (hashNumber(primary) % 628) / 100) % TAU;
          radius = 48 + Math.sqrt(order + 1) * 13;
          if (centers.length > 1) radius *= 0.72;
          startX = anchorX + Math.cos(angle) * radius;
          startY = anchorY + Math.sin(angle) * radius;
        } else {
          startX = Math.cos(index * GOLDEN) * radius;
          startY = Math.sin(index * GOLDEN) * radius;
        }
        const nodeRadius = paper.top_tiers.length ? 5.5 : 4.5;
        return {
          id: paper.id, paper, anchorX, anchorY, x: startX, y: startY, vx: 0, vy: 0, radius: nodeRadius
        };
      });
      for (let pass = 0; pass < 85; pass += 1) {
        for (const paper of paperPositions) {
          paper.vx += (paper.anchorX - paper.x) * 0.018;
          paper.vy += (paper.anchorY - paper.y) * 0.018;
          for (const card of cardPositions) {
            const halfWidth = card.width / 2 + paper.radius + 7;
            const halfHeight = card.height / 2 + paper.radius + 7;
            const dx = paper.x - card.x;
            const dy = paper.y - card.y;
            if (Math.abs(dx) >= halfWidth || Math.abs(dy) >= halfHeight) continue;
            const overlapX = halfWidth - Math.abs(dx);
            const overlapY = halfHeight - Math.abs(dy);
            if (overlapX < overlapY) paper.vx += (dx >= 0 ? 1 : -1) * overlapX * 0.18;
            else paper.vy += (dy >= 0 ? 1 : -1) * overlapY * 0.18;
          }
        }
        const grid = new Map();
        const cellSize = 28;
        for (const current of paperPositions) {
          const cellX = Math.floor(current.x / cellSize);
          const cellY = Math.floor(current.y / cellSize);
          for (let offsetX = -1; offsetX <= 1; offsetX += 1) {
            for (let offsetY = -1; offsetY <= 1; offsetY += 1) {
              const bucket = grid.get(`${cellX + offsetX}:${cellY + offsetY}`);
              if (!bucket) continue;
              for (const other of bucket) {
                const dx = current.x - other.x;
                const dy = current.y - other.y;
                const distance = Math.hypot(dx, dy) || 0.01;
                const overlap = current.radius + other.radius + 7 - distance;
                if (overlap <= 0) continue;
                const nx = dx / distance;
                const ny = dy / distance;
                other.vx -= nx * overlap * 0.34;
                other.vy -= ny * overlap * 0.34;
                current.vx += nx * overlap * 0.34;
                current.vy += ny * overlap * 0.34;
              }
            }
          }
          const key = `${cellX}:${cellY}`;
          if (!grid.has(key)) grid.set(key, []);
          grid.get(key).push(current);
        }
        for (const paper of paperPositions) {
          paper.vx *= 0.72;
          paper.vy *= 0.72;
          paper.x += clamp(paper.vx, -18, 18);
          paper.y += clamp(paper.vy, -18, 18);
        }
      }
      for (const paper of paperPositions) positions.set(paper.id, { x: paper.x, y: paper.y, fixed: false, type: 'paper' });
      state.positions = positions;
    }

    function fitCanvasText(text, width) {
      if (width <= 0) return '';
      if (context.measureText(text).width <= width) return text;
      let low = 0;
      let high = text.length;
      while (low < high) {
        const middle = Math.ceil((low + high) / 2);
        if (context.measureText(`${text.slice(0, middle)}…`).width <= width) low = middle;
        else high = middle - 1;
      }
      return low ? `${text.slice(0, low)}…` : '…';
    }

    function roundedPath(contextToDraw, x, y, width, height, radius) {
      const r = Math.min(radius, width / 2, height / 2);
      contextToDraw.beginPath();
      contextToDraw.moveTo(x + r, y);
      contextToDraw.arcTo(x + width, y, x + width, y + height, r);
      contextToDraw.arcTo(x + width, y + height, x, y + height, r);
      contextToDraw.arcTo(x, y + height, x, y, r);
      contextToDraw.arcTo(x, y, x + width, y, r);
      contextToDraw.closePath();
    }

    function paperColor(paper) {
      const tier = TOP_TIER_KEYS.find((key) => paper.top_tiers.includes(key));
      if (tier === 'top-10') return '#1f49a8';
      if (tier === 'top-20') return '#315fc0';
      if (tier === 'top-50') return '#5379c7';
      if (tier === 'top-200') return '#7896c4';
      return '#8190a7';
    }

    function paperRadius(paper) {
      const tierIndex = TOP_TIER_KEYS.findIndex((key) => paper.top_tiers.includes(key));
      const tierBoost = tierIndex < 0 ? 0 : (TOP_TIER_KEYS.length - tierIndex) * 0.2;
      return 4.2 + Math.min(1.8, Math.log1p(paper.cited_by) / 7) + tierBoost;
    }

    function anchorPoint(node, toward, padding) {
      const position = state.positions.get(node.id);
      const dx = toward.x - position.x;
      const dy = toward.y - position.y;
      if (node.type === 'paper') {
        const distance = Math.hypot(dx, dy) || 1;
        const radius = Math.max(paperRadius(node), 2.6 / state.viewport.k) + padding;
        return { x: position.x + (dx / distance) * radius, y: position.y + (dy / distance) * radius };
      }
      const size = cardSize(node);
      const scale = Math.min((size.width / 2 + padding) / (Math.abs(dx) || 0.001), (size.height / 2 + padding) / (Math.abs(dy) || 0.001));
      return { x: position.x + dx * scale, y: position.y + dy * scale };
    }

    function drawArrow(contextToDraw, point, tangent, color, alpha) {
      const size = 7 / state.viewport.k;
      const angle = Math.atan2(tangent.y, tangent.x);
      contextToDraw.save();
      contextToDraw.globalAlpha = alpha;
      contextToDraw.fillStyle = color;
      contextToDraw.beginPath();
      contextToDraw.moveTo(point.x, point.y);
      contextToDraw.lineTo(point.x - Math.cos(angle - 0.45) * size, point.y - Math.sin(angle - 0.45) * size);
      contextToDraw.lineTo(point.x - Math.cos(angle + 0.45) * size, point.y - Math.sin(angle + 0.45) * size);
      contextToDraw.closePath();
      contextToDraw.fill();
      contextToDraw.restore();
    }

    function drawEdge(contextToDraw, edge, focusId, visibleSet) {
      const source = nodeById(edge.source);
      const target = nodeById(edge.target);
      const a = state.positions.get(edge.source);
      const b = state.positions.get(edge.target);
      if (!source || !target || !a || !b) return;
      const touchesFocus = focusId && (edge.source === focusId || edge.target === focusId);
      const baseAlpha = edge.kind === 'membership' ? (edge.virtual ? 0.5 : 0.34) : edge.kind === 'similar' ? 0.62 : 0.66;
      const alpha = focusId ? (touchesFocus ? 0.95 : 0.035) : baseAlpha;
      const color = edge.kind === 'similar' ? '#7655c8' : edge.kind === 'membership' ? (edge.virtual ? '#9b8467' : '#9aacc5') : '#5874a7';
      const width = (edge.kind === 'membership' ? (edge.virtual ? 0.95 : 0.75) : touchesFocus ? 1.7 : 1.15) / state.viewport.k;
      contextToDraw.save();
      contextToDraw.globalAlpha = alpha;
      contextToDraw.strokeStyle = color;
      contextToDraw.fillStyle = color;
      contextToDraw.lineWidth = width;
      contextToDraw.setLineDash(edge.kind === 'similar' ? [5 / state.viewport.k, 5 / state.viewport.k] : edge.virtual ? [3 / state.viewport.k, 4 / state.viewport.k] : []);
      if (edge.kind === 'membership') {
        const end = anchorPoint(target, a, 2);
        const start = anchorPoint(source, end, 1);
        contextToDraw.beginPath();
        contextToDraw.moveTo(start.x, start.y);
        contextToDraw.lineTo(end.x, end.y);
        contextToDraw.stroke();
      } else {
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const length = Math.hypot(dx, dy) || 1;
        const bend = Math.min(52, length * (edge.kind === 'similar' ? 0.11 : 0.065));
        const side = (hashNumber(edge.id) % 2 ? 1 : -1);
        const control = { x: (a.x + b.x) / 2 - (dy / length) * bend * side, y: (a.y + b.y) / 2 + (dx / length) * bend * side };
        const start = anchorPoint(source, control, 3);
        const end = anchorPoint(target, control, 3);
        contextToDraw.beginPath();
        contextToDraw.moveTo(start.x, start.y);
        contextToDraw.quadraticCurveTo(control.x, control.y, end.x, end.y);
        contextToDraw.stroke();
        if (edge.kind === 'lineage') drawArrow(contextToDraw, end, { x: end.x - control.x, y: end.y - control.y }, color, alpha);
      }
      contextToDraw.restore();
    }

    function drawPaper(contextToDraw, paper, point, alpha, selected, hovered) {
      const radius = Math.max(paperRadius(paper), 2.7 / state.viewport.k);
      contextToDraw.save();
      contextToDraw.globalAlpha = alpha;
      contextToDraw.fillStyle = paperColor(paper);
      contextToDraw.beginPath();
      contextToDraw.arc(point.x, point.y, radius, 0, TAU);
      contextToDraw.fill();
      if (selected || hovered) {
        contextToDraw.strokeStyle = selected ? '#13213d' : '#255bd6';
        contextToDraw.lineWidth = (selected ? 2.4 : 1.6) / state.viewport.k;
        contextToDraw.beginPath();
        contextToDraw.arc(point.x, point.y, radius + 3 / state.viewport.k, 0, TAU);
        contextToDraw.stroke();
      }
      contextToDraw.restore();
    }

    function drawLabel(contextToDraw, label, point, alpha, selected, hovered) {
      const size = cardSize(label);
      const left = point.x - size.width / 2;
      const top = point.y - size.height / 2;
      contextToDraw.save();
      contextToDraw.globalAlpha = alpha;
      contextToDraw.shadowColor = selected ? 'rgba(37,91,214,.24)' : 'rgba(24,46,82,.12)';
      contextToDraw.shadowBlur = selected ? 16 : 9;
      contextToDraw.shadowOffsetY = 4;
      roundedPath(contextToDraw, left, top, size.width, size.height, 13);
      contextToDraw.fillStyle = selected ? '#edf3ff' : '#ffffff';
      contextToDraw.fill();
      contextToDraw.shadowColor = 'transparent';
      contextToDraw.strokeStyle = selected ? '#255bd6' : hovered ? '#7899eb' : '#cbd7e8';
      contextToDraw.lineWidth = (selected ? 2.1 : 1.15) / state.viewport.k;
      contextToDraw.stroke();
      contextToDraw.fillStyle = '#255bd6';
      contextToDraw.font = '700 10px Inter, "PingFang SC", sans-serif';
      contextToDraw.textBaseline = 'middle';
      contextToDraw.fillText(String(label.year || '—'), left + 13, top + 16);
      contextToDraw.fillStyle = '#718099';
      contextToDraw.font = '500 10px Inter, "PingFang SC", sans-serif';
      contextToDraw.textAlign = 'right';
      contextToDraw.fillText(T('{count} 篇', { count: label.count || label.catalog.count || 0 }), left + size.width - 13, top + 16);
      contextToDraw.textAlign = 'left';
      contextToDraw.fillStyle = '#142440';
      contextToDraw.font = '700 14px Inter, "PingFang SC", sans-serif';
      contextToDraw.fillText(fitCanvasText(label.name, size.width - 26), left + 13, top + 40);
      contextToDraw.restore();
    }

    function drawUnclassified(contextToDraw, group, point, alpha, selected, hovered) {
      const size = cardSize(group);
      const left = point.x - size.width / 2;
      const top = point.y - size.height / 2;
      contextToDraw.save();
      contextToDraw.globalAlpha = alpha;
      contextToDraw.shadowColor = selected ? 'rgba(132,100,62,.22)' : 'rgba(79,61,39,.1)';
      contextToDraw.shadowBlur = selected ? 14 : 7;
      contextToDraw.shadowOffsetY = 3;
      roundedPath(contextToDraw, left, top, size.width, size.height, 13);
      contextToDraw.fillStyle = selected ? '#f2eadf' : '#fbf8f2';
      contextToDraw.fill();
      contextToDraw.shadowColor = 'transparent';
      contextToDraw.setLineDash([6 / state.viewport.k, 4 / state.viewport.k]);
      contextToDraw.strokeStyle = selected ? '#87643f' : hovered ? '#b18a5e' : '#c6b49c';
      contextToDraw.lineWidth = (selected ? 2.1 : 1.25) / state.viewport.k;
      contextToDraw.stroke();
      contextToDraw.setLineDash([]);
      contextToDraw.fillStyle = '#8a7358';
      contextToDraw.font = '700 10px Inter, "PingFang SC", sans-serif';
      contextToDraw.textBaseline = 'middle';
      contextToDraw.fillText(T('尚未归入研究方向'), left + 14, top + 16);
      contextToDraw.fillStyle = '#4a3b2d';
      contextToDraw.font = '700 13px Inter, "PingFang SC", sans-serif';
      contextToDraw.fillText(fitCanvasText(T('未归类 · {count} 篇', { count: matchingUnclassifiedCount() }), size.width - 28), left + 14, top + 40);
      contextToDraw.restore();
    }

    function updateTooltip(node, clientX, clientY) {
      if (!node) {
        refs.tooltip.hidden = true;
        tooltipNodeId = null;
        return;
      }
      if (tooltipNodeId !== node.id) {
        tooltipNodeId = node.id;
        clear(refs.tooltip);
        refs.tooltip.append(element('strong', { text: node.type === 'paper' ? node.title : node.name }));
        let detail;
        if (node.type === 'label') {
          const labelAliases = displayedAliases(node.catalog);
          const topics = labelAliases.length ? labelAliases.join(' / ') : T('研究方向');
          const values = { count: node.count || node.catalog.count || 0, topics };
          detail = node.year
            ? T('{year} · {count} 篇 · {topics}', { ...values, year: node.year })
            : T('{count} 篇 · {topics}', values);
        } else if (node.type === 'unclassified') {
          detail = T('{count} 篇论文未归入现有研究方向', { count: node.count });
        } else {
          const values = { authors: names(node.authors), citations: node.cited_by.toLocaleString(LOCALE) };
          detail = node.year
            ? T('{authors} · {year} · {citations} 次引用', { ...values, year: node.year })
            : T('{authors} · {citations} 次引用', values);
        }
        refs.tooltip.append(element('small', { text: detail }));
      }
      refs.tooltip.hidden = false;
      const bounds = refs.stage.getBoundingClientRect();
      const left = clamp(clientX - bounds.left + 14, 8, Math.max(8, bounds.width - refs.tooltip.offsetWidth - 8));
      const top = clamp(clientY - bounds.top + 14, 8, Math.max(8, bounds.height - refs.tooltip.offsetHeight - 8));
      refs.tooltip.style.left = `${left}px`;
      refs.tooltip.style.top = `${top}px`;
    }

    function focusSet() {
      const selected = selectedNode();
      const id = state.hovered || (selected && selected.id);
      if (!id) return null;
      return new Set([id, ...(model.adjacency.get(id) || [])]);
    }

    function draw(now) {
      drawRequested = false;
      if (state.view !== 'graph' || !state.canvasWidth || !state.canvasHeight) return;
      if (viewAnimation) {
        const elapsed = reducedMotion ? 1 : clamp((now - viewAnimation.started) / viewAnimation.duration, 0, 1);
        const eased = 1 - Math.pow(1 - elapsed, 3);
        state.viewport.x = viewAnimation.from.x + (viewAnimation.to.x - viewAnimation.from.x) * eased;
        state.viewport.y = viewAnimation.from.y + (viewAnimation.to.y - viewAnimation.from.y) * eased;
        state.viewport.k = viewAnimation.from.k + (viewAnimation.to.k - viewAnimation.from.k) * eased;
        if (elapsed < 1) requestDraw();
        else viewAnimation = null;
      }
      const graph = visibleGraph();
      lastGraph = graph;
      context.setTransform(1, 0, 0, 1, 0, 0);
      context.clearRect(0, 0, refs.canvas.width, refs.canvas.height);
      context.setTransform(state.dpr, 0, 0, state.dpr, 0, 0);
      context.fillStyle = '#f8faff';
      context.fillRect(0, 0, state.canvasWidth, state.canvasHeight);
      context.fillStyle = '#dfe7f3';
      const grid = 24 * state.viewport.k;
      if (grid >= 10) {
        const offsetX = ((state.viewport.x % grid) + grid) % grid;
        const offsetY = ((state.viewport.y % grid) + grid) % grid;
        for (let x = offsetX; x < state.canvasWidth; x += grid) for (let y = offsetY; y < state.canvasHeight; y += grid) context.fillRect(x, y, 1, 1);
      }
      context.setTransform(state.dpr * state.viewport.k, 0, 0, state.dpr * state.viewport.k, state.dpr * state.viewport.x, state.dpr * state.viewport.y);
      const active = focusSet();
      const selected = selectedNode();
      const focusId = state.hovered || (selected && selected.id);
      for (const edge of graph.edges) drawEdge(context, edge, active ? focusId : null, graph.visibleIds);
      for (const paper of graph.nodes) if (paper.type === 'paper') {
        const point = state.positions.get(paper.id);
        if (!point) continue;
        const alpha = active && !active.has(paper.id) ? 0.13 : 1;
        drawPaper(context, paper, point, alpha, selected && selected.id === paper.id, state.hovered === paper.id);
      }
      for (const label of graph.nodes) if (label.type === 'label') {
        const point = state.positions.get(label.id);
        if (!point) continue;
        const alpha = active && !active.has(label.id) ? 0.16 : 1;
        drawLabel(context, label, point, alpha, selected && selected.id === label.id, state.hovered === label.id);
      }
      for (const group of graph.nodes) if (group.type === 'unclassified') {
        const point = state.positions.get(group.id);
        if (!point) continue;
        const alpha = active && !active.has(group.id) ? 0.18 : 1;
        drawUnclassified(context, group, point, alpha, selected && selected.id === group.id, state.hovered === group.id);
      }
      refs.empty.hidden = graph.nodes.length > 0;
      if (!graph.nodes.length) {
        clear(refs.empty).append(element('strong', { text: T('当前筛选没有节点') }), T('调整论文类型或清空筛选，即可重新显示图谱。'));
      }
      const groupCount = graph.nodes.filter((node) => node.type === 'unclassified').length;
      const labelCount = graph.nodes.filter((node) => node.type === 'label').length;
      const paperCount = graph.nodes.filter((node) => node.type === 'paper').length;
      const ariaLabel = groupCount
        ? T('研究知识图谱，显示 {labels} 个标签和 {papers} 篇论文，其中无研究方向论文集中到一个未归类分组。使用方向键切换节点，Enter 打开，加减号缩放，0 适配全图，Esc 清除选择。', { labels: labelCount, papers: paperCount })
        : T('研究知识图谱，显示 {labels} 个标签和 {papers} 篇论文。使用方向键切换节点，Enter 打开，加减号缩放，0 适配全图，Esc 清除选择。', { labels: labelCount, papers: paperCount });
      refs.canvas.setAttribute('aria-label', ariaLabel);
    }

    function requestDraw() {
      if (drawRequested) return;
      drawRequested = true;
      requestAnimationFrame(draw);
    }

    function animateView(target) {
      const next = { x: target.x, y: target.y, k: clamp(target.k, 0.12, 4) };
      if (reducedMotion) {
        state.viewport = next;
        viewAnimation = null;
        requestDraw();
        return;
      }
      viewAnimation = { from: { ...state.viewport }, to: next, started: performance.now(), duration: 240 };
      requestDraw();
    }

    function fitView(animate) {
      const graph = visibleGraph();
      if (!graph.nodes.length || !state.canvasWidth || !state.canvasHeight) return;
      let minX = Infinity;
      let minY = Infinity;
      let maxX = -Infinity;
      let maxY = -Infinity;
      for (const node of graph.nodes) {
        const point = state.positions.get(node.id);
        if (!point) continue;
        const halfWidth = node.type === 'paper' ? Math.max(paperRadius(node), 5) : cardSize(node).width / 2;
        const halfHeight = node.type === 'paper' ? Math.max(paperRadius(node), 5) : cardSize(node).height / 2;
        minX = Math.min(minX, point.x - halfWidth);
        maxX = Math.max(maxX, point.x + halfWidth);
        minY = Math.min(minY, point.y - halfHeight);
        maxY = Math.max(maxY, point.y + halfHeight);
      }
      const padding = Math.min(62, Math.max(26, Math.min(state.canvasWidth, state.canvasHeight) * 0.07));
      const k = clamp(Math.min((state.canvasWidth - padding * 2) / Math.max(1, maxX - minX), (state.canvasHeight - padding * 2) / Math.max(1, maxY - minY)), 0.12, 1.2);
      const target = {
        k, x: (state.canvasWidth - (minX + maxX) * k) / 2,
        y: (state.canvasHeight - (minY + maxY) * k) / 2
      };
      state.fitted = true;
      if (animate) animateView(target);
      else { state.viewport = target; viewAnimation = null; requestDraw(); }
    }

    function focusNode(id, zoom) {
      const point = state.positions.get(id);
      if (!point || !state.canvasWidth || !state.canvasHeight) return;
      const k = clamp(Math.max(state.viewport.k, zoom || 1.15), 0.2, 2.6);
      state.userAdjusted = true;
      animateView({ k, x: state.canvasWidth / 2 - point.x * k, y: state.canvasHeight / 2 - point.y * k });
    }

    function resizeCanvas() {
      const bounds = refs.stage.getBoundingClientRect();
      const width = Math.max(0, bounds.width);
      const height = Math.max(0, bounds.height);
      if (!width || !height) return;
      const dpr = Math.min(global.devicePixelRatio || 1, 2);
      const previousWidth = state.canvasWidth;
      const previousHeight = state.canvasHeight;
      state.canvasWidth = width;
      state.canvasHeight = height;
      state.dpr = dpr;
      refs.canvas.width = Math.round(width * dpr);
      refs.canvas.height = Math.round(height * dpr);
      if (!state.fitted) fitView(false);
      else if (previousWidth && previousHeight) {
        state.viewport.x += (width - previousWidth) / 2;
        state.viewport.y += (height - previousHeight) / 2;
        requestDraw();
      }
    }

    function labelHash(tag) { return `#map/label/${encodePart(tag)}`; }
    function paperHash(paper, tag) {
      const contextTag = tag || (paper.labels && paper.labels[0]) || 'unclassified';
      return `#map/paper/${encodePart(contextTag)}/${encodePart(paper.citation)}`;
    }

    function navigateGraph(hash, push) {
      if (global.location.hash !== hash) {
        try { global.history[push === false ? 'replaceState' : 'pushState'](null, '', hash); }
        catch (error) { global.location.hash = hash; }
      }
      global.DSTZSyncLanguageLinks?.();
      applyHash(hash, false);
    }

    function openMethod(id) {
      if (typeof actions.openMethod === 'function') actions.openMethod(id);
      else global.location.hash = `#map/${encodePart(id)}`;
    }

    function openPaper(paper, tag) {
      if (typeof actions.openPaper === 'function') actions.openPaper(paper.citation, paper);
      else navigateGraph(paperHash(paper, tag), true);
    }

    function openLibrary(hash) {
      if (typeof actions.openLibrary === 'function') actions.openLibrary(hash);
      else global.location.hash = hash;
    }

    function ensurePaperVisible(paper) {
      state.showPapers = true;
      refs.showPapers.checked = true;
      if (state.paperType !== 'all' && !paper.top_tiers.includes(state.paperType)) {
        state.paperType = 'all';
        refs.paperType.value = 'all';
      }
      if (state.tagFilter && !paper.labels.includes(state.tagFilter)) state.tagFilter = null;
    }

    function ensureUnclassifiedVisible() {
      state.showPapers = true;
      state.tagFilter = null;
      if (!model.paperNodes.some((paper) => !paper.labels.length && paperMatches(paper))) state.paperType = 'all';
      refs.showPapers.checked = true;
      refs.paperType.value = state.paperType;
    }

    function selectNode(type, id, options) {
      const settings = options || {};
      const node = type === 'label' ? labelNode(id) : type === 'unclassified'
        ? model.unclassifiedNode && model.unclassifiedNode.id === id ? model.unclassifiedNode : null
        : model.paperNodes.find((paper) => paper.id === id) || null;
      if (!node) return false;
      if (type === 'label') {
        if (!settings.keepFilter) state.tagFilter = null;
        state.contextTag = id;
      } else if (type === 'unclassified') {
        ensureUnclassifiedVisible();
        state.contextTag = null;
      } else {
        ensurePaperVisible(node);
        const requestedTag = settings.tag && labelNode(settings.tag) ? settings.tag : null;
        state.contextTag = requestedTag || (state.tagFilter || node.labels[0] || null);
        if (!requestedTag && state.tagFilter && !node.labels.includes(state.tagFilter)) state.contextTag = node.labels[0] || null;
      }
      state.selected = { type, id };
      state.expandedLabel = null;
      refs.neighborhood.hidden = false;
      syncControls();
      renderInspector();
      requestDraw();
      refs.inspector.scrollTop = 0;
      say(type === 'label'
        ? T('已选择研究方向：{name}', { name: node.name })
        : type === 'unclassified'
          ? T('已选择未归类论文，共 {count} 篇', { count: node.count })
          : T('已选择论文：{title}', { title: node.title }));
      if (settings.center) focusNode(node.id, type === 'paper' ? 1.55 : 1.15);
      return true;
    }

    function clearSelection(options) {
      state.selected = null;
      state.neighborhood = false;
      state.tagFilter = options && options.keepFilter ? state.tagFilter : null;
      state.contextTag = null;
      state.expandedLabel = null;
      refs.neighborhood.hidden = true;
      refs.neighborhood.setAttribute('aria-pressed', 'false');
      renderInspector();
      requestDraw();
      if (!(options && options.silent)) say(T('已清除选择，显示完整图谱。'));
    }

    function resolveMethodLabel(method) {
      const direct = model.labelNodes.find((label) => label.methods.includes(method));
      if (direct) return direct;
      if (model.labelNodeMap.has(method)) return model.labelNodeMap.get(method);
      return model.labelNodes.find((label) => label.catalog.methods && label.catalog.methods.includes(method)) || null;
    }

    function applyHash(rawHash, initial) {
      const parsed = parseHash(rawHash);
      if (parsed.type === 'other') return false;
      if (parsed.type === 'all') {
        state.view = 'all';
        renderView();
        renderChronology();
        say(T('标签年表，共 {count} 个研究方向。', { count: model.labels.length }));
        return true;
      }
      state.view = 'graph';
      renderView();
      if (parsed.type === 'map') {
        clearSelection({ silent: true });
        state.fitted = false;
        resizeCanvas();
        fitView(!initial);
        say(T('已显示完整研究图谱。'));
        return true;
      }
      let node = null;
      let type = null;
      if (parsed.type === 'label') {
        node = labelNode(parsed.tag);
        type = 'label';
      } else if (parsed.type === 'paper') {
        node = paperNode(parsed.citation);
        type = 'paper';
      } else if (parsed.type === 'unclassified') {
        node = model.unclassifiedNode;
        type = node ? 'unclassified' : null;
      } else {
        node = resolveMethodLabel(parsed.method);
        type = node ? 'label' : null;
      }
      if (!node) {
        clearSelection({ silent: true });
        say(T('链接中的节点不在当前图谱数据中。'));
        return false;
      }
      selectNode(type, type === 'label' ? node.tag : node.id, { tag: parsed.tag, keepFilter: type === 'paper' && Boolean(state.tagFilter), center: false });
      if (initial) requestAnimationFrame(() => focusNode(node.id, type === 'paper' ? 1.55 : 1.15));
      else focusNode(node.id, type === 'paper' ? 1.55 : 1.15);
      return true;
    }

    function clearInspector() {
      clear(refs.inspector);
    }

    function renderOverview() {
      clearInspector();
      const included = model.papers.length;
      const relationCount = model.labelEdges.length + model.membershipEdges.length;
      appendContent(refs.inspector,
        element('p', { className: 'dg-kicker', text: T('全站知识图谱') }),
        element('h4', { text: T('不用先选论文') }),
        element('p', { className: 'dg-intro', text: T('每个研究方向是一张卡片，论文以圆点连接到一个或多个方向。点击节点查看方法、经典工作和库内论文；搜索可以直接定位任意节点。') }),
        element('div', { className: 'dg-stat-grid' },
          element('div', { className: 'dg-stat' }, element('strong', { text: String(model.labels.length) }), element('span', { text: T('研究方向') })),
          element('div', { className: 'dg-stat' }, element('strong', { text: String(included) }), element('span', { text: T('第一面论文') })),
          element('div', { className: 'dg-stat' }, element('strong', { text: String(relationCount) }), element('span', { text: T('可见关系') }))
        ),
        model.unclassifiedNode ? element('div', { className: 'dg-group-note' },
          element('div', {},
            element('strong', { text: T('{count} 篇论文尚未归入研究方向', { count: model.unclassifiedNode.count }) }),
            element('p', { text: T('它们在图中集中为一个虚线卡片，不计入研究方向统计；打开分组可以逐篇查看。') })
          ),
          actionButton(T('查看未归类论文'), () => navigateGraph(UNCLASSIFIED_HASH, true))
        ) : null,
        element('div', { className: 'dg-actions' },
          element('button', { type: 'button', className: 'dg-action is-primary', text: T('适配全图'), onClick: () => fitView(true) }),
          element('button', { type: 'button', className: 'dg-action', text: T('浏览节点'), onClick: () => openBrowser() })
        )
      );
      if (!model.labels.length) {
        refs.inspector.append(element('p', { className: 'dg-muted', text: T('图谱数据中还没有研究方向。') }));
        return;
      }
      const listNode = element('div', { className: 'dg-paper-list', 'aria-label': T('研究方向列表') });
      for (const label of [...model.labelNodes].sort((a, b) => a.year - b.year || a.name.localeCompare(b.name, 'zh-CN'))) {
        listNode.append(element('button', {
          type: 'button', className: 'dg-overview-label', onClick: () => navigateGraph(labelHash(label.tag), true)
        }, element('time', { text: String(label.year || '—') }), element('strong', { text: label.name }), element('span', { text: T('{count} 篇', { count: label.count || label.catalog.count || 0 }) })));
      }
      refs.inspector.append(element('div', { className: 'dg-section-head' }, element('h5', { text: T('按创立年份浏览') }), element('span', { text: T('{count} 个方向', { count: model.labels.length }) })), listNode);
    }

    function renderView() {
      const chronology = state.view === 'all';
      refs.main.classList.toggle('is-chronology', chronology);
      refs.chronology.hidden = !chronology;
      refs.controls.hidden = chronology;
      refs.viewButtons.forEach((button) => button.setAttribute('aria-selected', String(button.dataset.view === state.view)));
      if (chronology) root.querySelector('.dg-search-row').hidden = false;
      else requestDraw();
    }

    function renderChronology() {
      clear(refs.chronology);
      refs.chronology.append(element('p', { className: 'dg-chrono-intro', text: T('按经典论文出现的年份排列研究方向。选择一个方向即可返回图谱，查看其论文、前序工作和后续发展。') }));
      if (!model.labels.length) {
        refs.chronology.append(element('p', { className: 'dg-muted', text: T('数据中还没有研究方向。') }));
        return;
      }
      const groups = new Map();
      for (const label of [...model.labelNodes].sort((a, b) => a.year - b.year || a.name.localeCompare(b.name, 'zh-CN'))) {
        const year = label.year || T('年份未注明');
        if (!groups.has(year)) groups.set(year, []);
        groups.get(year).push(label);
      }
      for (const [year, labels] of groups) {
        const cards = element('div', { className: 'dg-chrono-list' });
        for (const label of labels) {
          const classic = label.classic;
          const classicTitle = classic ? classic.title || T('经典论文') : '';
          const classicCopy = classic
            ? classic.authors ? T('{title} · {authors}', { title: classicTitle, authors: names(classic.authors) }) : classicTitle
            : T('尚未标注经典论文');
          cards.append(element('article', { className: 'dg-chrono-card' },
            element('div', { className: 'dg-chrono-card-head' },
              element('button', { type: 'button', text: label.name, onClick: () => navigateGraph(labelHash(label.tag), true) }),
              element('span', { text: T('{count} 篇', { count: label.count || label.catalog.count || 0 }) })
            ),
            element('p', { text: classicCopy })
          ));
        }
        refs.chronology.append(element('div', { className: 'dg-chrono-year' }, element('time', { text: String(year) }), cards));
      }
    }

    function actionButton(labelText, onClick, primary) {
      return element('button', { type: 'button', className: `dg-action${primary ? ' is-primary' : ''}`, text: labelText, onClick });
    }

    function directionChips(tags, emptyText) {
      if (!tags.length) return element('span', { className: 'dg-muted', text: emptyText });
      const holder = element('div', { className: 'dg-chip-list' });
      for (const tag of tags) {
        const label = labelNode(tag);
        if (label) holder.append(element('button', { type: 'button', className: 'dg-chip', text: label.name, onClick: () => navigateGraph(labelHash(tag), true) }));
      }
      return holder;
    }

    function workLink(work) {
      if (!work || !work.title) return element('span', { className: 'dg-muted', text: T('尚未标注') });
      const url = safeExternalUrl(work.url);
      const detail = [names(work.authors), work.year || (work.published ? String(work.published).slice(0, 4) : ''), work.venue || ''].filter(Boolean).join(' · ');
      return element('div', { className: 'dg-work-card' },
        url ? element('a', { className: 'dg-inline-link', href: url, target: '_blank', rel: 'noopener noreferrer', text: `${work.title} ↗` }) : element('strong', { text: work.title }),
        element('small', { text: detail || T('出处未注明') }),
        work.module ? actionButton(T('打开方法与实现'), () => openMethod(work.module)) : null
      );
    }

    function renderLabelInspector(label) {
      clearInspector();
      const includedPapers = model.paperNodes.filter((paper) => paper.labels.includes(label.tag)).sort((a, b) => b.cited_by - a.cited_by || a.title.localeCompare(b.title));
      const totalPapers = label.count || label.catalog.count || includedPapers.length;
      const aliases = displayedAliases(label.catalog);
      const kindNames = {
        technique: T('计算方法'),
        rule: T('组合规则'),
        theory: T('基础理论'),
        measure: T('度量方法'),
        application: T('应用方向'),
        model: T('模型')
      };
      const intro = label.year
        ? T('这个方向从 {year} 年的经典工作出发，在论文库中收录了 {count} 篇论文。点击相邻方向可以继续比较，或只保留与它相连的节点。', { year: label.year, count: totalPapers })
        : T('这个方向从 未注明 年的经典工作出发，在论文库中收录了 {count} 篇论文。点击相邻方向可以继续比较，或只保留与它相连的节点。', { count: totalPapers });
      appendContent(refs.inspector,
        element('p', { className: 'dg-kicker', text: kindNames[label.catalog.kind] || T('研究方向') }),
        element('h4', { text: label.name }),
        element('p', { className: 'dg-intro', text: intro }),
        aliases.length ? element('div', { className: 'dg-chip-list' }, aliases.map((alias) => element('span', { className: 'dg-chip', text: alias }))) : null,
        state.tagFilter === label.tag ? element('div', { className: 'dg-actions' },
          element('span', { className: 'dg-chip', text: T('正在只看“{name}”的论文', { name: label.name }) }),
          actionButton(T('清除图谱筛选'), () => { state.tagFilter = null; syncControls(); renderInspector(); fitView(true); requestDraw(); })
        ) : null,
        element('p', { className: 'dg-kicker', text: T('研究方法') }),
        label.methods.length ? element('div', { className: 'dg-actions' }, label.methods.map((method) => actionButton(T('方法：{name}', { name: (label.methodNames || {})[method] || method }), () => openMethod(method), true))) : element('p', { className: 'dg-muted', text: T('这个方向暂无单独的方法入口。') }),
        element('div', { className: 'dg-direction-row' }, element('span', { className: 'dg-direction-label', text: T('前序方向') }), directionChips(label.previous, T('没有标注更早的方向。'))),
        element('div', { className: 'dg-direction-row' }, element('span', { className: 'dg-direction-label', text: T('后续方向') }), directionChips(label.next, T('没有标注后续方向。'))),
        element('div', { className: 'dg-direction-row' }, element('span', { className: 'dg-direction-label', text: T('相似方向') }), directionChips(label.similar, T('没有标注相似方向。'))),
        element('div', { className: 'dg-section-head' }, element('h5', { text: T('经典论文') }), element('span', { text: String(label.year || '') })),
        workLink(label.classic),
        element('div', { className: 'dg-section-head' }, element('h5', { text: T('库内最新') }), element('span', { text: String(label.latest && (label.latest.published || label.latest.year) || '') })),
        workLink(label.latest)
      );
      const classicCitation = label.classic && label.classic.citation;
      const latestCitation = label.latest && label.latest.citation;
      const others = includedPapers.filter((paper) => paper.citation !== classicCitation && paper.citation !== latestCitation);
      const visiblePapers = others.slice(0, state.expandedLabel === label.tag ? others.length : 6);
      const listHolder = element('div', { className: 'dg-paper-list' });
      for (const paper of visiblePapers) {
        listHolder.append(element('div', { className: 'dg-paper-item' }, element('button', { type: 'button', onClick: () => navigateGraph(paperHash(paper, label.tag), true) },
          element('strong', { text: paper.title }), element('small', { text: T('{authors} · {year} · {citations} 次引用', { authors: names(paper.authors), year: paper.year || T('年份未注明'), citations: paper.cited_by.toLocaleString(LOCALE) }) })
        )));
      }
      appendContent(refs.inspector,
        element('div', { className: 'dg-section-head' }, element('h5', { text: T('库内其他论文') }), element('span', { text: T('{count} 篇，按引用量排列', { count: others.length }) })),
        others.length ? listHolder : element('p', { className: 'dg-muted', text: T('除经典与最新论文外，当前第一面数据没有其他同方向论文。') }),
        others.length > 6 ? actionButton(state.expandedLabel === label.tag ? T('收起论文列表') : T('展开其余 {count} 篇', { count: others.length - 6 }), () => { state.expandedLabel = state.expandedLabel === label.tag ? null : label.tag; renderInspector(); }) : null,
        element('div', { className: 'dg-actions' },
          label.methods.length ? actionButton(T('打开方法详情'), () => openMethod(label.methods[0]), true) : null,
          actionButton(T('在论文库查看全部 {count} 篇', { count: totalPapers }), () => openLibrary(`#papers/${encodePart(label.tag)}`)),
          actionButton(T('聚焦这个方向'), () => focusNode(label.id, 1.2)),
          actionButton(state.tagFilter === label.tag ? T('返回该方向全图') : T('只显示这个方向的论文'), () => { state.tagFilter = state.tagFilter === label.tag ? null : label.tag; state.neighborhood = false; state.showPapers = true; syncControls(); renderInspector(); fitView(true); requestDraw(); }),
          actionButton(T('只看相邻节点'), () => { state.neighborhood = !state.neighborhood; syncControls(); renderInspector(); fitView(true); requestDraw(); })
        )
      );
    }

    function renderUnclassifiedInspector(group) {
      clearInspector();
      const papers = model.paperNodes.filter((paper) => !paper.labels.length).sort((a, b) => b.cited_by - a.cited_by || a.title.localeCompare(b.title));
      const expanded = state.expandedLabel === 'unclassified';
      const visiblePapers = papers.slice(0, expanded ? papers.length : 10);
      const listHolder = element('div', { className: 'dg-paper-list' });
      for (const paper of visiblePapers) {
        listHolder.append(element('div', { className: 'dg-paper-item' }, element('button', { type: 'button', onClick: () => navigateGraph(paperHash(paper, 'unclassified'), true) },
          element('strong', { text: paper.title }), element('small', { text: T('{authors} · {year} · {citations} 次引用', { authors: names(paper.authors), year: paper.year || T('年份未注明'), citations: paper.cited_by.toLocaleString(LOCALE) }) })
        )));
      }
      appendContent(refs.inspector,
        element('p', { className: 'dg-kicker', text: T('图内分组，不计入研究方向') }),
        element('h4', { text: T('未归类论文') }),
        element('p', { className: 'dg-intro', text: T('这里集中了 {papers} 篇尚未归入现有研究方向的论文。它们保留在总论文数中，但不增加“{labels} 个研究方向”的统计；点击论文即可继续查看它的图示、摘要和原文。', { papers: papers.length, labels: model.labels.length }) }),
        element('div', { className: 'dg-section-head' }, element('h5', { text: T('未归类论文') }), element('span', { text: T('{count} 篇，按引用量排列', { count: papers.length }) })),
        papers.length ? listHolder : element('p', { className: 'dg-muted', text: T('当前数据没有未归类论文。') }),
        papers.length > 10 ? actionButton(expanded ? T('收起论文列表') : T('展开其余 {count} 篇', { count: papers.length - 10 }), () => { state.expandedLabel = expanded ? null : 'unclassified'; renderInspector(); }) : null,
        element('div', { className: 'dg-actions' },
          actionButton(T('聚焦这个分组'), () => focusNode(group.id, 1.25), true),
          actionButton(state.neighborhood ? T('返回全图') : T('只看相邻节点'), () => { state.neighborhood = !state.neighborhood; renderInspector(); refreshFilter(true); say(state.neighborhood ? T('只显示未归类分组和其中的论文。') : T('已恢复全图。')); })
        )
      );
    }

    function renderVisual(visual) {
      if (!visual) return element('div', { className: 'dg-visual' }, element('div', { className: 'dg-visual-placeholder', text: T('这篇论文暂无可预览的图或公式。') }));
      const holder = element('div', { className: 'dg-visual' });
      if (visual.kind === 'formula' && visual.math) {
        const math = sanitizedMath(visual.math);
        if (math) holder.append(math);
        else holder.append(element('div', { className: 'dg-visual-placeholder', text: T('公式无法显示，请查看论文原文。') }));
      } else {
        const imageUrl = safeImageUrl(visual.image || visual.cover);
        if (imageUrl) {
          const image = element('img', { src: imageUrl, alt: visual.label || visual.caption || T('论文图示'), loading: 'lazy', decoding: 'async' });
          image.addEventListener('error', () => { image.replaceWith(element('div', { className: 'dg-visual-placeholder', text: T('图片无法加载，请查看论文原文。') })); }, { once: true });
          holder.append(image);
        } else {
          holder.append(element('div', { className: 'dg-visual-placeholder', text: visual.kind === 'cover' ? T('这篇论文暂无封面图。') : T('这篇论文暂无图示。') }));
        }
      }
      const details = element('div');
      if (visual.caption || visual.label) details.append(element('p', { className: 'dg-caption', text: visual.caption || visual.label }));
      const credit = [visual.credit, visual.source].filter(Boolean).join(' · ');
      if (credit) details.append(element('p', { className: 'dg-credit', text: T('来源：{credit}', { credit }) }));
      if (visual.note) details.append(element('p', { className: 'dg-visual-note', text: visual.note }));
      return element('div', {}, holder, details);
    }

    function relatedPapers(paper) {
      const ownLabels = new Set(paper.labels);
      return model.paperNodes.filter((candidate) => candidate.id !== paper.id && candidate.labels.some((tag) => ownLabels.has(tag))).map((candidate) => ({
        paper: candidate,
        shared: candidate.labels.filter((tag) => ownLabels.has(tag)).length
      })).sort((a, b) => b.shared - a.shared || b.paper.cited_by - a.paper.cited_by || a.paper.title.localeCompare(b.paper.title));
    }

    async function copyText(value) {
      let copied = false;
      if (global.navigator.clipboard && global.navigator.clipboard.writeText) {
        try { await global.navigator.clipboard.writeText(value); copied = true; }
        catch (error) { copied = false; }
      }
      if (!copied) {
        const input = element('textarea', { value, 'aria-hidden': 'true' });
        input.style.position = 'fixed';
        input.style.opacity = '0';
        root.append(input);
        input.select();
        try { copied = document.execCommand('copy'); }
        catch (error) { copied = false; }
        input.remove();
      }
      say(copied ? T('已复制：{value}', { value }) : T('浏览器没有允许复制，请手动选择引用键。'));
    }

    function renderPaperInspector(paper) {
      clearInspector();
      const related = relatedPapers(paper);
      const citationIsDoi = /^10\.\d{4,9}\//i.test(paper.citation);
      const contextTag = state.contextTag && paper.labels.includes(state.contextTag) ? state.contextTag : state.tagFilter || paper.labels[0] || null;
      const sourceUrl = safeExternalUrl(paper.url);
      const keywords = list(paper.keywords);
      appendContent(refs.inspector,
        element('p', { className: 'dg-kicker', text: T('论文节点') }),
        element('h4', { text: paper.title }),
        element('p', { className: 'dg-intro', text: `${names(paper.authors)}${paper.year ? ` · ${paper.year}` : ''}${paper.venue ? ` · ${paper.venue}` : ''}` }),
        renderVisual(paper.visual),
        element('div', { className: 'dg-stat-grid' },
          element('div', { className: 'dg-stat' }, element('strong', { text: paper.cited_by.toLocaleString(LOCALE) }), element('span', { text: T('引用量') })),
          element('div', { className: 'dg-stat' }, element('strong', { text: String(paper.labels.length) }), element('span', { text: T('研究方向') })),
          element('div', { className: 'dg-stat' }, element('strong', { text: paper.top_tiers.length ? `Top ${paper.top_tiers[0].slice(4)}` : '—' }), element('span', { text: T('引用排名') }))
        ),
        element('h5', { text: T('研究方向') }),
        directionChips(paper.labels, T('这篇论文尚未归入研究方向。')),
        paper.summary ? element('div', {}, element('h5', { text: T('论文说明') }), element('p', { className: 'dg-summary', text: paper.summary })) : null,
        keywords.length ? element('div', {}, element('h5', { text: T('关键词') }), element('div', { className: 'dg-chip-list' }, keywords.slice(0, 8).map((keyword) => element('span', { className: 'dg-chip', text: keyword })))) : null,
        element('div', { className: 'dg-section-head' }, element('h5', { text: T('相关论文') }), element('span', { text: related.length ? T('共享方向越多，排得越前') : '' })),
        related.length ? element('div', {}, related.slice(0, 6).map((item) => element('button', { type: 'button', className: 'dg-related', onClick: () => navigateGraph(paperHash(item.paper, contextTag || item.paper.labels[0]), true) },
          element('span', {}, element('strong', { text: item.paper.title }), element('small', { text: `${names(item.paper.authors)}${item.paper.year ? ` · ${item.paper.year}` : ''}` })),
          element('span', { text: T('{count} 个共同方向', { count: item.shared }) })
        ))) : element('p', { className: 'dg-muted', text: T('没有找到共享研究方向的论文。') }),
        element('div', { className: 'dg-actions' },
          actionButton(T('查看论文详情'), () => openPaper(paper, contextTag), true),
          paper.module ? actionButton(T('打开方法详情'), () => openMethod(paper.module)) : null,
          sourceUrl ? element('a', { className: 'dg-action', href: sourceUrl, target: '_blank', rel: 'noopener noreferrer', text: T('查看原文 ↗') }) : null,
          actionButton(citationIsDoi ? T('复制 DOI：{citation}', { citation: paper.citation }) : T('复制引用键：{citation}', { citation: paper.citation }), () => copyText(paper.citation)),
          paper.labels.length ? actionButton(T('在论文库筛选“{name}”', { name: labelNode(paper.labels[0]).name }), () => openLibrary(`#papers/${encodePart(paper.labels[0])}`)) : null,
          paper.labels.length ? actionButton(T('聚焦所属方向'), () => navigateGraph(labelHash(paper.labels[0]), true)) : actionButton(T('查看未归类论文'), () => navigateGraph(UNCLASSIFIED_HASH, true))
        )
      );
    }

    function renderInspector() {
      if (state.view === 'all') return;
      const node = selectedNode();
      if (!node) renderOverview();
      else if (node.type === 'label') renderLabelInspector(node);
      else if (node.type === 'unclassified') renderUnclassifiedInspector(node);
      else renderPaperInspector(node);
    }

    function nodeSearchText(node) {
      if (node.type === 'label') {
        return [node.tag, node.name, ...(node.catalog.aliases || []), node.catalog.kind, ...node.methods].join(' ').toLocaleLowerCase('zh-CN');
      }
      if (node.type === 'unclassified') return [node.tag, node.name, '未归类论文', '无研究方向', '未分类', 'unclassified'].join(' ').toLocaleLowerCase('zh-CN');
      return [node.title, paperTextAuthors(node), node.citation, node.venue, node.summary, ...(node.keywords || []), ...Object.values(node.tags || {}), ...node.labels.map((tag) => labelNode(tag) ? labelNode(tag).name : tag)].filter(Boolean).join(' ').toLocaleLowerCase('zh-CN');
    }

    function nodeDisplayTitle(node) {
      return node.type === 'paper' ? node.title : node.name;
    }

    function nodeDisplayMark(node) {
      return node.type === 'label' ? T('方') : node.type === 'unclassified' ? T('组') : T('文');
    }

    function nodeTypeRank(node) {
      return node.type === 'label' ? 2 : node.type === 'unclassified' ? 1 : 0;
    }

    function paperTextAuthors(paper) {
      return names(paper.authors);
    }

    function searchNodes(rawQuery) {
      const query = String(rawQuery || '').trim().toLocaleLowerCase('zh-CN');
      if (!query) return [];
      const tokens = query.split(/\s+/).filter(Boolean);
      return model.allNodes.map((node) => {
        const haystack = nodeSearchText(node);
        if (!tokens.every((token) => haystack.includes(token))) return null;
        const title = nodeDisplayTitle(node).toLocaleLowerCase('zh-CN');
        let score = node.type === 'label' ? 3 : node.type === 'unclassified' ? 2 : 0;
        if (title === query) score += 100;
        else if (title.startsWith(query)) score += 45;
        else if (title.includes(query)) score += 20;
        for (const token of tokens) if (title.includes(token)) score += 4;
        if (node.type === 'label') score += Math.min(3, node.next.length + node.previous.length);
        else if (node.type === 'unclassified') score += 1;
        else score += Math.min(4, Math.log1p(node.cited_by));
        return { node, score };
      }).filter(Boolean).sort((a, b) => b.score - a.score || nodeTypeRank(b.node) - nodeTypeRank(a.node)
        || (a.node.type === 'paper' && b.node.type === 'paper' ? b.node.cited_by - a.node.cited_by : nodeDisplayTitle(a.node).localeCompare(nodeDisplayTitle(b.node), 'zh-CN'))).map((item) => item.node);
    }

    function chooseSearchNode(node) {
      state.query = '';
      refs.search.value = '';
      closeSearch();
      if (node.type === 'label') navigateGraph(labelHash(node.tag), true);
      else if (node.type === 'unclassified') navigateGraph(UNCLASSIFIED_HASH, true);
      else navigateGraph(paperHash(node, node.labels[0]), true);
    }

    function closeSearch() {
      refs.searchResults.hidden = true;
      refs.search.setAttribute('aria-expanded', 'false');
      refs.search.removeAttribute('aria-activedescendant');
      state.searchIndex = 0;
      renderSearchMeta();
    }

    function renderSearchMeta() {
      if (state.query.trim()) refs.searchCount.textContent = T('{count} 个匹配', { count: state.searchResults.length });
      else refs.searchCount.textContent = T('{labels} 个标签 · {papers} 篇论文', { labels: model.labels.length, papers: model.papers.length });
      refs.searchClear.hidden = !refs.search.value;
    }

    function renderSearchResults(open) {
      clear(refs.searchResults);
      state.searchResults = searchNodes(state.query);
      state.searchIndex = clamp(state.searchIndex, 0, Math.max(0, Math.min(state.searchResults.length, 7) - 1));
      renderSearchMeta();
      const query = state.query.trim();
      if (!query) {
        refs.searchResults.hidden = true;
        refs.search.setAttribute('aria-expanded', 'false');
        return;
      }
      for (const [index, node] of state.searchResults.slice(0, 7).entries()) {
        const id = `dg-search-option-${index}`;
        const button = element('button', {
          type: 'button', id, className: `dg-result${node.type === 'paper' ? ' is-paper' : node.type === 'unclassified' ? ' is-group' : ''}`, role: 'option', 'aria-selected': String(index === state.searchIndex),
          onClick: () => chooseSearchNode(node)
        }, element('span', { className: 'dg-result-mark', 'aria-hidden': 'true', text: nodeDisplayMark(node) }),
          element('span', { className: 'dg-result-copy' }, element('strong', { text: nodeDisplayTitle(node) }),
            element('small', { text: node.type === 'label'
              ? T('{year} · {count} 篇', { year: node.year || T('年份未注明'), count: node.count || node.catalog.count || 0 })
              : node.type === 'unclassified'
                ? T('{count} 篇未归入现有研究方向', { count: node.count })
                : T('{authors} · {year} · {citations} 次引用', { authors: names(node.authors), year: node.year || T('年份未注明'), citations: node.cited_by.toLocaleString(LOCALE) }) })));
        refs.searchResults.append(button);
      }
      if (!state.searchResults.length) refs.searchResults.append(element('p', { className: 'dg-muted', text: T('没有找到匹配的标签或论文。') }));
      if (state.searchResults.length > 7) refs.searchResults.append(element('button', { type: 'button', className: 'dg-result-more', text: T('在节点列表中查看全部 {count} 项', { count: state.searchResults.length }), onClick: () => openBrowser(query) }));
      const show = open !== false;
      refs.searchResults.hidden = !show;
      refs.search.setAttribute('aria-expanded', String(show));
      const active = show && state.searchResults.length ? document.getElementById(`dg-search-option-${state.searchIndex}`) : null;
      if (active) refs.search.setAttribute('aria-activedescendant', active.id);
      else refs.search.removeAttribute('aria-activedescendant');
    }

    function browserNodes() {
      if (state.view === 'all') return model.allNodes;
      return visibleGraph().nodes;
    }

    function renderBrowserList() {
      clear(refs.browserList);
      const tokens = state.browserQuery.trim().toLocaleLowerCase('zh-CN').split(/\s+/).filter(Boolean);
      const nodes = browserNodes().filter((node) => tokens.every((token) => nodeSearchText(node).includes(token)));
      for (const node of nodes) {
        const selected = state.selected && state.selected.id === (node.type === 'label' ? node.tag : node.id);
        refs.browserList.append(element('button', {
          type: 'button', className: `dg-node${node.type === 'paper' ? ' is-paper' : node.type === 'unclassified' ? ' is-group' : ''}`, 'aria-current': selected ? 'true' : 'false',
          onClick: () => { closeBrowser(); chooseSearchNode(node); }
        }, element('span', { className: 'dg-node-mark', 'aria-hidden': 'true', text: nodeDisplayMark(node) }), element('span', { text: nodeDisplayTitle(node) })));
      }
      if (!nodes.length) refs.browserList.append(element('p', { className: 'dg-muted', text: T('当前图谱里没有符合条件的节点。') }));
    }

    function openBrowser(initialQuery) {
      closeSearch();
      state.browserOpen = true;
      state.browserQuery = typeof initialQuery === 'string' ? initialQuery : '';
      refs.browserInput.value = state.browserQuery;
      refs.browserLayer.hidden = false;
      renderBrowserList();
      requestAnimationFrame(() => refs.browserInput.focus());
    }

    function closeBrowser() {
      if (!state.browserOpen) return;
      state.browserOpen = false;
      refs.browserLayer.hidden = true;
      refs.browserButton.focus();
    }

    function syncControls() {
      refs.showPapers.checked = state.showPapers;
      refs.paperType.value = state.paperType;
      refs.layout.value = state.layout;
      refs.edgeInputs.forEach((input) => { input.checked = Boolean(state.edgeKinds[input.dataset.edge]); });
      refs.neighborhood.hidden = !state.selected;
      refs.neighborhood.setAttribute('aria-pressed', String(state.neighborhood));
      refs.neighborhood.textContent = state.neighborhood ? T('返回全图') : T('只看相邻节点');
    }

    function refreshFilter(refit) {
      const selected = selectedNode();
      if (state.neighborhood && selected && !visibleGraph().visibleIds.has(selected.id)) state.neighborhood = false;
      syncControls();
      requestDraw();
      if (refit) fitView(true);
      if (state.browserOpen) renderBrowserList();
    }

    function screenPoint(event) {
      const bounds = refs.canvas.getBoundingClientRect();
      return { x: event.clientX - bounds.left, y: event.clientY - bounds.top };
    }

    function toWorld(point) {
      return { x: (point.x - state.viewport.x) / state.viewport.k, y: (point.y - state.viewport.y) / state.viewport.k };
    }

    function hitNode(worldPoint) {
      const cards = lastGraph.nodes.filter((node) => node.type !== 'paper');
      for (let index = cards.length - 1; index >= 0; index -= 1) {
        const card = cards[index];
        const point = state.positions.get(card.id);
        const size = cardSize(card);
        if (point && Math.abs(worldPoint.x - point.x) <= size.width / 2 && Math.abs(worldPoint.y - point.y) <= size.height / 2) return card;
      }
      const papers = lastGraph.nodes.filter((node) => node.type === 'paper');
      let nearest = null;
      let nearestDistance = Infinity;
      for (const paper of papers) {
        const point = state.positions.get(paper.id);
        if (!point) continue;
        const distance = Math.hypot(worldPoint.x - point.x, worldPoint.y - point.y);
        const radius = Math.max(paperRadius(paper), 3 / state.viewport.k) + 5 / state.viewport.k;
        if (distance <= radius && distance < nearestDistance) {
          nearest = paper;
          nearestDistance = distance;
        }
      }
      return nearest;
    }

    function zoomAt(screen, multiplier) {
      viewAnimation = null;
      const before = toWorld(screen);
      const k = clamp(state.viewport.k * multiplier, 0.12, 4);
      state.viewport = { k, x: screen.x - before.x * k, y: screen.y - before.y * k };
      state.userAdjusted = true;
      requestDraw();
    }

    function selectFromCanvas(node) {
      if (node.type === 'label') navigateGraph(labelHash(node.tag), true);
      else if (node.type === 'unclassified') navigateGraph(UNCLASSIFIED_HASH, true);
      else navigateGraph(paperHash(node, state.contextTag && node.labels.includes(state.contextTag) ? state.contextTag : node.labels[0]), true);
    }

    function pointerDown(event) {
      if (event.button !== undefined && event.button !== 0) return;
      const point = screenPoint(event);
      pointers.set(event.pointerId, point);
      refs.canvas.setPointerCapture && refs.canvas.setPointerCapture(event.pointerId);
      viewAnimation = null;
      if (pointers.size === 2) {
        const pair = Array.from(pointers.values());
        const middle = { x: (pair[0].x + pair[1].x) / 2, y: (pair[0].y + pair[1].y) / 2 };
        pinch = { distance: Math.max(1, Math.hypot(pair[0].x - pair[1].x, pair[0].y - pair[1].y)), middle, world: toWorld(middle), viewport: { ...state.viewport } };
        pointerDrag = null;
        return;
      }
      if (pointers.size > 1) return;
      const node = hitNode(toWorld(point));
      pointerDrag = { pointerId: event.pointerId, node, start: point, last: point, moved: false, offset: null, viewport: { ...state.viewport } };
      if (node) {
        const position = state.positions.get(node.id);
        const world = toWorld(point);
        pointerDrag.offset = { x: position.x - world.x, y: position.y - world.y };
      }
    }

    function pointerMove(event) {
      const point = screenPoint(event);
      if (!pointers.has(event.pointerId)) {
        const node = hitNode(toWorld(point));
        const nextHovered = node ? node.id : null;
        if (nextHovered !== state.hovered) {
          state.hovered = nextHovered;
          requestDraw();
        }
        updateTooltip(node, event.clientX, event.clientY);
        return;
      }
      pointers.set(event.pointerId, point);
      if (pointers.size >= 2 && pinch) {
        const pair = Array.from(pointers.values());
        const middle = { x: (pair[0].x + pair[1].x) / 2, y: (pair[0].y + pair[1].y) / 2 };
        const distance = Math.max(1, Math.hypot(pair[0].x - pair[1].x, pair[0].y - pair[1].y));
        const k = clamp(pinch.viewport.k * distance / pinch.distance, 0.12, 4);
        state.viewport = { k, x: middle.x - pinch.world.x * k, y: middle.y - pinch.world.y * k };
        state.userAdjusted = true;
        refs.canvas.classList.add('is-dragging');
        requestDraw();
        return;
      }
      if (!pointerDrag || pointerDrag.pointerId !== event.pointerId) return;
      if (!pointerDrag.moved && Math.hypot(point.x - pointerDrag.start.x, point.y - pointerDrag.start.y) > 4) {
        pointerDrag.moved = true;
        refs.canvas.classList.add('is-dragging');
        updateTooltip(null);
      }
      if (!pointerDrag.moved) return;
      if (pointerDrag.node) {
        const world = toWorld(point);
        const position = state.positions.get(pointerDrag.node.id);
        if (position) {
          position.x = world.x + pointerDrag.offset.x;
          position.y = world.y + pointerDrag.offset.y;
          position.fixed = true;
          state.draggedNode = pointerDrag.node.id;
          state.userAdjusted = true;
          requestDraw();
        }
      } else {
        state.viewport.x += point.x - pointerDrag.last.x;
        state.viewport.y += point.y - pointerDrag.last.y;
        state.userAdjusted = true;
        requestDraw();
      }
      pointerDrag.last = point;
    }

    function pointerUp(event) {
      const active = pointerDrag && pointerDrag.pointerId === event.pointerId ? pointerDrag : null;
      const wasPinching = pointers.size >= 2;
      pointers.delete(event.pointerId);
      if (refs.canvas.hasPointerCapture && refs.canvas.hasPointerCapture(event.pointerId)) refs.canvas.releasePointerCapture(event.pointerId);
      if (wasPinching) {
        if (pointers.size < 2) pinch = null;
        pointerDrag = null;
      } else if (active) {
        pointerDrag = null;
        if (!active.moved) {
          if (active.node) selectFromCanvas(active.node);
          else if (state.selected) {
            navigateGraph('#map', true);
          }
        }
      }
      refs.canvas.classList.remove('is-dragging');
    }

    function canvasKeyDown(event) {
      if (event.key === 'Escape') {
        event.preventDefault();
        if (state.selected) navigateGraph('#map', true);
        return;
      }
      if (event.key === '+' || event.key === '=') { event.preventDefault(); zoomAt({ x: state.canvasWidth / 2, y: state.canvasHeight / 2 }, 1.2); return; }
      if (event.key === '-' || event.key === '_') { event.preventDefault(); zoomAt({ x: state.canvasWidth / 2, y: state.canvasHeight / 2 }, 1 / 1.2); return; }
      if (event.key === '0' || event.key === 'Home') { event.preventDefault(); fitView(true); return; }
      if (event.key === 'ArrowRight' || event.key === 'ArrowDown' || event.key === 'ArrowLeft' || event.key === 'ArrowUp') {
        const nodes = lastGraph.nodes;
        if (!nodes.length) return;
        event.preventDefault();
        const currentIndex = state.selected ? nodes.findIndex((node) => node.id === (state.selected.type === 'label' ? `label:${state.selected.id}` : state.selected.id)) : -1;
        const direction = event.key === 'ArrowRight' || event.key === 'ArrowDown' ? 1 : -1;
        let nextIndex;
        if (currentIndex < 0) nextIndex = direction > 0 ? 0 : nodes.length - 1;
        else nextIndex = (currentIndex + direction + nodes.length) % nodes.length;
        const node = nodes[nextIndex];
        if (node.type === 'label') navigateGraph(labelHash(node.tag), true);
        else if (node.type === 'unclassified') navigateGraph(UNCLASSIFIED_HASH, true);
        else navigateGraph(paperHash(node, node.labels[0]), true);
        requestAnimationFrame(() => focusNode(node.id, node.type === 'label' ? 1.1 : 1.45));
        return;
      }
      if ((event.key === 'Enter' || event.key === ' ') && state.hovered) {
        const node = nodeById(state.hovered);
        if (node) { event.preventDefault(); selectFromCanvas(node); }
      }
    }

    function bindEvents() {
      refs.search.addEventListener('input', () => {
        state.query = refs.search.value;
        state.searchIndex = 0;
        renderSearchResults(true);
      });
      refs.search.addEventListener('focus', () => { if (refs.search.value.trim()) renderSearchResults(true); });
      refs.search.addEventListener('keydown', (event) => {
        if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
          const choices = Math.min(state.searchResults.length, 7);
          if (!choices) return;
          event.preventDefault();
          if (refs.searchResults.hidden) renderSearchResults(true);
          state.searchIndex = (state.searchIndex + (event.key === 'ArrowDown' ? 1 : -1) + choices) % choices;
          renderSearchResults(true);
        } else if (event.key === 'Enter' && !refs.searchResults.hidden && state.searchResults[state.searchIndex]) {
          event.preventDefault();
          chooseSearchNode(state.searchResults[state.searchIndex]);
        } else if (event.key === 'Escape') {
          event.preventDefault();
          event.stopPropagation();
          if (!refs.searchResults.hidden) closeSearch();
          else if (refs.search.value) {
            refs.search.value = '';
            state.query = '';
            renderSearchResults(false);
          }
        }
      });
      refs.searchClear.addEventListener('click', () => {
        refs.search.value = '';
        state.query = '';
        closeSearch();
        refs.search.focus();
      });
      const outsideSearch = (event) => { if (!event.target.closest('.dg-search-row')) closeSearch(); };
      document.addEventListener('pointerdown', outsideSearch);

      refs.viewButtons.forEach((button) => button.addEventListener('click', () => navigateGraph(button.dataset.view === 'all' ? '#map/all' : '#map', true)));
      refs.layout.addEventListener('change', () => {
        state.layout = refs.layout.value;
        state.draggedNode = null;
        computeLayout(state.layout);
        state.fitted = false;
        state.userAdjusted = false;
        fitView(true);
        say(state.layout === 'time' ? T('已按创立年份排列研究方向。') : T('已按关联关系排列研究方向。'));
      });
      refs.showPapers.addEventListener('change', () => {
        state.showPapers = refs.showPapers.checked;
        if (!state.showPapers) state.neighborhood = false;
        refreshFilter(false);
      });
      refs.paperType.addEventListener('change', () => { state.paperType = refs.paperType.value; refreshFilter(false); });
      refs.edgeInputs.forEach((input) => input.addEventListener('change', () => {
        state.edgeKinds[input.dataset.edge] = input.checked;
        refreshFilter(false);
      }));
      refs.neighborhood.addEventListener('click', () => {
        if (!state.selected) return;
        state.neighborhood = !state.neighborhood;
        refreshFilter(true);
        say(state.neighborhood ? T('只显示选中节点和直接相邻节点。') : T('已恢复全图。'));
      });
      root.querySelector('[data-zoom="in"]').addEventListener('click', () => zoomAt({ x: state.canvasWidth / 2, y: state.canvasHeight / 2 }, 1.25));
      root.querySelector('[data-zoom="out"]').addEventListener('click', () => zoomAt({ x: state.canvasWidth / 2, y: state.canvasHeight / 2 }, 0.8));
      root.querySelector('[data-fit]').addEventListener('click', () => { state.userAdjusted = false; fitView(true); });
      root.querySelector('[data-reset]').addEventListener('click', () => {
        computeLayout(state.layout);
        state.draggedNode = null;
        state.fitted = false;
        state.userAdjusted = false;
        fitView(true);
        say(T('已重置移动过的节点和视图。'));
      });
      refs.browserButton.addEventListener('click', () => openBrowser());
      root.querySelector('[data-close-browser]').addEventListener('click', closeBrowser);
      refs.browserLayer.addEventListener('pointerdown', (event) => { if (event.target === refs.browserLayer) closeBrowser(); });
      refs.browserInput.addEventListener('input', () => { state.browserQuery = refs.browserInput.value; renderBrowserList(); });

      refs.canvas.addEventListener('pointerdown', pointerDown);
      refs.canvas.addEventListener('pointermove', pointerMove);
      refs.canvas.addEventListener('pointerup', pointerUp);
      refs.canvas.addEventListener('pointercancel', pointerUp);
      refs.canvas.addEventListener('pointerleave', () => {
        if (!pointers.size) { state.hovered = null; updateTooltip(null); requestDraw(); }
      });
      refs.canvas.addEventListener('wheel', (event) => {
        event.preventDefault();
        const multiplier = Math.exp(-event.deltaY * (event.deltaMode === 1 ? 0.025 : 0.0015));
        zoomAt(screenPoint(event), multiplier);
      }, { passive: false });
      refs.canvas.addEventListener('dblclick', (event) => {
        const node = hitNode(toWorld(screenPoint(event)));
        if (node) selectFromCanvas(node);
        else zoomAt(screenPoint(event), 1.55);
      });
      refs.canvas.addEventListener('keydown', canvasKeyDown);

      root.addEventListener('keydown', (event) => {
        if (event.key === 'Escape') {
          if (state.browserOpen) { event.preventDefault(); closeBrowser(); return; }
          if (!refs.searchResults.hidden) { event.preventDefault(); closeSearch(); return; }
          if (state.selected && state.view === 'graph') { event.preventDefault(); navigateGraph('#map', true); }
        }
        if (event.key === 'Tab' && state.browserOpen) {
          const focusable = Array.from(refs.browser.querySelectorAll('button, input')).filter((item) => !item.disabled);
          if (!focusable.length) return;
          const first = focusable[0];
          const last = focusable[focusable.length - 1];
          if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
          else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
        }
      });
      const onHashChange = () => applyHash(global.location.hash, false);
      global.addEventListener('hashchange', onHashChange);
      let resizeObserver = null;
      if (typeof ResizeObserver === 'function') {
        resizeObserver = new ResizeObserver(resizeCanvas);
        resizeObserver.observe(refs.stage);
      } else global.addEventListener('resize', resizeCanvas);
      return () => {
        document.removeEventListener('pointerdown', outsideSearch);
        global.removeEventListener('hashchange', onHashChange);
        if (resizeObserver) resizeObserver.disconnect();
        else global.removeEventListener('resize', resizeCanvas);
      };
    }

    computeLayout(state.layout);
    syncControls();
    renderView();
    renderInspector();
    const unbind = bindEvents();
    resizeCanvas();
    if (global.location.hash.startsWith('#map')) applyHash(global.location.hash, true);
    else fitView(false);
    requestDraw();

    return {
      focus(rawHash) {
        const hash = String(rawHash || '#map');
        const normalized = hash.startsWith('#') ? hash : `#${hash}`;
        if (!normalized.startsWith('#map')) return false;
        navigateGraph(normalized, true);
        return true;
      },
      destroy() {
        unbind();
        refs.canvas.width = 0;
        refs.canvas.height = 0;
        root.replaceChildren();
        root.classList.remove('dstz-graph');
      }
    };
  }

  global.DSTZGraph = Object.freeze({ mount });
})(window);
