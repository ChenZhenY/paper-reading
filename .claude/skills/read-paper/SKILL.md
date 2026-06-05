---
name: read-paper
description: >
  Ingest a paper (arXiv/PDF URL or local path) into a distilled, cross-linked markdown note
  in papers/: a ~200-word summary (key insights + implementation & results), auto-labeled
  topics, deep links to key claims, a relation to what's already been read, and sharp prompts
  for the user's own take. Invoke as /read-paper <url|path> [--effort low|med|high].
---

# read-paper

Turn a paper into a note that fits this repo. Read `CLAUDE.md` first — its cardinal rules
override anything here if they ever conflict — then follow the method in `docs/reading-method.md`
and the stance in `docs/research-stance.md`. Assume the human did **pass 1** (manual skim)
themselves; you provide **pass 2** (this summary) and offer **pass 3** (`/go-deeper`).

`--effort` (default `med`):
- **low** — sections 1–2 (summary) + topics only. Fast skim.
- **med** — adds section 3 (relation to the DB) and the take-prompts. The normal mode.
- **high** — also WebSearch 1–3 pieces of related work and, if a `code:` repo exists, fetch
  its README to ground the implementation summary. Note what you checked in the Q&A log.

## Procedure

1. **Resolve the source.**
   - arXiv `…/abs/<id>` → set `url`=abs, `pdf`=`…/pdf/<id>`, `html`=`…/html/<id>`.
   - **Prefer fetching the HTML** (it has deep-link anchors). If HTML 404s (older papers),
     try `https://ar5iv.org/abs/<id>`; else fetch the PDF (WebFetch reads PDFs).
   - Local path → Read it directly.

2. **Check the database first.** Read `INDEX.md`; `rg` the candidate topics and key terms
   across `papers/` and `topics/`. Note which existing notes are related — you'll need them
   for section 3 and the `related:` field. If nothing matches, that's fine — say so.

3. **Extract** title, authors, year, venue, and any `code:` repo link.

4. **Choose topics.** List existing slugs from `topics/`. Reuse them. Only mint a new
   lowercase-kebab slug when the paper is genuinely about something new.

5. **Write the note** at `papers/<year>-<kebab-title>.md` from `templates/paper.md`:
   - Fill frontmatter (leave `rating:` blank — the user sets it; `status: skimmed` unless
     told otherwise; `added:` = today).
   - **Key insights** ≤100 words — *lead with the contribution in one sentence: the question
     the paper answers* (Mitzenmacher), then the non-obvious ideas. **Implementation & results**
     ≤100 words. Dense, no hedging, not a rephrased abstract.
   - **How this relates to what I've read**: classify the contribution (new idea / implementation
     / unification — Mitzenmacher) and state novelty vs `[[related notes]]` with the relationship
     (builds-on / contradicts / same-method / supersedes). Empty DB in this area → say so.
   - Cite 2–4 key claims with **deep links** (HTML anchors `#S3`, `#S3.SS1`, `#S3.p4`,
     `#S3.F2`, `#S3.E4`; or `pdf#page=N`).
   - **🟡 Your take (open)**: 3–5 sharp, paper-specific prompts drawn from the critical + creative
     lenses (`docs/reading-method.md`). Include at least one **critical** (weakest claim /
     unadmitted limitation / questionable assumption / does it scale — Sutton), one **creative**
     (*"what would you do next from here?"* / generalization / link to `[[an existing note]]`),
     and one **goal-driven** (how it bears on the human's own work — Schulman). **Do not answer
     them.** Generic prompts are useless.
   - Seed **Q&A log** with the extraction provenance (source fetched, effort level, anything
     checked at high effort).

6. **Update the taxonomy.** Create/append each used topic's page in `topics/` with a one-line
   definition and a link to this note.

7. **Update `INDEX.md`.** Add a row (newest on top): `| [[title]](papers/slug.md) | year | topics | status | ★ |`. Remove the "No papers yet" placeholder if present.

8. **Hand back to the human.** In chat: show the 200-word summary, then surface the
   take-prompts and explicitly ask for their view (their answers go into "Your take"; offer to
   paste them in and flip 🟡→🟢). Offer `/go-deeper` if the paper looks worth it.

## Don'ts
- Don't fill in "Your take." Don't invent the user's opinions.
- Don't exceed the word limits. Don't transcribe the paper — detail is regenerable on demand.
- Don't commit PDFs or download the whole paper.
