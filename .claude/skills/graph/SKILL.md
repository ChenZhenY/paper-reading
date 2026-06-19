---
name: graph
description: >
  Regenerate graph.html — an interactive, Obsidian-style force-graph of the whole knowledge base:
  papers + topics as nodes, curated related[] links and topic membership as edges. Open it in a
  browser to explore connections; hover a paper for authors + a one-line summary. Invoke as /graph.
---

# graph

Builds a self-contained `graph.html` at the repo root from the YAML frontmatter of `papers/*.md`
and `topics/*.md` — the same "database" `INDEX.md` is regenerated from (see `CLAUDE.md`). It is a
**view, not a source**: never hand-edit `graph.html`; change a note's frontmatter and rebuild.

## Procedure

1. Run the builder in the local uv env:
   ```
   uv run tools/build_graph.py
   ```
2. It parses every note's frontmatter, writes `graph.html` (data embedded inline; the force-graph
   library loads from CDN, so the first open needs internet), and prints
   `N nodes (… papers, … topics), M edges`.
3. **Report** the counts and **any dangling-reference warnings** it prints — a `related[]` slug with
   no matching note, or a topic with no page. Those are real KB inconsistencies worth fixing, not
   graph bugs. Then tell the user to open `graph.html` in a browser.

## What the graph shows

- **Nodes:** papers (colored by area; labelled *title (year)*) + topics (yellow). Size ∝ #connections.
- **Edges:** curated `related[]` (paper↔paper) + topic membership (paper↔topic).
- **Hover** a paper → authors · venue · year + its one-line `summary:`. **Click** → opens its `url`.
- **Toggles:** recolor by area / status / rating / year. The search box focuses a paper.

## Notes

- This only regenerates the view — it reads no new paper. `/read-paper` and `/reorganize` already
  rebuild `graph.html` automatically after they change frontmatter, so run `/graph` mainly to refresh
  on demand or after hand-editing frontmatter.
- The hover summary is the note's `summary:` field; if a note lacks one the hover says "no summary
  yet" — add a one-sentence `summary:` to its frontmatter and rebuild.
