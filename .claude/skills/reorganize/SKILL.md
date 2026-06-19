---
name: reorganize
description: >
  Re-derive the topic taxonomy across all paper notes and regroup them: read every note's
  frontmatter, propose merges/splits, write topic pages in topics/, set related[] cross-links
  between notes, and regenerate INDEX.md. Shows a plan before moving files. Invoke as /reorganize.
---

# reorganize

Maintain the database as it grows. Follow `CLAUDE.md` and the taste in `docs/research-stance.md`.

## Procedure

1. **Survey.** Read `INDEX.md` and every `papers/*.md` frontmatter (title, topics, related,
   status, rating) plus the "How this relates" sections. Use `rg` to see the current picture.
2. **Re-derive topics.** Cluster papers by what they're actually about. Propose a taxonomy:
   merge near-duplicate topics, split overloaded ones, rename for clarity. Prefer few meaningful
   topics over many tiny ones (Nielsen: importance over volume). Slugs stay lowercase-kebab.
   Group topics into a small set of **areas** (currently `robotics`, `language-models`); mint a new
   area only when a topic genuinely fits none. Paper `topics:` stay a flat slug list — areas are a
   navigation layer, not folders.
3. **Show the plan first.** Print the proposed taxonomy and any file renames/moves before doing
   them, and wait for confirmation. (Editing frontmatter `topics` and writing topic pages needs
   no confirmation; moving/renaming files does.)
4. **Write topic pages.** For each topic, create/update `topics/<slug>.md`: `area:` frontmatter, a
   one-line definition, then its member papers, each with the one-line relationship to the topic.
   Use `[[note]]` links. Regenerate `topics/README.md` as the by-area tree.
5. **Cross-link.** Set each note's `related:` frontmatter to the slugs of genuinely related notes,
   and ensure "How this relates" names the relationship (builds-on / contradicts / same-method /
   supersedes / complements). This is the graph `/map` traverses.
6. **Regenerate the derived views.** Rebuild `INDEX.md` from frontmatter (newest first), then run
   `uv run tools/build_graph.py` to regenerate `graph.html`.
7. **Report.** Summarize what changed and flag any notes whose **Your take** is still empty —
   the human owes those a judgment (proactivity).

## Don'ts
- Don't invent relationships that aren't there. Don't over-fragment the taxonomy. Never touch
  "Your take".
