# Operating manual for this repo

This is a **personal paper-reading knowledge base**. The human reads papers *with* you to
distill them and develop their own research thinking. Optimize for that, not for producing
shareable summaries.

## The database model

There is no database server. The "database" is:
- The **YAML frontmatter** of every file in `papers/` (machine-readable fields).
- `INDEX.md` — a master table regenerated from that frontmatter.
- `topics/` — one page per topic, an evolving taxonomy.
- Plain-text search (`rg`) over all of the above.

Before writing or answering, **read `INDEX.md` and grep `papers/` + `topics/`** so your
output is relational ("unlike `[[x]]`, this…") rather than generic.

## Paper notes

- One file per paper at `papers/<year>-<kebab-title>.md` (truncate title to ~6 words).
- Use `templates/paper.md` as the structure. Frontmatter schema:

```yaml
title:            # full title
authors:          # [first, ...]  (first few is fine)
year:             # int
venue:            # conf/journal or "preprint"
url:              # landing page (e.g. arxiv abs)
pdf:              # direct PDF link
html:             # arxiv/ar5iv HTML link if it exists (deep-linkable) — else omit
code:             # repo link if any — else omit
topics: []        # lowercase-kebab slugs, reuse existing ones from topics/
status:           # skimmed | read | deep
rating:           # 1-5, OPTIONAL — the human sets this, not you
related: []       # slugs of related notes in papers/
added:            # YYYY-MM-DD
```

### Body sections (in order)

1. **Key insights** — ≤100 words. The ideas, not the abstract. Why it's non-obvious.
2. **Implementation & results** — ≤100 words. How it works + the headline numbers/ablations.
3. **How this relates to what I've read** — situate against existing notes via `[[slug]]`
   links (builds-on / contradicts / same-method / supersedes). If the DB is empty in this
   area, say so plainly.
4. **🟡 Your take (open)** — 3–5 sharp, *paper-specific* prompts as a checklist for the
   human. See cardinal rules.
5. **Q&A log** — accumulates discussion over time (from `/read-paper` and later `/go-deeper`).

Total of sections 1+2 is ~200 words. Be dense; cut hedging.

## Cardinal rules

1. **Never fill in "Your take."** Never invent, guess, or paraphrase the human's opinions.
   Leave the prompts unanswered (🟡). The human answers them; once answered they mark it 🟢.
   This section is the entire point of the repo — protect it.
2. **Always end a reading session by surfacing the take-prompts in chat** and asking for the
   human's view. Offer to go deeper. Do not let a paper be "done" without inviting encoding.
3. **Cite claims with deep links.** Prefer arXiv/ar5iv HTML anchors so a link jumps to the
   exact place. Anchor conventions: section `#S3`, subsection `#S3.SS1`, paragraph `#S3.p4`,
   figure `#S3.F2`, equation `#S3.E4`. PDF fallback: `<pdf-url>#page=N`.
4. **Reuse topic slugs.** Read `topics/` first; only mint a new topic when genuinely new,
   and create/update its page when you do.
5. **Keep `INDEX.md` in sync.** Every new/edited note updates its row.
6. **Don't hoard.** Reference papers by link; don't commit PDFs (see `.gitignore`).
7. **Extraction is regenerable; don't pad.** If detail is needed later, the human asks and
   you re-derive it from the live link. Notes are an index + judgments, not a transcript.

## Skills

- `/read-paper <url|path> [--effort low|med|high]` — ingest a paper into a note.
- (planned) `/go-deeper`, `/reorganize`, `/map`.
