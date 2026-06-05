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

Coming next: `/go-deeper` (AI asks itself the hard questions), `/reorganize` (regroup by
evolving topics), `/map` (Mermaid mind-map of a topic).

## Philosophy

AI now handles **extraction** well, and extraction is *regenerable on demand* — so don't
transcribe papers. AI cannot do **encoding**: your judgments, critiques, and connections.
That's the generative act of research, and it's exactly what builds durable understanding.
This repo offloads the first and **forces** the second. The full operating rules for the
AI are in [CLAUDE.md](CLAUDE.md).
