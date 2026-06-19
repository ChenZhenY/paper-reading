---
title: "Training Compute-Optimal Large Language Models"
short: "Chinchilla"
authors: [Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, et al.]
year: 2022
venue: NeurIPS 2022
summary: "Shows compute-optimal LLM training scales model size and data equally (~20 tokens/param); most large models were badly undertrained. Chinchilla-70B beats Gopher-280B at equal compute."
url: https://arxiv.org/abs/2203.15556
pdf: https://arxiv.org/pdf/2203.15556
html: https://ar5iv.org/abs/2203.15556
topics: [llm, scaling-laws]
status: read
rating:
related: [2025-overtrained-language-models-harder-finetune]
added: 2026-06-05
---

# Training Compute-Optimal Large Language Models (Chinchilla)

> **Why you flagged this one:** the *framing question*, the *clean model-only / data-only ablation*
> done three independent ways, and the *visualization* — recreated below in [Figure worth stealing](#figure-worth-stealing).

## Key insights
The question: under a fixed compute budget *C*, how should you split it between model size *N* and
training tokens *D*? The answer overturns prior practice — scale them **equally** (N\_opt ∝ C^≈0.5,
D\_opt ∝ C^≈0.5), roughly **20 tokens per parameter**, so "double the data every time you double the
model." Most large models (Gopher 280B, GPT-3) were far too big and badly **undertrained**. Proof by
construction: **Chinchilla — 70B params, 1.4T tokens — 4× smaller than Gopher at the *same* compute —
beats it across the board.** Compute spent on parameters you can't feed enough data is wasted.

## Implementation & results
Three independent estimators of the optimal frontier, all agreeing: **(1)** fix model sizes, vary
tokens, take the loss envelope; **(2)** *IsoFLOP* — fix the FLOP budget (9 values), vary model size,
fit a parabola per budget, read off its minimum; **(3)** fit a parametric law L(N,D)=E+A/N^α+B/D^β to
all runs and minimize under a compute constraint. Fitted exponents (a, b): (.50, .50), (.49, .51),
(.46, .54) — ≈0.5 each. Gopher 280B / 300B-tok → Chinchilla 70B / 1.4T-tok at equal compute; MMLU
**67.6 vs 60.0**, BIG-bench **65.1 vs 54.4** (5-shot).

## How this relates to what I've read
**Contribution type: an empirical correction / re-measurement** — it proposes no new model; it
re-measures the scaling trade-off and overturns **Kaplan et al. (2020)**, whose laws under-weighted
data (a learning-rate-schedule confound). It now anchors the `language-models` cluster (still unrelated to the TAMP / manipulation notes); its
first neighbour is [[2025-overtrained-language-models-harder-finetune]], which carries the story
*past* compute-optimal — extra pre-training tokens eventually *hurt* fine-tunability. Filed under the `llm` and `scaling-laws`
topics. Natural neighbours to add next: **Kaplan et al. 2020** (the laws this corrects) and **GPT-3**
(the "too big, undertrained" exhibit).

## Figure worth stealing

![Stylized reconstruction of Chinchilla-style IsoFLOP profiles and the compute-optimal frontier](../assets/chinchilla-isoflop-reconstruction.png)

*Original teaching reconstruction — synthetic data, **not** the paper's figure. Regenerate with
`uv run python tools/plots/chinchilla_isoflop.py`. The paper's real versions are Figs 1 & 3.*

What makes their visualization worth reusing:
- **IsoFLOP profile** (left): hold compute fixed, sweep model size, and the loss traces a clean **U** —
  the minimum *is* the compute-optimal model for that budget. It turns "optimal trade-off" into
  "find the bottom of the curve."
- **Triangulation as the argument**: three different methods plotted on the *same* params-vs-tokens
  axes (Fig 1) land on one line. The figure itself *is* the robustness claim — no extra rhetoric.
- **Log-log frontier** (right): optimal *N* and *D* vs compute become **straight, parallel, slope-≈0.5
  lines**, so "scale them equally" is legible at a glance. Power laws are linear in log-log — exploit it.
- **Reusable recipe**: *sweep one axis at fixed budget → mark the minimum → plot minima vs budget on
  log-log → read the exponent off the slope.*

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [x] 🟢 **(your call, 2026-06-05):** the keepers are (a) the *framing question* — compute as a budget
  to allocate between N and D; (b) the *clean ablation* — isolating model-size-only vs data-size-only,
  triangulated by three independent methods; (c) the *visualization*, worth reusing (above).
- [ ] 🟡 The fits assume a single unbroken power law. Where might the frontier **bend** — very large C,
  repeated/multi-epoch data, MoE, data-constrained regimes? What in *your* setting breaks the IsoFLOP
  parabola assumption?
- [ ] 🟡 Chinchilla optimizes **training** compute and ignores **inference** cost. For a model you'll
  serve heavily the optimum shifts smaller-and-longer-trained — how would you redo Approach 3 with an
  inference-weighted objective?
- [ ] 🟡 The exponents differ across methods (a: .50 / .49 / .46). Is the agreement reassuring, or do
  the three share a hidden assumption (same corpus, same fixed LR schedule)? What would an adversarial
  replication vary first?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-06-05 — ingested via `/read-paper`.** Source read: ar5iv (`https://ar5iv.labs.arxiv.org/abs/2203.15556`); arXiv 2203.15556, NeurIPS 2022 (Hoffmann, Borgeaud, Mensch, … Sifre). No official code/weights released → `code:` omitted.
- **Figure:** `assets/chinchilla-isoflop-reconstruction.png` is an original synthetic reconstruction from `tools/plots/chinchilla_isoflop.py` (matplotlib, in the local uv env) — to learn the technique, not the paper's data.
- **Deep links:** Approach 1 / fix models, vary tokens — [§3.1](https://ar5iv.org/abs/2203.15556#S3.SS1); Approach 2 / IsoFLOP — [§3.2](https://ar5iv.org/abs/2203.15556#S3.SS2); Approach 3 / parametric L(N,D) — [§3.3](https://ar5iv.org/abs/2203.15556#S3.SS3); IsoFLOP + frontier — [Fig 3](https://ar5iv.org/abs/2203.15556#S3.F3); three-method overlay — [Fig 1](https://ar5iv.org/abs/2203.15556#S1.F1).
- **2026-06-05 — neighbour added:** [[2025-overtrained-language-models-harder-finetune]] bears on the open take-prompt about where the frontier *bends* (inference-driven overtraining): it studies the post-compute-optimal regime and finds a fine-tunability cost. (Cross-reference only — that take-prompt is still yours.)
