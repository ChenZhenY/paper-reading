---
name: map
description: >
  Generate a Mermaid mind-map / graph overview of a topic (or the whole database): papers as
  nodes, edges labeled builds-on / contradicts / same-method, plus a short prose overview that
  renders in GitHub/VS Code/Obsidian. Invoke as /map <topic|all>.
---

# map

Visualize a slice of the database. The prose overview follows the taste in `docs/research-stance.md`.

## Procedure

1. **Scope.** A topic slug (use its `topics/<slug>.md` member list) or `all`.
2. **Gather.** Pull the relevant notes via frontmatter `topics` and `related`.
3. **Diagram.** Emit a **Mermaid** graph (in a ```mermaid fenced block): nodes = papers (short
   label), edges = relationships drawn from `related` + "How this relates", and **label each edge**
   (builds-on / extends / same-method / contradicts / complements). Use subgraphs for sub-themes.
4. **Write it.** Put the diagram under a `## Map` section of `topics/<slug>.md` (or print it for
   `all`), followed by a 3–5 sentence overview: the shape of the area, the main line of work, and
   the open tension or gap.
5. **No silent truncation.** If a topic has more than ~15 papers, map the most important (by
   rating / centrality) and state what was left out.
