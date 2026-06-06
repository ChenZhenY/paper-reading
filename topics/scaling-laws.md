---
area: language-models
---

# Scaling Laws

How model loss and the *optimal* allocation of resources vary as power laws in compute, parameters,
and data.

## Papers
- [Training Compute-Optimal LLMs / Chinchilla (2022)](../papers/2022-training-compute-optimal-chinchilla.md) — the compute-optimal frontier: N and D should scale ~equally (≈0.5 each), ~20 tokens/param; corrects Kaplan et al. 2020.
- [Overtrained LMs Are Harder to Fine-Tune (2025)](../papers/2025-overtrained-language-models-harder-finetune.md) — scaling *past* compute-optimal: extra pre-training tokens raise parameter sensitivity and degrade fine-tunability — a downstream-cost caveat on "more tokens".

Natural papers to add next: **Kaplan et al. 2020** (original LLM scaling laws this corrects),
Hestness et al. 2017. See also [llm](llm.md), [fine-tuning](fine-tuning.md).
