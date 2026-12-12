#!/usr/bin/env python3
"""Build a self-contained, Obsidian-style graph.html from the KB's frontmatter.

The single source of truth is the YAML frontmatter of ``papers/*.md`` and
``topics/*.md`` — exactly the same "database" that ``INDEX.md`` is regenerated
from. This script reads it and emits one self-contained ``graph.html`` (data
embedded inline, force-graph loaded from CDN) that you can double-click to open;
there is no server and no separate database. Re-run after editing notes, or via
the ``/graph`` skill.

    uv run tools/build_graph.py

Nodes  : papers (labelled by ``short`` name, colored by area) + topics (yellow,
         shown only when toggled on), size ∝ #connections in the current view.
Edges  : curated ``related[]`` links (paper↔paper) + topic membership (paper↔topic).
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = ROOT / "papers"
TOPICS_DIR = ROOT / "topics"
OUT = ROOT / "graph.html"

_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---", re.DOTALL)


def parse_frontmatter(path: Path) -> dict | None:
    """Return the YAML frontmatter of a note as a dict, or None if absent/invalid."""
    m = _FRONTMATTER.match(path.read_text(encoding="utf-8"))
    if not m:
        return None
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError as exc:
        print(f"  ! YAML error in {path.name}: {exc}", file=sys.stderr)
        return None
    return data if isinstance(data, dict) else None


def load_topic_areas() -> dict[str, str]:
    """Map each topic slug -> its declared area (from topics/<slug>.md frontmatter)."""
    areas: dict[str, str] = {}
    for p in sorted(TOPICS_DIR.glob("*.md")):
        if p.name == "README.md":
            continue
        area = (parse_frontmatter(p) or {}).get("area")
        if area:
            areas[p.stem] = area
        else:
            print(f"  ! topic '{p.stem}' has no area: field", file=sys.stderr)
    return areas


def load_papers() -> dict[str, dict]:
    """Map each paper slug -> its frontmatter dict (skips files without a title)."""
    papers: dict[str, dict] = {}
    for p in sorted(PAPERS_DIR.glob("*.md")):
        if p.name == "README.md":
            continue
        fm = parse_frontmatter(p)
        if fm and fm.get("title"):
            papers[p.stem] = fm
    return papers


def majority_area(topics: list[str], topic_area: dict[str, str]) -> str | None:
    """A paper's area = the most common area among its topics, tie-broken by the
    first-listed topic (so it stays deterministic and intuitive)."""
    areas = [topic_area[t] for t in topics if t in topic_area]
    if not areas:
        return None
    counts = Counter(areas)
    top = max(counts.values())
    return next(a for a in areas if counts[a] == top)  # first-listed among the leaders


def build_graph() -> tuple[list[dict], list[dict], list[str]]:
    topic_area = load_topic_areas()
    papers = load_papers()
    paper_slugs, topic_slugs = set(papers), set(topic_area)

    edges: list[dict] = []
    seen_edges: set[tuple[str, str]] = set()
    warnings: list[str] = []
    used_topics: set[str] = set()

    def add_edge(a: str, b: str, kind: str) -> None:
        key = tuple(sorted((a, b)))
        if key not in seen_edges:
            seen_edges.add(key)
            edges.append({"source": a, "target": b, "kind": kind})

    nodes: list[dict] = []
    for slug, fm in papers.items():
        topics = fm.get("topics") or []
        for t in topics:
            if t not in topic_slugs:
                warnings.append(f"{slug}: topic '{t}' has no page in topics/")
                continue
            used_topics.add(t)
            add_edge(slug, f"topic:{t}", "topic")
        for r in fm.get("related") or []:
            if r not in paper_slugs:
                warnings.append(f"{slug}: related '{r}' is not a note in papers/")
                continue
            add_edge(slug, r, "related")
        nodes.append({
            "id": slug,
            "kind": "paper",
            "title": fm.get("title", slug),
            "short": fm.get("short") or fm.get("title", slug),
            "year": fm.get("year"),
            "area": majority_area(topics, topic_area),
            "status": fm.get("status"),
            "rating": fm.get("rating"),
            "authors": fm.get("authors") or [],
            "venue": fm.get("venue"),
            "summary": fm.get("summary"),
            "url": fm.get("url"),
        })

    for t in sorted(used_topics):
        nodes.append({"id": f"topic:{t}", "kind": "topic", "title": t, "short": t, "area": topic_area.get(t)})

    return nodes, edges, warnings


def render_html(nodes: list[dict], edges: list[dict]) -> str:
    payload = json.dumps({"nodes": nodes, "links": edges}, ensure_ascii=True)
    payload = payload.replace("</", "<\\/")  # never break out of the <script> tag
    return HTML_TEMPLATE.replace("/*__DATA__*/", payload)


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Paper-reading graph</title>
<style>
  :root { --bg:#0d0d0d; --fg:#d8dade; --muted:#9aa0a6; --accent:#e3b341; --panel:#16171b; }
  html,body { margin:0; height:100%; background:var(--bg); color:var(--fg);
              font:13px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif; }
  #graph { position:fixed; inset:0; }
  .panel { position:fixed; background:rgba(22,23,27,0.92); border:1px solid #2a2c33;
           border-radius:10px; padding:10px 12px; backdrop-filter:blur(6px); }
  #controls { top:14px; left:14px; display:flex; flex-direction:column; gap:8px; max-width:250px; }
  #controls .row { display:flex; gap:6px; flex-wrap:wrap; align-items:center; }
  #controls .lbl { color:var(--muted); font-size:11px; text-transform:uppercase; letter-spacing:.05em; }
  button { background:#21232a; color:var(--fg); border:1px solid #2f323b; border-radius:6px;
           padding:4px 9px; font-size:12px; cursor:pointer; }
  button:hover { background:#2b2e37; }
  button.active { background:var(--accent); color:#1a1a1a; border-color:var(--accent); font-weight:600; }
  #search { width:100%; box-sizing:border-box; background:#0f1014; color:var(--fg);
            border:1px solid #2f323b; border-radius:6px; padding:5px 8px; font-size:12px; }
  #legend { bottom:14px; left:14px; font-size:12px; }
  #legend .item { display:flex; align-items:center; gap:7px; margin:3px 0; }
  #legend .dot { width:11px; height:11px; border-radius:50%; flex:0 0 auto; }
  #count { bottom:14px; right:14px; color:var(--muted); font-size:11px; }
  #tooltip { position:fixed; pointer-events:none; max-width:360px; z-index:20; display:none;
             background:rgba(20,21,25,0.97); border:1px solid #34373f; border-radius:8px;
             padding:9px 11px; box-shadow:0 6px 24px rgba(0,0,0,.5); }
  #tooltip .t-title { font-weight:600; margin-bottom:3px; }
  #tooltip .t-meta { color:var(--muted); font-size:11px; margin-bottom:5px; }
  #tooltip .t-sum { color:#c7cad0; font-style:italic; }
  #tooltip .t-hint { color:#6b7079; font-size:10px; margin-top:6px; }
  h1 { font-size:13px; margin:0 0 2px; }
  .sub { color:var(--muted); font-size:11px; }
</style>
</head>
<body>
<div id="graph"></div>

<div id="controls" class="panel">
  <div><h1>Paper-reading graph</h1><div class="sub"><b id="headcount" style="color:var(--fg)"></b> · hover → related pull in · click → arXiv</div></div>
  <div class="row" id="colorBtns">
    <span class="lbl">color</span>
    <button data-mode="area" class="active">area</button>
    <button data-mode="status">status</button>
    <button data-mode="rating">rating</button>
    <button data-mode="year">year</button>
  </div>
  <div class="row">
    <button id="topicsBtn">+ topics</button>
    <button id="resetBtn">reset layout</button>
  </div>
  <input id="search" placeholder="search a paper (e.g. RTC, SAIL, π₀.₇)…" autocomplete="off" />
</div>

<div id="legend" class="panel"></div>
<div id="count" class="panel"></div>
<div id="tooltip"></div>

<script src="https://cdn.jsdelivr.net/npm/force-graph"></script>
<script>
const DATA = /*__DATA__*/;

const AREA_COLORS = { "robotics":"#4da3ff", "language-models":"#7ee787", "generative-models":"#ff7b9c", "vision":"#d2a8ff" };
const STATUS_COLORS = { "queued":"#f0883e", "skimmed":"#9aa0a6", "read":"#4da3ff", "deep":"#7ee787" };
const TOPIC_COLOR = "#e3b341", DIM = "#5a5d66", PAPER_FALLBACK = "#9aa0a6";
const LEGENDS = {
  area:   [["robotics","#4da3ff"],["language-models","#7ee787"],["generative-models","#ff7b9c"],["vision","#d2a8ff"],["topic","#e3b341"]],
  status: [["queued","#f0883e"],["skimmed","#9aa0a6"],["read","#4da3ff"],["deep","#7ee787"],["topic","#e3b341"]],
  rating: [["rated","#e3b341"],["unrated","#5a5d66"],["topic","#e3b341"]],
  year:   [["2020","hsl(205,70%,28%)"],["2023","hsl(205,70%,48%)"],["2026","hsl(205,70%,70%)"],["topic","#e3b341"]],
};

let colorMode = "area";
let showTopics = false;   // topics off by default — clean paper graph; toggle on for themes

const idOf = x => (x && typeof x === "object") ? x.id : x;
const nodeById = new Map(DATA.nodes.map(n => [n.id, n]));
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

const YEARS = DATA.nodes.filter(n => n.year).map(n => n.year);
const Y_MIN = Math.min(...YEARS), Y_MAX = Math.max(...YEARS);
function yearColor(y) {
  if (!y) return DIM;
  const t = Y_MAX === Y_MIN ? 1 : (y - Y_MIN) / (Y_MAX - Y_MIN);
  return `hsl(205,70%,${Math.round(28 + t * 42)}%)`;
}
function colorOf(n) {
  if (n.kind === "topic") return TOPIC_COLOR;
  if (colorMode === "area")   return AREA_COLORS[n.area] || PAPER_FALLBACK;
  if (colorMode === "status") return STATUS_COLORS[n.status] || PAPER_FALLBACK;
  if (colorMode === "rating") return n.rating ? TOPIC_COLOR : DIM;
  if (colorMode === "year")   return yearColor(n.year);
  return PAPER_FALLBACK;
}
const radius = n => 2.2 + Math.sqrt((n._deg || 0) + 1) * 1.9;
const labelOf = n => n.kind === "paper" ? `${n.short || n.title} (${n.year ?? "?"})` : n.title;

// ---- view + adjacency (rebuilt when the topics layer is toggled) -----------------
let neighbors = new Map(), incident = new Map(), view = { nodes: [], links: [] };
function buildAdjacency(links) {
  neighbors = new Map(); incident = new Map();
  DATA.nodes.forEach(n => { neighbors.set(n.id, new Set()); incident.set(n.id, new Set()); });
  links.forEach(l => {
    const s = idOf(l.source), t = idOf(l.target);
    if (!neighbors.has(s) || !neighbors.has(t)) return;
    neighbors.get(s).add(t); neighbors.get(t).add(s);
    incident.get(s).add(l); incident.get(t).add(l);
  });
}
function applyData() {
  view = showTopics
    ? { nodes: DATA.nodes, links: DATA.links }
    : { nodes: DATA.nodes.filter(n => n.kind === "paper"), links: DATA.links.filter(l => l.kind === "related") };
  buildAdjacency(view.links);
  view.nodes.forEach(n => n._deg = (neighbors.get(n.id) || new Set()).size);
  Graph.graphData(view);
  const np = view.nodes.filter(n => n.kind === "paper").length, nt = view.nodes.length - np;
  document.getElementById("headcount").textContent = `${np} papers`;
  document.getElementById("count").textContent =
    `${np} papers${showTopics ? ` · ${nt} topics` : ""} · ${view.links.length} links`;
}

// ---- hover highlight --------------------------------------------------------------
let hoverNode = null, hi = { nodes: new Set(), links: new Set() };
function setHover(node) {
  hoverNode = node || null;
  hi.nodes.clear(); hi.links.clear();
  if (node) {
    hi.nodes.add(node.id);
    (neighbors.get(node.id) || new Set()).forEach(id => hi.nodes.add(id));
    (incident.get(node.id) || new Set()).forEach(l => hi.links.add(l));
  }
}

// ---- focus: pull a node's neighbours in; pin everything else so it stays put ------
let focusId = null;
function setFocus(id, reheat) {
  focusId = id;
  DATA.nodes.forEach(n => {
    const free = !id || (neighbors.get(id) && neighbors.get(id).has(n.id));
    if (free || n.x == null) { n.fx = null; n.fy = null; }
    else { n.fx = n.x; n.fy = n.y; }            // freeze non-neighbours (and the focus node itself)
  });
  if (reheat) Graph.d3ReheatSimulation();
}

// ---- tooltip ----------------------------------------------------------------------
const tip = document.getElementById("tooltip");
function showTip(node, evt) {
  if (!node) { tip.style.display = "none"; return; }
  let html;
  if (node.kind === "paper") {
    const meta = [(node.authors || []).join(", "), node.venue, node.year].filter(Boolean).join(" · ");
    html = `<div class="t-title">${esc(node.title)}</div>` +
           (meta ? `<div class="t-meta">${esc(meta)}</div>` : "") +
           (node.summary ? `<div class="t-sum">${esc(node.summary)}</div>`
                         : `<div class="t-sum" style="color:#6b7079">no summary yet</div>`) +
           `<div class="t-hint">click → open on arXiv</div>`;
  } else {
    html = `<div class="t-title" style="color:${TOPIC_COLOR}">${esc(node.title)}</div>` +
           `<div class="t-meta">topic · ${esc(node.area || "—")} · ${node._deg} paper${node._deg === 1 ? "" : "s"}</div>`;
  }
  tip.innerHTML = html;
  tip.style.display = "block";
  const pad = 14, w = tip.offsetWidth, h = tip.offsetHeight;
  let x = evt.clientX + pad, y = evt.clientY + pad;
  if (x + w > innerWidth)  x = evt.clientX - w - pad;
  if (y + h > innerHeight) y = evt.clientY - h - pad;
  tip.style.left = x + "px"; tip.style.top = y + "px";
}

// ---- graph ------------------------------------------------------------------------
const Graph = ForceGraph()(document.getElementById("graph"))
  .backgroundColor("#0d0d0d")
  .nodeId("id")
  .nodeLabel(() => "")
  .linkColor(l => hi.links.has(l) ? "rgba(227,179,65,0.85)" : "rgba(188,192,205,0.38)")
  .linkWidth(l => hi.links.has(l) ? 2.6 : 1.3)
  .nodeCanvasObjectMode(() => "replace")
  .nodeCanvasObject((node, ctx, scale) => {
    const dim = hoverNode && !hi.nodes.has(node.id);
    const r = radius(node);
    ctx.globalAlpha = dim ? 0.12 : 1;
    ctx.beginPath();
    ctx.arc(node.x, node.y, r, 0, 2 * Math.PI);
    ctx.fillStyle = colorOf(node);
    ctx.fill();
    const show = node.kind === "paper"
      ? (scale > 0.6 || hi.nodes.has(node.id) || node === hoverNode)   // short labels → keep them on
      : (scale > 1.1 || hi.nodes.has(node.id) || node === hoverNode);
    if (show) {
      const fs = Math.max(5, 17 / scale);
      ctx.font = `600 ${fs}px -apple-system, Helvetica, Arial, sans-serif`;
      ctx.textAlign = "center"; ctx.textBaseline = "top";
      ctx.shadowColor = "rgba(0,0,0,0.98)"; ctx.shadowBlur = 6;
      ctx.fillStyle = node.kind === "topic" ? TOPIC_COLOR : "#e7e9ee";
      ctx.fillText(labelOf(node), node.x, node.y + r + 1.5);
      ctx.shadowBlur = 0;
    }
    ctx.globalAlpha = 1;
  })
  .nodePointerAreaPaint((node, color, ctx) => {
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.arc(node.x, node.y, radius(node) + 2, 0, 2 * Math.PI);
    ctx.fill();
  })
  .onNodeHover(node => {
    setHover(node);
    document.body.style.cursor = node ? "pointer" : "default";
    clearTimeout(window.__hoverT);
    const id = node ? node.id : null;
    window.__hoverT = setTimeout(() => { if (id !== focusId) setFocus(id, !!id); }, 90);
  })
  .onNodeClick(node => { if (node.kind === "paper" && node.url) window.open(node.url, "_blank"); })
  .onBackgroundClick(() => setFocus(null, true));

Graph.d3Force("charge").strength(-100).distanceMax(320);
Graph.d3Force("link").distance(l => (l.kind === "topic" ? 45 : 55));
Graph.d3VelocityDecay(0.45);
// gentle pull toward centre so disconnected clusters stay compact instead of drifting apart
Graph.d3Force("center2", alpha => {
  const k = alpha * 0.09;
  view.nodes.forEach(n => { if (n.x != null && n.fx == null) { n.vx -= n.x * k; n.vy -= n.y * k; } });
});
// custom "focus" force: nudge the focused node's (free) neighbours toward it
Graph.d3Force("focus", alpha => {
  if (!focusId) return;
  const f = nodeById.get(focusId);
  if (!f || f.x == null) return;
  const nbrs = neighbors.get(focusId);
  if (!nbrs) return;
  const k = alpha * 0.18;
  nbrs.forEach(id => {
    const n = nodeById.get(id);
    if (!n || n.fx != null || n.x == null) return;  // skip pinned / unplaced
    n.vx += (f.x - n.x) * k;
    n.vy += (f.y - n.y) * k;
  });
});

// tooltip follows the cursor
const gEl = document.getElementById("graph");
gEl.addEventListener("mousemove", e => showTip(hoverNode, e));
gEl.addEventListener("mouseleave", () => { tip.style.display = "none"; });

// color toggles
document.querySelectorAll("#colorBtns button").forEach(b => {
  b.addEventListener("click", () => {
    colorMode = b.dataset.mode;
    document.querySelectorAll("#colorBtns button").forEach(x => x.classList.toggle("active", x === b));
    renderLegend();
  });
});
function renderLegend() {
  const items = LEGENDS[colorMode].filter(([name]) => showTopics || name !== "topic");
  document.getElementById("legend").innerHTML =
    items.map(([name, c]) => `<div class="item"><span class="dot" style="background:${c}"></span>${esc(name)}</div>`).join("");
}

// topics layer toggle
const topicsBtn = document.getElementById("topicsBtn");
topicsBtn.addEventListener("click", () => {
  showTopics = !showTopics;
  topicsBtn.textContent = showTopics ? "− topics" : "+ topics";
  topicsBtn.classList.toggle("active", showTopics);
  setFocus(null, false);
  applyData();
  renderLegend();
  setTimeout(() => Graph.zoomToFit(500, 60), 200);
});
document.getElementById("resetBtn").addEventListener("click", () => {
  setFocus(null, true);
  setTimeout(() => Graph.zoomToFit(500, 60), 60);
});

// search → focus a paper (matches the short name OR the full title)
const search = document.getElementById("search");
search.addEventListener("keydown", e => {
  if (e.key !== "Enter") return;
  const q = search.value.trim().toLowerCase();
  if (!q) return;
  const hit = view.nodes.find(n =>
    (n.short || "").toLowerCase().includes(q) || (n.title || "").toLowerCase().includes(q));
  if (hit) { setHover(hit); setFocus(hit.id, true); Graph.centerAt(hit.x, hit.y, 700); Graph.zoom(3, 700); }
  else { search.style.borderColor = "#a33"; setTimeout(() => search.style.borderColor = "", 600); }
});

addEventListener("resize", () => Graph.width(innerWidth).height(innerHeight));
Graph.width(innerWidth).height(innerHeight);
applyData();
renderLegend();
setTimeout(() => Graph.zoomToFit(600, 60), 400);
</script>
</body>
</html>
"""


def main() -> int:
    nodes, edges, warnings = build_graph()
    OUT.write_text(render_html(nodes, edges), encoding="utf-8")
    papers = sum(1 for n in nodes if n["kind"] == "paper")
    topics = len(nodes) - papers
    if warnings:
        print(f"  {len(warnings)} dangling reference(s):", file=sys.stderr)
        for w in warnings:
            print(f"    - {w}", file=sys.stderr)
    print(f"{len(nodes)} nodes ({papers} papers, {topics} topics), {len(edges)} edges → {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
