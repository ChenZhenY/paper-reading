---
name: add-to-list
description: >
  Add a paper to the reading list WITHOUT reading it: a stub note in papers/ with full frontmatter
  (status: queued), topic + related[] links so it shows up in INDEX.md and graph.html, and a 1–3
  sentence AI hot take grounded in what the knowledge base already holds. No summary sections, no
  take-prompts, no deep links. Invoke as /add-to-list <url|arxiv-id> [--note "why I queued it"].
---

# add-to-list

Bookmark a paper into the database so it is *findable and connected* — nothing more. The human has
**not** read it and neither should you (beyond the landing page / abstract). The stub exists to
(a) put a node in the graph next to the right neighbours, and (b) record a first, falsifiable
reaction that `/read-paper` will later confirm or overturn. Read `CLAUDE.md` first; its cardinal rules
apply (especially: never write the human's opinion — the hot take is *yours*, labelled as such).

## Procedure

1. **Resolve the source — abstract only.** Fetch the landing page (project page or arXiv abs).
   Extract title, authors, year, venue (or `preprint`), `url`, `pdf`, `html` (arXiv only), `code`.
   Do **not** read the body of the paper. Budget: one fetch, two if the project page lacks the arXiv id.

2. **Check the database.** Read `INDEX.md`; `rg` the paper's key terms across `papers/` and `topics/`.
   Pick 1–4 `related:` slugs — the notes the human would want next to this one in the graph.

3. **Choose topics.** Reuse existing slugs from `topics/`. Mint a new one only if the paper is
   plainly about something the taxonomy lacks (then create its page with an `area:`). When unsure,
   *don't* mint — `/read-paper` can add it later.

4. **Write the stub** at `papers/<year>-<kebab-title>.md` from `templates/queued.md`:
   - Full frontmatter. `status: queued`. `summary:` ≤25 words, from the abstract, declarative
     (it's the graph hover). `rating:` blank. `added:` today.
   - **Hot take (AI)** — 1–3 sentences, *relational and falsifiable*: what this paper looks like
     from where the DB stands ("reads as X + Y", "the obvious test is whether…", "same move as
     `[[slug]]` but on …"). It must lean on `[[related notes]]`; if the DB has nothing near it, say so
     in one sentence. Do not pad into a summary. It is the AI's take — the human's take does not
     exist yet and no 🟡 prompts are written.
   - **Why queued** — the human's `--note` verbatim if given, else leave `- [ ]` for them.
   - **Q&A log** — one provenance line: what was fetched, topic/related calls made.

5. **Update the taxonomy.** Append a one-line entry to each used topic page, tagged *(queued)*.

6. **Update the derived views.** Add an `INDEX.md` row (newest on top) with status `queued`; run
   `uv run tools/build_graph.py`.

7. **Hand back.** In chat: title, the hot take, the topics/related it was wired to, and offer
   `/read-paper <path>` for later. When that runs on a queued stub it keeps the frontmatter, flips
   `status`, replaces the body with the full note, and moves the hot take into the Q&A log as the
   pre-read prediction (so the human can see whether it held).

## Don'ts
- Don't read or summarize the paper body. Don't write Key insights / Implementation / take-prompts.
- Don't speak for the human. The hot take is the AI's, labelled.
- Don't mint topics speculatively. Don't exceed 3 sentences of hot take.
