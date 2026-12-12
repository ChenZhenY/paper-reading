# Paper Reading

A lightweight, git-tracked knowledge base for reading papers **with** an AI partner —
distilling them and growing *your own* research thinking. No Zotero, no database server,
no PDF hoard: just markdown + YAML frontmatter + git.

## How it works

- Each paper becomes **one markdown file** in [`papers/`](papers/). Its YAML frontmatter is
  the machine-readable "database"; the body is for you and the AI.
- The AI does **extraction** (what the paper says) and **prompts you for encoding**
  (what *you* think). It never fills in your opinions for you — see *Philosophy*.
- Topics live in [`topics/`](topics/) and evolve over time. [`INDEX.md`](INDEX.md) is the
  master table, regenerated from frontmatter.
- Papers are referenced by **link** (arXiv HTML / PDF), with deep links to specific
  sections or paragraphs where possible. We don't download whole papers.

## Usage (in Claude Code)

```
/read-paper <arxiv-url | pdf-url | local-path> [--effort low|med|high]
```

Ingests a paper into a distilled note: a ~200-word summary (key insights +
implementation & results), auto-labeled topics, deep links to key claims, a relation to
what you've already read, and sharp prompts for your own take.

```
/add-to-list <url> [--note "why"]
```

Bookmarks a paper you *haven't* read: frontmatter, topics, `related:` links (so it appears in
`INDEX.md` and the graph, coloured `queued`), plus a 1–3 sentence AI hot take from the knowledge
base. Upgrade later with `/read-paper` on the stub.

## Roadmap

**v1 — done (now).** markdown-per-paper notes, `CLAUDE.md` operating rules, the note
template, `INDEX.md`, and `/read-paper`.

**v2 — next.** Three skills:
- `/go-deeper <paper> [--effort]` — the AI generates its *own* hard questions (weakest claim,
  untested assumption, missing related work, conflicts with `[[an existing note]]`); at higher
  effort it searches related work and reads the linked `code:` repo, then appends to the Q&A
  log. This is the engine that "gradually grabs more nuance" without you transcribing.
- `/reorganize` — re-reads all frontmatter, proposes taxonomy merges/splits as topics mature,
  and updates topic pages + `INDEX.md`. Shows a diff before moving anything (git makes it safe).
- `/map <topic>` — emits a Mermaid mind-map (renders in GitHub/VS Code/Obsidian) plus a short
  prose overview: papers as nodes, edges = builds-on / contradicts / same-method.

**v3 — only if needed.** An optional embeddings index for semantic search, added *only* when
`rg` over a few hundred notes starts to hurt. Deferred on purpose — it's the one piece that
breaks the "lightweight, no-infra" promise, so we don't pay for it until the pain is real.

## Philosophy

AI now handles **extraction** well, and extraction is *regenerable on demand* — so don't
transcribe papers. AI cannot do **encoding**: your judgments, critiques, and connections.
That's the generative act of research, and it's exactly what builds durable understanding.
This repo offloads the first and **forces** the second. The full operating rules for the
AI are in [CLAUDE.md](CLAUDE.md); the reading method and research stance it follows — grounded
in Mitzenmacher, Karpathy, Schulman, Nielsen, and Sutton — are in
[`docs/reading-method.md`](docs/reading-method.md) and [`docs/research-stance.md`](docs/research-stance.md).
