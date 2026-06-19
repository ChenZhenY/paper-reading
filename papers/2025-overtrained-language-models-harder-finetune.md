---
title: "Overtrained Language Models Are Harder to Fine-Tune"
short: "Overtrained LMs"
authors: [Jacob Mitchell Springer, Sachin Goyal, Kaiyue Wen, et al.]
year: 2025
venue: preprint
summary: "Beyond an inflection point, extra pre-training makes models harder to fine-tune and worse downstream — rising parameter sensitivity means pre-training loss no longer predicts downstream quality."
url: https://arxiv.org/abs/2503.19206
pdf: https://arxiv.org/pdf/2503.19206
html: https://arxiv.org/html/2503.19206
topics: [llm, scaling-laws, fine-tuning]
status: read
rating:
related: [2022-training-compute-optimal-chinchilla]
added: 2026-06-05
---

# Overtrained Language Models Are Harder to Fine-Tune

> **Why this pairs with [[2022-training-compute-optimal-chinchilla]]:** it enters the
> *post-compute-optimal* regime (small model, huge token count) that Chinchilla's "scale equally"
> story pushes you toward for inference — and finds a hidden tax on *fine-tunability*.

## Key insights
Does more pre-training always help the *final*, post-trained model? **No.** Past an inflection point,
extra pre-training tokens make a model **harder to fine-tune** and yield *worse* downstream
performance — **"catastrophic overtraining."** The engine is **progressive sensitivity**: as
pre-training extends, parameters grow monotonically more sensitive to *any* perturbation —
fine-tuning *or* random Gaussian noise. Downstream quality = (pre-training gain) − (sensitivity
penalty); the penalty eventually wins, tracing a **U-shape**. The punchline that bites the scaling
literature: **pre-training loss is not a sufficient statistic for downstream quality**, and the
optimum hinges on **pre-train ↔ fine-tune task misalignment**.

## Implementation & results
Three mutually-reinforcing legs. **(1) Real models:** OLMo-1B/-2-7B, Amber-7B at intermediate
checkpoints, fine-tuned on Anthropic-HH, TULU, LLaVA — OLMo-1B at **3T < 2.3T tokens** after
instruction tuning. **(2) Controlled sweep:** 15/30/90M params on C4, **4B→128B** tokens, every
checkpoint annealed to zero (kills the LR-schedule confound). **(3) Task-free probe:**
fixed-magnitude Gaussian weight noise whose perplexity jump *rises monotonically* with tokens →
fragility is intrinsic, not a fine-tuning artifact. The effect survives tuning the fine-tuning LR;
only *rapid* LR decay escapes. Inflection ≈**2.5T** (OLMo-1B); **not** seen on 7B ≤3T. Backed by
2-layer-linear theory.

## How this relates to what I've read
Direct counterpoint and extension to [[2022-training-compute-optimal-chinchilla]] (builds-on →
*complicates*). Chinchilla minimizes **pre-training loss** for a fixed compute budget (scale N≈D,
~20 tok/param). This paper works in the **post-compute-optimal** regime everyone actually ships for
inference (small model, many tokens) and exposes a **second optimum** — best for *fine-tunability* —
that can sit *left* of "more tokens is better," all while attacking Chinchilla's own yardstick
(loss ≠ downstream quality). **Contribution type:** a new empirical phenomenon + mechanistic account
+ linear-theory characterization. It is **Chinchilla's first `related:` neighbour** in the
`language-models` area. Unrelated to the TAMP cluster — though the **VLA / robot-foundation-model**
angle (fine-tuning a policy from an over-pre-trained VLM backbone) is a live crossover to the
manipulation notes.

## 🟡 Your take (open)
<!-- AI leaves 3-5 sharp prompts here and does NOT answer them. You do. Mark 🟢 when done. -->
- [ ] 🟡 **Misalignment is load-bearing.** The theory predicts *no* catastrophe when pre-train and
  fine-tune tasks are aligned (α≈1). So is "catastrophic overtraining" really just "your downstream is
  misaligned with pre-training"? For *your* adaptation tasks, how misaligned are they — and does that
  predict whether you'd ever hit the inflection?
- [ ] 🟡 **External validity.** 7B shows nothing up to 3T; the dramatic case is a 1B model. Small-model
  / extreme-token-ratio curiosity, or does it bite frontier models at today's 15–30T budgets? What
  evidence would settle it for you?
- [ ] 🟡 **Law or hyperparameter artifact?** Rapid LR decay (and regularization, at a downstream cost)
  avoids it. What is the *cleanest* experiment that separates a "fundamental limit" from "you forgot to
  lower the fine-tuning LR"?
- [ ] 🟡 **Your domain.** Would you bet the *most* pre-trained VLM backbone is the best base for robot
  fine-tuning — or measure the inflection on your own adaptation first? Does this change how you'd spend
  a pre-training budget (Chinchilla-optimal vs deliberately under-train for adaptability)?

## Q&A log
<!-- Discussion accumulates here over time (read-paper, go-deeper). -->
- **2026-06-05 — condensed from our reading discussion.** Source: arXiv 2503.19206 v2
  ([abs](https://arxiv.org/abs/2503.19206) · [html](https://arxiv.org/html/2503.19206)), Springer,
  Goyal, Wen, … Neubig, Raghunathan (CMU); 72 pp. No official code located → `code:` omitted.
- **Design & verification.** Three legs, each covering the others' weakness: real-model checkpoints
  ([§2](https://arxiv.org/html/2503.19206#S2)); a controlled small-model sweep that **anneals every
  checkpoint to zero** to remove the "later checkpoint = different LR" confound
  ([§3.2](https://arxiv.org/html/2503.19206#S3.SS2)); and a **task-free Gaussian-perturbation probe**
  ([§3.3](https://arxiv.org/html/2503.19206#S3.SS3)) whose monotone rise is the cleanest evidence that
  fragility is intrinsic. The fine-tuning-LR objection is largely **defused**: degradation persists
  even after tuning the FT LR to maximize ID performance ([§3.4](https://arxiv.org/html/2503.19206#S3.SS4),
  Figs 6–7); only rapid LR decay escapes both ID & OOD, and the regularization fix trades away
  downstream quality.
- **Boundary (undertrained ↔ overtrained).** An **inflection point** (Def 4.2) = the token budget where
  downstream performance first turns back up (bottom of the U). ≈**2.5T** for OLMo-1B (instruction
  tuning); shifts *earlier* with larger fine-tuning LR / perturbation γ / task-misalignment; **not
  observed on 7B ≤3T** → the boundary rises with model scale. So "overtrained" is *relative to how
  you'll adapt the model*, not an absolute token count.
- **Theory ([§4](https://arxiv.org/html/2503.19206#S4)).** 2-layer linear net (Saxe/Gidel lineage),
  data y = Aᵖʳᵉ·x, model θ = W₁W₂ via gradient flow. **Incremental feature learning** (Thm 4.1):
  singular directions are acquired one-at-a-time, so "more pre-training" = "more locked-in features."
  Under **(α,r)-misalignment** (Def 4.5, α>1): **Thm 4.6** — the post-FT rise in pre-training loss is
  ≥0 and *monotone* in #features (progressive sensitivity); **Thm 4.7** — beyond a threshold α₀ the
  downstream loss *inevitably* increases without regularization, and regularization only delays it by
  sacrificing fine-tuned loss. **No closed-form optimal stop** — conditions for inevitability, not a
  predictive T*.
- **AI reading notes (mine — not "Your take").** (a) The strongest leg is the task-free noise probe;
  it's the hardest result to wave away as an LR artifact. (b) α>1 misalignment does the heavy lifting,
  so the real story is *over-specialization* to pre-training-specific feature directions. (c) Biggest
  threat to importance is the 7B null result — frontier-scale problem or sub-1B curiosity? (d)
  Relational kicker: it introduces a *second* optimum (fine-tunability), distinct from Chinchilla's
  pre-training-loss optimum.
